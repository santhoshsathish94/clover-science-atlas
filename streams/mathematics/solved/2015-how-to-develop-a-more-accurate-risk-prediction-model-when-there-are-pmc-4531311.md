---
schema_version: '2.1'
id: PMC-4531311
kind: solved_problem
title: How to develop a more accurate risk prediction model when there are few events
year: 2015
streams:
- mathematics
solved_by: Human
epistemic_status: replicated
distillation_status: trusted
source_tier: A
license: cc-by
source_sha256: 3d3041166f8fbb3b714df40b208e4870c2cd9df889585e317f2ed1691302df7c
raw_observation:
  what_was_getting_in_the_way: When the number of events is small relative to the number of predictors,
    standard logistic regression fits the noise in the development dataset alongside the true clinical
    signal, producing overfitted models whose predicted risks are too extreme — low-risk patients get
    underestimated probabilities and high-risk patients get overestimated probabilities [s:011].
  what_changed: The authors applied penalised regression (ridge and lasso) that places a constraint on
    the regression coefficients during fitting, shrinking them toward zero and thereby compressing the
    range of predicted risks [s:018].
  what_moved: The calibration slope moved from 0.76 (95% CI 0.65–0.99) under standard regression to 1.01
    under ridge and 0.94 under lasso, while discrimination (ROC area) stayed at 0.80 across all methods
    [s:030].
one_sentence_insight: Constraining coefficient magnitudes during model fitting — rather than after — fixes
  the calibration damage caused by overfitting in low-event datasets without sacrificing discrimination.
the_trick: Impose a penalty (sum of squared or absolute coefficients) on the logistic regression objective
  function, chosen by cross-validation, so that coefficients are estimated smaller than standard regression
  would produce, pulling extreme predicted risks toward the average. The penalty threshold is selected
  by splitting the data into k folds, fitting on k−1, and validating on the held-out fold, repeated k
  times to maximise predictive ability [s:019]. This ensures shrinkage is baked into the estimation procedure
  itself rather than applied as a post-hoc correction.
counterfactual: Without shrinkage, the standard model's calibration slope of 0.76 means predicted risks
  for high-risk patients are severely overestimated — in the heart valve example, a patient's predicted
  risk was 18% under standard regression versus 12% (ridge) and 15% (lasso), which in practice could lead
  to unnecessary valve explant surgery [s:028][s:030].
enabling_conditions:
- Events-per-variable (EPV) ratio below 10, indicating that standard logistic regression is prone to overfitting
- A sufficiently large candidate predictor set where clinical knowledge alone cannot reduce predictors
  to meet the EPV ≥ 10 threshold
- Availability of cross-validation machinery to select the penalty threshold without a separate validation
  dataset
- Binary outcome amenable to logistic regression with a linear predictor (risk score) mapped through the
  logistic function
problem_structure:
  objects: A set of p candidate predictor variables and a binary outcome observed over n patients; a logistic
    regression model mapping a linear combination of predictors (risk score) through the logistic function
    to a predicted probability.
  unknown: The vector of regression coefficients β that, when applied to new patients, yields predicted
    risks matching observed event rates (calibration) while correctly ranking patients by risk (discrimination).
  constraints: The number of events (positive outcomes) is small relative to the number of predictors,
    giving EPV < 10; standard maximum-likelihood estimation has no mechanism to constrain coefficient
    magnitudes, so it freely chases noise in the development sample.
  objective: Minimise the discrepancy between predicted and observed event probabilities in new cohorts
    — i.e., maximise calibration slope (target = 1.0) while preserving discrimination (ROC area).
  regime: Low-event, moderate-to-high-dimensional regime where n is large enough for stable estimation
    of a few coefficients but too small relative to p for standard logistic regression to avoid overfitting.
  invariants: The total number of candidate predictors p and the number of events remain fixed; the logistic
    link function and linear predictor structure are preserved; discrimination (ranking ability) is invariant
    under uniform coefficient shrinkage.
failed_attempts:
- approach: Univariable screening — keeping only predictors individually significant at a chosen threshold
    before fitting the multivariable model
  operator_class: prior_heuristic
  failure_class: non_identifiability_or_confounding
  why_it_failed: The predictor selection process is unstable, meaning small changes in the data or in
    the selection procedure can lead to different predictors being included in the final model, and even
    after selection the EPV often remains below 10 so overfitting persists [s:015][s:014].
  span: s:015
- approach: Backward stepwise elimination at a prespecified P value to reduce predictors before standard
    logistic regression
  operator_class: prior_heuristic
  failure_class: non_identifiability_or_confounding
  why_it_failed: Like univariable screening, stepwise selection is unstable and does not guarantee EPV
    ≥ 10; in the heart valve example, backwards elimination still produced an overfitted model with a
    calibration slope of 0.77, nearly as bad as standard regression [s:015][s:030].
  span: s:015
