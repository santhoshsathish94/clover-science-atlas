---
schema_version: '2.1'
id: W2148143831
kind: solved_problem
title: 'SMOTE: Synthetic Minority Over-sampling Technique'
year: 2002
streams:
- computer-science
solved_by: Human
epistemic_status: replicated
distillation_status: trusted
source_tier: A
license: cc-by
source_sha256: 35676cd9d9699998fa6cd04db4f4427cc9ebe9d912847975a3a350aa29d788bf
one_sentence_insight: Generating synthetic minority samples by interpolating between
  nearest neighbors in feature space expands the minority decision boundary into majority
  territory without overfitting.
the_trick: For each minority sample, find its k nearest minority neighbors, pick one
  at random, and create a new synthetic point by linearly interpolating along the
  line segment connecting the sample to that neighbor using a random scalar between
  0 and 1. This fills the feature-space gaps between existing minority instances,
  effectively spreading the minority decision boundary outward rather than merely
  sharpening it around replicated points.
counterfactual: Without synthetic generation, over-sampling by simple replication
  forces a decision tree to carve increasingly narrow and specific regions around
  each duplicated point, causing overfitting with more terminal nodes while the minority
  boundary never actually expands into majority-dominated territory.
enabling_conditions:
- A meaningful distance metric exists in the feature space so that nearest-neighbor
  relationships between minority samples are well-defined.
- The minority class has enough samples (T >= k+1) to identify meaningful nearest
  neighbors for interpolation.
- Features are continuous (or a variant like SMOTE-NC handles nominal features), since
  interpolation requires arithmetic on feature values.
- The minority class is spatially clustered or at least locally coherent, so that
  interpolation between neighbors produces realistic synthetic points rather than
  noise.
problem_structure:
  objects: A labeled training dataset with two classes of highly unequal size, a feature-space
    representation of each sample, a base classifier (decision tree, rule learner,
    or naive Bayes), and a nearest-neighbor structure over the minority subset.
  unknown: A classifier decision function that maximizes minority-class sensitivity
    (measured by ROC AUC) without destroying majority-class performance.
  constraints: Class imbalance ratios can reach 100,000:1; standard accuracy is misleading;
    the minority decision boundary must expand into majority territory rather than
    merely sharpen locally; synthetic samples must lie on line segments between real
    minority instances to remain plausible.
  objective: Maximize the area under the ROC curve (AUC) for the minority class, evaluated
    via trapezoidal rule, while maintaining majority-class discrimination.
  regime: Finite-sample regime with severe class imbalance (minority proportions from
    ~0.001% to ~35%), moderate to large dataset sizes (hundreds to hundreds of thousands
    of samples), and feature spaces where Euclidean or similar distance metrics are
    meaningful.
  invariants: Synthetic samples always lie on the line segment between two real minority
    instances (convex combination with coefficient in [0,1]); the total number of
    generated samples is exactly (N/100) × T; the minority-to-majority ratio after
    augmentation is controlled by the over-sampling percentage and optional under-sampling
    ratio.
failed_attempts:
- approach: Majority-class under-sampling (random removal of majority examples until
    classes are balanced)
  operator_class: prior_heuristic
  failure_class: expressiveness_bottleneck
  why_it_failed: Under-sampling discards potentially useful majority-class information,
    reducing the learner's ability to model the majority boundary accurately and leaving
    overall classifier performance suboptimal compared to methods that preserve majority
    data.
  span: s:008
- approach: Minority-class over-sampling with replacement (simple replication of existing
    minority points)
  operator_class: prior_heuristic
  failure_class: expressiveness_bottleneck
  why_it_failed: Replicating minority points causes a decision tree to create very
    specific, narrow decision regions around each copy, leading to overfitting with
    more and more terminal nodes, but the minority decision boundary never actually
    spreads into the majority class region, so minority recognition does not significantly
    improve.
  span: s:016
operator_interface:
  requires:
  - A labeled dataset with a measurable distance metric in a continuous feature space
  - A minority class that is sparse but locally clustered (not pure noise)
  - A base learner whose decision boundary can be shaped by training-set density
  produces:
  - An augmented training set with a denser minority class whose decision boundary
    extends into majority-dominated regions
  - Improved minority-class sensitivity measured by ROC-AUC rather than raw accuracy
  conflicts_with:
  - Datasets with purely categorical (nominal) features where linear interpolation
    is undefined without a specialized variant
  - Minority classes that are scattered as isolated noise points rather than forming
    local neighborhoods
  - Scenarios where discarding majority samples (under-sampling) destroys more signal
    than synthetic expansion recovers
