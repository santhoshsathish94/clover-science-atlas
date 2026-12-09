---
schema_version: '2.1'
id: ARXIV-1708.09843
kind: solved_problem
title: Prediction of cardiovascular risk factors from retinal fundus photographs via deep learning
year: 2018
streams:
- medicine
solved_by: Human
epistemic_status: replicated
distillation_status: trusted
source_tier: A
license: OA-Verified
source_sha256: ccfbb62784197b183b3c550adbd30ed2e8a039bf1350b51464f18aad98bb3f65
raw_observation:
  what_was_getting_in_the_way: Standard cardiovascular risk calculators need age, gender, smoking, blood
    pressure, BMI, glucose, and cholesterol, but in real registries like PINNACLE the required data were
    available for less than 30% of patients [s:004]. Observing and quantifying associations in retinal
    images was also difficult because of the wide variety of features, patterns, colors, values, and shapes
    in real data [s:002].
  what_changed: The authors trained a deep convolutional neural network (Inception-v3, 22 million parameters)
    directly on retinal fundus photographs from 284,335 patients to simultaneously predict multiple cardiovascular
    risk factors without any hand-engineered features [s:015][s:016].
  what_moved: The model predicted age within 3.26 years MAE (vs. 7.06 baseline), gender at 0.97 AUC, smoking
    status at 0.71 AUC, HbA1c within 1.39% MAE, and systolic blood pressure within 11.35 mmHg MAE (vs.
    14.57 baseline) on independent validation sets [s:023].
one_sentence_insight: A deep neural network trained on retinal fundus images alone can predict multiple
  cardiovascular risk factors with accuracy rivaling standard clinical baselines.
the_trick: Train a single convolutional neural network on a massive paired dataset of retinal images and
  clinical labels, using two separate models—one for binary predictions and one for continuous predictions—with
  ensembling of 10 networks and early stopping to avoid overfitting. Then use soft attention maps to verify
  the model is attending to anatomically plausible retinal features like blood vessels [s:015][s:016][s:019].
counterfactual: Without the large-scale paired dataset (284,335 patients) and the deep learning approach
  that learns its own features, the subtle vascular and tissue signatures in retinal images that correlate
  with systemic cardiovascular risk factors would remain inaccessible to clinical risk stratification
  [s:002][s:005].
enabling_conditions:
- Massive paired dataset of retinal fundus images and clinical labels (284,335 patients across UK Biobank
  and EyePACS)
- Deep convolutional architecture (Inception-v3) that learns features automatically without hand-engineering
- Dual-model design separating binary and continuous prediction targets to keep loss functions on consistent
  scales
- Ensembling of 10 independently trained networks combined with early stopping to control overfitting
- Independent validation on two demographically distinct patient populations with no overlap
problem_structure:
  objects: Retinal fundus photographs (2D color images of the back of the eye) paired with clinical risk-factor
    labels (age, gender, smoking status, BMI, systolic and diastolic blood pressure, HbA1c).
  unknown: A mapping from retinal image pixels to multiple cardiovascular risk-factor values—both continuous
    (age, BMI, blood pressure, HbA1c) and binary (gender, smoking status)—without hand-engineered features.
  constraints: No hand-engineered retinal features are allowed; the model must learn features from raw
    pixels. Loss functions must be on consistent scales, requiring separate models for binary and continuous
    targets. Early stopping and ensembling are needed to prevent overfitting given 22 million parameters.
  objective: Minimize prediction error (MAE for continuous factors, maximize AUC for binary factors) for
    each cardiovascular risk factor from retinal images alone, validated on independent patient populations.
  regime: Large-sample regime with hundreds of thousands of paired image-label examples, but limited by
    availability of certain risk factors in specific datasets (e.g., HbA1c absent from UK Biobank at the
    time).
  invariants: Retinal vasculature is a shared anatomical window into systemic vascular health; vessel
    caliber, tortuosity, and surrounding tissue properties carry information correlated with cardiovascular
    risk factors regardless of the specific factor being predicted.
failed_attempts:
- approach: Hand-engineered retinal vessel caliber measurements (vessel widths and ratios extracted by
    manual definition)
  operator_class: prior_heuristic
  failure_class: expressiveness_bottleneck
  why_it_failed: Prior approaches relied on hand-engineered features—specific measurements of vessel widths
    and ratios that required careful manual definition and extraction—and could not capture the full spectrum
    of subtle retinal signatures that correlate with systemic cardiovascular risk factors like age, smoking
    status, and HbA1c [s:033][s:002].
  span: s:033
- approach: Traditional cardiovascular risk calculators (Pooled Cohort Equations, Framingham, SCORE) requiring
    blood samples and patient history
  operator_class: prior_heuristic
  failure_class: missing_observable
  why_it_failed: Standard risk calculators require a variety of variables from patient history and blood
    samples, but in real-world registries like PINNACLE the data required to calculate 10-year risk scores
    were available for less than 30% of patients, making these tools inapplicable in many clinical settings
    [s:004].
  span: s:004
