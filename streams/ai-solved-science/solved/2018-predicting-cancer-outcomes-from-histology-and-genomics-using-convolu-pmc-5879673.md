---
schema_version: '2.1'
id: PMC-5879673
kind: solved_problem
title: Predicting cancer outcomes from histology and genomics using convolutional
  networks
year: 2018
streams:
- ai-solved-science
solved_by: AI+Human
epistemic_status: replicated
distillation_status: trusted
source_tier: A
license: cc-by-nc-nd
source_sha256: b2987742a34f2b906a2890b3738403fa2cb0c0542c9bd8ab93cc52ab990cb596
one_sentence_insight: Survival convolutional neural networks learn time-to-event prognostic
  patterns directly from histology images and genomic biomarkers, surpassing human
  expert accuracy.
the_trick: The network replaces a fixed-time binary classifier with a Cox proportional
  hazards output layer, so the model learns a continuous risk score rather than a
  yes/no label at one arbitrary cutoff. Random resampling of high-power fields each
  training epoch, combined with a prediction-time rule that takes the second-highest
  median ROI risk, handles intratumoral heterogeneity and filters outlier patches
  without discarding aggressive-disease signal.
counterfactual: Without the sampling and ranking procedure, the median c index dropped
  from 0.754 to 0.696, confirming that the heterogeneity-handling mechanism was essential
  rather than decorative. A binary classification approach at a fixed time point would
  also exclude all patients with incomplete follow-up from training entirely.
enabling_conditions:
- Whole-slide H&E-stained tissue digitized at 20× with expert-identified regions of
  interest containing viable tumor
- Color normalization to a gold-standard H&E calibration image to reduce staining
  variation
- Cox proportional hazards layer enabling end-to-end training on censored time-to-event
  data
- Random HPF resampling and augmentation each epoch to address intratumoral heterogeneity
  and limited labeled data
- Genomic biomarkers (IDH mutation status, 1p/19q codeletion) available for joint
  integration in GSCNN
problem_structure:
  objects: Whole-slide H&E-stained tissue images decomposed into 256×256-pixel high-power
    fields, each ROI represented as a set of sampled patches, and a vector of genomic
    biomarkers per patient.
  unknown: A continuous risk score per patient that correctly orders patients by time-to-event
    (overall survival), learned as a map from image patches and genomic features to
    a Cox proportional hazards score.
  constraints: Right-censored survival times (some patients have incomplete follow-up),
    intratumoral heterogeneity requiring aggregation across spatially diverse patches,
    limited labeled cohort size (769 gliomas) relative to CNN parameter count, and
    staining/orientation variation across slides.
  objective: Maximize Harrell's c index (concordance between predicted risk ordering
    and observed survival ordering) via minimization of the Cox partial negative log-likelihood
    over network parameters.
  regime: Small-to-medium cohort regime (hundreds of patients) with very high-dimensional
    inputs (whole-slide images), where each image patch is a pixel array whose semantic
    meaning depends on spatial context.
  invariants: Relative risk ordering of patients must be preserved regardless of which
    HPFs are sampled; the Cox partial likelihood depends only on the ordering of risk
    scores relative to event times, not on absolute risk calibration.
failed_attempts:
- approach: Binary classification at a fixed time point for survival prediction
  operator_class: prior_heuristic
  failure_class: discontinuity_or_nondifferentiability
  why_it_failed: Treating survival as a binary label at a fixed cutoff creates a hard
    discontinuity — patients just inside versus just outside the threshold receive
    opposite labels despite nearly identical biology — and all subjects with incomplete
    follow-up are discarded from training entirely.
  span: s:006
- approach: Early neural network Cox regression on tabular features
  operator_class: prior_heuristic
  failure_class: expressiveness_bottleneck
  why_it_failed: Neural network Cox regression was tested on datasets with only tens
    of features and subsequent analysis found no improvement over basic linear Cox
    regression, indicating the added network capacity provided no benefit when the
    input space was already low-dimensional and linearly separable.
  span: s:006
- approach: Cox regression combined with CNNs for lung cancer histology survival prediction
  operator_class: prior_heuristic
  failure_class: asymptotic_or_regime_breakdown
  why_it_failed: The prior CNN-Cox approach for lung cancer histology achieved only
    marginally better than random accuracy (c index 0.629), because a single pixel's
    meaning depends entirely on spatial context and convolutional networks with over
    100 million free parameters require large cohorts that were not available.
  span: s:007
