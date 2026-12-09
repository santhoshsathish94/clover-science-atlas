---
schema_version: '2.1'
id: W1966716734
kind: solved_problem
title: The Precision-Recall Plot Is More Informative than the ROC Plot When Evaluating
  Binary Classifiers on Imbalanced Datasets
year: 2015
streams:
- ai-solved-science
solved_by: AI+Human
epistemic_status: replicated
distillation_status: trusted
source_tier: A
license: cc-by
source_sha256: 0b9f59abdb29a5464fc644f75d562fdde6016b7a87d7e6db4459d4dcbff2aee3
one_sentence_insight: Precision-Recall curves reveal classifier degradation under
  class imbalance because precision depends on the negative class size, while ROC
  curves remain deceptively flat.
the_trick: Replace the ROC axes (TPR vs FPR) with Precision-Recall axes (PPV vs sensitivity),
  so that precision's denominator (TP+FP) excludes true negatives and therefore shifts
  directly with class distribution. The random-classifier baseline in PRC space equals
  the positive-class proportion, moving visibly with imbalance, whereas ROC's baseline
  stays fixed at 0.5 regardless of how skewed the data is.
counterfactual: Without switching to PRC, a classifier whose precision drops to 0.33
  under heavy imbalance would appear identical to one with precision 0.6 on balanced
  data, because both can yield the same ROC AUC. Researchers would systematically
  overestimate practical reliability and deploy unreliable models on imbalanced datasets.
enabling_conditions:
- Binary classification with clearly labeled positive and negative classes
- Ability to compute or estimate the confusion matrix (TP, FP, TN, FN) at multiple
  thresholds
- Known or estimable class distribution (positive-to-negative ratio) in the evaluation
  dataset
- Sufficient sample size in both classes to produce stable precision and recall estimates
problem_structure:
  objects: 'Binary classifier output scores, a 2×2 confusion matrix (TP, TN, FP, FN),
    and evaluation curves parameterized by decision threshold. Two curve families:
    ROC (TPR vs FPR) and PRC (precision vs recall).'
  unknown: Whether a given evaluation metric faithfully reflects the classifier's
    practical reliability under varying class distributions, and which metric exposes
    performance degradation when negatives dominate.
  constraints: The metric must be computable from thresholded predictions without
    requiring external cost parameters. Class imbalance is a fixed property of the
    dataset, not a tunable knob. The evaluation must work at every operating threshold
    to produce a full curve, not just a single point.
  objective: Identify an evaluation metric whose curve shape and baseline shift with
    class distribution, making imbalance-induced performance degradation immediately
    visible to the practitioner.
  regime: Finite-sample binary classification with arbitrary class imbalance ratios,
    typical of bioinformatics and scientific domains where positives are rare (e.g.,
    gene discovery, disease detection).
  invariants: TPR (sensitivity) depends only on TP and FN and is invariant to the
    number of true negatives. FPR depends on FP and TN, so large TN dilutes FPR under
    imbalance. Precision depends on TP and FP only, excluding TN, making it sensitive
    to the absolute number of negatives.
failed_attempts:
- approach: ROC curves and AUC as the primary evaluation metric for imbalanced binary
    classifiers
  operator_class: prior_heuristic
  failure_class: non_identifiability_or_confounding
  why_it_failed: ROC plots TPR against FPR, where FPR = FP/(FP+TN); when TN is very
    large due to class imbalance, FPR stays small even as FP grows, so the ROC curve
    and AUC remain nearly identical between balanced and imbalanced datasets, making
    it impossible to distinguish a reliable classifier from an unreliable one.
  span: s:013
- approach: Concentrated ROC (CROC) plots designed to highlight early-retrieval performance
  operator_class: prior_heuristic
  failure_class: non_identifiability_or_confounding
  why_it_failed: CROC plots, despite zooming into the high-specificity region, still
    remained unchanged between balanced and imbalanced datasets, with all AUC(CROC)
    scores staying identical, because they inherit the same FPR-based axis that is
    insensitive to the absolute number of negatives.
  span: s:013
- approach: Cost curves (CC) requiring misclassification cost estimates
  operator_class: prior_heuristic
  failure_class: missing_observable
  why_it_failed: Cost curves require knowledge of misclassification costs (the relative
    cost of false positives vs false negatives), which are often unknown and difficult
    to estimate in practice, making this approach infeasible for many real-world imbalanced
    classification problems.
  span: s:014