operator_card:
  operator_class: dimensional_lifting
  abstract_form: 'Expand a sparse region of a data manifold by generating new points
    along line segments between existing points and their nearest neighbors, thereby
    increasing the effective volume of that region in feature space without simple
    replication.

    '
  before_state: 'A labeled dataset where one class occupies a sparse, low-density
    region of feature space, causing any learner to produce a decision boundary that
    tightly wraps only the existing minority points and ignores minority-like regions
    embedded within the majority class.

    '
  obstacle: 'Simple replication of minority points forces a learner to carve increasingly
    narrow, overfit decision regions around each copy without ever expanding the minority
    boundary into majority-dominated territory; the boundary sharpens locally but
    never spreads [s:016].

    '
  transformation: 'For each minority sample x_i, select one of its k nearest minority
    neighbors x_j uniformly at random, then generate a synthetic point x_i'' = x_i
    + λ(x_j − x_i) where λ ~ Uniform(0,1), filling the convex hull between minority
    instances and lifting the minority class density into previously empty or majority-dominated
    regions [s:018].

    '
  invariant_exploited: 'The assumption that the minority class forms a connected or
    locally coherent manifold in feature space, so that linear interpolation between
    nearby minority points remains within the minority class region — exploiting local
    convexity of the class manifold.

    '
  cost_paid: 'O(T · k · d) nearest-neighbor computation for T minority samples with
    k neighbors in d dimensions; synthetic points are approximations that may fall
    on the boundary or in noise regions; hyperparameters (k, over-sampling ratio N)
    require tuning per dataset [s:031].

    '
  preconditions:
  - Features must be continuous or encoded such that linear interpolation is meaningful
  - The minority class must have enough samples to identify k nearest neighbors (T
    > k)
  - A distance metric must be defined and appropriate for the feature space
  failure_modes:
  - If minority samples are isolated noise points, interpolation creates synthetic
    points in arbitrary regions, degrading the classifier
  - If the minority class is not locally coherent (e.g., multiple disjoint clusters
    far apart), nearest-neighbor interpolation only fills within-cluster gaps and
    misses inter-cluster regions
  - On datasets where under-sampling alone already achieves near-optimal ROC convex
    hull, SMOTE adds computational cost without AUC improvement [s:037][s:041]
  - With purely nominal (categorical) features, linear interpolation is undefined;
    a specialized variant (SMOTE-NC) is required [s:025]
sources:
- id: W2148143831
  title: 'SMOTE: Synthetic Minority Over-sampling Technique'
  url: https://doi.org/10.1613/jair.953
solves:
- P-smote-synthetic-minority-over-sampling-technique
uses:
- nearest_neighbor_search
- linear_interpolation
- random_under_sampling
breaks_obstacle:
- minority_replication_overfitting
- majority_class_bias_in_decision_boundary
depends_on: []
combines_with:
- W2131681506
provenance:
  domain_engineer:
    role: eng-01
    exec_on: eng-05
    box: BoxB
    port: '19005'
    tok_s: 56.41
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
    exec_on: eng-09
    box: BoxC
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
experimental_model: physical_or_computational_experiment
---

## 0. One-Sentence Insight & The Trick
- **One-Sentence Insight:** Over-sampling the minority class by generating synthetic examples along nearest-neighbor line segments in feature space — rather than by simple replication — expands the minority decision region into the majority region without causing overfitting, yielding better classifier performance in ROC space than under-sampling alone [s:003][s:16].
- **The Trick:** For each minority sample, find its *k* nearest minority neighbors, pick one at random, and create a new synthetic point by interpolating along the line segment connecting the sample to that neighbor using a random number between 0 and 1 [s:018].
- **Counterfactual:** Without synthetic generation, over-sampling by replication merely forces the decision tree to carve out increasingly specific (overfit) regions around each duplicated minority point, without spreading the minority boundary into the majority class territory [s:016].

## 1. What Was the Problem?
Many real-world datasets are heavily imbalanced — one class dominates while the other is rare [s:004]. For example, a mammography dataset might contain 98% normal pixels and only 2% abnormal pixels, so a trivial classifier that always predicts "normal" achieves 98% accuracy yet misses every cancer case [s:005]. Imbalance ratios of 100 to 1 are common in fraud detection, and ratios up to 100,000 to 1 have been reported [s:004]. The core difficulty is that standard accuracy is a misleading metric under imbalance, and the cost of misclassifying a rare but critical positive example (e.g., a fraud or a cancer) is often far higher than the reverse error [s:003]. The challenge is to build a classifier that is sensitive to the minority class without destroying performance on the majority class, and to evaluate it properly using ROC curves rather than plain error rate [s:007].

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)
The main prior strategy was under-sampling the majority class — randomly removing majority examples until classes were balanced [s:008][s:010]. While this improved minority sensitivity, it discarded potentially useful majority information. Over-sampling the minority class *with replacement* (simple replication) was also tried, but prior work (Ling & Li, 1998; Japkowicz, 2000) found it did not significantly improve minority recognition [s:014]. The reason is geometric: when you replicate minority points, a decision tree creates very specific, narrow decision regions around each copy, leading to overfitting with more and more terminal nodes, but the minority decision boundary never actually spreads into the majority class region [s:016]. In other words, replication sharpens the boundary locally without expanding it, so the classifier still fails to capture minority examples that fall inside majority-dominated areas of feature space [s:015].

