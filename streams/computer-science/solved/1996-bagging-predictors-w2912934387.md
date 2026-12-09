---
schema_version: '2.1'
id: W2912934387
kind: solved_problem
title: Bagging Predictors
year: 1996
streams:
- computer-science
solved_by: Human
epistemic_status: replicated
distillation_status: trusted
source_tier: A
license: OA-Verified
source_sha256: f80aca9f0f0f740df690245156575ac19e8d8dde27c27507f01e11e2ddd23a47
one_sentence_insight: Averaging or voting over many predictors built on bootstrap
  resamples of the training data reduces variance and improves accuracy for unstable
  learners.
the_trick: 'The vital element is the instability of the base prediction method: if
  perturbing the learning set causes significant changes in the predictor, then averaging
  (for regression) or plurality voting (for classification) over many such perturbed
  predictors cancels out sample-specific variance. Each bootstrap replicate captures
  a different idiosyncratic slice of the data, and the aggregate smooths away the
  noise that any single fit would carry.'
counterfactual: For stable procedures where small changes in the learning set produce
  only small changes in the predictor, bagging does not help and can even hurt, because
  the bootstrap approximation to the underlying distribution introduces bias that
  degrades accuracy. Without instability to exploit, there is no variance to cancel.
enabling_conditions:
- The base predictor must be unstable, meaning small perturbations of the learning
  set cause large changes in the constructed predictor.
- Multiple bootstrap replicates must be generated and combined via averaging or plurality
  voting.
- The original learning set must be large enough that sampling with replacement approximates
  sampling from the underlying distribution.
problem_structure:
  objects: A single finite learning set Ω of N observations {(yₙ, xₙ)}, a predictor
    function φ(x, Ω) mapping inputs to numerical or categorical outputs, and bootstrap
    replicates Ω_B drawn by sampling with replacement from Ω.
  unknown: An aggregated predictor φ_A(x) that achieves lower expected error (mean-squared
    error for regression, misclassification rate for classification) than any individual
    predictor built from a single learning set.
  constraints: Only one original learning set Ω is available; no additional data or
    distributional knowledge beyond Ω can be used. The base predictor must be unstable
    for bagging to help. Bootstrap samples are drawn with replacement from Ω, so each
    replicate has size N but contains roughly 63.2% unique observations.
  objective: Minimize the expected prediction error of the aggregated predictor by
    reducing the variance component of the error decomposition across bootstrap replicates.
  regime: Finite-sample regime with a single available learning set; the method operates
    by simulating additional samples via bootstrapping from the original set.
  invariants: The underlying true distribution P_Ω is fixed but unknown; the bootstrap
    distribution P̂_Ω approximates it. The instability of the base predictor is a
    fixed property that determines whether bagging helps or hurts.
failed_attempts:
- approach: Single predictor built from one finite learning set using unstable methods
    (neural nets, CART, subset selection)
  operator_class: prior_heuristic
  failure_class: discontinuity_or_nondifferentiability
  why_it_failed: Unstable prediction procedures produce highly variable outputs depending
    on the specific training sample, so a single predictor carries all the variance
    induced by that particular sample's idiosyncrasies, making its accuracy unreliable
    and suboptimal.
  span: s:004
- approach: Relying on the base learner's inherent accuracy without any aggregation
    or stabilization mechanism
  operator_class: prior_heuristic
  failure_class: ill_conditioning
  why_it_failed: There was no systematic way to exploit the instability of the base
    learner; the bottleneck was not the base learner itself but the inability to stabilize
    its output across different data realizations without additional information beyond
    the original learning set.
  span: s:004
operator_interface:
  requires:
  - A base predictor whose output is highly variable under perturbation of the training
    set (unstable predictor)
  - A finite original learning set from which bootstrap replicates can be drawn with
    replacement
  - An aggregation rule (mean for numerical outputs, plurality vote for class labels)
  produces:
  - A single aggregated predictor whose mean-squared error (numerical) or misclassification
    rate (classification) is provably no worse than the average error of individual
    bootstrap predictors
  - Variance of the predictor across data realizations reduced by a factor proportional
    to the number of bootstrap replicates
  conflicts_with:
  - Stable base predictors where small perturbations of the training set produce negligible
    changes in the predictor (bagging adds bootstrap bias without reducing variance)
  - Base predictors already operating near the theoretical accuracy limit of the data
    distribution
