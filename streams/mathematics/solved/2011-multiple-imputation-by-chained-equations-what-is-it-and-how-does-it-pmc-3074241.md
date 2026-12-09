---
schema_version: '2.1'
id: PMC-3074241
kind: solved_problem
title: 'Multiple imputation by chained equations: what is it and how does it work?'
year: 2011
streams:
- mathematics
solved_by: Human
epistemic_status: replicated
distillation_status: trusted
source_tier: A
license: OA-Verified
source_sha256: be17e03c8c3e76157e90c1c363b7effc96ace7f27bc2d1084f24c1ab27ded380
raw_observation:
  what_was_getting_in_the_way: Early multiple imputation procedures assumed a single large joint model
    for all variables, such as a joint normal distribution, which is rarely appropriate for large datasets
    with hundreds of variables of varying types [s:007].
  what_changed: MICE replaces the single joint model with a series of conditional regression models, where
    each variable with missing data is modeled conditional upon the other variables, allowing each variable
    to be modeled according to its own distribution [s:007].
  what_moved: The method now produces accurate standard errors by creating multiple predictions for each
    missing value, capturing the uncertainty in the imputations rather than treating imputed values as
    known true values [s:004].
one_sentence_insight: By cycling through variable-specific conditional regressions rather than forcing
  one joint distribution, MICE handles mixed variable types flexibly while still accounting for imputation
  uncertainty.
the_trick: Initialize all missing values with simple placeholders (e.g., mean), then iteratively cycle
  through each variable—setting its missing values back to missing, regressing observed values on all
  other variables, and replacing missing values with predictions—repeating until the regression coefficients
  stabilize [s:008]–[s:011]. Each variable gets its own conditional model appropriate to its type (logistic
  for binary, linear for continuous), so no single joint distribution must be assumed. Multiple complete
  datasets are then generated and combined, with variance estimates incorporating both within-dataset
  and between-dataset uncertainty [s:032].
counterfactual: Without multiple imputed datasets, single imputation procedures like mean imputation lead
  to overly precise results and the potential for incorrect conclusions because they do not account for
  uncertainty in the imputations [s:003]. The analyst would proceed as if imputed values were known true
  values, yielding standard errors that are too small.
enabling_conditions:
- Missing data are Missing At Random (MAR), meaning the probability that a value is missing depends only
  on observed values and not on unobserved values [s:006].
- A sufficient number of complete cycles (generally ten) are performed so that the distribution of imputation
  parameters converges and stabilizes [s:011].
- Multiple imputed datasets (5–40) are created and combined using Rubin's rules, incorporating both within
  and between variance [s:015], [s:032].
- Post-imputation diagnostics (summary statistics, histograms, Q-Q plots) are conducted to verify that
  imputed values are consistent with observed distributions [s:023], [s:026].
problem_structure:
  objects: A dataset of N observations across J variables, where some entries are missing; each variable
    has its own type (continuous, binary, categorical, count) and its own conditional distribution given
    the remaining variables.
  unknown: The set of plausible values for each missing entry, represented as a distribution rather than
    a point estimate, plus the final combined parameter estimates and their standard errors across multiple
    imputed datasets.
  constraints: Missing At Random assumption must hold [s:006]; each variable's conditional model must
    match its distributional type; the chained equations must converge to stable parameter distributions
    across cycles [s:011]; the series of conditional distributions may not be consistent with a proper
    joint distribution [s:035].
  objective: Produce accurate standard errors and unbiased parameter estimates by capturing imputation
    uncertainty through multiple completed datasets, rather than treating any single imputation as ground
    truth.
  regime: Large datasets with potentially hundreds of variables of varying types and thousands of observations,
    where complete case analysis is infeasible due to missingness rates well above 5% [s:003], [s:007].
  invariants: The observed values are never altered; only missing entries are replaced. The conditional
    regression structure ensures each variable is modeled on its own terms. The within and between variance
    decomposition remains valid across any number of imputed datasets combined via Rubin's rules.
failed_attempts:
- approach: Single joint model (e.g., joint multivariate normal distribution) for all variables
  operator_class: prior_heuristic
  failure_class: expressiveness_bottleneck
  why_it_failed: Assuming a single large joint model for all variables, such as a joint normal distribution,
    is rarely appropriate for large datasets with hundreds of variables of varying types, because the
    joint model cannot easily handle variables of different types or complexities such as bounds or survey
    skip patterns [s:007], [s:002].
  span: s:007
- approach: Complete case analysis (discarding any observation with a missing value)
  operator_class: prior_heuristic
  failure_class: non_identifiability_or_confounding
  why_it_failed: Complete case analysis relies upon stronger missing data assumptions than multiple imputation
    and can result in biased estimates and a reduction in power; it may be acceptable only when there
    is less than 5% missingness and the missingness is totally random, circumstances that rarely occur
    in practice [s:003].
  span: s:003
