---
schema_version: '2.1'
id: W1966716734
kind: solved_problem
title: The Precision-Recall Plot Is More Informative than the ROC Plot When Evaluating Binary Classifiers
  on Imbalanced Datasets
year: 2015
streams:
- ai-solved-science
solved_by: AI+Human
epistemic_status: replicated
distillation_status: trusted
source_tier: A
license: cc-by
source_sha256: 0b9f59abdb29a5464fc644f75d562fdde6016b7a87d7e6db4459d4dcbff2aee3
one_sentence_insight: Precision-Recall curves are more informative than ROC curves for imbalanced binary
  classifiers because only precision shifts with class ratio, exposing poor performance that ROC hides.
the_trick: Replace the ROC axes (TPR vs. FPR) with precision (PPV) vs. recall (sensitivity), because precision
  incorporates the count of false positives relative to total predicted positives and therefore changes
  when the positive-to-negative ratio shifts, whereas TPR and FPR are computed independently within each
  class and remain invariant. This makes the PRC baseline move with prevalence, giving an immediate visual
  signal of how hard the imbalance makes the task.
counterfactual: Without switching to PRC, studies on strongly imbalanced datasets—such as genome-wide
  miRNA discovery with 819 positives against 11,060 negatives—would continue to report ROC curves that
  look "very good to excellent" even when actual precision drops to 0.33, systematically overestimating
  classifier quality.
enabling_conditions:
- Binary classification with a clear minority positive class
- Ability to compute precision (TP/(TP+FP)) which depends on both classes jointly
- Availability of a full ranking or score threshold to sweep for curve construction
- Known or estimable class prevalence to interpret the PRC random baseline
problem_structure:
  objects: Binary classifier outputs (scores or predictions), confusion matrix entries (TP, FP, FN, TN),
    and evaluation curves parameterized by decision threshold.
  unknown: The true performance quality of a binary classifier on an imbalanced dataset, as revealed by
    the appropriate evaluation metric.
  constraints: TPR = TP/P and FPR = FP/N are computed within-class and are therefore invariant to changes
    in class ratio; precision = TP/(TP+FP) mixes both classes and is sensitive to class ratio; the dataset
    has a fixed but potentially extreme positive-to-negative imbalance.
  objective: Identify an evaluation plot whose shape and baseline faithfully reflect classifier quality
    under varying degrees of class imbalance, avoiding overestimation of performance.
  regime: Finite-sample binary classification with arbitrary class imbalance ratios, typical of bioinformatics
    and life-science applications where negatives vastly outnumber positives.
  invariants: TPR and FPR are invariant to class-ratio changes; the PRC random-classifier baseline equals
    the positive prevalence and therefore moves with class distribution; AUC(ROC) is identical between
    balanced and imbalanced versions of the same classifier.
failed_attempts:
- approach: Receiver Operating Characteristic (ROC) plots with TPR vs. FPR axes
  operator_class: prior_heuristic
  failure_class: non_identifiability_or_confounding
  why_it_failed: ROC axes are computed from within-class rates (TPR = TP/P, FPR = FP/N) and are therefore
    mathematically invariant to class-ratio changes, so ROC curves and AUC scores remain identical whether
    the dataset is balanced or strongly imbalanced, masking poor precision on the minority class.
  span: s:019
- approach: Concentrated ROC (CROC) plots with exponential magnifier function f(x) = (1 − exp(−αx))/(1
    − exp(−α))
  operator_class: prior_heuristic
  failure_class: non_identifiability_or_confounding
  why_it_failed: CROC plots also remained unchanged between balanced and imbalanced datasets, and the
    optimal magnifier parameter α is usually unknown and difficult to decide, offering no improvement
    over standard ROC for imbalance detection.
  span: s:013
- approach: Cost curves (CC) requiring misclassification cost estimates
  operator_class: prior_heuristic
  failure_class: missing_observable
  why_it_failed: Cost curves require misclassification costs that are often unknown and difficult to estimate
    in practice, making them infeasible as a general-purpose replacement for ROC on imbalanced data.
  span: s:014
