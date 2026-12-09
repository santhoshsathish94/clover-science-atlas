---
schema_version: '2.1'
id: PMC-7863449
kind: solved_problem
title: The Matthews correlation coefficient (MCC) is more reliable than balanced accuracy,
  bookmaker informedness, and markedness in two-class confusion matrix evaluation
year: 2021
streams:
- ai-solved-science
solved_by: AI+Human
epistemic_status: replicated
distillation_status: trusted
source_tier: A
license: cc-by
source_sha256: f87310d6fc10ddd70ebf9427abe9e467f3d55f40fc5aef4c7fe45cf9d95f9f3b
one_sentence_insight: MCC is the geometric mean of bookmaker informedness and markedness,
  making it the only single-value confusion matrix metric that penalizes classifiers
  excelling on just one class.
the_trick: By reparameterizing every confusion matrix entry in terms of sample size
  N, prevalence ϕ, TPR, and TNR, the authors derive exact algebraic identities linking
  MCC, BM, and MK—most critically MCC = √(BM × MK). This identity proves MCC can only
  score high when both classifier discrimination (BM) and prediction marking quality
  (MK) are simultaneously high, exposing the blind spots of metrics that depend on
  only one dimension.
counterfactual: Without the geometric-mean identity, practitioners would continue
  using BA or BM alone, which ignore prevalence and prediction bias, leading to near-perfect
  scores for classifiers that are catastrophically useless on the minority class (e.g.,
  UC2 where BA = 0.9 but MCC = +0.027).
enabling_conditions:
- Exact algebraic reparameterization of all four confusion matrix cells (TP, TN, FP,
  FN) in terms of N, ϕ, TPR, and TNR
- Derivation of closed-form relationships between MCC, BM, and MK from that reparameterization
- Availability of large-scale simulated confusion matrices (~8 million) to validate
  metric disagreements across regimes
problem_structure:
  objects: Two-class confusion matrices (TP, TN, FP, FN), derived rates (TPR, TNR,
    PPV, NPV), dataset prevalence ϕ, prediction bias β, and single-value summary metrics
    (MCC, BA, BM, MK, accuracy, F1).
  unknown: Which single-value metric most faithfully reflects true classifier quality
    across all four confusion matrix categories simultaneously, without generating
    misleading conclusions under class imbalance or asymmetric performance.
  constraints: All metrics must reduce three relevant dimensions (prevalence ϕ, TPR,
    TNR) to one number, inherently losing information; no metric can match the full
    confusion matrix; metrics must handle extreme class imbalance and asymmetric per-class
    performance without sign flips or inflated scores.
  objective: Identify and prove that MCC is the most reliable single-value summary
    statistic for two-class confusion matrices by demonstrating it captures all four
    categories and equals the geometric mean of BM and MK.
  regime: Finite-sample regime with arbitrary class distributions; validated across
    ~8 million simulated confusion matrices of 40,000 samples each spanning the full
    range of prevalence, TPR, and TNR values.
  invariants: MCC and BM always share the same sign (Equation 21); MCC equals the
    geometric mean of BM and MK (Equation 26); BA and BM carry equivalent information
    differing only by affine rescaling; all four confusion matrix cells are fully
    determined by N, ϕ, TPR, and TNR.
failed_attempts:
- approach: Balanced Accuracy (BA) as a single-value classifier quality metric
  operator_class: prior_heuristic
  failure_class: non_identifiability_or_confounding
  why_it_failed: BA depends exclusively on TPR and TNR, making it completely independent
    of dataset prevalence ϕ and prediction bias β; this means BA reports near-perfect
    scores even when a classifier catastrophically fails on the minority class, as
    demonstrated in UC2 where BA = 0.9 but NPV = 0.001.
  span: s:024
- approach: Bookmaker Informedness (BM) as a standalone evaluation metric
  operator_class: prior_heuristic
  failure_class: non_identifiability_or_confounding
  why_it_failed: BM contains information equivalent to BA (differing only in value
    range) and also depends solely on TPR and TNR, ignoring prevalence and prediction
    quality; in UC1, BM = 0.94 suggested excellent performance while MCC = 0.136 correctly
    indicated poor correlation due to extreme class imbalance.
  span: s:023
- approach: Markedness (MK) as a standalone evaluation metric
  operator_class: prior_heuristic
  failure_class: non_identifiability_or_confounding
  why_it_failed: MK depends on PPV and NPV and is even more strongly biased by class
    and prediction imbalance than MCC, making it unreliable as a sole summary statistic
    when prediction distributions are skewed.
  span: s:026