- approach: Single imputation procedures (e.g., mean imputation)
  operator_class: prior_heuristic
  failure_class: ill_conditioning
  why_it_failed: Single imputation procedures do not account for the uncertainty in the imputations; once
    completed, analyses proceed as if the imputed values were the known, true values rather than imputed,
    leading to overly precise results and the potential for incorrect conclusions [s:003].
  span: s:003
- approach: Maximum likelihood methods
  operator_class: prior_heuristic
  failure_class: expressiveness_bottleneck
  why_it_failed: Maximum likelihood methods are primarily available for limited model types and cannot
    incorporate auxiliary variables as readily as multiple imputation procedures, which utilize only the
    variables in the analysis model [s:003], [s:018].
  span: s:003
operator_interface:
  requires:
  - A dataset with partially observed variables where missingness depends on observed variables (MAR)
  - A set of conditional regression models, each appropriate to the variable's type (linear, logistic,
    etc.)
  - An initialization strategy (e.g., mean imputation) to seed the iterative cycling
  produces:
  - Multiple completed datasets whose combined within- and between-dataset variance yields accurate standard
    errors reflecting imputation uncertainty
  - Flexible handling of mixed variable types without requiring a single joint distribution
  conflicts_with:
  - When missingness is not at random (MNAR), the conditional models are systematically biased
  - When a proper joint distribution is known and tractable (e.g., multivariate normal with few variables),
    the conditional cycling may converge to an incompatible joint
  - When data have complex dependency structures (clustering, longitudinal) not captured by the conditional
    models
operator_card:
  operator_class: randomized_or_monte_carlo_sampling
  abstract_form: 'Iteratively cycle through a set of variables, each time regressing the currently-missing
    entries of one variable on all others (using current imputed values as predictors), drawing stochastic
    predictions from the fitted conditional model, and repeating until the imputation parameters stabilize;
    then repeat the entire cycling process to generate multiple independent completed datasets whose variability
    captures imputation uncertainty.

    '
  before_state: 'A dataset with partially observed entries where a single joint distributional model is
    either intractable or inappropriate for the mixed types and high dimensionality of the variables.

    '
  obstacle: 'A monolithic joint model forces a single distributional assumption (e.g., multivariate normality)
    across all variables, which fails when variables are heterogeneous in type (binary, count, bounded)
    or when the number of variables is large, making the joint model misspecified and the resulting inferences
    biased or imprecise.

    '
  transformation: 'Decompose the joint modeling problem into a sequence of variable-specific conditional
    regressions. Initialize missing values with simple placeholders, then iteratively: (1) reset one variable''s
    imputed values to missing, (2) fit a conditional model of that variable on all others using observed
    data, (3) draw stochastic predictions for the missing entries from the fitted model, (4) cycle through
    all variables until convergence. Repeat the full cycling process M times to produce M independent
    completed datasets. Combine estimates across datasets using within- and between-dataset variance decomposition.

    '
  invariant_exploited: 'Under the MAR assumption, the conditional distribution of any variable given all
    others contains all information needed to predict its missing values; cycling through conditionals
    approximates draws from the (implicit) joint distribution without requiring it to be specified in
    closed form.

    '
  cost_paid: 'Computational cost of multiple regression fits per cycle times the number of cycles times
    the number of imputed datasets (M × C × V regressions). Theoretical cost: the sequence of conditionals
    may not correspond to a proper joint distribution, so convergence does not guarantee compatibility
    with any single coherent generative model.

    '
  preconditions:
  - Missingness is at random conditional on observed variables (MAR)
  - Each variable's conditional model is correctly or approximately specified (e.g., logistic for binary,
    linear for continuous)
  - Sufficient observed data exist to fit each conditional regression reliably
  - The cycling process is run long enough for parameter stability (convergence)
  failure_modes:
  - Under MNAR, conditional models are systematically biased and imputations are invalid
  - The sequence of conditional models may be mutually incompatible with any proper joint distribution,
    leading to subtle inferential distortions
  - Complex data structures (clustering, longitudinal dependencies, skip patterns) not encoded in the
    conditional models produce biased imputations
  - Insufficient number of imputed datasets (M too small) leads to Monte Carlo error in variance estimates
sources:
- id: PMC-3074241
  title: 'Multiple imputation by chained equations: what is it and how does it work?'
  url: https://doi.org/10.1002/mpr.329