operator_interface:
  requires:
  - Binary classification task with known class prevalence (positive-to-negative ratio)
  - Confusion matrix components (TP, FP, FN, TN) or equivalent rate quantities computable at each threshold
  - Class distribution is imbalanced (prevalence significantly below 0.5) for the operator to provide
    diagnostic advantage
  produces:
  - A performance evaluation curve whose baseline shifts with class prevalence, making classifier quality
    visually interpretable relative to task difficulty
  - A scalar summary (AUC-PRC) that is sensitive to class imbalance, unlike prevalence-invariant alternatives
  conflicts_with:
  - When class distribution is balanced (prevalence ≈ 0.5), PRC and ROC convey equivalent information
    and the operator adds no diagnostic value
  - When a single scalar metric is required without curve inspection, AUC-PRC compresses the recall range
    and loses shape information
operator_card:
  operator_class: unclassified_novel
  proposed_operator_class: evaluation_metric_reparameterization
  abstract_form: 'Replace a pair of evaluation axes that are each computed within a single class (and
    therefore invariant to class-ratio changes) with a pair where at least one axis mixes counts across
    both classes, thereby making the evaluation surface sensitive to the underlying class distribution.

    '
  before_state: 'A binary classifier is evaluated using a metric whose axes are each normalized within
    one class independently (e.g., true-positive-rate = TP/P and false-positive-rate = FP/N), so the metric
    is invariant to the ratio of positive to negative instances.

    '
  obstacle: 'When the positive class is a small minority, a within-class-normalized metric remains visually
    unchanged under extreme imbalance, systematically overestimating practical classifier quality because
    the denominator of the false-positive axis (total negatives) is inflated.

    '
  transformation: 'Substitute one axis with a cross-class ratio (precision = TP/(TP+FP)) that pools counts
    from both predicted-positive populations, while retaining the within-class recall axis (TPR = TP/P).
    The resulting curve''s random-classifier baseline equals the prevalence, so the plot shifts with class
    distribution.

    '
  invariant_exploited: 'The algebraic identity that TPR and FPR are each functions of a single class''s
    counts (P or N) and are therefore invariant to the other class''s size, whereas precision depends
    on both TP and FP and is not invariant to class-ratio changes.

    '
  cost_paid: 'AUC-PRC is a single scalar that summarizes the full curve and cannot express performance
    variation across the recall range; no additional computational cost beyond computing precision at
    each threshold.

    '
  preconditions:
  - Binary classification with a well-defined positive (minority) class
  - Ability to compute TP, FP, FN, TN at each decision threshold
  - Class prevalence is known or estimable
  failure_modes:
  - When prevalence is near 0.5 (balanced), PRC and ROC are informationally equivalent and the operator
    provides no advantage
  - AUC-PRC compresses information at low recall ranges and cannot substitute for curve inspection when
    the operating point matters
  - Does not address the choice of classifier or threshold; only changes the evaluation lens
sources:
- id: W1966716734
  title: The Precision-Recall Plot Is More Informative than the ROC Plot When Evaluating Binary Classifiers
    on Imbalanced Datasets
  url: https://doi.org/10.1371/journal.pone.0118432
solves:
- P-the-precision-recall-plot-is-more-informative-than-the-r
uses:
- within-class-rate-invariance
- prevalence-dependent-baseline-calibration
breaks_obstacle:
- class-imbalance-blind-evaluation-metric
depends_on: []
combines_with:
- PMC-6941312
provenance:
  memory_snapshot_sha: 35233d92bb67
  domain_engineer:
    role: eng-02
    exec_on: eng-07
    box: BoxB
    port: '19007'
    tok_s: 64.34
  clarity_editor:
    role: eng-08
    exec_on: eng-03
    box: BoxA
  operator_normalizer:
    role: eng-10
    exec_on: eng-03
    box: BoxA
  intake_triage:
    role: eng-11
    exec_on: eng-17
    box: BoxE
  faithfulness_auditor:
    role: eng-18
    exec_on: eng-13
    box: BoxD
    score: 5
  blind_critic:
    role: eng-16
    exec_on: eng-16
    box: BoxE
    score: 5
