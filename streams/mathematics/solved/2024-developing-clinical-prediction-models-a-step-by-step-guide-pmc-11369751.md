---
schema_version: '2.1'
id: PMC-11369751
kind: solved_problem
title: 'Developing clinical prediction models: a step-by-step guide'
year: 2024
streams:
- mathematics
solved_by: Human
epistemic_status: replicated
distillation_status: trusted
source_tier: A
license: cc-by
source_sha256: c098a84ecec2161d1e9fa1f1c0ccf911dbeadfe98015c53d4db79b813efcda22
raw_observation:
  what_was_getting_in_the_way: Published prediction models routinely overfit—too many parameters estimated
    from too few data points—so their reported performance is inflated and their real-world usefulness
    is unknown [s:004]. Reviews of 363 cardiovascular models and 308 psychiatric models found most suffered
    from these methodological shortcomings [s:004].
  what_changed: The authors laid out a structured 13-step protocol covering objective definition, sample
    size calculation, missing data handling, penalized model fitting, and mandatory internal and external
    validation [s:005]. This replaced ad-hoc modeling with a reproducible lifecycle that forces honest
    performance assessment [s:041].
  what_moved: Enforcing a strict separation between model development and validation—specifically using
    bootstrapping for internal optimism correction before any external test—ensures reported performance
    reflects true generalizability rather than training-data optimism [s:041].
one_sentence_insight: Prediction models fail when development ignores the structural gap between training-data
  optimism and real-world transportability.
the_trick: 'The key mechanism is enforcing a hard wall between model development and performance assessment:
  never evaluate on the same data used to fit the model. Instead, internal validation via bootstrapping
  corrects for the optimism baked into apparent performance, and only then is external validation on a
  separate population attempted. This two-layer validation, combined with penalization (e.g., LASSO) to
  control parameter complexity, ensures that reported discrimination and calibration metrics are honest
  estimates of future performance rather than artifacts of overfitting.'
counterfactual: Without this structured separation, models like the 363 cardiovascular models reviewed
  would continue to report inflated performance from apparent validation, making them useless in practice
  [s:004]. Any single-population, single-split evaluation leaves optimism uncorrected and transportability
  untested.
enabling_conditions:
- Sufficient sample size relative to the number of candidate predictors (pre-specified via formal calculation)
  [s:022]
- Availability of a second dataset from a different population or setting for external validation [s:013]
- Use of multiple imputation rather than complete-case analysis to preserve sample size and reduce bias
  from missing data [s:025]
- Adoption of penalization methods (LASSO, Ridge) instead of stepwise or univariable selection to control
  model complexity [s:031]
- Reporting aligned with TRIPOD guidelines and risk-of-bias assessment via PROBAST [s:003]
problem_structure:
  objects: A set of candidate predictor variables (continuous, categorical, or derived) measured on a
    cohort of patients, a binary or time-to-event outcome, and a mapping from predictor space to predicted
    risk.
  unknown: The true risk function mapping each patient's predictor profile to their probability of the
    target outcome, and an honest estimate of how well that function generalizes.
  constraints: Finite sample size limits the number of parameters that can be reliably estimated; missing
    data in predictors must be accounted for without discarding observations; predictor associations must
    be preserved (no univariable screening); the model must satisfy both discrimination and calibration
    criteria simultaneously.
  objective: Minimize the gap between apparent performance and true out-of-sample performance, quantified
    by optimism-corrected discrimination (e.g., C-statistic) and calibration (e.g., calibration slope,
    Brier score).
  regime: Finite-sample regime where the ratio of events to candidate predictors is the binding constraint;
    asymptotic guarantees do not apply, so formal sample size calculations and internal validation corrections
    are necessary.
  invariants: The distinction between reproducibility (same population, new patients) and transportability
    (different population) is invariant regardless of modeling technique; calibration must hold for any
    model intended to inform threshold-based clinical decisions.
failed_attempts:
- approach: Apparent validation (evaluating model performance on the same data used for development)
  operator_class: prior_heuristic
  failure_class: non_identifiability_or_confounding
  why_it_failed: Evaluating on training data conflates model fit with model generalizability, producing
    systematically optimistic performance estimates that do not reflect how the model will perform on
    new patients [s:041].
  span: s:041