solves:
- P-multiple-imputation-by-chained-equations-what-is-it-and-
uses:
- conditional-regression-cycling
- multiple-imputation-variance-combination
breaks_obstacle:
- joint-model-distributional-rigidity
- imputation-analysis-model-incompatibility
depends_on: []
combines_with: []
provenance:
  memory_snapshot_sha: 42e9706376e1
  domain_engineer:
    role: eng-00
    exec_on: eng-00
    box: BoxA
    port: '19000'
    tok_s: 63.27
  clarity_editor:
    role: eng-08
    exec_on: eng-04
    box: BoxB
  operator_normalizer:
    role: eng-10
    exec_on: eng-04
    box: BoxB
  intake_triage:
    role: eng-11
    exec_on: eng-05
    box: BoxB
  faithfulness_auditor:
    role: eng-18
    exec_on: eng-01
    box: BoxA
    score: 5
  blind_critic:
    role: eng-16
    exec_on: eng-01
    box: BoxA
    score: 5
---

## 0. One-Sentence Insight & The Trick
- **What Was Getting In The Way:** Early multiple imputation procedures assumed a single large joint model for all variables, such as a joint normal distribution, which is rarely appropriate for large datasets with hundreds of variables of varying types [s:007].
- **What Changed:** MICE replaces the single joint model with a series of conditional regression models, where each variable with missing data is modeled conditional upon the other variables, allowing each variable to be modeled according to its own distribution (e.g., logistic for binary, linear for continuous) [s:007].
- **What Moved:** The method now produces accurate standard errors by creating multiple predictions for each missing value, capturing the uncertainty in the imputations rather than treating imputed values as known true values [s:004].
- **One-Sentence Insight:** By cycling through variable-specific conditional regressions rather than forcing one joint distribution, MICE handles mixed variable types flexibly while still accounting for imputation uncertainty [s:007].
- **The Trick:** Initialize all missing values with simple placeholders (e.g., mean), then iteratively cycle through each variable—setting its missing values back to missing, regressing observed values on all other variables, and replacing missing values with predictions—repeating until the regression coefficients stabilize [s:008]–[s:011].
- **Counterfactual:** Without multiple imputed datasets, single imputation procedures like mean imputation lead to overly precise results and the potential for incorrect conclusions because they do not account for uncertainty in the imputations [s:003].

## 1. What Was the Problem?
Missing data are a common problem in psychiatric research, and researchers need principled methods to address them [s:002]. Complete case analysis may be acceptable only when there is less than 5% missingness and the missingness is totally random, but in practice these circumstances rarely occur [s:003]. Complete case analysis relies upon stronger missing data assumptions than multiple imputation and can result in biased estimates and a reduction in power [s:003]. Single imputation procedures, such as mean imputation, are an improvement but do not account for the uncertainty in the imputations; once completed, analyses proceed as if the imputed values were the known, true values rather than imputed, leading to overly precise results and the potential for incorrect conclusions [s:003]. Maximum likelihood methods are sometimes viable but are primarily available for limited model types [s:003]. Multiple imputation involves filling in the missing values multiple times, creating multiple "complete" datasets, where the analyses take into account the uncertainty in the imputations and yield accurate standard errors [s:004].

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)
Many of the initially developed multiple imputation procedures assumed a large joint model for all of the variables, such as a joint normal distribution [s:007]. In large datasets, with hundreds of variables of varying types, this is rarely appropriate [s:007]. The joint model approach cannot easily handle variables of different types (e.g., continuous, binary, categorical, count) or complexities such as bounds or survey skip patterns [s:002]. Maximum likelihood methods are primarily available for limited model types and cannot incorporate auxiliary variables as readily as multiple imputation procedures [s:003], [s:018]. The ability to incorporate additional information through auxiliary variables is a benefit of multiple imputation procedures as compared to standard maximum likelihood methods for handling missing data, which utilize only the variables in the analysis model [s:018].

## 3. What Solution Worked
MICE operates under the assumption that given the variables used in the imputation procedure, the missing data are Missing At Random (MAR), meaning the probability that a value is missing depends only on observed values and not on unobserved values [s:006]. MICE approaches have been used in datasets with thousands of observations and hundreds (e.g., 400) of variables [s:007]. The chained equation approach is very flexible and can handle variables of varying types (e.g., continuous or binary) as well as complexities such as bounds or survey skip patterns [s:002]. Multiple imputation procedures, particularly MICE, are very flexible and can be used in a broad range of settings [s:004]. Because multiple imputation involves creating multiple predictions for each missing value, the analyses of multiply imputed data take into account the uncertainty in the imputations and yield accurate standard errors [s:004].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)
1. **Initialize placeholders:** A simple imputation, such as imputing the mean, is performed for every missing value in the dataset; these mean imputations can be thought of as "place holders" [s:008].
2. **Reset one variable:** The "place holder" mean imputations for one variable ("var") are set back to missing [s:008].
3. **Regress on other variables:** The observed values from the variable "var" are regressed on the other variables in the imputation model, where "var" is the dependent variable and all the other variables are independent variables [s:009].
4. **Impute missing values:** The missing values for "var" are then replaced with predictions from the regression model; when "var" is subsequently used as an independent variable in regression models for other variables, both the observed and these imputed values will be used [s:010].
5. **Cycle through variables:** Steps 2–4 are then repeated for each variable that has missing data; the cycling through each of the variables constitutes one iteration or "cycle" [s:010].
6. **Repeat for convergence:** Steps 2 through 4 are repeated for a number of cycles, with the imputations being updated at each cycle; generally, ten cycles are performed, and by the end of the cycles the distribution of the parameters governing the imputations should have converged in the sense of becoming stable [s:011].
7. **Create multiple datasets:** Once the designated number of cycles has been completed, the entire imputation process is repeated to generate multiple imputed datasets; initial research indicated that 5–10 imputed datasets was sufficient, however, recent research suggests that increasing that to as many as 40 imputed datasets can improve power [s:015].
8. **Analyze and combine:** Each imputed dataset is analyzed using standard analysis methods, and the estimates from each dataset are combined to obtain the final result; the variance estimates involve both the "within" variance calculated for each dataset individually, as well as the "between" variance that reflects the uncertainty in the imputations [s:032].