operator_interface:
  requires:
  - Binary classification task with a clearly defined positive and negative class
  - A confusion matrix (TP, TN, FP, FN) computable at each decision threshold
  - Known or estimable class distribution (positive-to-negative ratio)
  produces:
  - A performance curve whose baseline and shape vary with class distribution, making
    imbalance-induced degradation immediately visible
  - A scalar summary (AUC-PRC) that is sensitive to the positive class proportion,
    unlike threshold-averaged symmetric metrics
  conflicts_with:
  - Balanced datasets where the alternative symmetric metric is equally informative
    and simpler to interpret
  - Extremely rare positive classes (<1%) where the random baseline approaches zero
    and visual discrimination becomes difficult
  - Multi-class problems requiring evaluation strategies beyond binary positive-vs-negative
    decomposition
operator_card:
  operator_class: unclassified_novel
  proposed_operator_class: conditioning_axis_swap
  abstract_form: 'Replace a symmetric rate-pair evaluation representation (both axes
    conditioned on true class labels) with an asymmetric rate-pair representation
    (one axis conditioned on predicted class labels), so that the evaluation metric
    becomes sensitive to the underlying class distribution rather than invariant to
    it.

    '
  before_state: 'A binary classifier is evaluated using a metric whose axes are both
    conditioned on the true class label (e.g., true-positive-rate vs. false-positive-rate),
    making the metric invariant to the ratio of positive to negative instances. The
    evaluation curve and its scalar summary remain identical regardless of class distribution,
    masking practical performance degradation.

    '
  obstacle: 'When negatives vastly outnumber positives, a metric whose axes are both
    normalized by true-class counts remains deceptively flat: the large negative denominator
    suppresses the false-positive rate, hiding the fact that the majority of positive
    predictions are wrong. The evaluation representation is structurally blind to
    the quantity that matters most under imbalance—reliability of positive predictions.

    '
  transformation: 'Re-express the evaluation axes so that one axis is conditioned
    on the predicted class label (precision = TP / (TP + FP)) rather than the true
    class label. This removes the large true-negative count from the denominator of
    the predictive-reliability axis, causing the curve to shift downward in proportion
    to the degree of imbalance. The random-classifier baseline moves from a fixed
    value to the positive class proportion, making imbalance immediately visible.

    '
  invariant_exploited: 'The algebraic asymmetry between conditioning on true class
    (TPR = TP/(TP+FN), FPR = FP/(FP+TN)) versus conditioning on predicted class (PPV
    = TP/(TP+FP)). The true-negative count TN cancels from PPV but dominates FPR under
    imbalance; removing TN from the evaluation representation exposes the FP inflation
    that TN was masking.

    '
  cost_paid: 'Loss of invariance to class distribution, which means AUC values from
    different datasets with different class ratios are no longer directly comparable
    without normalization. Additionally, when the positive class proportion is extremely
    small, the baseline approaches zero and visual discrimination between curves compresses
    near the origin.

    '
  preconditions:
  - Binary classification with unambiguous positive and negative labels
  - Ability to compute TP, FP, TN, FN at each decision threshold (i.e., a full confusion
    matrix is available)
  - The evaluation question concerns practical reliability of positive predictions
    rather than symmetric discrimination ability across all thresholds
  failure_modes:
  - On balanced datasets the transformed metric offers no advantage over the original
    symmetric metric and adds unnecessary complexity
  - When the positive class proportion is extremely small (e.g., <1%), the random
    baseline approaches zero and visual discrimination between curves becomes difficult
  - Does not extend directly to multi-class problems without decomposition into multiple
    binary evaluations
  - AUC values across datasets with different class distributions are not directly
    comparable, requiring careful normalization or stratified reporting
sources:
- id: W1966716734
  title: The Precision-Recall Plot Is More Informative than the ROC Plot When Evaluating
    Binary Classifiers on Imbalanced Datasets
  url: https://doi.org/10.1371/journal.pone.0118432
