---
schema_version: '2.1'
id: ARXIV-1711.00837
kind: solved_problem
title: Improving imbalanced learning through a heuristic oversampling method based on k-means and SMOTE
year: 2018
streams:
- ai-solved-science
solved_by: AI+Human
epistemic_status: benchmark
distillation_status: trusted
source_tier: A
license: OA-Verified
source_sha256: 6ccd252ba5bc00dbbfab22708aa33249b8d645a2bcd22623ff0563386bfbbcc5
one_sentence_insight: Clustering the full dataset, filtering to minority-dominated clusters, and weighting
  synthetic samples by cluster sparsity simultaneously fixes between-class imbalance, within-class imbalance,
  and noise generation.
the_trick: Run k-means on the entire input space (both classes together) so that overlapping regions are
  naturally identified, then retain only clusters where at least 50% of samples belong to the minority
  class—discarding noisy or majority-dominated regions. Within each surviving cluster, compute a density-based
  sparsity weight (inverse of minority count divided by average pairwise distance raised to the feature
  dimension) and allocate synthetic samples proportionally, so sparse minority sub-regions receive more
  new instances than dense ones.
counterfactual: Without the clustering-and-filtering step, SMOTE would oversample uniformly across all
  minority instances, amplifying noise in overlapping class regions while leaving sparse minority sub-regions
  (small disjuncts) still underrepresented. The classifier would overfit to duplicated dense regions and
  miss rare minority patterns entirely.
enabling_conditions:
- Both classes must be clustered together (not separately) so that overlapping regions are discoverable
  and can be excluded by the filter.
- The number of clusters k must be large enough to isolate minority-dominated regions but small enough
  that each cluster retains enough minority samples for meaningful SMOTE interpolation.
- The imbalance-ratio threshold (default 50% minority) must be tunable to adapt to datasets with varying
  degrees of overlap.
- The knn hyperparameter for SMOTE must be reduced when a selected cluster contains fewer than knn+1 minority
  samples.
problem_structure:
  objects: A labeled dataset D = {(x_i, y_i)} in R^m where y_i ∈ {majority, minority}, with a heavy skew
    between class counts. The minority class instances form one or more sub-regions (disjuncts) of varying
    density in the m-dimensional feature space.
  unknown: A set of synthetic minority samples S such that the augmented dataset D ∪ S yields a training
    distribution where between-class imbalance is corrected, within-class imbalance is reduced, and noise
    from overlapping regions is not amplified.
  constraints: Synthetic samples must be interpolations of real minority instances (SMOTE-style) to avoid
    trivial duplication. Oversampling must be confined to clusters where the minority class dominates,
    to avoid generating noisy points in overlapping regions. Sampling allocation across clusters must
    reflect cluster sparsity to address small disjuncts.
  objective: Maximize minority-class recall and overall classification performance (e.g., F1, G-mean)
    on the augmented dataset by producing a balanced, noise-filtered, sparsity-aware synthetic sample
    distribution.
  regime: Binary classification with heavy class imbalance (e.g., 99:1 or worse) in moderate-dimensional
    feature spaces, with finite training samples where minority instances may form multiple disconnected
    or overlapping sub-regions.
  invariants: The total number of synthetic samples generated equals n (determined by the target class
    ratio). Sampling weights across all selected clusters sum to 1.0. Density is always computed from
    minority instances only within each cluster. The original dataset is never modified—synthetic samples
    are appended.
failed_attempts:
- approach: Random oversampling (simple duplication of minority instances)
  operator_class: prior_heuristic
  failure_class: expressiveness_bottleneck
  why_it_failed: Random oversampling merely duplicates existing minority instances, which encourages overfitting
    because classifiers build rules that appear to cover multiple observations but in fact cover many
    replicas of the same point, providing no new information about the minority class boundary.
  span: s:016
- approach: SMOTE (Synthetic Minority Over-sampling Technique)
  operator_class: prior_heuristic
  failure_class: expressiveness_bottleneck
  why_it_failed: SMOTE selects minority instances uniformly at random for interpolation, so dense minority
    regions get inflated further while sparse regions (small disjuncts) remain sparse; it also amplifies
    noise by interpolating noisy minority samples sitting among majority instances without distinguishing
    overlapping class regions from safe areas.
  span: s:018
- approach: Cluster-SMOTE (clustering only the minority class)
  operator_class: prior_heuristic
  failure_class: expressiveness_bottleneck
  why_it_failed: Cluster-SMOTE clusters only the minority class and therefore cannot identify overlapping
    regions between classes, leaving it unable to tackle the small disjuncts problem or avoid noise generation
    in border areas.
  span: s:022