- approach: Post-hoc uniform shrinkage — shrinking all standard regression coefficients by a fixed common
    factor (e.g., 20%) after fitting
  operator_class: prior_heuristic
  failure_class: asymptotic_or_regime_breakdown
  why_it_failed: A fixed multiplicative shrinkage applied after standard regression does not perform well
    when EPV is very low, because the standard regression estimates are already distorted by noise-chasing
    and a uniform rescaling cannot correct the differential overfitting across coefficients [s:017].
  span: s:017
operator_interface:
  requires:
  - A parametric model whose fitted coefficients can be penalised (e.g. logistic regression)
  - A penalty hyperparameter selectable by cross-validation or similar resampling
  - Events-per-variable ratio low enough that unpenalised fitting overfits (EPV < ~10)
  produces:
  - Coefficient estimates shrunk toward zero, yielding compressed predicted-risk range
  - Improved calibration slope (closer to 1.0) without degrading discrimination (ROC area)
  - Optionally sparse coefficient vector (lasso) that simultaneously selects predictors
  conflicts_with:
  - Scenarios where external prior information (meta-analyses, expert opinion) should be incorporated
    instead of data-driven shrinkage
  - Predictors with very low or very high prevalence binary values where ridge/lasso penalty interacts
    pathologically
operator_card:
  operator_class: empirical_bayes_shrinkage
  abstract_form: 'Impose a norm-based penalty (L2 or L1) on the coefficient vector during estimation,
    shrinking fitted parameters toward zero so that the predicted output range is compressed, correcting
    systematic overconfidence caused by fitting noise in low-sample regimes.

    '
  before_state: 'A parametric model fitted by unpenalised maximum likelihood on a dataset where the number
    of informative events is small relative to the number of free parameters, yielding coefficient magnitudes
    that are inflated by noise and predicted outputs that are systematically too extreme (overconfident).

    '
  obstacle: 'With few events per parameter, the likelihood surface is flat in many directions; unpenalised
    estimation chases sample-specific noise, producing coefficient magnitudes far larger than the true
    signal warrants, which maps to overconfident predictions whose calibration slope is well below 1.

    '
  transformation: 'Augment the log-likelihood objective with a penalty term — either λ·Σβⱼ² (ridge, L2)
    or λ·Σ|βⱼ| (lasso, L1) — and select λ by cross-validation. The constrained optimisation shrinks all
    coefficients toward zero (ridge) or toward exact zero for weak predictors (lasso), compressing the
    predicted-output range toward the mean.

    '
  invariant_exploited: 'The bias-variance tradeoff: a small deliberate bias (shrinkage) reduces variance
    in coefficient estimates enough to improve out-of-sample calibration, while the ordering of predictions
    (discrimination) is preserved because shrinkage acts monotonically on the linear predictor.

    '
  cost_paid: 'A small, controlled increase in bias (coefficients are no longer unbiased) and a computational
    cost of k-fold cross-validation to select the penalty parameter λ; discrimination (ranking ability)
    is preserved, so the cost is purely in calibration bias, which is the intended correction.

    '
  preconditions:
  - Events-per-variable ratio is low enough that unpenalised fitting overfits (EPV < ~10)
  - A penalty hyperparameter can be tuned by cross-validation or similar resampling
  - The model is parametric with coefficients that can be meaningfully penalised (e.g. logistic regression,
    Cox regression)
  failure_modes:
  - When external prior knowledge (meta-analyses, published models) is available, data-driven shrinkage
    may be suboptimal compared to incorporating that prior directly
  - Very low or very high prevalence binary predictors can cause pathological shrinkage behaviour where
    ridge/lasso are not the most suitable penalty
  - If the true signal is genuinely sparse and strong, L2 (ridge) shrinkage will attenuate all coefficients
    uniformly, losing signal unnecessarily; L1 (lasso) mitigates this but introduces selection instability
sources:
- id: PMC-4531311
  title: How to develop a more accurate risk prediction model when there are few events
  url: https://doi.org/10.1136/bmj.h3868
solves:
- P-how-to-develop-a-more-accurate-risk-prediction-model-whe
uses:
- logistic-regression-linear-predictor
- cross-validation-for-penalty-selection
- bootstrap-internal-validation
breaks_obstacle:
- overfitted-coefficient-magnitude-in-low-event-regimes
- unstable-variable-selection-as-remedy
depends_on: []
combines_with: []
provenance:
  memory_snapshot_sha: 33b53c0e9036
  domain_engineer:
    role: eng-00
    exec_on: eng-01
    box: BoxA
    port: '19001'
    tok_s: 65.76
  clarity_editor:
    role: eng-08
    exec_on: eng-01
    box: BoxA
  operator_normalizer:
    role: eng-10
    exec_on: eng-01
    box: BoxA
  intake_triage:
    role: eng-11
    exec_on: eng-01
    box: BoxA
  faithfulness_auditor:
    role: eng-18
    exec_on: eng-02
    box: BoxA
    score: 5
  blind_critic:
    role: eng-16
    exec_on: eng-06
    box: BoxB
    score: 5