- approach: Reducing three relevant dimensions (prevalence, TPR, TNR) into any single
    number
  operator_class: prior_heuristic
  failure_class: expressiveness_bottleneck
  why_it_failed: Any single-value metric inherently loses information because the
    confusion matrix has more degrees of freedom than one number can capture; no metric
    can be as informative as the complete confusion matrix, yet practitioners need
    a summary that does not mislead.
  span: s:021
operator_interface:
  requires:
  - A two-class evaluation scenario reducible to a 2×2 contingency table (four cells
    TP, TN, FP, FN)
  - All four cells must be non-degenerate (no entire row or column of zeros) unless
    extended by convention
  - Prevalence ϕ of the test set must be representative of the target population for
    the metric to be externally valid
  produces:
  - A single scalar in [-1, +1] that is provably the geometric mean of two complementary
    sub-metrics (informedness and marking quality)
  - A sign-agreement guarantee with one sub-metric (BM) while additionally encoding
    sensitivity to dataset prevalence and prediction bias
  conflicts_with:
  - When test-set prevalence ϕ is arbitrary or unrepresentative of the deployment
    population, the metric conflates classifier quality with dataset composition
  - When a whole row or column of the contingency table is zero, the denominator vanishes
    and the metric is undefined without extension
operator_card:
  operator_class: problem_reduction_or_unified_interface
  abstract_form: 'Unify three independently defined scalar evaluation metrics (each
    reducing a 2×2 contingency table to one number) into a single metric that equals
    the geometric mean of two complementary sub-metrics, thereby reducing the evaluation
    problem to a conjunction of two orthogonal quality axes.

    '
  before_state: 'Three separate scalar metrics (A, B, C) each attempt to summarize
    a four-cell contingency table into one number, but each depends on a different
    subset of the underlying parameters (TPR, TNR, PPV, NPV, prevalence ϕ, prediction
    bias β), leading to contradictory rankings of classifiers.

    '
  obstacle: 'Each individual metric discards information by depending on only a subset
    of the relevant dimensions; specifically, metrics A and B are invariant to prevalence
    ϕ and prediction bias β, so they cannot detect when a classifier excels on one
    class but catastrophically fails on the other, producing misleadingly high scores
    under class imbalance.

    '
  transformation: 'Reparameterize all four contingency-table cells in terms of (N,
    ϕ, TPR, TNR), then derive exact algebraic identities showing that metric C = √(A
    × B) (geometric mean of two complementary sub-metrics) and that sign(C) = sign(A)
    always holds, while C additionally encodes sensitivity to ϕ and β that A and B
    discard.

    '
  invariant_exploited: 'The geometric-mean identity MCC = √(BM × MK) is an exact algebraic
    consequence of the reparameterization; it guarantees that the unified metric is
    high only when both sub-metrics are simultaneously high, exploiting the multiplicative
    structure of the correlation coefficient formula applied to a binary contingency
    table.

    '
  cost_paid: 'The unified metric loses prevalence-independence: it is no longer a
    pure classifier-quality descriptor but a joint classifier-plus-dataset descriptor,
    so its value changes with ϕ even if the classifier is unchanged; this is the price
    of capturing all four contingency cells in one scalar.

    '
  preconditions:
  - The evaluation scenario is strictly binary (two classes) with a well-defined 2×2
    contingency table
  - All four cells (TP, TN, FP, FN) are nonzero, or a mathematical extension handles
    degenerate rows/columns
  - The test-set prevalence ϕ is intended to reflect the deployment population prevalence
  failure_modes:
  - When ϕ is unrepresentative of the target population, the metric conflates dataset
    composition with classifier quality and cannot be interpreted as a standalone
    classifier score
  - When one class is entirely absent from predictions (entire row or column zero),
    the denominator vanishes and the metric is undefined without ad-hoc extension
  - Medium values of the unified metric cannot be interpreted on the same scale as
    medium values of either sub-metric alone, because the geometric mean compresses
    the range asymmetrically depending on which sub-metric is low
sources:
- id: PMC-7863449
  title: The Matthews correlation coefficient (MCC) is more reliable than balanced
    accuracy, bookmaker informedness, and markedness in two-class confusion matrix
    evaluation
  url: https://doi.org/10.1186/s13040-021-00244-z