operator_interface:
  requires:
  - A large unlabeled or weakly labeled input set decomposable into spatially localized
    patches sampled from a coherent whole
  - Per-sample time-to-event labels with right-censoring indicators (not binary fixed-time
    outcomes)
  - A differentiable partial-likelihood loss (e.g., Cox) compatible with gradient-based
    optimization of a feature extractor
  - Sufficient intra-sample heterogeneity that a single patch cannot represent the
    full signal
  produces:
  - A continuous per-sample risk score ordered by predicted time-to-event, learned
    end-to-end from raw localized features
  - A robust patient-level aggregate risk derived from multiple patch-level predictions
    via median-then-rank selection
  conflicts_with:
  - Tasks where the prognostic signal is uniform across all patches (no intra-sample
    heterogeneity to exploit)
  - Settings with very few samples per class, where the feature extractor cannot learn
    meaningful representations before the risk layer
operator_card:
  operator_class: amortized_neural_inference
  abstract_form: 'A learned feature extractor amortizes expensive per-sample inference
    by mapping high-dimensional localized inputs into a low-dimensional risk score
    through a differentiable partial-likelihood loss, with a rank-based aggregation
    rule that suppresses outlier patch predictions while preserving the most aggressive
    signal.

    '
  before_state: 'Each sample is represented as a set of spatially localized patches
    drawn from a larger whole; the target is a continuous time-to-event outcome with
    right-censoring; no reliable fixed-size feature vector exists a priori because
    the informative signal is distributed heterogeneously across patches.

    '
  obstacle: 'Direct application of a standard classifier fails because (a) the target
    is censored time-to-event rather than a binary label, (b) intra-sample heterogeneity
    means any single patch is an unreliable proxy, and (c) the feature space is too
    large relative to the labeled cohort, causing premature convergence to a suboptimal
    landscape where the model memorizes noise instead of learning generalizable risk
    structure.

    '
  transformation: '(1) Replace fixed-size classification with a convolutional feature
    extractor followed by a Cox proportional-hazards output layer, so the loss is
    the Cox partial likelihood over censored survival data. (2) At each training iteration,
    randomly resample and augment patches from each sample, amortizing the cost of
    stochastic patch selection across epochs. (3) At inference, compute per-patch
    risk scores, take the median within each region, then select the second-highest
    median across regions as the sample-level risk, filtering outlier patches while
    retaining the most aggressive sub-region signal.

    '
  invariant_exploited: 'The Cox partial likelihood is invariant to the baseline hazard
    function, so the network need only learn the ordering of risk scores, not calibrate
    absolute survival curves; additionally, the median is robust to outlier patch
    scores, so the second-highest-median rule preserves the true aggressive signal
    while discarding spurious high-risk patches.

    '
  cost_paid: 'Requires large cohorts (hundreds of samples) to train the feature extractor
    without overfitting; inference cost scales with the number of patches sampled
    per sample (nine in the source); the rank-based aggregation is a heuristic that
    may discard genuinely informative outlier regions; ROI selection still requires
    expert guidance, limiting full automation.

    '
  preconditions:
  - Input decomposes into spatially localized patches whose informative content varies
    across regions (intra-sample heterogeneity)
  - Per-sample labels are time-to-event with censoring indicators, not binary fixed-time
    outcomes
  - A differentiable partial-likelihood loss (e.g., Cox) can be appended to the feature
    extractor for end-to-end training
  - Cohort size is large enough relative to the feature extractor's parameter count
    to avoid overfitting
  failure_modes:
  - When intra-sample heterogeneity is absent (all patches carry the same signal),
    the median-then-rank aggregation adds noise without benefit
  - When the cohort is too small, the feature extractor converges to a degenerate
    solution and the risk layer cannot learn meaningful ordering
  - When the most informative region is a single outlier patch, the second-highest-median
    rule may discard it, underestimating risk
  - When the target is not time-to-event (e.g., binary classification at a fixed horizon),
    the Cox layer is inapplicable and must be replaced, losing the censoring-aware
    loss
sources:
- id: PMC-5879673
  title: Predicting cancer outcomes from histology and genomics using convolutional
    networks
  url: https://doi.org/10.1073/pnas.1717139115