- approach: Cluster-based oversampling with random duplication
  operator_class: prior_heuristic
  failure_class: expressiveness_bottleneck
  why_it_failed: This approach uses random duplication within clusters rather than interpolation, which
    may overfit for the same reason as naive random oversampling—replicas of the same point provide no
    new boundary information.
  span: s:024
- approach: CURE-SMOTE (outlier removal before SMOTE)
  operator_class: prior_heuristic
  failure_class: expressiveness_bottleneck
  why_it_failed: CURE-SMOTE removes outliers before applying SMOTE but ignores within-class imbalance
    entirely, so sparse minority sub-regions within the cleaned data remain underrepresented.
  span: s:027
- approach: Song et al. (separate clustering of each class)
  operator_class: prior_heuristic
  failure_class: expressiveness_bottleneck
  why_it_failed: Song et al. cluster both classes separately, which makes the method blind to overlapping
    borders between classes because clusters are formed independently per class and cannot capture shared
    boundary regions.
  span: s:025
operator_interface:
  requires:
  - A labeled dataset with a measurable minority class and a continuous or discretized feature space suitable
    for k-means partitioning
  - A target class-balance ratio and a minimum cluster-size threshold exceeding the nearest-neighbor parameter
    knn + 1
  produces:
  - A rebalanced dataset where synthetic samples are concentrated in minority-dominated, low-density clusters,
    reducing both between-class and within-class skew while suppressing noise amplification in overlapping
    regions
  conflicts_with:
  - Datasets where minority instances form no coherent cluster structure (e.g., pure label noise or perfectly
    uniform minority distribution), causing the filter to discard all clusters or assign degenerate weights
  - Extremely high-dimensional spaces where Euclidean distance concentration makes mean-pairwise-distance-based
    density estimates uninformative
operator_card:
  operator_class: divide_and_conquer_or_multiscale
  scale_hierarchy_or_partition: 'The input space is partitioned into k clusters via k-means; each cluster
    is then independently filtered by imbalance ratio and weighted by inverse density, creating a multi-scale
    allocation hierarchy from global partition down to per-cluster synthetic-sample budgets.

    '
  abstract_form: 'Partition a mixed-label input space into clusters, retain only clusters dominated by
    a target subpopulation, allocate synthetic generation budget inversely proportional to subpopulation
    density per cluster, and apply local interpolation within each retained cluster.

    '
  before_state: 'A labeled dataset exhibiting both between-class imbalance (one class vastly outnumbered)
    and within-class imbalance (minority instances concentrated in dense regions while sparse sub-regions
    are underrepresented), with overlapping class boundaries generating noise risk during naive oversampling.

    '
  obstacle: 'Uniform random oversampling amplifies noise in overlapping regions and fails to address sparse
    minority sub-regions (small disjuncts); prior clustering-based methods each resolve at most one of
    {noise, within-class imbalance, small disjuncts} but never all three simultaneously.

    '
  transformation: '(1) Cluster the full dataset (both classes) with k-means to expose overlapping regions.
    (2) Filter clusters by imbalance ratio, retaining only those where minority fraction ≥ threshold.
    (3) Compute per-cluster density as minorityCount / (meanMinorityPairwiseDistance)^m, invert to sparsity,
    normalize to sampling weights summing to 1. (4) Apply local interpolation (SMOTE) within each retained
    cluster proportional to its sampling weight.

    '
  invariant_exploited: 'Density-inverse-proportional allocation: sparser minority clusters receive more
    synthetic samples, directly counteracting within-class skew; the cluster-filtering step exploits the
    geometric separation between majority-dominated (noisy/overlapping) and minority-dominated (safe)
    regions to avoid noise amplification.

    '
  cost_paid: 'O(k · N · d · iterations) for k-means convergence on N samples in d dimensions; additional
    O(k) density computations; sensitivity to hyperparameter k (too small misses minority clusters, too
    large fragments them below interpolation viability); knn must be reduced when cluster minority count
    < knn + 1.

    '
  preconditions:
  - The feature space admits meaningful Euclidean-distance-based clustering (not applicable to purely
    categorical or highly degenerate metrics)
  - Minority instances exhibit some cluster structure (not pure uniform noise) so that the imbalance-ratio
    filter retains informative clusters
  - The number of clusters k is chosen such that each retained cluster contains enough minority instances
    for local interpolation (≥ knn + 1)
  failure_modes:
  - If k is too small, minority-dominated clusters are merged with majority and excluded by the filter,
    yielding zero synthetic samples
  - If k is too large, clusters become too small for meaningful nearest-neighbor interpolation, forcing
    knn to 1 and degenerating to random duplication within tiny neighborhoods
  - In very high dimensions, distance concentration causes mean-pairwise-distance estimates to converge,
    making density and sparsity weights nearly uniform and negating the adaptive allocation
  - For multi-class problems, the binary imbalance-ratio filter does not directly generalize without pairwise
    or one-vs-rest decomposition