- approach: Univariable or stepwise variable selection before multivariable model fitting
  operator_class: prior_heuristic
  failure_class: non_identifiability_or_confounding
  why_it_failed: Screening predictors one at a time ignores associations between them, introduces selection
    bias, and degrades predictive performance compared to penalization methods that account for joint
    predictor structure [s:030].
  span: s:030
- approach: Complete-case analysis for handling missing data
  operator_class: prior_heuristic
  failure_class: missing_observable
  why_it_failed: Discarding any observation with a missing predictor value dramatically reduces sample
    size and introduces bias when missingness is not completely random, leading to invalid inferences
    and reduced statistical power [s:024].
  span: s:024
- approach: Ad-hoc modeling without a structured protocol (no pre-specified objective, no sample size
    calculation, no validation plan)
  operator_class: prior_heuristic
  failure_class: asymptotic_or_regime_breakdown
  why_it_failed: Without a pre-specified protocol, critical steps like defining the target population,
    calculating adequate sample size, and planning validation are skipped, leaving the model vulnerable
    to overfitting and unassessable in real-world transportability [s:006].
  span: s:006
operator_interface:
  requires:
  - A labeled dataset with a target population, outcome, and candidate predictor set defined a priori
  - Sufficient sample size relative to candidate parameter count (pre-calculated or post-hoc justified)
  - Missing-data mechanism characterized (MCAR / MAR / MNAR) to select imputation strategy
  produces:
  - An optimism-corrected performance estimate (discrimination + calibration) valid for the target population
  - A transportability-assessed model whose external validation is separable from internal development
  conflicts_with:
  - Apparent validation (same data for development and performance assessment)
  - Univariable or stepwise variable selection that ignores predictor associations
  - Complete-case analysis when missingness is non-trivial
operator_card:
  operator_class: randomized_or_monte_carlo_sampling
  abstract_form: 'A structured multi-step protocol that replaces ad-hoc model fitting with a pipeline
    enforcing sample-size adequacy, stochastic missing-data recovery (multiple imputation), penalized
    estimation, and bootstrap-based internal validation to produce an optimism-corrected performance estimate
    before external testing.

    '
  before_state: 'A dataset with candidate predictors and a binary or continuous outcome, where model parameters
    are fit on the same data used to report performance, yielding an optimistically biased estimate; missing
    data handled by discarding incomplete cases; variable selection done via univariable screening or
    stepwise methods.

    '
  obstacle: 'The ratio of estimated parameters to available data points is too small, causing the model
    to memorize noise in the training set (overfitting). Apparent validation on the same data compounds
    this by reporting the inflated in-sample fit as the model''s true performance. Complete-case deletion
    further shrinks the effective sample, worsening the ratio.

    '
  transformation: '(1) Pre-specify target population and outcome to bound the predictor search space.
    (2) Compute minimum sample size from the candidate parameter count to ensure the parameter-to-sample
    ratio stays above a threshold. (3) Replace complete-case deletion with multiple imputation: generate
    M complete datasets by drawing from the posterior predictive distribution of missing values, fit the
    model on each, and pool estimates via Rubin''s rules. (4) Fit the model with penalization (e.g., L1/L2
    shrinkage) rather than stepwise selection to control effective degrees of freedom. (5) Perform internal
    validation via bootstrap resampling: for each of B bootstrap samples, refit the model, evaluate on
    the original sample, and compute the mean optimism; subtract this optimism from the apparent performance
    to obtain a bias-corrected estimate. (6) Validate the final model on an independent external dataset
    to assess transportability.

    '
  invariant_exploited: 'The expected optimism of a model fit on n samples with p parameters is proportional
    to p/n; bootstrap resampling provides a stochastic estimate of this optimism without requiring a separate
    hold-out set, exploiting the identity that the in-sample fit minus the out-of-sample fit estimates
    the overfitting bias. Multiple imputation exploits the law of total variance to correctly propagate
    uncertainty from missing values into the final estimate.

    '
  cost_paid: 'B bootstrap refits (typically B = 200–1000) multiply computational cost by B; M imputed
    datasets (typically M = 5–20) multiply fitting cost by M; the combined cost is O(B × M × p³) for OLS-based
    models. The protocol also requires upfront sample-size calculation, which may demand larger datasets
    than an ad-hoc approach would use.

    '
  preconditions:
  - Candidate predictor set and outcome are defined before any model fitting begins
  - Sample size is sufficient relative to the number of candidate parameters (e.g., ≥10 events per parameter
    for logistic regression)
  - Missing-data mechanism is at least MAR for multiple imputation to yield unbiased estimates
  - A held-out external dataset exists or can be obtained for transportability assessment
  failure_modes:
  - If apparent validation is used (same data for fit and performance report), the optimism correction
    is bypassed and performance is overestimated
  - If univariable or stepwise selection is used, predictor associations are ignored and the selected
    model is biased regardless of subsequent validation
  - If missing data is handled by complete-case deletion under MNAR, the reduced sample is systematically
    biased and imputation cannot recover validity
  - If the model is poorly calibrated (systematic over- or under-prediction), good discrimination alone
    does not guarantee clinical usefulness