## 5. Concrete Walkthrough / Core Equation
Consider a toy dataset with 3 variables: age, income, and gender, where all 3 have some missing values [d:toy_check]. The MAR assumption would imply that the probability of a particular variable being missing depends only on the observed values [d:toy_check]. In step 1 of the MICE process, each variable would first be imputed using mean imputation, temporarily setting any missing value equal to the mean observed value for that variable [d:toy_check]. Then in step 2 the imputed mean values of age would be set back to missing [d:toy_check]. In step 3, a linear regression of age predicted by income and gender would be run using all cases where age was observed [d:toy_check]. In step 4, predictions of the missing age values would be obtained from that regression equation and imputed [d:toy_check]. Steps 2–4 would then be repeated for the income variable [d:toy_check].

```python
# [d:toy_check]
import numpy as np

# Toy dataset: 5 observations, 3 variables (age, income, gender_binary)
# Missing values marked as np.nan
data = np.array([
    [25, 50000, 1],
    [30, np.nan, 0],
    [35, 60000, 1],
    [np.nan, 55000, 0],
    [28, 52000, np.nan]
], dtype=float)

# Step 1: Mean imputation for all missing values
means = np.nanmean(data, axis=0)
data_imputed = np.where(np.isnan(data), means, data)

# Step 2: Set age (col 0) missing values back to missing
data_step2 = data.copy()  # original with NaNs
observed_age_mask = ~np.isnan(data_step2[:, 0])

# Step 3: Regress observed age on income (col 1) and gender (col 2)
# Use only rows where BOTH predictors AND target are observed
valid_mask = observed_age_mask & ~np.isnan(data_step2[:, 1]) & ~np.isnan(data_step2[:, 2])
X_obs = data_step2[valid_mask, 1:3]
y_obs = data_step2[valid_mask, 0]
X_obs_with_const = np.column_stack([np.ones(len(X_obs)), X_obs])
beta = np.linalg.lstsq(X_obs_with_const, y_obs, rcond=None)[0]

# Step 4: Predict missing age values using mean-imputed predictors
missing_age_mask = np.isnan(data_step2[:, 0])
X_missing = data_imputed[missing_age_mask, 1:3]  # use mean-imputed for predictors
X_missing_with_const = np.column_stack([np.ones(len(X_missing)), X_missing])
predictions = X_missing_with_const @ beta

# Verify predictions are reasonable (within range of observed ages)
assert np.all(predictions >= np.min(y_obs) - 10) and np.all(predictions <= np.max(y_obs) + 10)
```

## 6. Verification & Where It Breaks
After the data have been imputed and diagnostics have been conducted, it is important to check the model and refine as necessary [s:023]. Summary statistics that provide information on the observed values, the imputed values, and the combined values for each variable are useful for identifying problematic variables and variables that need modification before their use in analyses [s:023]. Histograms, quantile-quantile plots, and density plots provide visual representations of the extent that imputed values differ from observed values [s:026]. Numerical summaries that compare differences in means and standard deviations between the observed and imputed values are an additional approach to identifying variables of concern [s:026]. It is suggested to identify variables where the absolute difference in means between observed and imputed values is greater than two standard deviations, or where the ratio of variances is less than 0.5 or greater than 2.0 [s:026]. A primary disadvantage is that MICE does not have the same theoretical justification as other imputation approaches; in particular, fitting a series of conditional distributions, as is done using the series of regression models, may not be consistent with a proper joint distribution [s:035]. When there are relatively few variables needing imputation and a multivariate normal model would be appropriate, a joint model such as a multivariate normal may be preferable [s:035]. There are also a number of data complexities for which standard imputation strategies do not yet exist, such as clustering and longitudinal data [s:036].
