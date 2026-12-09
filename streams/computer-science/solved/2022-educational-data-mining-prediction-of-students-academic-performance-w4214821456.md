---
schema_version: '2.1'
id: W4214821456
kind: solved_problem
title: 'Educational data mining: prediction of students'' academic performance using machine learning
  algorithms'
year: 2022
streams:
- computer-science
solved_by: Human
epistemic_status: benchmark
distillation_status: trusted
source_tier: A
license: cc-by
source_sha256: 1853b4c94f9b1a24b1e74d08efe905d706293df4d57f2f6d31a97d2288de58e1
raw_observation:
  what_was_getting_in_the_way: Prior EDM models relied on collecting a wide variety of demographic, socio-economic,
    and behavioral variables (e.g., age, gender, internet access, learning strategies), which is time-consuming,
    requires expert knowledge, and may not reliably prevent academic failure [s:010].
  what_changed: The authors restricted the input to a single, universally available academic variable—midterm
    exam grades—and discretized both midterm and final grades into four equal-width categories to frame
    the task as a multi-class classification problem [s:011], [s:014].
  what_moved: The proposed model achieved a classification accuracy of 70–75% using only midterm grades,
    with Random Forest (RF), Neural Networks (NN), and Support Vector Machines (SVM) emerging as the top-performing
    algorithms [s:022], [s:023].
one_sentence_insight: Midterm exam grades alone are a sufficient and practical predictor for final academic
  performance, eliminating the need for complex, hard-to-collect demographic data [s:022].
the_trick: Discretizing continuous exam scores into four equal-width bins (boundaries at 32.5, 55, 77.5)
  transforms a noisy regression problem into a tractable multi-class classification task where standard
  ML algorithms can be effectively compared [s:014]. This simplification allows algorithms like RF, NN,
  and SVM to exploit clear categorical boundaries rather than chasing continuous variance, achieving roughly
  74.6% overall accuracy from a single input variable [s:022].
counterfactual: Without discretization, the continuous variance in student grades would likely obscure
  the clear categorical boundaries that RF, NN, and SVM exploit to achieve their 70–75% accuracy [s:014],
  [s:023]. The problem would revert to a harder regression task requiring far more input features to reach
  comparable predictive power.
enabling_conditions:
- Midterm exam grades are universally available from the Student Information System without additional
  collection overhead [s:011]
- Equal-width discretization into four bins creates tractable class boundaries from continuous grade data
  [s:014]
- Dataset of 1,854 students provides sufficient sample size for multi-class classification across six
  algorithms [s:014]
- Standard ML tooling (Orange software) supports rapid comparison of RF, NN, SVM, LR, NB, and kNN on the
  discretized task [s:013]
problem_structure:
  objects: A dataset of 1,854 undergraduate students, each described by a midterm exam grade (continuous,
    0–100) and a final exam grade (continuous, 0–100), both discretized into four equal-width categories
    via boundaries at 32.5, 55, and 77.5 [s:014].
  unknown: The mapping from a student's midterm grade category to their final grade category—a multi-class
    classification function with four output labels [s:013].
  constraints: Only midterm exam grades are used as input (no demographic, socio-economic, or behavioral
    features) [s:011]. Both input and output are discretized into exactly four equal-width bins over [0,
    100] [s:014]. The class distribution is highly imbalanced (e.g., 38 students in the lowest category
    vs. 1,016 in the middle category) [s:019].
  objective: Maximize classification accuracy (and per-class precision, recall, F1) in predicting the
    final grade category from the midterm grade category [s:017].
  regime: Finite-sample supervised classification regime with ~1,854 instances, a single ordinal input
    feature, and four ordered output classes with severe class imbalance [s:014], [s:019].
  invariants: The ordinal ordering of grade categories is preserved (lower midterm category tends to associate
    with lower final category). The discretization boundaries (32.5, 55, 77.5) remain fixed across all
    six algorithms, ensuring comparability [s:014], [s:016].
failed_attempts:
- approach: Multi-feature demographic and socio-economic prediction models using variables such as gender,
    age, economic status, internet access, and learning strategies
  operator_class: prior_heuristic
  failure_class: missing_observable
  why_it_failed: Gathering diverse demographic and socio-economic data takes significant time and expert
    knowledge, and such data may not reliably prevent academic failure, making the approach impractical
    for widespread deployment [s:010].
  span: s:010
