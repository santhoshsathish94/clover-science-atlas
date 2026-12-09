---
schema_version: '2.1'
id: PMC-6941312
kind: solved_problem
title: The advantages of the Matthews correlation coefficient (MCC) over F1 score
  and accuracy in binary classification evaluation
year: 2020
streams:
- ai-solved-science
solved_by: AI+Human
epistemic_status: replicated
distillation_status: trusted
source_tier: A
license: cc-by
source_sha256: c77af14f1513211837da38339da0e2c592c81b21c05c510c6bde7778586cbcaf
one_sentence_insight: MCC scores a binary classifier only when all four confusion-matrix
  cells are handled proportionally, immune to the inflated results accuracy and F1
  produce on imbalanced data.
the_trick: MCC is the Pearson product-moment correlation coefficient computed between
  actual and predicted class labels, so it consumes all four confusion-matrix entries—TP,
  TN, FP, FN—simultaneously rather than ignoring true negatives (as F1 does) or being
  dominated by the majority class (as accuracy does). This correlation formulation
  naturally penalizes classifiers that succeed on one class while failing on the other,
  producing a score near zero for coin-tossing behavior and a high score only when
  both classes are correctly classified in proportion to their sizes.
counterfactual: Without MCC's four-cell correlation structure, a classifier on a 91%
  positive dataset that predicts every sample positive still scores accuracy = 0.91
  and looks excellent, while MCC correctly returns 0, exposing the classifier as no
  better than random guessing.
enabling_conditions:
- All four confusion-matrix entries (TP, TN, FP, FN) are available and meaningful
  for the evaluation task.
- The metric must be symmetric under class-label swapping to avoid arbitrary positive/negative
  assignment bias.
- Degenerate cases where a row or column of the confusion matrix is zero must be handled
  via an epsilon-limit convention.
problem_structure:
  objects: A 2×2 confusion matrix M with entries TP, FN, TN, FP derived from binary
    classifier predictions on a dataset of n samples, where n⁺ = TP + FN and n⁻ =
    TN + FP.
  unknown: A single scalar evaluation score that truthfully reflects classifier quality
    across both classes, independent of class-imbalance ratio.
  constraints: The score must use all four confusion-matrix entries symmetrically;
    it must return zero for a coin-tossing or trivial-majority classifier; it must
    be bounded in [−1, +1]; it must be invariant under swapping of positive and negative
    labels.
  objective: Identify a confusion-matrix-based scalar metric that produces a high
    score only when the classifier correctly handles both classes proportionally,
    and that does not inflate on imbalanced datasets.
  regime: Binary classification evaluation with arbitrary class imbalance, applicable
    to finite-sample settings including highly skewed distributions common in medical
    and biological datasets.
  invariants: The sum TP + FN + TN + FP equals the total sample count n; the Pearson
    correlation structure guarantees MCC = 0 for random predictions regardless of
    class distribution; MCC is invariant under simultaneous row-column permutation
    of the confusion matrix.
failed_attempts:
- approach: Accuracy (ratio of correctly classified samples to total samples)
  operator_class: prior_heuristic
  failure_class: non_identifiability_or_confounding
  why_it_failed: On an unbalanced dataset a trivial majority classifier that labels
    every sample as the largest class achieves accuracy ≈ 1, giving a completely unreliable
    estimate of classifier quality because accuracy is dominated by the majority class
    and cannot distinguish genuine skill from class-frequency exploitation.
  span: s:026
- approach: F1 score (harmonic mean of precision and recall)
  operator_class: prior_heuristic
  failure_class: non_identifiability_or_confounding
  why_it_failed: F1 is entirely independent of true negatives, so a classifier that
    correctly identifies every positive but misclassifies every negative can still
    score well, and it is not symmetric under class swapping—renaming positive to
    negative changes the score, making it an unreliable and asymmetric evaluation
    measure.
  span: s:013
- approach: Cohen's kappa statistic
  operator_class: prior_heuristic
  failure_class: ill_conditioning
  why_it_failed: Cohen's kappa suffers from high sensitivity to marginal-total distributions,
    meaning its value fluctuates unpredictably with changes in class prevalence even
    when classifier behavior remains constant, making it an unstable evaluation metric.
  span: s:014