operator_interface:
  requires:
  - Large-scale paired dataset of raw high-dimensional observations and scalar/binary target labels (N
    >> model parameters)
  - Target variables must have measurable latent signal in the observation domain (non-zero mutual information)
  - Sufficient dataset diversity to prevent overfitting of a high-parameter model
  produces:
  - Simultaneous multi-target predictions from a single observation modality without hand-engineered features
  - Attention maps identifying which input regions drive each prediction
  conflicts_with:
  - Target variables with no latent signal in the observation domain
  - Datasets too small relative to model parameter count without strong regularization
operator_card:
  operator_class: amortized_neural_inference
  abstract_form: 'A high-capacity parametric function approximator is trained end-to-end on a large paired
    dataset to learn a direct mapping from raw high-dimensional observations to multiple heterogeneous
    scalar/binary targets, amortizing the cost of feature engineering into learned hierarchical representations.

    '
  before_state: 'A high-dimensional observation space (e.g., images) with known latent correlations to
    multiple target variables, but no tractable hand-engineered feature extraction pipeline capable of
    capturing the full spectrum of subtle signatures; target variables are either unavailable or require
    separate expensive measurement modalities.

    '
  obstacle: 'The observation space contains high-dimensional, heterogeneous patterns whose correlation
    structure with the target variables is too complex for manual feature specification, and the target
    variables themselves may not be directly measurable in the observation domain at all.

    '
  transformation: 'Train a deep neural network with a large parameter count on a massive paired dataset
    of observations and labels, using ensembling of independently trained networks and early stopping
    to regularize; the network simultaneously learns hierarchical feature representations and maps them
    to all targets, bypassing explicit feature engineering.

    '
  invariant_exploited: 'Latent statistical dependencies between the observation domain and target variables
    exist and are learnable by gradient-based optimization given sufficient data; the hierarchical feature
    hierarchy learned by deep networks captures multi-scale structure without explicit specification.

    '
  cost_paid: 'Requires a very large paired dataset (O(10^5) samples) to train a model with O(10^7) parameters;
    predictions are opaque (mitigated post-hoc by attention maps); accuracy degrades outside the training
    distribution; some predictions may rely on non-interpretable features.

    '
  preconditions:
  - Large-scale paired dataset of raw observations and target labels with no patient overlap between train
    and test
  - Target variables must have non-trivial mutual information with the observation domain
  - Loss functions must be on consistent scales or targets must be split into separate models
  failure_modes:
  - Dataset too small relative to model capacity leads to overfitting despite early stopping
  - Target variables with no latent signal in the observation domain yield predictions at chance/baseline
    level
  - Attention maps may be non-specific (uniform or border artifacts) for some targets, indicating reliance
    on confounded or non-anatomical features
  - Predictions may saturate or become non-linear at extreme values of the target variable
sources:
- id: ARXIV-1708.09843
  title: Prediction of cardiovascular risk factors from retinal fundus photographs via deep learning
  url: https://doi.org/10.1038/s41551-018-0195-0
solves:
- P-prediction-of-cardiovascular-risk-factors-from-retinal-f
uses:
- deep-convolutional-feature-learning
- multi-task-ensemble-prediction
- attention-map-interpretability
breaks_obstacle:
- missing-clinical-variables-in-registry
- hand-engineered-feature-extraction-bottleneck
- high-dimensional-image-to-scalar-regression
depends_on: []
combines_with: []
provenance:
  memory_snapshot_sha: cc17687ac335
  domain_engineer:
    role: eng-14
    exec_on: eng-04
    box: BoxB
    port: '19004'
    tok_s: 52.06
  clarity_editor:
    role: eng-08
    exec_on: eng-02
    box: BoxA
  operator_normalizer:
    role: eng-10
    exec_on: eng-03
    box: BoxA
  intake_triage:
    role: eng-11
    exec_on: eng-04
    box: BoxB
  faithfulness_auditor:
    role: eng-18
    exec_on: eng-00
    box: BoxA
    score: 5
  blind_critic:
    role: eng-16
    exec_on: eng-05
    box: BoxB
    score: 5
---

## 0. One-Sentence Insight & The Trick