solves:
- P-predicting-cancer-outcomes-from-histology-and-genomics-u
uses:
- premature-convergence-in-multimodal-landscape
breaks_obstacle:
- premature-convergence-in-multimodal-landscape
depends_on: []
combines_with: []
provenance:
  memory_snapshot_sha: 967fbab576ed
  domain_engineer:
    role: eng-02
    exec_on: eng-16
    box: BoxE
    port: '19016'
    tok_s: 58.67
  clarity_editor:
    role: eng-08
    exec_on: eng-08
    box: BoxC
  operator_normalizer:
    role: eng-10
    exec_on: eng-10
    box: BoxC
  intake_triage:
    role: eng-11
    exec_on: eng-16
    box: BoxE
  faithfulness_auditor:
    role: eng-18
    exec_on: eng-13
    box: BoxD
    score: 5
  blind_critic:
    role: eng-16
    exec_on: eng-12
    box: BoxD
    score: 4
experimental_model: physical_or_computational_experiment
---

## 0. One-Sentence Insight & The Trick
- **One-Sentence Insight:** Survival convolutional neural networks (SCNNs) can learn time-to-event prognostic patterns directly from histology images and genomic biomarkers, surpassing the prognostic accuracy of human experts using the current clinical standard for classifying brain tumors [s:002].
- **The Trick:** The key trick is to combine deep convolutional feature learning with a Cox proportional hazards layer, while using image sampling and risk filtering to handle intratumoral heterogeneity and limited labeled training data [s:011][s:012].
- **Counterfactual:** Without the sampling and ranking procedure, the median c index dropped from 0.754 to 0.696, showing that the heterogeneity-handling mechanism was essential rather than decorative [s:018][s:019].

## 1. What Was the Problem?
Predicting the expected outcome of patients diagnosed with cancer is a critical step in treatment, yet prognostication remains largely subjective despite vast amounts of genomic and imaging data [s:002]. Cancer histology reflects underlying molecular processes and disease progression, but human assessments of histology are highly subjective and are not repeatable [s:003][s:004]. The specific task was to predict overall survival of patients diagnosed with brain tumors from microscopic images of tissue biopsies and genomic biomarkers [s:002]. The study used diffuse gliomas as a driving application, with whole-slide H&E-stained tissue sections and clinical follow-up for 769 gliomas from TCGA [s:008][s:014]. The dataset included lower-grade gliomas, WHO grades II and III, and glioblastomas, WHO grade IV, with overall survivals ranging from less than 1 to 14 y or more [s:014].

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)
Deep learning had not been widely applied to time-to-event prediction, even though many important problems in cancer management involve outcomes such as overall survival and time to progression [s:006]. Treating survival as binary classification at a fixed time point has important limitations, because subjects with incomplete follow-up cannot be used in training and binary classifiers do not model survival probability at other times [s:006]. Early neural network Cox regression work used datasets containing tens of features, but subsequent analysis found no improvement over basic linear Cox regression [s:006]. Learning survival from histology was harder because a “feature” in an image is a pixel whose meaning depends entirely on context, while convolutional networks can contain more than 100 million free parameters and therefore need large cohorts [s:007]. A prior approach combining Cox regression with CNNs to predict survival from lung cancer histology achieved only marginally better than random accuracy, with a 0.629 c index [s:007].

