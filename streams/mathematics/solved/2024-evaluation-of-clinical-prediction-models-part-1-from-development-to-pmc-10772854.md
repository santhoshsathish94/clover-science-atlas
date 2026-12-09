---
schema_version: '2.1'
id: PMC-10772854
kind: solved_problem
title: 'Evaluation of clinical prediction models (part 1): from development to external validation'
year: 2024
streams:
- mathematics
solved_by: Human
epistemic_status: replicated
distillation_status: trusted
source_tier: A
license: cc-by
source_sha256: d1c576f0174d3187f358b072b14663ade4ef8ff396cf652fa66ef3863167220a
one_sentence_insight: A prediction model's apparent performance on its own training data is almost always
  optimistic, so honest evaluation must estimate future performance rather than celebrate fit to the data
  at hand.
the_trick: Use every available observation for model development, then correct the optimism built into
  apparent performance by resampling the entire model-building pipeline (bootstrapping or k-fold cross-validation)
  and subtracting the average optimism from the apparent score. When data are naturally clustered, hold
  out one cluster at a time, rebuild the model on the rest, and evaluate in the held-out cluster, summarizing
  across clusters with meta-analysis to expose heterogeneity and generalisability.
counterfactual: Randomly splitting data into a "development" set and a "test" set creates two smaller
  datasets from the same source, inflating overfitting risk and producing imprecise performance estimates
  while giving a false impression of rigour. Researchers can also repeatedly split until desired results
  appear, which is functionally equivalent to p-hacking.
enabling_conditions:
- Sufficient number of outcome events relative to model complexity so that optimism is estimable and not
  overwhelming
- Availability of a resampling or cluster-holdout scheme that exercises the full model-building pipeline,
  not just the final fitted model
- Access to external data from the target population, setting, and outcome for final validation beyond
  internal correction
problem_structure:
  objects: A clinical prediction model mapping multiple predictors (age, symptoms, biomarkers) to an estimated
    outcome risk for an individual; observed outcomes; estimated risks; calibration and discrimination
    metrics computed over a dataset or cluster.
  unknown: The true predictive accuracy (calibration and discrimination) the model will achieve in the
    target population and setting, corrected for optimism introduced by the model-building process.
  constraints: Apparent performance is computed on the same data used for development, so it is systematically
    optimistic when model complexity is large relative to the number of events. Any internal split reduces
    effective sample size in both halves. Clustered data introduce between-cluster heterogeneity that
    must be accounted for.
  objective: Produce an optimism-corrected or externally validated estimate of calibration (slope near
    1, calibration-in-the-large near 0) and discrimination (c statistic) that fairly represents future
    performance in representative target populations.
  regime: Finite-sample regime where the ratio of events to candidate predictors is moderate, making overfitting
    non-negligible and naive apparent performance unreliable; extends to clustered or multi-centre settings
    with between-cluster variability.
  invariants: 'The optimism-correction identity holds: corrected performance equals apparent performance
    minus average optimism across resamples. The calibration slope of 1 and calibration-in-the-large of
    0 remain the ideal targets regardless of the correction method used.'
failed_attempts:
- approach: Treating validation as a binary label (the model is "validated" or "not validated") rather
    than as a carefully designed multi-stage performance evaluation
  operator_class: prior_heuristic
  failure_class: non_identifiability_or_confounding
  why_it_failed: Labeling a model as validated without specifying the evaluation design conflates apparent
    fit with genuine predictive accuracy, leaving the true performance in the target population unidentified.
  span: s:011
- approach: Reporting apparent performance (same data for development and evaluation) as the model's accuracy
  operator_class: prior_heuristic
  failure_class: asymptotic_or_regime_breakdown
  why_it_failed: Apparent performance is typically optimistic when model complexity is large relative
    to the number of events, and this optimism can be substantial in small datasets, making the reported
    accuracy misleading.
  span: s:019
- approach: Randomly splitting data into development and test sets, perceiving the split as a methodological
    strength
  operator_class: prior_heuristic
  failure_class: ill_conditioning
  why_it_failed: The two parts still come from the same dataset and are not independent, so the split
    creates a smaller development set (increasing overfitting risk) and a smaller test set (making performance
    estimates less precise), while giving a false impression of rigour.
  span: s:022
- approach: Repeatedly splitting data until desired results appear
  operator_class: prior_heuristic
  failure_class: discontinuity_or_nondifferentiability
  why_it_failed: Selective splitting until a favourable result emerges is functionally equivalent to p-hacking,
    producing a discontinuous jump from honest evaluation to cherry-picked performance with no principled
    stopping criterion.
  span: s:027