sources:
- id: ARXIV-1711.00837
  title: Improving imbalanced learning through a heuristic oversampling method based on k-means and SMOTE
  url: https://doi.org/10.1016/j.ins.2018.06.056
solves:
- P-improving-imbalanced-learning-through-a-heuristic-oversa
uses:
- density-proportional-synthetic-allocation
- cluster-filtered-safe-region-oversampling
breaks_obstacle:
- uniform-oversampling-amplifies-noise-and-leaves-sparse-subregions
depends_on: []
combines_with: []
provenance:
  memory_snapshot_sha: 8a3ca59867bf
  domain_engineer:
    role: eng-02
    exec_on: eng-06
    box: BoxB
    port: '19006'
    tok_s: 63.0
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
    exec_on: eng-12
    box: BoxD
  faithfulness_auditor:
    role: eng-18
    exec_on: eng-17
    box: BoxE
    score: 5
  blind_critic:
    role: eng-16
    exec_on: eng-17
    box: BoxE
    score: 5
---

## 0. One-Sentence Insight & The Trick

- **One-Sentence Insight:** Combining k-means clustering with SMOTE oversampling—clustering the entire dataset regardless of class label, filtering to minority-dominated clusters, and distributing synthetic samples proportionally to cluster sparsity—simultaneously resolves between-class imbalance, within-class imbalance, and noise generation, problems that no prior single oversampler addressed together [s:002][s:030].
- **The Trick:** Cluster the full input space (both classes together) with k-means, then select only clusters where at least 50 % of samples are minority, and allocate more synthetic samples to sparser minority clusters by computing a density-based sampling weight inversely proportional to minority density [s:031][s:035][s:037].
- **Counterfactual:** Without the clustering-and-filtering step, SMOTE would oversample uniformly across all minority instances, amplifying noise in overlapping regions and leaving sparse minority sub-regions (small disjuncts) still underrepresented [s:018][s:019].

## 1. What Was the Problem?

Class imbalance is pervasive in real-world datasets: fraud detection, rare medical diagnoses, and satellite image recognition all exhibit heavy skew where one class dominates [s:003]. Standard classifiers optimize overall accuracy, which is biased toward the majority class—a trivial all-majority predictor can score 99.9 % accuracy on a dataset with 0.1 % fraud while detecting zero fraud cases [s:004]. Misclassification costs are also asymmetric: missing a minority instance (e.g., a fraudulent transaction) typically costs far more than a false alarm on the majority side [s:005]. Additionally, the "small disjuncts problem" arises when minority-class rules cover only a handful of training examples, making rule induction error-prone; edge cases that individually appear negligible can collectively represent a substantial portion of the minority class [s:006]. Together, these issues mean that classifiers trained on imbalanced data systematically neglect the minority class unless the training distribution is corrected [s:002].

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)

Random oversampling merely duplicates minority instances, which encourages overfitting because classifiers build rules that appear to cover multiple observations but in fact cover many replicas of the same point [s:016]. SMOTE improves on this by interpolating new synthetic samples, yet it selects minority instances uniformly at random, so dense minority regions get inflated further while sparse regions remain sparse—within-class imbalance and small disjuncts are ignored [s:018]. SMOTE also amplifies noise: interpolating a noisy minority sample sitting among majority instances with its nearest minority neighbor produces new noisy points, because SMOTE does not distinguish overlapping class regions from safe areas [s:019]. Existing clustering-based extensions each address only one weakness: Cluster-SMOTE clusters only the minority class and does not tackle small disjuncts [s:022]; cluster-based oversampling uses random duplication and may overfit [s:024]; CURE-SMOTE removes outliers before SMOTE but ignores within-class imbalance [s:027]; Song et al. cluster both classes separately and are blind to overlapping borders [s:025]. No prior method simultaneously avoided noise generation and alleviated both between-class and within-class imbalance without excessive complexity [s:029].

## 3. What Solution Worked