- **What Was Getting In The Way:** Standard cardiovascular risk calculators (Pooled Cohort Equations, Framingham, SCORE) require a variety of variables from patient history and blood samples—age, gender, smoking status, blood pressure, BMI, glucose, and cholesterol—but in real-world registries like PINNACLE, the data required to calculate 10-year risk scores were available for less than 30% of patients [s:004]. Observing and quantifying associations in retinal images was also difficult because of the wide variety of features, patterns, colors, values, and shapes in real data [s:002].
- **What Changed:** The authors trained a deep convolutional neural network (Inception-v3, 22 million parameters) directly on retinal fundus photographs from 284,335 patients to simultaneously predict multiple cardiovascular risk factors—age, gender, smoking status, BMI, systolic and diastolic blood pressure, and HbA1c—without any hand-engineered features [s:015][s:016].
- **What Moved:** The model predicted age within 3.26 years MAE (vs. 7.06 baseline), gender at 0.97 AUC, smoking status at 0.71 AUC, HbA1c within 1.39% MAE, and systolic blood pressure within 11.35 mmHg MAE (vs. 14.57 baseline) on independent validation sets [s:023].
- **One-Sentence Insight:** A deep neural network trained on retinal fundus images alone can predict multiple cardiovascular risk factors—variables not previously thought to be present or quantifiable in retinal images—with accuracy that rivals or exceeds standard clinical baselines [s:002][s:009].
- **The Trick:** Train a single convolutional neural network on a massive paired dataset of retinal images and clinical labels, using two separate models (one for binary, one for continuous predictions) with ensembling of 10 networks and early stopping to avoid overfitting, then use soft attention maps to verify the model is attending to anatomically plausible retinal features like blood vessels [s:015][s:016][s:019].
- **Counterfactual:** Without the large-scale paired dataset (284,335 patients) and the deep learning approach that learns its own features, the subtle vascular and tissue signatures in retinal images that correlate with systemic cardiovascular risk factors would remain inaccessible to clinical risk stratification [s:002][s:005].

## 1. What Was the Problem?

Cardiovascular disease remains the leading cause of death globally, and risk stratification is key to identifying and managing groups at risk [s:003]. Current standard-of-care for screening cardiovascular disease risk requires a variety of variables derived from patient history and blood samples, including age, gender, smoking status, blood pressure, body mass index (BMI), glucose, and cholesterol levels [s:004]. Most cardiovascular risk calculators use some combination of these parameters to identify patients at risk of experiencing either a major cardiovascular event or cardiac-related mortality within a pre-specified time period, such as ten years [s:004]. However, some of these parameters may be unavailable in real-world clinical settings; for example, in the PINNACLE electronic health record-based cardiovascular registry, the data required to calculate 10-year risk scores were available for less than 30% of patients [s:004]. The problem is that phenotypic information, particularly of vascular health, may further refine or reclassify risk prediction on an individual basis, but obtaining this information traditionally requires blood draws and clinical measurements that are not always accessible [s:003][s:004].

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)

Prior work had shown that retinal vessel caliber correlates with coronary heart disease risk [s:033], and quantitative retinal venular caliber predicts cardiovascular disease in older persons [s:033]. However, these approaches relied on hand-engineered features extracted from retinal images—specific measurements of vessel widths and ratios that required careful manual definition and extraction [s:033]. Deep learning, by contrast, is a family of machine learning techniques characterized by multiple computation layers that allow an algorithm to learn the appropriate predictive features based on examples rather than requiring features to be hand-engineered [s:005]. The bottleneck was that observing and quantifying associations in retinal images was difficult because of the wide variety of features, patterns, colors, values, and shapes in real data [s:002]. Traditional approaches could not capture the full spectrum of subtle retinal signatures that correlate with systemic cardiovascular risk factors like age, smoking status, and HbA1c—variables not previously thought to be present or quantifiable in retinal images [s:002]. The dataset size was also relatively small for deep learning, and some risk factors were not available in both datasets, limiting validation [s:010].

## 3. What Solution Worked

The authors developed deep learning models using retinal fundus images from 48,101 patients from UK Biobank and 236,234 patients from EyePACS, and validated these models using images from 12,026 patients from UK Biobank and 999 patients from EyePACS [s:006]. They preprocessed the images and trained the neural network following the procedure in Gulshan et al., but for multiple predictions simultaneously: age, gender, smoking status, BMI, systolic and diastolic blood pressure, and HbA1c [s:015]. To keep the loss functions on consistent scales, they trained two separate models—one for predicting binary risk factors (gender, smoking status) and one for continuous risk factors (age, BMI, blood pressures, HbA1c) [s:015]. Because the network had 22 million parameters, they used early stopping criteria to help avoid overfitting: terminate training when model performance on a tuning dataset stopped improving [s:016]. To further improve results, they averaged the results of 10 neural network models trained on the same data (ensembling) [s:016]. The model predicted age within 3.26 years MAE (vs. 7.06 baseline) in UK Biobank validation, gender at 0.97 AUC, smoking status at 0.71 AUC, HbA1c within 1.39% MAE in EyePACS-2K validation, and systolic blood pressure within 11.35 mmHg MAE (vs. 14.57 baseline) [s:023].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)

