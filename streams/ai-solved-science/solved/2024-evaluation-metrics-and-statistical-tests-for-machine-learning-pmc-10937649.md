---
schema_version: '2.1'
id: PMC-10937649
kind: solved_problem
title: Evaluation metrics and statistical tests for machine learning
year: 2024
streams:
- ai-solved-science
solved_by: AI+Human
epistemic_status: replicated
distillation_status: trusted
source_tier: A
license: cc-by
source_sha256: eb2458f2e8f79bfa7aaf088d2ab086e24d846057c68def913647716ea77d7138
one_sentence_insight: Most ML researchers misuse statistical tests when comparing models, so the authors
  map every task type to its correct metric, resampling strategy, and non-parametric test.
the_trick: Instead of inventing a new metric, the authors systematically connect each supervised ML task
  (binary/multi-class classification, regression, segmentation, detection, retrieval) to its proper evaluation
  metric and then prescribe the correct non-parametric test—Wilcoxon signed-rank for pairwise comparisons,
  Friedman's with Iman-Davenport correction for multi-model comparisons—paired with k-fold or repeated
  cross-validation to generate the required distribution of metric values.
counterfactual: Without this framework, researchers continue defaulting to the paired t-test on a single
  accuracy value, which is invalid when resampled test sets are used and strongly affected by outliers,
  leading to false claims of model superiority.
enabling_conditions:
- Cross-validation or repeated cross-validation must be used to generate multiple metric values per model,
  providing the paired observations that non-parametric tests require.
- Classification thresholds must be selected on training data only, never on the test set, to avoid unrealistically
  inflated performance estimates.
- The evaluation metric must be chosen to match the task type (confusion-matrix metrics for classification,
  error measures for regression, overlap metrics for segmentation, mAP for detection).
- For multi-model comparisons, the Iman-Davenport F-statistic variant of Friedman's test must be used
  rather than the original Friedman statistic, which standard libraries implement.
problem_structure:
  objects: Sets of ML models evaluated on shared datasets or cross-validation folds, each producing a
    vector of metric values (one per fold or dataset). Each model-task pair maps to a specific evaluation
    metric derived from a confusion matrix, error distribution, or spatial overlap measure.
  unknown: Whether observed differences in evaluation metrics between models are statistically significant,
    i.e., whether to reject the null hypothesis that all models perform equivalently on the given task.
  constraints: Metric values from resampled test folds are not fully independent. The paired t-test assumes
    normality and independence violated by cross-validation resampling. Multiple pairwise comparisons
    inflate type I error. The sign test is valid but has very weak power. Bonferroni correction is overly
    conservative.
  objective: Establish a correct, task-aware pipeline from problem type to evaluation metric to statistical
    test that controls type I error at a chosen significance level while maintaining adequate statistical
    power.
  regime: 'Finite-sample regime typical of ML experiments: J folds or datasets (often 5–20), K models
    (often 2–10), with metric values that may be skewed or outlier-prone, precluding parametric assumptions.'
  invariants: The confusion matrix entries (TP, FP, FN, TN) are invariant under permutation of correctly
    classified instances. The F1-score identity (harmonic mean of precision and recall equals 2TP/(2TP+FP+FN))
    holds algebraically regardless of dataset. The ranking of models on each fold is the fundamental quantity
    preserved across non-parametric tests.
failed_attempts:
- approach: Paired t-test applied to a single accuracy value from one test set
  operator_class: prior_heuristic
  failure_class: asymptotic_or_regime_breakdown
  why_it_failed: The paired t-test assumes normally distributed, independent observations, but when resampled
    test sets are used the values are not independent, and a single accuracy value from one test set is
    strongly affected by outliers, making the test invalid and producing unreliable conclusions about
    model superiority.
  span: s:037
- approach: Sign test for pairwise model comparison
  operator_class: prior_heuristic
  failure_class: asymptotic_or_regime_breakdown
  why_it_failed: While the sign test is statistically valid, it has very weak power for detecting significant
    differences between models, meaning real performance gaps are frequently missed (high type II error
    rate).
  span: s:038
- approach: Bonferroni correction for multiple pairwise comparisons across K models
  operator_class: prior_heuristic
  failure_class: asymptotic_or_regime_breakdown
  why_it_failed: Repeating pairwise Wilcoxon tests inflates the type I error rate, and while Bonferroni
    correction controls this, it is overly radical—dividing the significance level by the number of comparisons
    makes it excessively conservative, causing genuine differences to go undetected.
  span: s:040