## 3. What Solution Worked
SMOTE (Synthetic Minority Over-sampling TEchnique) generates new synthetic minority examples by interpolating between existing minority samples and their nearest minority neighbors [s:017]. For a given minority sample, one of its *k* nearest neighbors is selected, and a new point is created along the line segment connecting them: the new sample equals the original plus a random scalar (between 0 and 1) times the difference vector to the neighbor [s:018]. This fills in the feature space between minority instances, effectively spreading the minority decision boundary into regions previously dominated by the majority class [s:016]. SMOTE can then be combined with majority-class under-sampling to further reverse the learner's bias toward the majority class [s:020]. The algorithm takes three inputs: the number of minority samples *T*, the desired over-sampling percentage *N*, and the number of nearest neighbors *k* [s:017].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)
1. **Identify minority samples.** Given a training set, isolate the *T* minority-class examples [s:017].
2. **Find nearest neighbors.** For each minority sample, compute its *k* nearest minority neighbors in feature space using a distance metric [s:017].
3. **Select a neighbor at random.** Pick one of the *k* neighbors uniformly at random [s:018].
4. **Interpolate to create a synthetic point.** Compute the difference vector between the chosen neighbor and the original sample, then multiply by a random number between 0 and 1, and add the result to the original sample: `(f1', f2') = (f1, f2) + rand(0–1) × (f2 − f1)` [s:018].
5. **Repeat** until `(N/100) × T` synthetic samples are generated [s:017].
6. **Optionally under-sample** the majority class by randomly removing majority examples until the minority class reaches a specified proportion relative to the majority [s:020].
7. **Train the classifier** on the augmented dataset. Because synthetic points fill the gap between minority instances, the decision boundary expands into majority territory rather than overfitting to replicated points [s:016].
8. **Evaluate** using ROC curves and AUC (via trapezoidal rule) rather than plain accuracy, since accuracy is misleading under imbalance [s:007][s:024].

## 5. Concrete Walkthrough / Core Equation
Consider a tiny 2-D minority class with three samples: **(1, 1)**, **(2, 3)**, and **(4, 5)** [d:toy_check]. We set *k* = 2 and want to generate 3 synthetic samples (N = 100%, T = 3). For each sample we find its 2 nearest minority neighbors, pick one at random, and interpolate. For instance, sample **(1, 1)** has neighbors **(2, 3)** and **(4, 5)**; if we pick **(2, 3)**, the difference vector is (1, 2), and with `rand = 0.5` the synthetic point is (1, 1) + 0.5 × (1, 2) = **(1.5, 2.0)** [d:toy_check]. This matches the paper's formula exactly: `(f1', f2') = (f1, f2) + rand(0–1) × (f2 − f1)` [s:018].

```python
# [d:toy_check]
import numpy as np

np.random.seed(42)

# Three minority-class samples in 2-D
minority = np.array([[1, 1], [2, 3], [4, 5]], dtype=float)

# Core SMOTE interpolation for one pair
sample_idx = 0
neighbor_idx = 1  # nearest neighbor of sample 0
rand_val = 0.5

diff = minority[neighbor_idx] - minority[sample_idx]
synthetic = minority[sample_idx] + rand_val * diff

# Verify: (1,1) + 0.5 * (1,2) = (1.5, 2.0)
expected = np.array([1.5, 2.0])
assert np.allclose(synthetic, expected), f"Got {synthetic}, expected {expected}"

# Verify the synthetic point lies on the line segment between the two samples
t = np.dot(synthetic - minority[sample_idx], diff) / np.dot(diff, diff)
assert 0.0 <= t <= 1.0, "Synthetic point is outside the line segment"

# Verify formula matches paper: f' = f1 + rand * (f2 - f1)
assert np.allclose(synthetic, minority[sample_idx] + rand_val * (minority[neighbor_idx] - minority[sample_idx]))
```

## 6. Verification & Where It Breaks
SMOTE was validated on nine datasets of varying sizes and imbalance ratios — from Pima Indian Diabetes (768 samples, 268 positive) to the Can dataset (443,872 samples) — using three base classifiers: C4.5, Ripper, and Naive Bayes [s:025][s:026]. Across all datasets, the combined SMOTE + under-sampling approach improved AUC over plain under-sampling with C4.5 [s:035]. ROC convex hull analysis showed that SMOTE-generated classifiers were more often potentially optimal than those from under-sampling alone [s:035][s:038]. However, SMOTE does not universally dominate: on the Oil dataset with Ripper, under-sampling and SMOTE curves intersected and under-sampling actually had more points on the convex hull [s:037]. On the Can dataset, SMOTE and under-sampling ROC curves largely overlapped [s:041][s:042]. The method also requires careful tuning of the over-sampling percentage and under-sampling ratio, which depend on dataset size and class proportions [s:031]. A key limitation is that SMOTE as described handles only continuous features; a variant called SMOTE-NC was needed for datasets with nominal (categorical) features like the Adult dataset [s:025].