## 3. What Solution Worked
The solution was a survival convolutional neural network, or SCNN, that combines deep CNNs with traditional survival models to learn survival-related patterns from histology images [s:011]. H&E-stained tissue sections were digitized to whole-slide images, expert-reviewed regions of interest were identified, and high-power fields from those ROIs were used to train the network [s:010][s:011]. The network used convolutional layers to extract visual features, fully connected layers for additional transformations, and a final Cox model layer to output patient risk [s:010]. During training, new 256 × 256-pixel HPFs were randomly sampled from each ROI at the start of each training iteration, and each HPF was transformed randomly to reinforce robustness to tissue orientation and staining variation [s:012][s:013]. For prediction, nine HPFs were sampled from each ROI, median HPF risk was calculated within each region, and the second highest median risk was selected as patient risk [s:013]. The genomic survival convolutional neural network, or GSCNN, then incorporated genomic data into the fully connected layers so histology and genomics were learned simultaneously [s:022].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)
1. Whole-slide images were generated from H&E-stained glass slides, and a web-based viewer was used to manually identify representative ROIs containing viable tumor with representative histologic characteristics and no artifacts [s:010][s:011][s:041].
2. ROI images of 1,024 × 1,024 pixels were cropped at 20× objective magnification using OpenSlide and color-normalized to a gold standard H&E calibration image, then 256 × 256-pixel HPFs were sampled for training and testing [s:042].
3. Convolutional layers extracted visual features from each HPF at multiple scales using convolutional kernels and pooling operations, while fully connected layers performed additional transformations before the Cox layer [s:010].
4. The Cox proportional hazards layer modeled time-to-event data, allowing the network to predict patient risk rather than a fixed-time binary outcome [s:011].
5. Random resampling of HPFs at each training epoch, together with random transformations, addressed intratumoral heterogeneity and limited labeled data [s:012][s:013].
6. Prediction aggregated multiple HPFs per ROI by median risk, then sorted ROI medians and selected the second highest value to reject outlying risk estimates while preserving aggressive-disease signal [s:012][s:013].
7. The SCNN achieved a median c index of 0.754, compared with 0.745 for manual histologic-grade baseline models and 0.746 for molecular subtype baseline models [s:018].
8. The WHO classification baseline integrating molecular subtype and manual histologic grade had a median c index of 0.774, slightly better than SCNN alone [s:018].
9. GSCNN added IDH mutation status and 1p/19q codeletion as inputs to fully connected layers, improving median c index from 0.754 to 0.801 [s:024].
10. Superficial integration, where SCNN risks were combined with IDH and 1p/19q variables in a simple three-variable Cox model, performed worse than GSCNN, with median c index decreasing to 0.785 [s:024].
11. Heat map visualization showed that SCNNs recognized important histologic structures such as microvascular proliferation, cell density, nuclear pleomorphism, and abnormal microvascular structures [s:029][s:030][s:039].

## 5. Concrete Walkthrough / Core Equation
A tiny deterministic example shows the Cox risk ordering used by the SCNN output layer: higher linear prognostic scores map to higher predicted risk [s:010][s:011]. The toy uses fixed arrays only, so the identity check is reproducible and does not depend on sampling or random initialization [d:toy_check]. The Cox layer outputs a prediction of patient risk from learned image-derived features, and the paper’s sampling rule then uses median ROI risks and selects the second highest median risk for patient-level prediction [s:010][s:013]. The following check verifies that the Cox partial likelihood is lower for a model whose score ordering disagrees with observed survival ordering [d:toy_check].
```python
# [d:toy_check]
import numpy as np

def cox_partial_likelihood(beta, times, events):
    order = np.argsort(times)
    t = np.asarray(times)[order]
    e = np.asarray(events)[order]
    score = np.asarray(beta)[order]
    risk_set = np.cumsum(np.exp(score))
    observed = np.exp(score) / risk_set
    return -np.sum(e * np.log(observed))

times = [1.0, 2.0, 3.0]
events = [1, 1, 1]
good_beta = [1.0, 2.0, 3.0]
bad_beta = [3.0, 2.0, 1.0]

good_loss = cox_partial_likelihood(good_beta, times, events)
bad_loss = cox_partial_likelihood(bad_beta, times, events)

assert bad_loss > good_loss
```

## 6. Verification & Where It Breaks
Accuracy was assessed using Monte Carlo cross-validation with 15 random 80% training and 20% testing splits, measuring Harrell’s c index for concordance between predicted risks and actual survival [s:015]. SCNN models achieved a median c index of 0.754 and performed comparably with manual histologic-grade baseline models, median c index 0.745, P = 0.307, and molecular subtype baseline models, median c index 0.746, P = 4.68e-2 [s:018]. Removing sampling and ranking reduced median c index to 0.696, significantly worse than models using sampling, P = 6.55e-4 [s:019]. GSCNN improved median c index to 0.801 and significantly outperformed the baseline WHO subtype-grade model trained on equivalent data, signed rank P = 1.06e-2 [s:024]. In multivariable Cox regression, SCNN risks had a hazard ratio of 3.05 and P = 2.71e-12, while GSCNN risks had a hazard ratio of 8.83 and P = 9.69e-12 [s:025][s:027]. The approach has limitations: only a relatively small portion of each slide was used, ROI selection required expert guidance, risk-category thresholds were determined subjectively, and heat map interpretation was based on subjective evaluation by neuropathologists [s:040].