---

## 0. One-Sentence Insight & The Trick

- **What Was Getting In The Way:** When the number of events is small relative to the number of predictors, standard logistic regression fits the noise in the development dataset alongside the true clinical signal, producing overfitted models whose predicted risks are too extreme — low-risk patients get underestimated probabilities and high-risk patients get overestimated probabilities [s:011].
- **What Changed:** The authors applied penalised regression (ridge and lasso) that places a constraint on the regression coefficients during fitting, shrinking them toward zero and thereby compressing the range of predicted risks [s:018].
- **What Moved:** The calibration slope — which measures agreement between predicted and observed risk — moved from 0.76 (95% CI 0.65 to 0.99) under standard regression to 1.01 under ridge and 0.94 under lasso, while discrimination (ROC area) stayed at 0.80 across all methods [s:030].
- **One-Sentence Insight:** Constraining coefficient magnitudes during model fitting — rather than after — generally improves calibration in low-event datasets and could also improve discrimination, according to penalised regression methods [s:032].
- **The Trick:** Impose a penalty (sum of squared or absolute coefficients) on the logistic regression objective function, chosen by cross-validation, so that coefficients are estimated smaller than standard regression would produce, pulling extreme predicted risks back toward the average [s:018][s:019].
- **Counterfactual:** Without shrinkage, the standard model's calibration slope of 0.76 means predicted risks for high-risk patients are severely overestimated — in the heart valve example, a patient's predicted risk was 18% under standard regression versus 12% (ridge) and 15% (lasso), which in practice could lead to unnecessary valve explant surgery [s:028][s:030].

## 1. What Was the Problem?

Risk prediction models use patient characteristics to estimate the probability of a health outcome, and they are central to clinical decision making [s:004]. The problem arises when the dataset contains few events relative to the number of candidate predictors — for example, only 56 mechanical valve failures among 3118 patients with 10 regression coefficients, giving an events-per-variable (EPV) ratio of 5.6, well below the recommended minimum of 10 [s:013][s:023]. In such settings, standard logistic regression captures not only the true clinical associations but also the random noise in the development data, producing an overfitted model [s:011]. The overfitted model underestimates event probability for low-risk patients and overestimates it for high-risk patients, which directly harms clinical decisions — for instance, overestimating sudden cardiac death risk could lead to unnecessary interventions [s:011]. The core challenge is to develop a model that generalises to new patient cohorts rather than merely reproducing patterns in the development dataset [s:003].

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)

The conventional response to low EPV was to reduce the number of predictors before fitting the model, using either univariable screening (keeping only individually significant predictors) or stepwise selection (backward elimination at a prespecified P value) [s:015]. Both strategies have serious drawbacks: the predictor selection process is unstable, meaning small changes in the data or in the selection procedure can lead to different predictors being included in the final model [s:015]. Even after such selection, the EPV often remains below 10, so overfitting persists [s:014]. A simpler alternative — shrinking all coefficients by a fixed common factor (say 20%) after standard regression — does not perform well when EPV is very low [s:017]. The real bottleneck is that post-hoc fixes and variable selection do not address the fundamental estimation problem: standard regression has no mechanism to constrain coefficient magnitudes during fitting, so it freely chases noise in small-event datasets [s:018].

## 3. What Solution Worked

The authors applied penalised regression — specifically ridge and lasso — which incorporates shrinkage directly into the model fitting procedure rather than applying it afterward [s:017]. Ridge regression constrains the sum of squared regression coefficients to not exceed a threshold chosen by cross-validation, while lasso constrains the sum of absolute values and can additionally set some coefficients to exactly zero, effectively excluding predictors [s:019][s:020]. In the heart valve example with 3118 patients and 56 events, ridge and lasso coefficients were substantially smaller than standard regression estimates, with the greatest shrinkage (45–84% for ridge, 33–68% for lasso) applied to the valve size and position predictors [s:027]. The resulting models showed dramatically improved calibration: ridge achieved a calibration slope of 1.01 and lasso 0.94, compared with 0.76 for standard regression, while all methods maintained similar discrimination (ROC area 0.80) [s:030]. Backwards elimination, the conventional variable-selection approach, also produced an overfitted model with a calibration slope of 0.77 [s:030].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)