sources:
- id: PMC-11369751
  title: 'Developing clinical prediction models: a step-by-step guide'
  url: https://doi.org/10.1136/bmj-2023-078276
solves:
- P-developing-clinical-prediction-models-a-step-by-step-gui
uses:
- optimism-corrected-internal-validation
- multiple-imputation-missing-data-recovery
breaks_obstacle:
- apparent-validation-optimism
- overfitting-parameter-to-sample-ratio
- complete-case-missing-data-bias
depends_on: []
combines_with: []
provenance:
  memory_snapshot_sha: a308b70774be
  domain_engineer:
    role: eng-00
    exec_on: eng-14
    box: BoxD
    port: '19014'
    tok_s: 56.96
  clarity_editor:
    role: eng-08
    exec_on: eng-00
    box: BoxA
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
    score: 4
  blind_critic:
    role: eng-16
    exec_on: eng-17
    box: BoxE
    score: 4
---

## 0. One-Sentence Insight & The Trick
- **What Was Getting In The Way:** Published prediction modelling studies often have severe methodological limitations, including overfitting—estimating many model parameters from few data points—which leads to overestimating the model's performance and limits internal validity and applicability [s:004].
- **What Changed:** The authors identified 13 steps to guide researchers, emphasizing clear objective definition, rigorous sample size calculation, and proper handling of missing data via multiple imputation [s:005].
- **What Moved:** The shift from ad-hoc modeling to a structured protocol ensures that model performance assessments are honest and free from optimism, particularly when sample sizes are small [s:041].
- **One-Sentence Insight:** Prediction models fail when development ignores the structural gap between training data optimism and real-world transportability [s:041].
- **The Trick:** Enforcing a strict separation between model development steps and validation strategies, specifically using internal validation to correct for optimism before external testing [s:042].
- **Counterfactual:** Without this structured approach, models like the 363 cardiovascular models reviewed would likely remain useless due to methodological shortcomings and lack of external validation [s:004].

## 1. What Was the Problem?
Clinical prediction models aim to forecast future health outcomes to facilitate decision making, yet many published models suffer from severe limitations [s:002]. A review of 363 models for cardiovascular disease concluded that their usefulness remains unclear due to methodological shortcomings and incomplete presentation [s:004]. Similarly, a review of 308 prediction models in psychiatry found that most were at high risk of bias [s:004]. These failures often stem from overfitting, where too many parameters are estimated from too few data points, leading to an overestimation of performance [s:004]. The problem is compounded by the increasing availability of big data and machine learning methods, which can obscure these fundamental issues if not handled with rigorous statistical principles [s:002]. Researchers need a clear, step-by-step guide to navigate these complexities and avoid common pitfalls like inappropriate categorization of continuous variables [s:007].

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)
Prior approaches often got stuck because researchers relied on "apparent validation," using the same dataset for development and performance assessment, which inevitably leads to optimistic results [s:041]. This optimism is particularly dangerous when sample sizes are small and models are complex [s:041]. Furthermore, common practices like univariable selection methods or stepwise variable selection introduce bias and lead to worse predictive performance because they ignore associations between predictors [s:030]. Another bottleneck is the mishandling of missing data; relying only on complete cases can dramatically reduce sample size, while ignoring the uncertainty of missing data leads to invalid inferences [s:024]. The lack of a standardized protocol meant that critical steps, such as defining the target population or assessing clinical usefulness, were often skipped or performed poorly [s:006].