- approach: Confusion entropy, K measure, and informedness/markedness
  operator_class: prior_heuristic
  failure_class: expressiveness_bottleneck
  why_it_failed: These newer alternative proposals have not achieved enough diffusion
    to become standard evaluation measures, leaving researchers without a widely adopted
    replacement for accuracy and F1 despite the known flaws of those metrics.
  span: s:015
operator_interface:
  requires:
  - A binary classification outcome represented as a 2×2 contingency matrix (TP, TN,
    FP, FN) with all four cells populated or handled via ε-limit
  - Both classes must be identifiable and labeled (no ordinal or multi-class extension
    without decomposition)
  produces:
  - A single scalar in [−1, +1] that is zero if and only if the classifier is no better
    than random, positive only when both classes are correctly classified proportionally,
    and negative when the classifier systematically inverts one class
  - Symmetry under class-label swap (MCC is invariant to renaming positive ↔ negative)
  conflicts_with:
  - When one entire row or column of the contingency matrix is zero, MCC is undefined
    without ε-regularization and may exhibit large fluctuations under extreme class
    imbalance
  - When a single scalar summary is insufficient and the evaluation requires threshold-independent
    curves (PR AUC, ROC AUC), MCC alone is inadequate
operator_card:
  operator_class: problem_reduction_or_unified_interface
  abstract_form: 'Replace two asymmetric, information-losing scalar evaluation functions
    (one dominated by majority-class frequency, one blind to true negatives) with
    a single symmetric correlation coefficient computed over all four cells of a 2×2
    contingency matrix, unifying accuracy and precision-recall evaluation into one
    balanced measure.

    '
  before_state: 'A binary classification system evaluated by two popular scalar metrics:
    one that collapses the contingency matrix into a diagonal-sum ratio (dominated
    by the majority class) and one that is a harmonic mean of two ratios that entirely
    ignore one diagonal cell (true negatives) and are asymmetric under class relabeling.

    '
  obstacle: 'Both existing scalar evaluation functions produce inflated scores on
    imbalanced data because they either weight by marginal class frequency or discard
    one quadrant of the contingency matrix, making it impossible to distinguish a
    genuinely balanced classifier from a trivial majority-class predictor.

    '
  transformation: 'Compute the Pearson product-moment correlation coefficient between
    the binary actual-label vector and the binary predicted-label vector, which algebraically
    equals (TP·TN − FP·FN) / √[(TP+FP)(TP+FN)(TN+FP)(TN+FN)], thereby incorporating
    all four contingency-matrix cells symmetrically.

    '
  invariant_exploited: 'The Pearson correlation between two binary (0/1) random variables
    is algebraically identical to the Matthews φ-coefficient of the 2×2 contingency
    table, exploiting the identity that correlation of indicator variables equals
    the normalized cross-product difference of joint frequencies.

    '
  cost_paid: 'The formula requires all four contingency cells to be nonzero (or ε-regularized);
    under extreme class imbalance the denominator can approach zero, producing high-variance
    estimates that may need Bayesian or mathematical corrections.

    '
  preconditions:
  - Classification outcomes are binary (two classes) and representable as a 2×2 contingency
    matrix
  - Both class labels are fixed and meaningful (the metric is symmetric under swap,
    but both classes must exist in the ground truth)
  failure_modes:
  - When one row or column of the contingency matrix is identically zero, the denominator
    vanishes and MCC is undefined without ε-limiting
  - Under extreme class imbalance (e.g., 999:1 ratio), MCC can exhibit large stochastic
    fluctuations even for a well-performing classifier
  - MCC is a single-threshold scalar; it cannot replace threshold-independent evaluation
    curves when the full operating characteristic is needed
sources:
- id: PMC-6941312
  title: The advantages of the Matthews correlation coefficient (MCC) over F1 score
    and accuracy in binary classification evaluation
  url: https://doi.org/10.1186/s12864-019-6413-7