operator_card:
  operator_class: probabilistic_method_or_concentration
  abstract_form: 'Generate B independent resampled datasets from a single finite dataset,
    build an unstable predictor on each, and aggregate (average or vote) to reduce
    the variance of the predictor''s output, exploiting the inequality E[Z²] ≥ (E[Z])²
    to guarantee the aggregated estimator''s error is no greater than the average
    individual error.

    '
  before_state: 'A single finite training set Ω of N observations and an unstable
    base predictor φ(x, Ω) whose output varies significantly under perturbation of
    Ω, yielding high-variance, unreliable predictions.

    '
  obstacle: 'The base predictor is unstable—small changes in the training sample cause
    large changes in the constructed predictor—so the single predictor carries all
    the variance induced by the particular sample''s idiosyncrasies, and no additional
    information beyond Ω is available to stabilize it.

    '
  transformation: '(1) Draw B bootstrap replicates Ω_B from Ω by sampling with replacement,
    each of size N. (2) Build a predictor φ(x, Ω_B) on each replicate. (3) Aggregate:
    for numerical outputs compute φ_A(x) = (1/B) Σ φ(x, Ω_B); for class labels take
    the plurality vote across all B predictors.

    '
  invariant_exploited: 'The variance decomposition identity: MSE of the aggregated
    predictor equals the average individual MSE minus the variance of φ across replicates,
    which is non-negative—so aggregation can only reduce (never increase) the expected
    squared error relative to the average individual predictor.

    '
  cost_paid: 'B-fold increase in training computation (B independent predictor fits);
    each bootstrap sample has ~63.2% unique observations, introducing a slight distributional
    bias relative to the true underlying distribution P; no inter-replicate communication
    is needed, so the cost is parallelizable but still multiplicative in B.

    '
  preconditions:
  - The base predictor must be unstable (output varies substantially under perturbation
    of the training set) for bagging to provide improvement.
  - The original learning set must be large enough that bootstrap resampling provides
    a reasonable approximation to the underlying distribution.
  - An aggregation rule (mean or plurality vote) must be well-defined for the predictor's
    output space.
  failure_modes:
  - When the base predictor is stable (small perturbations of the training set produce
    small changes in the predictor), bagging provides no variance reduction and the
    bootstrap bias degrades accuracy.
  - When the base predictor is already near the theoretical accuracy limit of the
    data distribution, no amount of bagging helps.
  - For stable procedures using many variables (e.g., subset selection with large
    p), bagged predictors can have larger error than unbagged ones due to a cross-over
    effect.
sources:
- id: W2912934387
  title: Bagging Predictors
  url: https://doi.org/10.1007/bf00058655
solves:
- P-bagging-predictors
uses:
- bootstrap_resampling_with_replacement
- ensemble_aggregation_by_averaging_or_plurality_voting
breaks_obstacle:
- high_variance_of_unstable_predictors_on_finite_samples
depends_on: []
combines_with:
- W2179438025
provenance:
  domain_engineer:
    role: eng-01
    exec_on: eng-13
    box: BoxD
    port: '19013'
    tok_s: 56.33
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
    exec_on: eng-17
    box: BoxE
  faithfulness_auditor:
    role: eng-18
    exec_on: eng-17
    box: BoxE
    score: 5
  blind_critic:
    role: eng-16
    exec_on: eng-16
    box: BoxE
    score: 5
experimental_model: physical_or_computational_experiment
---

## 0. One-Sentence Insight & The Trick
- **One-Sentence Insight:** Bagging improves accuracy for unstable predictors by generating multiple bootstrap replicates of the learning set, building a predictor on each, and aggregating them—averaging for numerical outcomes, plurality voting for class labels [s:002].
- **The Trick:** The vital element is the instability of the prediction method: if perturbing the learning set causes significant changes in the predictor, then averaging or voting over many such perturbed predictors reduces variance and improves accuracy [s:002].
- **Counterfactual:** For stable procedures where small changes in the learning set produce only small changes in the predictor, bagging does not help and can even hurt, because the bootstrap approximation to the underlying distribution degrades accuracy [s:023].

## 1. What Was the Problem?
Given a single learning set Ω consisting of N observations {(yₙ, xₙ)}, a predictor φ(x, Ω) is built to predict either a numerical response or a class label [s:003]. The core problem is that a single predictor built from one finite sample can be highly sensitive to which particular observations happen to land in that sample. For unstable methods—such as neural nets, classification and regression trees, and subset selection in linear regression—small changes in the learning set can result in large changes in the constructed predictor [s:004]. This instability means the single predictor's accuracy is unreliable and suboptimal. The challenge is: given only a sequence of predictors built from different learning sets, how can we combine them into a better single predictor than any individual one? [s:003]

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)
The fundamental bottleneck was that unstable prediction procedures produce highly variable outputs depending on the specific training sample. Methods like neural nets, classification and regression trees, and subset selection in linear regression were identified as unstable—meaning a small change in the learning set Ω can result in large changes in the predictor φ [s:004]. Prior to bagging, there was no systematic way to exploit this instability. A single predictor φ(x, Ω) built from one finite sample carries all the variance induced by that particular sample's idiosyncrasies. For stable methods like k-nearest neighbors, small perturbations of the learning set produce small changes in the predictor, so there is no variance to exploit [s:004]. The bottleneck was not the base learner itself but the inability to stabilize its output across different data realizations without additional information beyond the original learning set.