operator_interface:
  requires:
  - A fitted model with a measurable performance metric (calibration + discrimination) computable on held-out
    data
  - Sufficient sample size relative to model complexity to permit resampling or cluster holdout
  - A well-defined model-building pipeline that can be re-executed on resampled or subset data
  produces:
  - An optimism-corrected performance estimate that approximates future (out-of-sample) accuracy
  - A calibration slope usable as a shrinkage factor for coefficient recalibration
  - A heterogeneity summary across clusters quantifying generalisability
  conflicts_with:
  - Validation sample too small for precise performance estimation
  - Repeated data splitting until desired results appear (p-hacking analogue)
  - No clustering structure when cluster-level heterogeneity assessment is needed
operator_card:
  operator_class: precision_instrumentation_or_calibration
  abstract_form: 'Estimate the optimism bias of a fitted model''s apparent performance by systematically
    re-executing the full model-building pipeline on resampled or held-out subsets, then subtract the
    average optimism from the apparent score to yield a corrected performance estimate.

    '
  before_state: 'A model fitted on all available data with an apparent performance score that is optimistically
    biased because the same data were used for fitting and evaluation.

    '
  obstacle: 'Apparent performance conflates genuine predictive signal with overfitting noise; random data
    splitting reduces both fitting and evaluation sample sizes, compounding overfitting risk and degrading
    estimate precision.

    '
  transformation: '(1) Generate B resampled datasets (bootstrap with replacement or k-fold / cluster holdout).
    (2) Re-execute the entire model-building pipeline on each resampled set. (3) Evaluate each resampled
    model on its corresponding held-out portion. (4) Compute per-repeat optimism as the difference between
    resampled-set performance and held-out performance. (5) Average optimism across repeats and subtract
    from apparent performance.

    '
  invariant_exploited: 'The expected optimism of the model-building process is estimable from the data
    itself by exploiting the distributional gap between in-sample fit and out-of-sample prediction within
    resampled copies; the identity corrected = apparent − mean_optimism holds deterministically once optimism
    is averaged.

    '
  cost_paid: 'B full re-executions of the model-building pipeline (compute cost proportional to B × pipeline
    cost); no data are wasted on a permanent holdout, but each resample introduces sampling variability
    that must average out over B repeats.

    '
  preconditions:
  - The model-building pipeline is deterministic or its stochasticity is captured within each repeat
  - A scalar or vector performance metric (e.g., c-statistic, calibration slope) is computable on any
    held-out subset
  - Sample size is large enough relative to model complexity that resampled fits are meaningful
  failure_modes:
  - Validation or held-out subsets too small, yielding imprecise performance estimates
  - Repeated splitting until a desired result appears, invalidating the correction (p-hacking analogue)
  - Cluster structure ignored when strong between-cluster heterogeneity exists, producing misleadingly
    homogeneous corrected estimates
sources:
- id: PMC-10772854
  title: 'Evaluation of clinical prediction models (part 1): from development to external validation'
  url: https://doi.org/10.1136/bmj-2023-074819
solves:
- P-evaluation-of-clinical-prediction-models-part-1-from-dev
uses:
- optimism-corrected-resampling-evaluation
- cluster-holdout-cross-validation
breaks_obstacle:
- overfitting-blind-in-sample-evaluation
- random-split-data-waste
depends_on: []
combines_with: []
provenance:
  memory_snapshot_sha: 6ad6e44aaa52
  domain_engineer:
    role: eng-00
    exec_on: eng-02
    box: BoxA
    port: '19002'
    tok_s: 57.93
  clarity_editor:
    role: eng-08
    exec_on: eng-03
    box: BoxA
  operator_normalizer:
    role: eng-10
    exec_on: eng-12
    box: BoxD
  intake_triage:
    role: eng-11
    exec_on: eng-05
    box: BoxB
  faithfulness_auditor:
    role: eng-18
    exec_on: eng-07
    box: BoxB
    score: 5
  blind_critic:
    role: eng-16
    exec_on: eng-07
    box: BoxB
    score: 4
---

## 0. One-Sentence Insight & The Trick
- **One-Sentence Insight:** A prediction model’s performance in its development data is usually optimistic, so meaningful evaluation must estimate future performance rather than celebrate apparent fit [s:009].  
- **The Trick:** Use all available data for model development, then correct optimism with resampling or examine performance across clusters, instead of wasting data on a random split [s:028][s:039].  
- **Counterfactual:** Randomly splitting data can make a study look rigorous while producing a less reliable model and an imprecise performance estimate [s:022][s:023].  