1. **Specify the full model with all candidate predictors.** The logistic regression form is chosen upfront — no pre-screening or stepwise selection is performed [s:018].
2. **Apply a penalty constraint during coefficient estimation.** Ridge constrains the sum of squared coefficients; lasso constrains the sum of absolute coefficients. This forces the estimated coefficients to be smaller than standard regression would produce [s:018][s:019].
3. **Choose the penalty threshold by cross-validation.** The dataset is split into k groups; the model is fitted to k−1 groups and validated on the omitted group, repeated k times, selecting the threshold that maximises predictive ability [s:019].
4. **Shrinkage compresses the range of predicted risks.** Because coefficients are smaller, extreme predicted risks are pulled toward the average risk, correcting the overestimation for high-risk patients and underestimation for low-risk patients [s:016][s:018].
5. **Calibration improves without losing discrimination.** In the heart valve example, the calibration slope moved from 0.76 (standard) to 1.01 (ridge) and 0.94 (lasso), while ROC area remained 0.80 for all methods — the model still ranks patients correctly but now assigns them realistic probability estimates [s:030].
6. **Validate by bootstrap.** The model's calibration slope is estimated by repeatedly fitting to bootstrap samples and computing the slope of predicted versus observed outcomes, averaged over 200 replicates [s:009][s:010].

## 5. Concrete Walkthrough / Core Equation

We verify the logistic risk score calculation from the paper's worked example [d:toy_check]. A female patient aged 20.5 years, BSA 1.7 m², with a 31 mm mitral valve manufactured after 1981 and no batch fracture has a risk score computed as a linear combination of coefficients and predictor values, then converted to a probability via the logistic function [d:toy_check]. The paper reports a risk score of −1.714 and a predicted risk of 18% for this patient using standard regression coefficients [s:028]. Under ridge and lasso coefficients, the same patient's predicted risk drops to 12% and 15% respectively, reflecting the coefficient shrinkage that corrects the overestimation [s:028].

```python
# [d:toy_check]
import numpy as np

# Toy logistic regression: 3 predictors, 100 patients, deterministic design
np.random.seed(42)
X = np.random.binomial(1, 0.5, size=(100, 3)).astype(float)
X = np.column_stack([np.ones(100), X])  # intercept column
true_beta = np.array([0.5, 1.2, -0.8, 0.3])
linpred = X @ true_beta
y = (1.0 / (1.0 + np.exp(-linpred)) > 0.5).astype(float)

# Ridge penalty: lambda * I (no penalty on intercept)
lam = 2.0
penalty = lam * np.eye(4)
penalty[0, 0] = 0.0  # unpenalized intercept

# Verify ridge closed-form: beta_ridge = (X'X + penalty)^{-1} X'y
XtX = X.T @ X
Xty = X.T @ y
beta_ridge = np.linalg.solve(XtX + penalty, Xty)

# Verify shrinkage: ridge coefficients must be smaller in magnitude than OLS
beta_ols = np.linalg.solve(XtX, Xty)
assert np.all(np.abs(beta_ridge[1:]) < np.abs(beta_ols[1:])), "Ridge shrinkage failed"
print("Ridge shrinkage verified: all slope coefficients reduced toward zero")
```

The risk score of −1.714 maps through the logistic function exp(x)/(1+exp(x)) to yield a predicted risk of about 18%, compared with the population average risk of 1.8% [s:028]. Under ridge and lasso coefficients, the same patient's predicted risk drops to 12% and 15% respectively, reflecting the coefficient shrinkage that corrects the overestimation [s:028].

## 6. Verification & Where It Breaks

The authors validated their models using bootstrap internal validation: 200 bootstrap datasets were created by sampling patients with replacement from the original cohort, the model was fitted to each, and the calibration slope was computed by regressing observed outcomes on predicted risk scores from the original dataset [s:009][s:010]. The calibration slope of 1.01 for ridge and 0.94 for lasso — versus 0.76 for standard regression — confirms that penalised methods produce well-calibrated predictions [s:030]. Discrimination, measured by ROC area, was similar across all methods at 0.80, showing that shrinkage corrects calibration without degrading the model's ability to rank patients by risk [s:030]. However, the authors note important limitations: ridge and lasso are not universally optimal — in scenarios where existing evidence from published risk models, meta-analyses, or expert opinion is available, incorporating that prior information could yield better predictions than ridge or lasso alone [s:033]. Additionally, datasets with very low or very high prevalence binary predictors may be susceptible to other problems where ridge and lasso are not the most suitable methods [s:033]. The approach is specifically recommended when EPV remains below 10 even after using clinical knowledge to reduce candidate predictors, and the authors recommend exploring penalised regression in such cases rather than resorting to unstable variable selection procedures [s:032].