- approach: Standard Friedman's test as implemented in scipy and R
  operator_class: prior_heuristic
  failure_class: asymptotic_or_regime_breakdown
  why_it_failed: Standard library implementations use the original Friedman statistic rather than the
    recommended Iman-Davenport F-statistic, which follows an F-distribution with proper degrees of freedom,
    making the standard implementations unreliable especially when the number of datasets or folds J is
    small.
  span: s:041
operator_interface:
  requires:
  - A labeled evaluation dataset partitionable into J resampled folds (k-fold or repeated CV)
  - A task-type classification (binary, multi-class, multi-label, regression, segmentation, detection,
    retrieval) to select the correct metric family
  - A decision threshold fixed on training data only (not test data) for any threshold-dependent metric
  produces:
  - A task-appropriate scalar evaluation metric computed per fold, yielding J paired values per model
  - A statistically valid p-value from the prescribed non-parametric test (Wilcoxon signed-rank for pairwise,
    Friedman/Iman-Davenport for K>2 models)
  - A controlled type-I error rate at significance level α with documented type-II error awareness
  conflicts_with:
  - When only a single test-set evaluation is available (no resampling), the paired t-test is invalid
    and the framework cannot generate the J paired values required for Wilcoxon or Friedman tests
  - When J is very small (e.g., J < 5), the Friedman test's Iman-Davenport F-statistic approximation to
    the F-distribution becomes unreliable
  - When resampled folds are not truly held out (data leakage between folds), the independence assumption
    underlying the non-parametric tests is violated
operator_card:
  operator_class: problem_reduction_or_unified_interface
  formal_reduction_or_ir: true
  target_problem_or_ir: Reduces the heterogeneous problem of ML model comparison (spanning classification,
    regression, segmentation, detection, retrieval) to a unified pipeline of (1) task-specific metric
    selection, (2) resampling to produce J paired values, and (3) prescribed non-parametric hypothesis
    testing
  abstract_form: 'Map a heterogeneous evaluation problem to a canonical triple (task-type → metric → statistical
    test), then apply a rank-based non-parametric test on resampled paired differences to decide whether
    observed performance gaps exceed chance.

    '
  before_state: 'A single scalar metric value computed from one test set for each of K models, with no
    principled way to determine whether differences are statistically significant; the default paired
    t-test is applied despite violated assumptions (non-normality, outlier sensitivity, invalidity under
    resampling).

    '
  obstacle: 'The structural mismatch between the granularity of different metrics (per-instance vs. per-fold
    vs. per-dataset) and the assumptions of common parametric tests, compounded by the absence of a decision
    procedure linking task type to the correct metric and the correct test, leading to inflated type-I
    error or undetected type-II error.

    '
  transformation: '(1) Classify the evaluation task into one of several canonical types; (2) select the
    corresponding metric from a task-specific menu (confusion-matrix metrics for classification, error/correlation
    for regression, overlap metrics for segmentation, mAP for detection); (3) fix any decision threshold
    on training data only; (4) resample the evaluation set into J folds to produce J paired metric values
    per model; (5) apply Wilcoxon signed-rank (K=2) or Friedman with Iman-Davenport correction (K>2) on
    the paired rank differences; (6) compare the resulting p-value to α.

    '
  invariant_exploited: 'The rank-order invariance of non-parametric signed-rank statistics: under the
    null hypothesis of no systematic difference, the ranks of paired differences are uniformly distributed
    regardless of the underlying metric''s distributional shape, making the test robust to outliers and
    non-normality that invalidate the t-test.

    '
  cost_paid: 'Computational cost of k-fold or repeated cross-validation (K models × J folds = K·J training
    runs); loss of statistical power relative to a perfectly specified parametric test when normality
    actually holds; acknowledged non-independence of resampled fold values; for K>2 models, the Iman-Davenport
    F-statistic requires manual implementation (not available in standard scipy/R defaults).

    '
  preconditions:
  - The evaluation dataset must be splittable into J ≥ 5 approximately independent folds
  - The same folds must be used for all K models being compared (paired design)
  - The metric must be well-defined and bounded (or at least rankable) on each fold
  - Any threshold-dependent metric must have its threshold selected exclusively on training data
  failure_modes:
  - When J is too small, rank-based tests lack power to detect real differences (type-II error inflation)
  - When folds are not truly independent (e.g., temporal leakage), the null distribution of the test statistic
    is misspecified
  - When the metric itself is ill-chosen for the task (e.g., accuracy under severe class imbalance), the
    test is valid but answers the wrong question
  - Bonferroni correction for post-hoc pairwise comparisons after a significant Friedman test is overly
    conservative, reducing power unnecessarily