solves:
- P-the-matthews-correlation-coefficient-mcc-is-more-reliabl
uses:
- algebraic-reparameterization-of-confusion-matrix
- geometric-mean-composition-of-independent-metrics
breaks_obstacle:
- single-axis-metric-blindness-to-class-imbalance
- information-loss-in-dimension-reduction-of-multidimensional-evaluation
depends_on: []
combines_with: []
provenance:
  memory_snapshot_sha: bee6463f877f
  domain_engineer:
    role: eng-02
    exec_on: eng-01
    box: BoxA
    port: '19001'
    tok_s: 62.53
  clarity_editor:
    role: eng-08
    exec_on: eng-09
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
    exec_on: eng-17
    box: BoxE
    score: 5
experimental_model: physical_or_computational_experiment
---

## 0. One-Sentence Insight & The Trick
- **One-Sentence Insight:** The Matthews correlation coefficient (MCC) is a more reliable single-value metric for two-class confusion matrix evaluation than balanced accuracy (BA), bookmaker informedness (BM), or markedness (MK), because it captures all four confusion matrix categories simultaneously and is the geometric mean of BM and MK [s:002][s:026].
- **The Trick:** By redefining the confusion matrix in terms of prevalence (ϕ), TPR, and TNR, one can derive exact algebraic relationships between MCC, BM, and MK—specifically, MCC equals the geometric mean of BM and MK—revealing that MCC is only high when both classifier informedness (BM) and prediction marking quality (MK) are high [s:026][s:024].
- **Counterfactual:** Had practitioners relied solely on BA or BM, they would have been misled in cases like UC2, where BA = 0.9 and BM = 0.8 suggested near-perfect classification while MCC = +0.027 and MK = 0.001 correctly flagged the classifier as nearly useless due to catastrophically low negative predictive value [s:039][s:040].

## 1. What Was the Problem?
Evaluating binary classifiers is a pivotal task in statistics and machine learning, influencing decisions in critical areas like patient prognosis and therapy [s:002]. The scientific community has not agreed on a general-purpose statistical indicator for evaluating two-class confusion matrices, despite known advantages of MCC over accuracy and F1 score [s:002]. Researchers commonly use metrics like balanced accuracy, bookmaker informedness, and markedness, but these can generate misleading conclusions when class distributions are imbalanced or when a classifier performs well on only one class [s:002][s:029]. The problem is compounded because each confusion matrix category (TP, TN, FP, FN) must be evaluated relative to the others, not independently [s:006]. Without a robust single-value metric that accounts for all four categories and their interdependencies, practitioners risk making erroneous decisions based on incomplete or biased summaries of classifier performance [s:002][s:021].

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)
Balanced accuracy and bookmaker informedness were developed independently but contain equivalent information, differing only in their value ranges (BA: 0 to 1, BM: -1 to 1) [s:023]. Both metrics depend exclusively on TPR and TNR, making them independent of dataset prevalence ϕ [s:024]. However, this independence becomes a liability: in use cases with extreme class imbalance or when a classifier excels on one class but fails on the other, BA and BM can report near-perfect scores while the classifier is actually useless for the minority class [s:039][s:040]. Markedness, which depends on PPV and NPV, is even more strongly biased by class and prediction imbalance than MCC [s:026]. The fundamental bottleneck is that all these metrics attempt to reduce three relevant dimensions (prevalence, TPR, TNR) into a single number, leading to information loss [s:021]. No single metric can be as informative as the complete confusion matrix, yet practitioners need a summary statistic that does not mislead [s:021].