K-means SMOTE proceeds in three steps: clustering, filtering, and oversampling [s:031]. First, the entire input space—both classes together—is partitioned into *k* clusters via k-means, which enables discovery of overlapping class regions [s:033][s:041]. Second, the filter step retains only clusters whose imbalance ratio (majority count + 1) / (minority count + 1) meets a threshold (default: at least 50 % minority), then assigns each selected cluster a sampling weight proportional to its sparsity, defined as the inverse of density = minorityCount / (averageMinorityDistance)^m [s:035][s:036][s:037]. Third, SMOTE is applied within each selected cluster, generating samplingWeight(f) × n synthetic samples per cluster, where n is the total number of samples needed to reach the target class ratio [s:039]. This design ensures that oversampling occurs only in minority-dominated (safe) clusters, avoiding noise amplification, while sparse clusters receive proportionally more samples, directly combating within-class imbalance and small disjuncts [s:030][s:034].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)

1. **Cluster the full dataset with k-means.** Both classes are clustered together so that overlapping regions are identified; clusters dominated by the majority class will be excluded in the next step [s:033][s:041].
2. **Filter clusters by imbalance ratio.** Compute each cluster's imbalance ratio as (majorityCount + 1) / (minorityCount + 1). Retain only clusters where at least 50 % of samples are minority (adjustable via the *irt* hyperparameter) [s:035].
3. **Compute density and sparsity per selected cluster.** For each filtered cluster *f*, compute the mean pairwise Euclidean distance among minority instances only, then density(f) = minorityCount(f) / averageMinorityDistance(f)^m, where m is the number of features [s:037].
4. **Derive sampling weights.** Invert density to get sparsity(f) = 1 / density(f). The sampling weight of cluster *f* is sparsity(f) divided by the sum of all selected clusters' sparsity factors, so all weights sum to one [s:037][s:038].
5. **Apply SMOTE within each cluster.** For cluster *f*, generate ⌊samplingWeight(f) × n⌋ synthetic samples by interpolating random minority pairs within that cluster, where n is the total number of new samples needed to achieve the target class balance [s:039].
6. **Return the augmented dataset.** All generated samples are appended to the original data; the classifier is then trained on the balanced, noise-filtered set [s:031][s:040].

## 5. Concrete Walkthrough / Core Equation

Consider a toy 2-D dataset with two features (m = 2) and two clusters after k-means. Cluster A has 4 minority and 6 majority samples; Cluster B has 2 minority and 1 majority sample. Both pass the 50 % minority filter (Cluster A: 4/10 = 40 %—fails; so only Cluster B passes at 2/3 ≈ 67 %). Suppose we need n = 6 total synthetic samples. [d:toy_check]

For Cluster B, assume the mean pairwise Euclidean distance among its 2 minority instances is 3.0. Then density(B) = 2 / 3.0² = 2 / 9. Sparsity(B) = 9 / 2 = 4.5. Since B is the only selected cluster, its sampling weight = 4.5 / 4.5 = 1.0, so all 6 samples go to Cluster B. [d:toy_check]

```python
# [d:toy_check]
import numpy as np

m = 2  # number of features
# Cluster B: 2 minority instances, mean pairwise distance = 3.0
minority_count_B = 2
avg_minority_dist_B = 3.0

# Density and sparsity for Cluster B
density_B = minority_count_B / (avg_minority_dist_B ** m)
sparsity_B = 1.0 / density_B

# Only one selected cluster, so sampling weight = 1.0
sampling_weight_B = sparsity_B / sparsity_B

# Total synthetic samples needed
n = 6
samples_for_B = int(np.floor(sampling_weight_B * n))

# Verify the algebraic identity: density = count / dist^m, sparsity = 1/density
assert np.isclose(density_B, 2.0 / 9.0), f"density_B = {density_B}"
assert np.isclose(sparsity_B, 4.5), f"sparsity_B = {sparsity_B}"
assert np.isclose(sampling_weight_B, 1.0), f"weight_B = {sampling_weight_B}"
assert samples_for_B == 6, f"samples_for_B = {samples_for_B}"
```

## 6. Verification & Where It Breaks

The authors validated k-means SMOTE on 71 datasets, reporting that it consistently improved classification results and outperformed other popular oversampling methods [s:002]. The method's key advantage—simultaneously handling between-class imbalance, within-class imbalance, and noise—stems from the clustering-filtering-sparsity-weighting pipeline, which no prior single technique achieved [s:029][s:030]. However, the method's effectiveness depends critically on the choice of *k* (the number of clusters): if *k* is too small, minority-dominated clusters may not be identified; if too large, clusters become too small for meaningful SMOTE interpolation [s:033]. The SMOTE hyperparameter *knn* must also be adjusted downward when a cluster contains fewer than knn + 1 minority samples [s:040]. For very large datasets where k-means convergence is slow, mini-batch k-means can substitute, but the core filtering and weighting logic remains unchanged [s:033]. The method is currently focused on binary classification; extension to multi-class problems requires additional considerations for evaluation and class-pair handling [s:013].