sources:
- id: PMC-10937649
  title: Evaluation metrics and statistical tests for machine learning
  url: https://doi.org/10.1038/s41598-024-56706-x
solves:
- P-evaluation-metrics-and-statistical-tests-for-machine-lea
uses:
- geometric-mean-composition-of-independent-metrics
breaks_obstacle:
- single-axis-metric-blindness-to-class-imbalance
depends_on: []
combines_with:
- PMC-7863449
provenance:
  memory_snapshot_sha: bd2f5eefb579
  domain_engineer:
    role: eng-02
    exec_on: eng-15
    box: BoxD
    port: '19015'
    tok_s: 62.7
  clarity_editor:
    role: eng-08
    exec_on: eng-15
    box: BoxD
  operator_normalizer:
    role: eng-10
    exec_on: eng-10
    box: BoxC
  intake_triage:
    role: eng-11
    exec_on: eng-06
    box: BoxB
  faithfulness_auditor:
    role: eng-18
    exec_on: eng-18
    box: BoxE
    score: 5
  blind_critic:
    role: eng-16
    exec_on: eng-14
    box: BoxD
    score: 4
---

## 0. One-Sentence Insight & The Trick

- **One-Sentence Insight:** The paper demonstrates that misuse of well-known tests such as the paired t-test is common and the required assumptions of these tests are often ignored, and provides a rigorous task-specific framework mapping each evaluation metric to the correct statistical test and resampling strategy [s:005][s:037].
- **The Trick:** Rather than inventing a new metric, the authors systematically connect every common supervised ML task—binary, multi-class, and multi-label classification, regression, image segmentation, object detection, and information retrieval—to its proper evaluation metric and then prescribe the Wilcoxon signed-rank test for pairwise comparisons and Friedman's test for multi-model comparisons [s:002][s:039][s:041].
- **Counterfactual:** Without this framework, researchers continue defaulting to the paired t-test, which is strongly affected by outliers and not valid when resampled test sets are used, leading to unreliable conclusions about model superiority [s:037][s:005].

## 1. What Was the Problem?

The explosion of ML applications across medicine, engineering, finance, and natural sciences has brought in many researchers who might not have a good grasp of basic statistical concepts for evaluating model performance [s:003]. When new models are created, they must be compared to existing ones—both to discard poor methods and to confirm whether a model outperforms an educated professional, especially in medicine [s:004]. However, the misuse of well-known tests such as the paired t-test is common, and the required assumptions of these tests are often ignored [s:005]. The problem spans binary classification, multi-class classification, multi-label classification, regression, image segmentation, object detection, and information retrieval—each demanding different metrics and different statistical testing procedures [s:002][s:005]. Without clear guidance, researchers compute a single accuracy number and apply an inappropriate test, producing unreliable conclusions about whether one model truly outperforms another [s:031][s:037].

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)

The core bottleneck is not a lack of metrics but a lack of understanding about which metric to use for which task and which statistical test to apply afterward [s:005]. Many researchers compute a single value of accuracy from one test set and then apply a paired t-test, which is strongly affected by outliers and not valid when resampled test sets are used [s:037]. For metrics like Dice score, one obtains a value per predicted segmentation mask, but for accuracy or MSE, only a single value emerges from the entire test set—yet researchers often do not distinguish these cases when choosing a test [s:033]. When comparing multiple models, repeating pairwise Wilcoxon tests increases the risk of type I error, and Bonferroni correction is overly radical as a fix [s:040]. The sign test, while valid, has a very weak power for detecting significant differences [s:038]. The real bottleneck was the absence of a unified, task-aware decision flowchart connecting metrics, resampling strategies, and statistical tests into one coherent pipeline [s:033][s:034].

## 3. What Solution Worked

The authors provide a comprehensive, task-specific mapping from ML problem type to evaluation metric to statistical test [s:002][s:034]. For binary classification, they detail accuracy, sensitivity, specificity, precision, Youden's index, F1-score, Cohen's kappa, MCC, and AUC, explaining when each is appropriate and how threshold selection must be done on training data only [s:009][s:010][s:011]. For multi-class tasks, they introduce macro-averaging (equal weight per class) and micro-averaging (equal weight per instance) [s:016]. For segmentation, they present Dice score, IoU, surface Dice, ASD, Hausdorff distance, SVD, VOE, and SSIM [s:024][s:025][s:026]. For object detection, they define mAP with IoU-based matching [s:028][s:029]. Crucially, they prescribe the Wilcoxon signed-rank test for pairwise model comparisons and Friedman's test using the Iman-Davenport F-statistic for comparing K models across J datasets, with k-fold or repeated cross-validation to generate the required metric values [s:039][s:041][s:035].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)