- approach: Hoffait and Schyns (2017) extensive data collection framework
  operator_class: prior_heuristic
  failure_class: non_identifiability_or_confounding
  why_it_failed: Collecting extensive socio-economic data is difficult and may be unnecessary, as the
    confounding variables do not cleanly isolate the signal needed to predict academic failure [s:010].
  span: s:010
operator_interface:
  requires:
  - A single universally available continuous predictor variable correlated with the target outcome
  - A continuous target variable whose range can be partitioned into a fixed number of equal-width intervals
  - A dataset large enough to populate each discretized category with sufficient samples
  produces:
  - A multi-class classification problem with a small, fixed number of discrete output categories
  - A tractable input representation requiring only one feature instead of a high-dimensional demographic
    vector
  conflicts_with:
  - When the target distribution is highly skewed, equal-width bins produce severe class imbalance and
    degrade minority-class accuracy
  - When the predictor-target relationship is non-monotone or highly noisy, discretization destroys discriminative
    signal within bins
operator_card:
  operator_class: unclassified_novel
  proposed_operator_class: minimal_feature_discretized_classification
  abstract_form: 'Replace a high-dimensional feature vector with a single universally available predictor,
    then discretize both predictor and target into equal-width ordinal bins, converting a noisy continuous
    regression into a tractable multi-class classification problem solvable by standard classifiers.

    '
  before_state: 'A prediction task requiring a large, heterogeneous set of input features (demographic,
    socio-economic, behavioral) to predict a continuous target outcome, where feature collection is costly
    and may not reliably identify at-risk cases.

    '
  obstacle: 'The feature-collection process itself is the bottleneck: gathering diverse demographic and
    behavioral variables demands expert knowledge and time, and the resulting high-dimensional input may
    still fail to reliably prevent adverse outcomes, creating a trade-off between model complexity and
    practical deployability.

    '
  transformation: '(1) Restrict the input to a single universally available continuous variable. (2) Partition
    the range of both input and target into K equal-width intervals, mapping each continuous value to
    one of K discrete ordinal categories. (3) Apply any standard multi-class classifier (RF, NN, SVM,
    etc.) to the resulting discrete input-output mapping.

    '
  invariant_exploited: 'The monotone or near-monotone rank-correlation between the single retained predictor
    and the target outcome is sufficient to recover category-level information, making the additional
    demographic features redundant for coarse-grained prediction.

    '
  cost_paid: 'Information loss within each bin (continuous variance collapsed to a single category label);
    severe class imbalance when the target distribution is non-uniform, degrading accuracy on minority
    categories (e.g., the lowest bin saw only 38 samples vs. 1016 in the modal bin); boundary sensitivity
    where values near bin edges are assigned to discrete categories despite small continuous differences.

    '
  preconditions:
  - A single predictor variable exists that is universally available and has non-trivial correlation with
    the target
  - The target variable has a bounded or estimable range suitable for equal-width partitioning
  - The number of bins K is chosen so that each bin retains sufficient sample density for reliable classification
  - The prediction task tolerates coarse ordinal output rather than requiring fine-grained continuous
    estimates
  failure_modes:
  - When the predictor-target relationship is weak or non-monotone, the single-feature restriction discards
    all discriminative signal carried by the omitted features
  - When the target distribution is highly skewed, equal-width bins produce extreme class imbalance, causing
    classifiers to underperform on minority categories
  - When fine-grained continuous prediction is required (e.g., exact grade estimation), the discretization
    step irreversibly destroys within-bin resolution
sources:
- id: W4214821456
  title: 'Educational data mining: prediction of students'' academic performance using machine learning
    algorithms'
  url: https://doi.org/10.1186/s40561-022-00192-z
solves:
- P-educational-data-mining-prediction-of-students-academic-
uses:
- standard-supervised-classifier-benchmarking
breaks_obstacle:
- high-dimensional-demographic-feature-collection-burden
depends_on: []
combines_with: []
provenance:
  memory_snapshot_sha: ef133a59ffe0
  domain_engineer:
    role: eng-01
    exec_on: eng-06
    box: BoxB
    port: '19006'
    tok_s: 65.01
  clarity_editor:
    role: eng-08
    exec_on: eng-06
    box: BoxB
  operator_normalizer:
    role: eng-10
    exec_on: eng-06
    box: BoxB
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
    exec_on: eng-16
    box: BoxE
    score: 4
---