## 1. What Was the Problem?
Clinical prediction models estimate outcome risk for an individual from multiple predictors, such as age, family history, symptoms, and blood pressure [s:002]. The problem is that many models are not routinely used because of study design and analysis concerns, incomplete reporting, and no clear link into clinical decision making [s:003]. A model’s performance can look excellent in the development dataset but be much lower in a separate dataset, even from the same population [s:009]. That drop matters because a poorly developed model could be harmful or exacerbate disparities in healthcare provision or outcomes [s:008]. The evaluation question is therefore not whether a model fits its own data, but whether its predictive accuracy is fairly estimated in representative target populations and settings [s:003].

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)
The common bottleneck was treating validation as a label rather than as a carefully designed performance evaluation [s:011]. Apparent performance uses the same data for development and evaluation, so it is typically optimistic when model complexity is large relative to the number of events [s:019]. Random splitting was often wrongly perceived as a methodological strength, even though the two parts still come from the same dataset and are not independent [s:022]. Splitting also creates a smaller development dataset and a smaller test dataset, increasing overfitting risk and making performance estimates less precise [s:023]. The authors stress that this observation is not new, but the message has still not reached mainstream biomedical and machine learning practice [s:025].

## 3. What Solution Worked
The solution is to evaluate performance at multiple stages, including internal validation during model development and external validation in new data [s:004]. For internal validation, bootstrapping evaluates the whole model-building process and estimates the optimism expected from that process at the available sample size [s:028]. K-fold cross validation also uses all available data for development and evaluation, and can perform comparably to bootstrapping [s:033]. When data are clustered by centre, region, or study, internal-external cross validation uses all data to build the model and iteratively holds out clusters to examine heterogeneity and generalisability [s:039]. External validation remains essential because any new prediction model should evaluate performance for the target population, setting, and outcome of interest [s:012].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)
1. Start by defining what evaluation means: agreement between observed outcomes and estimated risks, including calibration and discrimination [s:005][s:007].  
2. Avoid judging a model only by apparent performance, because optimism is usually present and can be substantial in small datasets [s:019].  
3. If using bootstrapping, develop the model on the full data, generate bootstrap samples with replacement, estimate bootstrap performance, test each bootstrap model in the original data, and average optimism across many repeats [s:029][s:030].  
4. Subtract average optimism from apparent performance to obtain an optimism-corrected estimate, and optionally use the optimism-corrected calibration slope as a shrinkage factor [s:030][s:031].  
5. If data are clustered, hold out one cluster at a time, rebuild the model on the remaining clusters, evaluate in the held-out cluster, and summarize across clusters with meta-analysis [s:039][s:040].  

## 5. Concrete Walkthrough / Core Equation
A tiny deterministic example checks the paper’s optimism-correction identity: corrected performance equals apparent performance minus average optimism [s:030]. The toy numbers are constructed only to verify the algebra, not to reproduce any clinical dataset [d:toy_check]. The identity mirrors the bootstrap logic where optimism is the difference between bootstrap performance and test performance, then averaged and subtracted from apparent performance [s:029][s:030]. This keeps the walkthrough exact and avoids stochastic simulation, which the paper does not require for demonstrating the formula [d:toy_check].

```python
# [d:toy_check]
import numpy as np

apparent_c = 0.78
bootstrap_c = np.array([0.76, 0.75, 0.74, 0.73])
test_c = np.array([0.70, 0.69, 0.68, 0.67])

optimism_each = bootstrap_c - test_c
average_optimism = optimism_each.mean()
corrected_c = apparent_c - average_optimism

assert np.allclose(optimism_each, [0.06, 0.06, 0.06, 0.06])
assert np.isclose(average_optimism, 0.06)
assert np.isclose(corrected_c, 0.72)
```

## 6. Verification & Where It Breaks
Verification should examine calibration and discrimination, not just one headline number [s:005][s:007]. Calibration compares estimated risks with observed outcomes and can be summarized by calibration slope, with ideal value 1, and calibration-in-the-large, with ideal value 0 [s:005]. A calibration slope below 1 suggests estimated risks are too extreme, while a slope above 1 suggests they are too narrow [s:006]. Discrimination is typically measured by the c statistic for binary outcomes, where 0.5 is no better than a coin toss and 1 is perfect discrimination [s:007]. The approach breaks when validation samples are too small, because performance estimates become imprecise [s:011]. It also breaks when researchers repeatedly split data until desired results appear, which the authors compare to p hacking [s:027].