---

## 0. One-Sentence Insight & The Trick

- **One-Sentence Insight:** The Precision-Recall Curve (PRC) plot is more informative than the ROC plot when evaluating binary classifiers on imbalanced datasets because only PRC changes with the ratio of positives and negatives, making it sensitive to class imbalance while ROC remains unchanged [s:019].
- **The Trick:** Replace the ROC plot's axes (TPR vs. FPR) with precision (PPV) vs. recall (sensitivity), because precision incorporates the number of true negatives and thus shifts with class distribution, whereas TPR and FPR are computed independently of class proportions [s:007].
- **Counterfactual:** Had the field continued relying solely on ROC plots, studies on strongly imbalanced bioinformatics datasets—such as genome-wide miRNA discovery with 819 positives against 11060 negatives—would have systematically overestimated classifier performance, as ROC curves appeared "very good to excellent" even when precision dropped to 0.33 on imbalanced data [s:012] [s:007].

## 1. What Was the Problem?

Binary classifiers are routinely evaluated with Receiver Operating Characteristic (ROC) plots, which display the true positive rate (TPR) against the false positive rate (FPR) [s:009]. Many bioinformatics studies develop classifiers for strongly imbalanced datasets where negatives significantly outnumber positives [s:001]. Class imbalance occurs across a wide range of scientific areas, including the life sciences, where unequal class distributions arise naturally [s:002]. Despite state-of-the-art solutions for building classifiers on imbalanced data, selecting a suitable performance evaluation method is often underestimated [s:002]. The core problem is that ROC plots can be misleading when applied to imbalanced datasets because they do not reflect the practical difficulty of correctly identifying the minority positive class [s:001]. A literature analysis of 58 research articles with full-text availability found that 66.7% used ROC as their evaluation method even when working with binary classifiers on imbalanced datasets, while only 6.0% used PRC [s:015].

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)

ROC plots are visually appealing and provide an overview of a classifier's performance across a wide range of specificities, but they fail to reveal performance differences under class imbalance [s:001]. The fundamental bottleneck is that ROC axes—TPR and FPR—are computed from within-class rates (TPR = TP/P, FPR = FP/N) and therefore remain unchanged when the ratio of positives to negatives shifts [s:019]. In a simulation comparing balanced and imbalanced datasets, ROC curves and their AUC scores were identical between the two conditions [s:012]. Concentrated ROC (CROC) plots, which transform FPR with an exponential function f(x) = (1 − exp(−αx))/(1 − exp(−α)) with α = 8, also remained unchanged between balanced and imbalanced datasets [s:013]. Cost curves (CC) require misclassification costs that are often unknown and difficult to estimate [s:014]. The literature analysis confirmed that ROC remained the dominant evaluation method even for imbalanced data, suggesting that the field lacked awareness that ROC could mislead [s:016].

## 3. What Solution Worked

The solution is to use Precision-Recall Curve (PRC) plots instead of ROC plots when evaluating classifiers on imbalanced datasets [s:019]. The PRC plot shows precision (PPV = TP/(TP+FP)) on the y-axis and sensitivity/recall (TPR = TP/P) on the x-axis [s:009]. Unlike ROC, the PRC baseline moves with class distribution: the random-classifier baseline sits at the prevalence ratio (positives / total), making the plot immediately sensitive to imbalance [s:007]. The authors demonstrated this through simulations, literature analysis, and a re-analysis of the MiRFinder study [s:012]. In the MiRFinder re-analysis on test set T2 (111 positives, 13444 negatives), ROC plots suggested all tools showed good performance, but PRC plots revealed that all classifiers had very poor performance, with AUC(PRC) scores as low as 0.024 for miPred and 0.106 for MiRFinder [s:017] [s:018]. The PRC plot allows for a quick and intuitive judgment of classifier performance by showing the tradeoff between precision and recall [s:018].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)