solves:
- P-the-advantages-of-the-matthews-correlation-coefficient-m
uses:
- confusion-matrix-quadruple-extraction
- pearson-correlation-between-binary-labels
breaks_obstacle:
- majority-class-inflation-of-scalar-metrics
- true-negative-blindness-of-harmonic-mean-metrics
- class-swap-asymmetry-of-precision-recall-metrics
depends_on: []
combines_with: []
provenance:
  domain_engineer:
    role: eng-02
    exec_on: eng-02
    box: BoxA
    port: '19002'
    tok_s: 59.54
  clarity_editor:
    role: eng-08
    exec_on: eng-09
    box: BoxC
  operator_normalizer:
    role: eng-10
    exec_on: eng-09
    box: BoxC
  intake_triage:
    role: eng-11
    exec_on: eng-15
    box: BoxD
  faithfulness_auditor:
    role: eng-18
    exec_on: eng-18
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
- **One-Sentence Insight:** The Matthews correlation coefficient (MCC) produces a high score only when a classifier performs well across all four confusion matrix categories—true positives, false negatives, true negatives, and false positives—proportionally to both class sizes, making it immune to the inflated results that accuracy and F1 score produce on imbalanced datasets [s:002].
- **The Trick:** MCC is the contingency-matrix formulation of the Pearson product-moment correlation coefficient between actual and predicted labels, so it uses all four confusion matrix entries simultaneously rather than ignoring true negatives (as F1 does) or being dominated by the majority class (as accuracy does) [s:027].
- **Counterfactual:** Without MCC, a classifier on a 91 % positive dataset that predicts every sample positive still scores accuracy ≈ 1, looking excellent, while MCC correctly returns 0, exposing the classifier as no better than a coin toss [s:026][s:030].

## 1. What Was the Problem?
Binary classification is pervasive in machine learning and computational biology—clinical cancer prediction, gene-expression survival analysis, metagenomic phenotype discrimination, and many other domains rely on it [s:004][s:005]. A crucial issue is how to evaluate classifier performance from the resulting confusion matrix [s:006]. Accuracy (the ratio of correctly classified samples to total samples) and F1 score (the harmonic mean of precision and recall) are the two most popular metrics, yet both can dangerously show overoptimistic inflated results, especially on imbalanced datasets where one class vastly outnumbers the other [s:001]. No widespread consensus has been reached on a unified preferred measure, leaving researchers to draw potentially misleading conclusions about their classifiers [s:001][s:006].

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)
Accuracy fails because on an unbalanced dataset a trivial majority classifier—one that simply labels every sample as the largest class—achieves accuracy ≈ 1, giving a completely unreliable estimate of classifier quality [s:026]. Several real-world classifiers are biased toward the largest class, so this is not merely a theoretical edge case [s:026]. F1 score has two distinct flaws: it is entirely independent of true negatives (TN), so a classifier that correctly identifies every positive but misclassifies every negative can still score well, and it is not symmetric under class swapping—renaming positive to negative changes the score [s:013][s:031]. Hand and Peter have argued that alternative measures should replace F1 due to these major conceptual flaws [s:013]. Alternative metrics like Cohen's kappa suffer from high sensitivity to marginal-total distributions, and newer proposals (confusion entropy, K measure, informedness/markedness) have not achieved enough diffusion to become standard [s:014][s:015][s:016].