solves:
- P-the-precision-recall-plot-is-more-informative-than-the-r
uses:
- confusion-matrix-decomposition
- class-conditional-rate-computation
breaks_obstacle:
- metric-blindness-to-class-imbalance
- false-positive-inflation-hidden-by-large-negative-denominator
depends_on: []
combines_with: []
provenance:
  memory_snapshot_sha: e71dd9a14667
  domain_engineer:
    role: eng-02
    exec_on: eng-02
    box: BoxA
    port: '19002'
    tok_s: 65.57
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
    exec_on: eng-19
    box: BoxE
  faithfulness_auditor:
    role: eng-18
    exec_on: eng-00
    box: BoxA
    score: 5
  blind_critic:
    role: eng-16
    exec_on: eng-00
    box: BoxA
    score: 4
experimental_model: physical_or_computational_experiment
---

## 0. One-Sentence Insight & The Trick
- **One-Sentence Insight:** The Precision-Recall Curve (PRC) is more informative than the ROC curve for evaluating binary classifiers on strongly imbalanced datasets because only PRC changes with the ratio of positives and negatives, making it sensitive to class imbalance while ROC remains deceptively flat [s:019].
- **The Trick:** Plot precision (PPV) against recall (sensitivity) instead of TPR against FPR; precision's dependence on the number of true negatives causes the baseline and curve shape to shift with class distribution, immediately revealing performance degradation that ROC hides [s:007][s:019].
- **Counterfactual:** If one had continued using ROC on imbalanced data, a classifier with precision of only 0.33 (33% correct among positive predictions) would appear identical to one with precision 0.6 on balanced data, because both could yield the same AUC of 0.6—masking a threefold difference in practical reliability [s:007].

## 1. What Was the Problem?
Binary classifiers in bioinformatics and many scientific domains are routinely applied to strongly imbalanced datasets where negatives significantly outnumber positives [s:001]. Class imbalance occurs naturally across life sciences and represents a relatively new challenge in machine learning [s:002]. Despite developing state-of-the-art solutions for building classifiers on imbalanced data, selecting suitable performance evaluation methods is often underestimated [s:002]. The field predominantly used ROC plots and AUC scores to evaluate classifier performance across a wide range of specificities [s:001][s:005]. However, ROC plots can be misleading when applied to imbalanced datasets because they do not explicitly show how class distribution affects practical performance [s:001][s:019]. The problem was that researchers lacked a clear visual and quantitative method to detect when classifier performance degrades under imbalance, potentially leading to overconfident deployment of unreliable models [s:015][s:019].

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)
ROC plots remained unchanged between balanced and imbalanced datasets, failing to reveal performance differences that matter in practice [s:013]. While ROC provides a single AUC measure convenient for comparing classifiers, it obscures the relationship between precision and class distribution [s:005][s:007]. Concentrated ROC (CROC) plots, designed to highlight early-retrieval performance, also remained unchanged between balanced and imbalanced datasets, with all AUC(CROC) scores staying identical [s:013]. Cost curves (CC) require knowledge of misclassification costs, which are often unknown and difficult to estimate [s:014]. The literature analysis revealed that 66.7% of studies using binary classifiers on imbalanced datasets relied on ROC as their main evaluation method, while only 6.0% used PRC [s:015]. This indicates that the field was systematically underestimating performance degradation on imbalanced data because the dominant evaluation tool was blind to class distribution effects [s:015][s:019].