1. **Identify the mathematical root cause:** TPR and FPR are computed within each class independently, so they are invariant to class ratio changes; precision, however, depends on TP + FP and thus shifts with the number of negatives [s:007].
2. **Demonstrate invariance of ROC under imbalance:** In simulations with balanced and imbalanced datasets, ROC curves and AUC scores remained identical, while precision dropped from 0.6 (balanced) to 0.33 (imbalanced) for the same classifier [s:007] [s:012].
3. **Show PRC baseline sensitivity:** The PRC random baseline equals the positive class proportion, so it moves with class distribution, making performance visually interpretable relative to the difficulty of the task [s:007] [s:019].
4. **Validate through literature analysis:** A PubMed search of SVM-based genome-wide studies found 66.7% used ROC on imbalanced data while only 6.0% used PRC, confirming widespread underuse of the more informative measure [s:015].
5. **Confirm via re-analysis:** The MiRFinder study re-analysis on T2 (111 positives, 13444 negatives) showed ROC plots appeared to indicate good performance for all tools, but PRC plots revealed AUC(PRC) scores as low as 0.024, exposing very poor actual performance [s:017] [s:018].
6. **Establish practical recommendation:** PRC plots express the susceptibility of classifiers to imbalanced datasets with clear visual cues and are useful for estimating the difficulty of creating a good classifier [s:019].

## 5. Concrete Walkthrough / Core Equation

Consider a small fixed dataset with 10 positives and 90 negatives (imbalanced, prevalence = 0.1). A classifier achieves TP = 5, FP = 10, FN = 5, TN = 80 [d:toy_check]. We verify the core identity: precision = TP/(TP+FP) = 5/15 ≈ 0.333, while TPR = TP/P = 5/10 = 0.5. Now flip to a balanced dataset with 50 positives and 50 negatives, same TP rate but FP = 10: precision = 50/(50+10) ≈ 0.833 while TPR remains 0.5. This demonstrates that TPR is invariant to class ratio but precision is not [d:toy_check].

```python
# [d:toy_check]
import numpy as np

# Imbalanced: 10 positives, 90 negatives
TP, FP, FN, TN = 5, 10, 5, 80
P = TP + FN  # 10
N = FP + TN  # 90

precision_imbalanced = TP / (TP + FP)  # 5/15
tpr_imbalanced = TP / P               # 5/10

# Balanced: 50 positives, 50 negatives, same TP rate, same FP count
TP2, FP2, FN2, TN2 = 25, 10, 25, 40
P2 = TP2 + FN2  # 50
N2 = FP2 + TN2  # 50

precision_balanced = TP2 / (TP2 + FP2)  # 25/35
tpr_balanced = TP2 / P2                 # 25/50

# TPR is the same (0.5) in both cases
assert np.isclose(tpr_imbalanced, tpr_balanced), "TPR should be invariant"
# Precision differs: imbalanced is lower
assert precision_imbalanced < precision_balanced, "Precision should drop with imbalance"
# Verify exact values
assert np.isclose(precision_imbalanced, 5/15), "Precision imbalanced = 1/3"
assert np.isclose(precision_balanced, 25/35), "Precision balanced = 5/7"
```

## 6. Verification & Where It Breaks

The PRC advantage is verified through three independent lines of evidence: simulation, literature analysis, and re-analysis of published studies [s:012]. In the MiRFinder re-analysis, AUC(PRC) scores on T2 were 0.945 for MiRFinder, 0.976 for miPred, and 0.85 for RNAmicro on T1, but dropped dramatically to 0.106, 0.024, and 0.85 respectively on T2, revealing that ROC had masked very poor performance on the more imbalanced test set [s:017]. However, PRC has its own limitations: AUC(PRC) scores are summaries of whole curves and cannot express the change of performance over the range of recall values [s:018]. The CROC plot can be useful for comparing performance in the early retrieval area, but it has the same issues as ROC in terms of interpretation under imbalance, and optimized parameters for magnifier functions such as α are usually unknown and difficult to decide [s:013]. Cost curves require misclassification costs that are often unknown [s:014]. The paper concludes that only PRC changes with the ratio of positives and negatives, making it the uniquely appropriate choice for imbalanced evaluation [s:019].