1. **Define the task and select the metric.** Binary classification uses confusion-matrix-derived metrics (accuracy, sensitivity, specificity, precision, F1, MCC, AUC); regression uses correlation or error measures (MAE, MSE); segmentation uses Dice/IoU; object detection uses mAP [s:009][s:021][s:024][s:029].
2. **Choose the threshold on training data only.** Using the test set to optimize the threshold produces unrealistically good results, so the cut-point must come from training predictions [s:011].
3. **Generate multiple metric values via resampling.** Use k-fold cross-validation or repeated cross-validation so that each model is evaluated on J different test folds, producing J values of the metric per model [s:035][s:033].
4. **Apply the correct statistical test.** For two models, use the Wilcoxon signed-rank test on the paired differences, which is non-parametric and robust to outliers [s:039]. For K > 2 models, use Friedman's test with the Iman-Davenport F-statistic, which follows an F-distribution under the null hypothesis [s:041].
5. **Interpret the p-value against the significance level.** If p is less than the chosen level of significance, reject the null hypothesis of no difference; control type I error at that level and be aware of type II error risk [s:032].
6. **Validate with worked examples.** The authors demonstrate the full pipeline on chest X-ray classification (modified U-Net vs. InceptionV3, AUC values of 0.845 and 0.821) and PET tumor segmentation (Dice of 0.885, IoU of 0.794) [s:012][s:021].

## 5. Concrete Walkthrough / Core Equation

Let us verify the F1-score identity as the harmonic mean of precision and recall, a core formula from the paper [s:010]. Suppose a binary classifier produces TP = 80, FP = 20, FN = 10, TN = 190. Then precision = TP/(TP+FP) = 80/100, recall = TP/(TP+FN) = 80/90, and F1 = 2·precision·recall/(precision+recall). We verify this algebraically with sympy [d:toy_check].

```python
# [d:toy_check]
import sympy as sp

# Confusion matrix values from a toy binary classifier
TP, FP, FN, TN = 80, 20, 10, 190

# Compute precision and recall
precision = sp.Rational(TP, TP + FP)   # 80/100 = 4/5
recall    = sp.Rational(TP, TP + FN)   # 80/90  = 8/9

# F1 as harmonic mean of precision and recall
F1_harmonic = 2 * precision * recall / (precision + recall)

# F1 directly from confusion matrix: 2*TP / (2*TP + FP + FN)
F1_direct = sp.Rational(2 * TP, 2 * TP + FP + FN)

# Verify the identity
assert sp.simplify(F1_harmonic - F1_direct) == 0, "F1 identity failed"
assert F1_direct == sp.Rational(160, 190), f"Expected 160/190, got {F1_direct}"
print(f"Precision = {precision}, Recall = {recall}")
print(f"F1 (harmonic mean) = {F1_harmonic}")
print(f"F1 (direct formula) = {F1_direct}")
print("Identity verified: F1 = 2TP/(2TP+FP+FN) = harmonic mean of P and R")
```

The direct formula F1 = 2·TP / (2·TP + FP + FN) is algebraically identical to the harmonic mean of precision and recall, confirming the equivalence stated in the paper [s:010][d:toy_check].

## 6. Verification & Where It Breaks

The paper validates its framework through concrete medical imaging examples: a modified U-Net classifying 300 chest X-rays with a confusion matrix of TP = 261, FP = 107, FN = 39, TN = 193, yielding AUC values of 0.845 (U-Net) and 0.821 (InceptionV3) [s:006][s:012]. A four-class classification task on 560 X-rays achieves accuracy of 0.847, MCC of 0.616, and macro-average F1-score of 0.677 [s:014][s:015]. For PET tumor segmentation, the U-Net achieves Dice of 0.885, IoU of 0.794, and pixel accuracy of 0.997 [s:021]. However, the framework has known limitations: the paired t-test is invalid with resampled test sets and is strongly affected by outliers [s:037]; the sign test has a very weak power for detecting significant differences [s:038]; Bonferroni correction for multiple comparisons is overly radical [s:040]; and standard implementations of Friedman's test in scipy and R use the original Friedman statistic rather than the recommended Iman-Davenport F-statistic, making them unreliable for small J [s:041]. Additionally, resampling methods do not produce fully independent values for the evaluation metrics, which must be acknowledged when interpreting results [s:035].