## 3. What Solution Worked
Bagging generates multiple versions of a predictor by creating bootstrap replicates of the learning set and building a predictor on each replicate [s:002]. For numerical prediction, the aggregated predictor φ_A(x) is the average of all individual predictors φ(x, Ω_k) over k [s:003]. For classification, the aggregated predictor uses plurality voting: the predicted class is the one receiving the most votes across all bootstrap predictors [s:003]. In practice, 50 bootstrap replicates were used for classification and 25 for regression [s:040]. The original learning set Ω serves as a test set for pruning each bootstrap tree, since sampling with replacement from Ω approximates sampling from the underlying distribution P_Ω [s:030]. This procedure requires no communication between bootstrap computations, making it almost a dream procedure for parallel computing [s:040].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)
1. **Generate bootstrap replicates.** Draw B bootstrap samples Ω_B from the original learning set Ω by sampling with replacement, each of the same size N [s:007].
2. **Build a predictor on each replicate.** Grow a large tree (or other unstable predictor) on each Ω_B, using the original learning set Ω to select the best pruned subtree [s:007].
3. **Aggregate predictions.** For numerical outcomes, average φ(x, Ω_B) over all B replicates to get φ_A(x) [s:019]. For classification, take the plurality vote across all B predictors [s:008].
4. **Why averaging helps (numerical case).** The mean-squared error of φ_A is provably lower than the mean-squared error averaged over Ω of the individual predictors, because E[Σ²] ≥ (E[])² applied to the decomposition shows the variance term is non-negative [s:020].
5. **Why voting helps (classification case).** If the base predictor is order-correct at x (i.e., it predicts the most probable class), then the aggregated predictor's correct classification probability equals max_j P(j|x), which is optimal [s:028].
6. **Stability is the key condition.** The more highly variable φ(x, Ω) is across replicates, the more improvement aggregation produces [s:021].

## 5. Concrete Walkthrough / Core Equation
Consider a toy numerical prediction problem with 3 data points and 3 bootstrap replicates [d:toy_check]. The core inequality from the paper states that the mean-squared error of the aggregated predictor φ_A is lower than the average MSE of individual predictors, because the variance of φ(x, Ω) across replicates is non-negative [s:020]. We verify this with a concrete example: suppose three bootstrap predictors give values 2, 4, and 6 at a test point x, while the true value y = 4. The aggregated predictor averages to 4, giving zero squared error, while the average individual squared error is ((2−4)² + (4−4)² + (6−4)²)/3 = 8/3 > 0.

```python
# [d:toy_check]
import numpy as np

# True value and three bootstrap predictor outputs at test point x
y = 4.0
predictors = np.array([2.0, 4.0, 6.0])

# Aggregated predictor: average over bootstrap replicates
phi_A = predictors.mean()

# MSE of aggregated predictor
mse_aggregated = (y - phi_A) ** 2

# Average MSE of individual predictors
mse_individual = ((y - predictors) ** 2).mean()

# Core inequality: aggregated MSE <= average individual MSE
# (follows from E[Z^2] >= (E[Z])^2 applied to the decomposition)
assert mse_aggregated <= mse_individual, "Aggregated MSE must be <= average individual MSE"
assert mse_aggregated == 0.0, "Aggregated predictor hits true value exactly here"
assert mse_individual == 8.0 / 3.0, "Average individual MSE is 8/3"
```

## 6. Verification & Where It Breaks
Bagging was verified on real and simulated data sets using classification and regression trees and subset selection in linear regression [s:002]. For classification trees, the reduction in test set misclassification rates ranged from 6% to 77% across data sets [s:004]. For regression trees, reductions in test set mean squared error ranged from 21% to 46% [s:004]. On the Statlog data sets, bagged trees ranked 1st on shuttle and letters, and 2nd on DNA and satellite, achieving an average rank of 1.8 compared to 6.3 for the next best of 22 classifiers [s:013]. However, bagging breaks down in two scenarios: (1) when the base predictor is already near the limits of attainable accuracy on that data set, no amount of bagging helps [s:023]; and (2) when the procedure is stable, bagging can actually degrade accuracy because the bootstrap approximation P_Ω to the true distribution P introduces bias [s:023]. The subset selection simulation showed a clear cross-over point: for stable procedures using many variables, bagged predictors had larger error than unbagged ones [s:037].