## 3. What Solution Worked
The paper demonstrates that MCC is superior because it measures the correlation between true classes and predicted labels, capturing performance across all four confusion matrix categories simultaneously [s:009]. MCC generates a high score only if the classifier correctly predicts most positive instances, most negative instances, and if most of its positive and negative predictions are correct [s:010]. The key mathematical insight is that MCC equals the geometric mean of BM and MK, meaning it is only high when both the classifier is well-informed (high BM) and the real class is well-marked by predictions (high MK) [s:026]. Unlike BA and BM, MCC accounts for dataset prevalence ϕ and prediction bias β, making it sensitive to both classifier quality and dataset characteristics [s:024][s:025]. While MCC depends on ϕ and thus does not describe the classifier objectively independent of the dataset, this dependence is actually informative for real-world applications where the test set prevalence matters [s:020][s:017].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)
1. **Redefine confusion matrix using prevalence and classifier properties:** All entries (TP, TN, FP, FN) can be derived from sample size N, prevalence ϕ, TPR, and TNR, which separates dataset-intrinsic from classifier-intrinsic properties [s:017].
2. **Express all metrics in terms of N, ϕ, TPR, TNR:** This reparameterization facilitates deriving exact algebraic relationships between MCC, BM, and MK [s:024].
3. **Derive MCC as geometric mean of BM and MK:** Equation 26 shows MCC = √(BM × MK), proving MCC is only high when both informedness and marking quality are high [s:026].
4. **Establish sign agreement between MCC and BM:** Equation 21 shows MCC and BM always yield the same sign, indicating whether a classifier is informative or deceptive [s:024].
5. **Quantify when MCC and BM diverge:** MCC is lower than BM when dataset imbalance |0.5−ϕ| exceeds prediction imbalance |0.5−β|, and vice versa [s:025].
6. **Demonstrate practical disagreements through use cases:** UC1 shows high BM (0.94) but low MCC (0.136) due to extreme class imbalance; UC2 shows misleadingly high BA (0.9) and BM (0.8) but near-zero MCC (+0.027) when NPV is catastrophically low [s:034][s:039].
7. **Validate through large-scale correlation analysis:** Scatterplots of approximately 8 million confusion matrices with 40 thousand samples each show MCC is concordant with BM, BA, and MK when all rates are high, but contradictions emerge when classifiers perform well on only one class [s:027][s:029].

## 5. Concrete Walkthrough / Core Equation
Let's verify the geometric mean identity MCC = √(BM × MK) using a concrete confusion matrix. Consider a classifier with TP=80, TN=90, FP=10, FN=20. We'll compute MCC, BM, and MK directly from their definitions and verify the identity holds exactly. [d:toy_check]

```python
# [d:toy_check]
import numpy as np

# Confusion matrix entries
TP, TN, FP, FN = 80, 90, 10, 20

# Compute basic rates
TPR = TP / (TP + FN)  # Sensitivity
TNR = TN / (TN + FP)  # Specificity
PPV = TP / (TP + FP)  # Precision
NPV = TN / (TN + FN)  # Negative predictive value

# Compute metrics
BM = TPR + TNR - 1  # Bookmaker informedness
MK = PPV + NPV - 1  # Markedness

# MCC from correlation formula
n = TP + TN + FP + FN
numerator = TP * TN - FP * FN
denom = np.sqrt((TP + FP) * (TP + FN) * (TN + FP) * (TN + FN))
MCC = numerator / denom

# Verify geometric mean identity: MCC = sign(numerator) * sqrt(|BM * MK|)
# When BM * MK >= 0, MCC = sqrt(BM * MK)
# When BM * MK < 0, MCC = -sqrt(|BM * MK|)
product = BM * MK
if product >= 0:
    expected_MCC = np.sqrt(product)
else:
    expected_MCC = -np.sqrt(abs(product))

assert np.isclose(MCC, expected_MCC, rtol=1e-10), f"Geometric mean identity failed: MCC={MCC}, expected={expected_MCC}"
print(f"MCC = {MCC:.6f}, BM = {BM:.6f}, MK = {MK:.6f}")
print(f"Expected MCC = {expected_MCC:.6f}")
```

This identity reveals why MCC is more conservative: it requires both high informedness (BM) and high marking quality (MK), whereas BM alone ignores prediction quality and MK alone ignores classifier discrimination power [d:toy_check].

## 6. Verification & Where It Breaks
The paper validates MCC's superiority through three use cases and large-scale correlation analysis across approximately 8 million confusion matrices [s:027][s:033]. In UC1 (high TPR=0.99, TNR=0.95, very low prevalence ϕ=0.001), MCC correctly reports 0.136 indicating poor correlation, while BM=0.94 misleadingly suggests excellent performance [s:034][s:033]. In UC2, BA=0.9 and BM=0.8 suggest near-perfect classification, but MCC=+0.027 and MK=0.001 correctly flag the classifier as nearly useless due to NPV=0.001 [s:039]. In UC3, MCC=+0.301 is higher than BM=0.091 because MK≈1 (high PPV and NPV due to high prevalence), demonstrating that medium MCC values cannot be interpreted like medium BM values [s:042]. However, MCC breaks down when the confusion matrix has a whole row or column filled with zeros, though the paper notes this can be handled by mathematical extension [s:010]. Additionally, MCC depends on dataset prevalence ϕ, which may be arbitrary in medical studies where test set prevalence differs from population prevalence [s:016][s:017]. When ϕ is not representative of the population of interest, MCC (and MK) will not reflect classifier performance for that population, making them unsuitable for such applications [s:017][s:020].