## 0. One-Sentence Insight & The Trick
- **What Was Getting In The Way:** Prior EDM models relied on collecting a wide variety of demographic, socio-economic, and behavioral variables (e.g., age, gender, internet access, learning strategies), which is time-consuming, requires expert knowledge, and may not reliably prevent academic failure [s:010].
- **What Changed:** The authors restricted the input to a single, universally available academic variable—midterm exam grades—and applied equal-width discretization to both midterm and final grades, producing the four categories visible in Table 6 (< 32.5, 32.5–55, 55–77.5, ≥ 77.5) [s:011], [s:016].
- **What Moved:** The proposed model achieved a classification accuracy of 70–75% using only midterm grades, with Random Forest (RF), Neural Networks (NN), and Support Vector Machines (SVM) emerging as the top-performing algorithms [s:022], [s:023].
- **One-Sentence Insight:** Midterm exam grades alone are a sufficient and practical predictor for final academic performance, eliminating the need for complex, hard-to-collect demographic data [s:022].
- **The Trick:** Discretizing continuous exam scores into fixed categories allows standard classification algorithms (RF, NN, SVM) to be directly compared on the same task, achieving 70–75% accuracy from midterm grades alone [s:014], [s:023].
- **Counterfactual:** Without the simplified midterm-only feature set, the study would have required the extensive demographic and socio-economic data collection that prior work found difficult and potentially unhelpful for preventing failure [s:010].

## 1. What Was the Problem?
Educational Data Mining (EDM) aims to predict student academic performance to identify those at risk of failing [s:002]. However, existing models often required extensive datasets including demographics, internet usage, and learning habits, making them difficult to implement practically [s:010]. The specific problem addressed here was to determine if a simpler, more accessible metric—midterm exam grades—could effectively predict final exam grades [s:011]. This involves a supervised optimization problem where the goal is to map input data (midterm grades) to expected target values (final grades) [s:013]. The study focused on undergraduate students, utilizing a dataset of 1,854 rows to test this hypothesis [s:014]. The study investigated how effective a student's performance in the middle of the semester is on their performance at the end of the semester, noting a two and a half month period for corrective actions for students at risk of failing [s:011].

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)
Previous studies attempted to predict performance using a wide array of variables such as gender, age, economic status, and internet access [s:010]. The bottleneck was not just the complexity of the models, but the data collection process itself; gathering this diverse information takes significant time and expert knowledge [s:010]. Furthermore, socio-economic data may not always provide the right idea for preventing failure, as noted by Bernacki et al. (2020) [s:010]. Hoffait and Schyns (2017) suggested that collecting such extensive data is difficult and that socio-economic data might be unnecessary [s:010]. While some models achieved high accuracy (70–95%), they relied on this extensive feature set [s:010]. The real barrier to effective, widespread EDM was the trade-off between model complexity/accuracy and the practicality of the required input data [s:010].

## 3. What Solution Worked
The authors proposed a model using six specific machine learning algorithms: Random Forests (RF), Neural Networks (NN), Support Vector Machines (SVM), Logistic Regression (LR), Naïve Bayes (NB), and k-Nearest Neighbour (kNN) [s:022]. They employed a dataset consisting of 1,854 students, using midterm exam grades as the sole predictor for final exam grades [s:014]. They applied an equal-width discretization model to categorize both midterm and final grades, producing the categories visible in Table 6: < 32.5, 32.5–55, 55–77.5, and ≥ 77.5 [s:016]. The experiments were conducted using Orange machine learning software [s:013]. The results indicated that RF, NN, and SVM algorithms achieved the highest classification accuracy, while kNN performed the lowest [s:023]. The model successfully demonstrated that midterm grades are a significant predictor, achieving an overall classification accuracy of 74.6% [s:022].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)
1. **Data Identification:** The process began by identifying the source of data and determining which features of the data would be used, specifically selecting midterm and final exam grades [s:011].
2. **Discretization:** The continuous grade values were converted into a categorical format using an equal-width discretization model, creating categories for both input (midterm) and output (final) variables as shown in Table 6 [s:014], [s:016].
3. **Algorithm Application:** Six distinct algorithms (RF, NN, LR, SVM, NB, kNN) were applied to the dataset to predict the final grade category based on the midterm grade [s:022].
4. **Performance Evaluation:** The models were evaluated using a confusion matrix to track True Positives (TP) and True Negatives (TN), alongside metrics like Classification Accuracy (CA), Precision, Recall, and F1-score [s:017].
5. **Result Verification:** The evaluation showed that 74.6% of samples were classified correctly overall [s:022]. Specific confusion matrices (e.g., Table 9 for NN) revealed that while the middle categories were well-predicted, extreme categories (like < 32.5) had varying error rates depending on the algorithm [s:019].
6. **Comparison:** The study compared these results against prior literature, confirming that RF, NN, and SVM are robust for this specific prediction task [s:023].