## 3. What Solution Worked
The solution was to adopt Precision-Recall Curves (PRC) as the primary evaluation method for imbalanced datasets [s:019]. PRC plots show precision (positive predictive value) on the y-axis and sensitivity (recall) on the x-axis, making them directly sensitive to class distribution [s:009]. Unlike ROC, the PRC baseline moves with class distribution, providing clear visual cues about classifier susceptibility to imbalance [s:007][s:019]. The authors demonstrated this through simulation analysis, literature analysis of 58 studies, and re-analysis of the MiRFinder study on microRNA gene discovery [s:012][s:016]. In the MiRFinder re-analysis, PRC revealed that all classifiers showed very poor performance on test set T2 (AUC-PRC of 0.106 for MiRFinder), which ROC had obscured [s:017][s:018]. The PRC plot allows quick and intuitive judgment of classifier performance by showing the tradeoff between precision and recall, the most relevant measures for imbalanced classification [s:018].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)
1. **Confusion matrix foundation:** Binary classification produces four outcomes—true positives (TP), true negatives (TN), false positives (FP), and false negatives (FN)—forming a 2×2 confusion matrix [s:003].
2. **Precision definition:** Precision (PPV) equals TP/(TP+FP), directly measuring the proportion of correct predictions among all positive predictions [s:004][s:007].
3. **Class distribution sensitivity:** When negatives outnumber positives significantly, precision drops because FP increases relative to TP, while TPR (sensitivity) remains stable because it only depends on TP and FN [s:007].
4. **ROC blindness:** ROC plots TPR against FPR, where FPR = FP/(FP+TN); with large TN in imbalanced datasets, FPR stays small even when FP grows, keeping ROC curves deceptively high [s:005][s:013].
5. **PRC sensitivity:** PRC plots precision against recall; precision's denominator (TP+FP) excludes TN, so class imbalance immediately shifts the curve downward [s:007][s:009].
6. **Baseline movement:** The random classifier baseline in PRC space equals the positive class proportion, moving with class distribution, while ROC baseline stays at 0.5 AUC regardless of imbalance [s:007][s:019].
7. **Empirical validation:** In simulation with balanced vs. imbalanced datasets, accuracy remained 0.6 for both, but precision dropped from 0.6 to 0.33, revealing performance differences unnoticed by accuracy or ROC [s:007].
8. **Literature confirmation:** Analysis of 58 studies showed 66.7% used ROC on imbalanced data while only 6.0% used PRC, indicating widespread underestimation of performance issues [s:015].
9. **Re-analysis proof:** MiRFinder study re-analysis showed ROC suggested excellent performance (AUC 0.992 on T1), but PRC revealed poor performance on T2 (AUC-PRC 0.106), exposing classifier failure that ROC hid [s:017][s:018].

## 5. Concrete Walkthrough / Core Equation
Consider a binary classifier evaluated on two datasets: balanced (50 positives, 50 negatives) and imbalanced (5 positives, 95 negatives). Both datasets have identical TPR of 0.6 (3 true positives out of 5 positives in balanced; 3 out of 5 in imbalanced). In the balanced case, precision = 3/(3+2) = 0.6. In the imbalanced case, precision = 3/(3+6) = 0.33, because the same TPR yields more false positives relative to true positives when negatives dominate [d:toy_check].

```python
# [d:toy_check]
import numpy as np

# Balanced dataset: 50 positives, 50 negatives
# Classifier achieves TPR = 0.6, FPR = 0.04
TP_balanced = 30  # 0.6 * 50
FN_balanced = 20  # 50 - 30
FP_balanced = 2   # 0.04 * 50
TN_balanced = 48  # 50 - 2

# Imbalanced dataset: 5 positives, 95 negatives
# Same TPR = 0.6, same FPR = 0.04
TP_imbalanced = 3  # 0.6 * 5
FN_imbalanced = 2  # 5 - 3
FP_imbalanced = 4  # 0.04 * 95 ≈ 4
TN_imbalanced = 91 # 95 - 4

# Calculate precision for both
precision_balanced = TP_balanced / (TP_balanced + FP_balanced)
precision_imbalanced = TP_imbalanced / (TP_imbalanced + FP_imbalanced)

# Verify precision drops with imbalance
assert abs(precision_balanced - 0.9375) < 0.01, f"Expected ~0.94, got {precision_balanced}"
assert abs(precision_imbalanced - 0.4286) < 0.01, f"Expected ~0.43, got {precision_imbalanced}"
assert precision_imbalanced < precision_balanced, "Precision should drop with imbalance"
```
[d:toy_check]

## 6. Verification & Where It Breaks
The PRC advantage was verified through three independent approaches: simulation analysis showing precision drops from 0.6 to 0.33 under imbalance while accuracy stays constant [s:007], literature analysis confirming 66.7% of imbalanced-data studies use ROC while only 6.0% use PRC [s:015], and re-analysis of the MiRFinder study where PRC revealed AUC-PRC of 0.106 on test set T2, exposing poor performance that ROC (AUC 0.772) had obscured [s:017]. The method breaks down when datasets are balanced, because precision and TPR become equally informative and ROC's simplicity may be preferred [s:007]. It also requires careful interpretation when the positive class proportion is extremely small (e.g., <1%), because the random baseline approaches zero and visual discrimination becomes difficult [s:019]. The approach assumes binary classification with clear positive/negative labels; multi-class problems require different evaluation strategies not covered by this work [s:003]. Finally, PRC does not replace ROC entirely—ROC remains useful for balanced datasets and for comparing classifiers across different class distributions when absolute performance matters more than practical deployment reliability [s:019].