## 3. What Solution Worked
The Matthews correlation coefficient, originally developed by Matthews in 1975 for comparing chemical structures and re-proposed by Baldi and colleagues in 2000 for machine learning, solves the problem by computing the Pearson correlation coefficient between actual and predicted class labels using all four confusion matrix entries [s:009][s:027]. MCC ranges from −1 (perfect misclassification) to +1 (perfect classification), with 0 as the expected value for a coin-tossing classifier [s:028]. It generates a high score only when the predictor correctly classifies the majority of both positive and negative instances [s:028]. The FDA already employed MCC as the main evaluation measure in the MicroArray / Sequencing Quality Control projects, demonstrating its real-world effectiveness [s:009]. The paper demonstrates through six synthetic use cases and a real genomics scenario that MCC produces a more informative and truthful score than accuracy or F1 [s:003].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)
1. **Define the confusion matrix.** Every sample falls into exactly one of four cells: TP, FN, TN, FP, with TP + FN = n⁺ and TN + FP = n⁻ [s:021][s:022].
2. **Compute accuracy** as (TP + TN) / n, which is dominated by the majority class on imbalanced data [s:025][s:026].
3. **Compute F1** as 2TP / (2TP + FP + FN), which ignores TN entirely and is asymmetric under class swap [s:030][s:031].
4. **Compute MCC** as the Pearson correlation between actual and predicted labels using all four cells: MCC = (TP·TN − FP·FN) / √[(TP+FP)(TP+FN)(TN+FP)(TN+FN)] [s:027].
5. **Handle degenerate cases.** When a row or column of M is zero, substitute an arbitrarily small ε and take the limit, yielding MCC = 0 for the trivial majority classifier and for the coin-tossing classifier [s:029][s:030].
6. **Verify concordance.** Pearson correlation between MCC and accuracy is strongly correlated, while the Pearson coefficient for MCC–F1 is less than 0.8, confirming they diverge precisely when one class is poorly handled [s:034][s:035].
7. **Demonstrate on synthetic and real data.** Six synthetic use cases and a colon-cancer gene-expression scenario show MCC exposing failures that accuracy and F1 mask [s:003][s:040][s:042].

## 5. Concrete Walkthrough / Core Equation
Consider Use Case A1: a positively imbalanced dataset of 100 patients—9 healthy (negatives) and 91 sick (positives). A classifier achieves TP = 90, FN = 1, TN = 0, FP = 9 [s:042]. Accuracy = (90 + 0) / 100 = 0.90, which looks excellent [s:025]. F1 = 2·90 / (2·90 + 9 + 1) = 180 / 190, also looks excellent [s:030]. But the classifier never correctly identified a single healthy patient (TN = 0). MCC captures this failure: the numerator TP·TN − FP·FN = 90·0 − 9·1 = −9, which is negative, so MCC < 0 despite the high accuracy and F1 [s:027][s:039]. The following Python block verifies the exact MCC formula on this confusion matrix:

```python
# [d:toy_check]
import numpy as np

# Use case A1 confusion matrix [s:042]
TP, FN, TN, FP = 90, 1, 0, 9

# MCC formula: Pearson correlation between actual and predicted labels [s:027]
numerator = TP * TN - FP * FN
denominator = np.sqrt((TP + FP) * (TP + FN) * (TN + FP) * (TN + FN))
MCC = numerator / denominator

# Accuracy and F1 for comparison [s:025][s:030]
accuracy = (TP + TN) / (TP + TN + FP + FN)
F1 = 2 * TP / (2 * TP + FP + FN)

# MCC numerator is negative → MCC < 0 despite high accuracy and F1
assert numerator == -9, f"Expected -9, got {numerator}"
assert MCC < 0, f"MCC should be negative, got {MCC}"
assert accuracy == 0.90, f"Accuracy should be 0.90, got {accuracy}"
assert abs(F1 - 180/190) < 1e-10, f"F1 mismatch: {F1}"
print(f"MCC = {MCC:.4f}, Accuracy = {accuracy:.4f}, F1 = {F1:.4f}")
```

## 6. Verification & Where It Breaks
MCC is undefined when an entire row or column of the confusion matrix is zero, because the denominator becomes zero [s:029]. The paper resolves this by substituting an arbitrarily small ε and taking the limit, which yields MCC = 0 for the trivial majority classifier and for matrices with only one non-zero entry MCC = ±1 depending on whether classification is correct or incorrect [s:029][s:030]. Even with these workarounds, MCC can display large fluctuations in extreme imbalance situations, though mathematical and Bayes-based improvements exist [s:010]. When no single confusion-matrix threshold is applicable, the paper recommends checking both PR AUC and ROC AUC rather than any single scalar metric, with particular focus on PR AUC for imbalanced biological and medical datasets [s:018]. The three measures—accuracy, F1, and MCC—show reliable concordance when a classifier correctly handles both classes, but they diverge precisely when performance is strong on one class and weak on the other, which is exactly the scenario where MCC's use of all four confusion matrix entries provides the critical advantage [s:039].