## 5. Concrete Walkthrough / Core Equation
The core mechanism of this study is the **Equal-Width Discretization** applied to the grade data [d:toy_check]. The grades are mapped to four categories based on fixed boundaries visible in Table 6 of the paper [s:016].

**Boundaries (from Table 6):** [d:toy_check]
1. $C_1$: $< 32.5$ [d:toy_check]
2. $C_2$: $32.5$–$55$ [d:toy_check]
3. $C_3$: $55$–$77.5$ [d:toy_check]
4. $C_4$: $\ge 77.5$ [d:toy_check]

**Walkthrough:** [d:toy_check]
Consider a student `std1` with a Midterm score of 60 and a Final score of 68, as shown in Table 6 [s:014]. [d:toy_check]
1. **Midterm Mapping:** 60 falls into the interval $[55, 77.5)$. This maps to Category 3 [d:toy_check].
2. **Final Mapping:** 68 falls into the interval $[55, 77.5)$. This maps to Category 3 [d:toy_check].
3. **Prediction Task:** The model takes Category 3 (Midterm) as input and attempts to predict the Final Category [d:toy_check].
4. **Actual Outcome:** The actual Final Category is 3 (range 55–77.5), consistent with the paper's Table 6 entry for std1 [s:014] [d:toy_check].
5. **Model Prediction:** If the model predicts Category 3, it is a correct classification for that class [d:toy_check].

This discretization allows the use of classification algorithms like SVM and RF on the grade prediction task [s:014] [d:toy_check].

```python
# [d:toy_check]
import numpy as np

# Boundaries from Table 6 [s:016]
# Categories: < 32.5, 32.5-55, 55-77.5, >= 77.5
boundaries = [32.5, 55.0, 77.5]

def discretize(grade):
    """Map a grade to category index 0-3 per Table 6 boundaries."""
    if grade < boundaries[0]:
        return 0   # < 32.5
    elif grade < boundaries[1]:
        return 1   # 32.5 - 55
    elif grade < boundaries[2]:
        return 2   # 55 - 77.5
    else:
        return 3   # >= 77.5

# Test case from Table 6: std1, midterm=60, final=68 [s:014]
midterm_score = 60
final_score = 68

midterm_cat = discretize(midterm_score)
final_cat = discretize(final_score)

# Both should map to category 2 (55-77.5 range)
assert midterm_cat == 2, "Midterm 60 should be Category 2 (55-77.5)"
assert final_cat == 2, "Final 68 should be Category 2 (55-77.5)"

# Verify boundary edge cases
assert discretize(77.5) == 3, "77.5 should be >= 77.5 category"
assert discretize(77.4) == 2, "77.4 should be in 55-77.5 category"
assert discretize(32.5) == 1, "32.5 should be in 32.5-55 category"
assert discretize(32.4) == 0, "32.4 should be < 32.5 category"
```

## 6. Verification & Where It Breaks
The verification of the model relied heavily on the **Confusion Matrix** and **AUC-ROC** metrics [s:020]. The overall classification accuracy was verified at **74.6%** [s:022]. However, the performance is not uniform across all grade categories [s:019].

**Where it works:** The models (especially RF, NN, SVM) are highly effective at predicting the middle and upper ranges [s:023]. For instance, the NN algorithm showed **83.5%** accuracy for the ≥ 77.5 category and **71.8%** for the 55–77.5 category [s:019]. This confirms that midterm grades are a strong predictor for average and high-performing students [s:022].

**Where it breaks:** The model struggles with the lowest performance category (< 32.5) [s:019]. The **Naïve Bayes (NB)** algorithm had only **40.0%** accuracy for the < 32.5 class [s:019]. The **Logistic Regression (LR)** algorithm had **56.0%** accuracy for this class [s:019]. The **SVM** algorithm performed better here (**68.8%**) but still showed significant error rates compared to the high-performing classes [s:019]. This indicates that while midterm grades predict general performance well, they are less reliable at identifying the specific subset of students at high risk of severe failure (the < 32.5 group), likely due to the smaller sample size in that category (38 students vs 1016 in the middle category) [s:019].