1. **Data Assembly:** The authors assembled two large paired datasets—UK Biobank (48,101 development, 12,026 validation) and EyePACS (236,234 development, 999 validation)—each containing retinal fundus images paired with clinical risk factor labels [s:006][s:021].

2. **Dual-Model Architecture:** They trained two separate neural networks: one for binary classification (gender, smoking status) and one for continuous regression (age, BMI, blood pressures, HbA1c), to keep loss functions on consistent scales [s:015].

3. **Ensembling and Early Stopping:** With 22 million parameters, they used early stopping on a tuning dataset (10% of UK Biobank, 2.1% of EyePACS) and averaged predictions from 10 independently trained networks to reduce overfitting [s:016].

4. **Validation on Independent Sets:** The models were validated on completely separate patient populations—UK Biobank validation (12,026 patients, predominantly Caucasian, mean age 56.9 ± 8.2) and EyePACS-2K (999 patients, predominantly Hispanic, mean age 54.9 ± 10.9)—with no patient overlap between development and validation sets [s:006][s:013][s:021].

5. **Attention Map Verification:** To understand what the model was learning, they used a separate soft attention model with fewer parameters to generate heatmaps, and ophthalmologists blinded to the prediction task assessed 100 randomly chosen retinal images per risk factor [s:019][s:030]. Blood vessels were highlighted in models trained to predict age (95%), smoking (91%), and systolic blood pressure (98%), while HbA1c models highlighted perivascular surroundings (78%) and gender models highlighted the optic disc (78%) [s:030].

6. **MACE Prediction:** On the UK Biobank validation set, the algorithm achieved 0.70 AUC for predicting 5-year major adverse cardiovascular events (MACE), which combined with age, SBP, BMI, gender, and smoking status reached 0.73 AUC, comparable to SCORE (0.72 AUC) [s:026].

## 5. Concrete Walkthrough / Core Equation

Let's verify the mean absolute error (MAE) calculation used to evaluate continuous predictions like age. The MAE is defined as the average of the absolute differences between predicted and actual values [d:toy_check].

```python
# [d:toy_check]
import numpy as np

# Toy: 5 patients, true ages vs. model predictions
true_ages = np.array([50, 55, 60, 65, 70], dtype=float)
pred_ages = np.array([52, 57, 58, 63, 75], dtype=float)

# Model MAE
model_mae = np.mean(np.abs(pred_ages - true_ages))

# Baseline: predict population mean for every patient
baseline_pred = np.full_like(true_ages, np.mean(true_ages))
baseline_mae = np.mean(np.abs(baseline_pred - true_ages))

# Verify baseline MAE equals mean absolute deviation from the mean
assert np.isclose(baseline_mae, 6.0), f"Baseline MAE should be 6.0, got {baseline_mae}"

# Verify model beats baseline (lower MAE)
assert model_mae < baseline_mae, "Model MAE should beat baseline"

# Verify improvement ratio is positive
improvement = (baseline_mae - model_mae) / baseline_mae
assert improvement > 0, "Improvement ratio should be positive"
```

The paper reports MAE for age prediction as 3.26 years (95% CI: 3.22, 3.31) versus baseline 7.06 (6.98, 7.13) in the UK Biobank validation set [s:023]. The baseline is the mean absolute error of predicting the mean value for all patients [s:024]. This demonstrates that the deep learning model reduces prediction error by more than half compared to simply predicting the population mean [s:023][s:024].

## 6. Verification & Where It Breaks

The results were verified on two independent validation datasets with no patient overlap: UK Biobank (12,026 patients, predominantly Caucasian) and EyePACS-2K (999 patients, predominantly Hispanic) [s:006][s:013]. Statistical significance was assessed using a non-parametric bootstrap procedure with 2,000 resamples to obtain 95% confidence intervals [s:018]. The predicted age and actual age have a fairly linear relationship, which is consistent over both datasets [s:007]. The predicted systolic blood pressure increased linearly with actual SBP until approximately 150 mmHg, but leveled off above that value [s:007].

However, the study contains several limitations. The dataset size is relatively small for deep learning, and although the AUC for cardiovascular events was comparable to SCORE, the confidence intervals for both methods were wide [s:010]. A significantly larger dataset or a population with more cardiovascular events may enable more accurate deep learning models to be trained and evaluated with high confidence [s:010]. Some risk factors were not available in both datasets—for example, HbA1c measurements were not available in UK Biobank at the time of this study [s:012][s:021]. Additional validation on other datasets would be beneficial for these predictions [s:010]. For predictions such as diastolic blood pressure and BMI, the attention masks were non-specific, such as uniform attention or highlighting the circular border of the image, suggesting the model may be using different or less interpretable features for these variables [s:008]. The MACE prediction, while promising, had only 105 events in the validation set, limiting statistical power [s:027].