## 3. What Solution Worked
The solution is a comprehensive 13-step guide that structures the entire lifecycle of a prediction model [s:005]. Key components include defining the objective and target population upfront [s:008], calculating the necessary sample size to prevent overfitting [s:022], and using multiple imputation to handle missing data effectively [s:025]. The authors recommend avoiding univariable selection in favor of penalization methods like LASSO or Ridge regression to control model complexity [s:031]. Crucially, the guide mandates a rigorous assessment of both discrimination and calibration [s:035]. For validation, it emphasizes internal validation to correct for optimism [s:042] and external validation to ensure transportability to different populations [s:013]. This structured approach aligns with reporting guidelines like TRIPOD and risk of bias tools like PROBAST [s:003].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)
1.  **Define Objective:** Clearly identify the target population, outcome, and intended users to guide predictor selection and data usage [s:008].
2.  **Literature Review:** Identify relevant predictors and existing models to avoid duplicating efforts and to understand established risk factors [s:011].
3.  **Sample Size Calculation:** Calculate the minimum sample size required to support the number of model parameters, ensuring the model is not overfitting [s:022].
4.  **Handle Missing Data:** Use multiple imputation to create several complete datasets, accounting for missing data uncertainty rather than discarding incomplete cases [s:025].
5.  **Model Development:** Fit models using penalization (e.g., LASSO) to shrink coefficients and prevent overfitting, avoiding stepwise selection methods [s:031].
6.  **Assess Performance:** Evaluate discrimination (ranking ability) and calibration (agreement between predicted and observed) using appropriate metrics like AUC and calibration curves [s:035].
7.  **Internal Validation:** Use techniques like bootstrapping to assess performance on new data from the same population, correcting for optimism in the development data [s:042].
8.  **External Validation:** Test the model on data from different populations or settings to verify transportability and reproducibility [s:013].

## 5. Concrete Walkthrough / Core Equation
The following walkthrough demonstrates the calculation of the **Brier Score**, a metric for overall performance mentioned in the text [s:039]. The Brier Score measures the mean squared difference between predicted probabilities and actual outcomes. It combines calibration and discrimination into a single value. A lower score indicates better performance.

```python
# [d:toy_check]
import numpy as np

# [s:039] The Brier score measures overall performance—it is simply calculated 
# as the mean squared difference between predicted probabilities and actual outcomes.

# Define a toy dataset of 5 patients
# Predicted probabilities (0.0 to 1.0)
y_pred = np.array([0.1, 0.4, 0.6, 0.9, 0.2])

# Actual outcomes (0 = No Event, 1 = Event)
y_true = np.array([0, 0, 1, 1, 0])

# Calculate the Brier Score
# Formula: BS = (1/N) * sum((y_pred - y_true)^2)
squared_errors = (y_pred - y_true) ** 2
brier_score = np.mean(squared_errors)

# Verify the calculation
# (0.1-0)^2 = 0.01
# (0.4-0)^2 = 0.16
# (0.6-1)^2 = 0.16
# (0.9-1)^2 = 0.01
# (0.2-0)^2 = 0.04
# Sum = 0.38
# Mean = 0.38 / 5 = 0.076

expected_score = 0.076

# Assert that the calculated score matches the expected value
assert np.isclose(brier_score, expected_score), f"Brier Score mismatch: {brier_score} != {expected_score}"
```

## 6. Verification & Where It Breaks
Verification of the model relies on distinguishing between **reproducibility** (performance in new patients from the same population) and **transportability** (performance in a different but related population) [s:041]. The guide breaks if **apparent validation** is used, as this overestimates performance due to optimism [s:041]. It also fails if **univariable selection** is used, as this ignores predictor associations and introduces bias [s:030]. Furthermore, the model's validity is compromised if **missing data** is handled by simply excluding cases (complete case analysis) rather than imputation, which reduces sample size and introduces bias [s:024]. Finally, if the model is not **calibrated** (i.e., it systematically overestimates or underestimates risk), it cannot be reliably used for clinical decision-making, even if it has good discrimination [s:036].
