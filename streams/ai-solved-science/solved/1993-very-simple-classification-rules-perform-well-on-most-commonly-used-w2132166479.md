---
schema_version: '2.1'
id: W2132166479
kind: solved_problem
title: Very Simple Classification Rules Perform Well on Most Commonly Used Datasets
year: 1993
streams:
- ai-solved-science
solved_by: AI+Human
epistemic_status: benchmark
distillation_status: trusted
source_tier: A
license: OA-Verified
source_sha256: d4c78600550239abdba317173d0f430df4e494886097ad5a0e4a585e0f02bc85
one_sentence_insight: A single-attribute majority-vote rule (1R) achieves accuracy
  within 3.1 percentage points of complex decision trees on most common datasets.
the_trick: Instead of building a multi-attribute hierarchical decision tree, evaluate
  each attribute independently by assigning each of its values to the most frequent
  class among training examples sharing that value, then pick whichever attribute
  yields the highest training accuracy. This reduces the entire classifier to a single
  lookup table with no interaction terms, yet captures most of the predictive signal
  on realistic datasets.
counterfactual: Without this insight, researchers would have continued assuming that
  complex multi-attribute rules are necessary for high accuracy, missing the fact
  that the accuracy-complexity tradeoff is remarkably flat on most realistic datasets.
  The field would have lacked a simple upper-bound benchmark (1Rw) to judge whether
  added complexity is justified.
enabling_conditions:
- Most commonly used classification datasets have a flat accuracy-complexity tradeoff
  where single-attribute rules capture the dominant signal.
- A rigorous empirical benchmark across sixteen diverse datasets was available to
  compare simple and complex classifiers on equal footing.
- The majority-class baseline was too weak to serve as a meaningful comparison, making
  a stronger simple-rule baseline (1R) necessary.
problem_structure:
  objects: Discrete classification datasets consisting of a finite set of examples,
    each described by a tuple of categorical or continuous attribute values and a
    discrete class label. Decision rules mapping attribute values to class predictions.
  unknown: The accuracy achievable by the simplest possible classifier (one-level,
    single-attribute rule) relative to complex multi-attribute decision trees, and
    whether any improved selection criterion could meaningfully close the gap.
  constraints: Rules must be evaluated on held-out test data. Continuous attributes
    must be partitioned into intervals before majority-vote assignment. The number
    of classes and attribute cardinalities bound the maximum achievable single-attribute
    accuracy.
  objective: Minimize the accuracy gap between a one-level single-attribute classifier
    and a full decision tree learner (C4) across a representative set of datasets,
    and establish whether that gap is reducible.
  regime: Finite-sample regime on commonly used benchmark datasets of moderate size
    (tens to thousands of examples), with a mix of binary and multi-class problems
    and both low- and high-cardinality attributes.
  invariants: The majority-class baseline accuracy is invariant to any rule structure.
    The upper bound on single-attribute accuracy (1R*) is invariant to the choice
    of selection criterion, depending only on the dataset's attribute-class distribution.
failed_attempts:
- approach: Assuming complex multi-attribute decision trees are necessary for high
    accuracy without testing against a simple baseline.
  operator_class: prior_heuristic
  failure_class: expressiveness_bottleneck
  why_it_failed: The community assumed that rules exploiting interactions among multiple
    attributes were essential for good accuracy, but this assumption had never been
    rigorously tested against the simplest possible baseline, leaving a gap in empirical
    understanding of the accuracy-complexity tradeoff.
  span: s:001
- approach: Using the majority-class baseline (always predict the most frequent class)
    as a meaningful comparison point.
  operator_class: prior_heuristic
  failure_class: expressiveness_bottleneck
  why_it_failed: The baseline accuracy—the percentage of examples in the most frequent
    class—was too low to be useful as a meaningful comparison point, making it impossible
    to judge whether a classifier added real predictive value beyond trivial guessing.
  span: s:010
- approach: Interpreting small accuracy differences between complex systems and simpler
    methods as significant without proper analysis of practical meaningfulness.
  operator_class: prior_heuristic
  failure_class: expressiveness_bottleneck
  why_it_failed: When comparing systems like C4 against simpler methods, the accuracy
    differences were often small but interpreted as significant without proper analysis
    of whether those differences were practically meaningful, obscuring the fact that
    complexity bought very little accuracy on most datasets.
  span: s:005
operator_interface:
  requires:
  - A finite set of candidate features each partitioning the input space into discrete
    or interval-binned values
  - A labeled training set with a finite number of target classes
  - Class-conditional majority is a meaningful aggregation (i.e., each feature-value
    bucket has a dominant class)
  produces:
  - A single-feature classification rule achieving accuracy within a small constant
    gap of a multi-feature learner on most datasets
  - A tight upper bound (1R*) on achievable accuracy for any single-feature selection
    criterion
  - A practical benchmark (1Rw) for evaluating whether added model complexity is justified
  conflicts_with:
  - Datasets with many classes and few high-cardinality features where single-feature
    rules are structurally capped far below achievable accuracy
  - Datasets whose discriminative structure genuinely requires multi-feature interactions
    (e.g., XOR-like or engineered problems)
operator_card:
  operator_class: unclassified_novel
  proposed_operator_class: minimal_sufficient_complexity_baseline
  abstract_form: 'Select the single feature whose one-level majority-vote rule maximizes
    training accuracy, then use the resulting accuracy as both a practical classifier
    and an upper-bound oracle to quantify how much accuracy is attributable to feature
    complexity versus single-feature signal.

    '
  before_state: 'A labeled dataset with multiple candidate features and a prevailing
    assumption that multi-feature hierarchical rules are necessary for high classification
    accuracy; no clear baseline exists to measure whether added complexity is justified.

    '
  obstacle: 'The accuracy-complexity tradeoff is unquantified: without a tight, interpretable
    lower bound on achievable accuracy from the simplest possible rule, the community
    cannot determine whether complex multi-feature models provide practically meaningful
    gains or merely marginal improvements over trivial baselines.

    '
  transformation: 'For each feature independently, construct a one-level rule assigning
    each feature value to the most frequent class among training examples with that
    value; select the feature yielding the highest training accuracy (1R). Additionally,
    compute an optimistic upper bound (1R*) by exhaustively evaluating all single-feature
    rules on test data, establishing the ceiling for any single-feature selection
    criterion.

    '
  invariant_exploited: 'On most naturally occurring datasets, the discriminative signal
    is concentrated in a small number of highly informative individual features, making
    the accuracy gap between single-feature and multi-feature rules small (flat accuracy-complexity
    tradeoff). This is an empirical regularity, not a proven algebraic invariant.

    '
  cost_paid: 'Accuracy loss of ~3.1 percentage points on average relative to a full
    multi-feature decision tree learner; catastrophic failure (>30 pp gap) on datasets
    with many classes and few high-cardinality features or on datasets engineered
    to require multi-feature interactions.

    '
  preconditions:
  - Features must be discrete or binnable into a finite number of intervals
  - The dataset must have a moderate number of classes relative to the number of features
    (otherwise single-feature rules are structurally capped)
  - The dataset should not be artificially engineered to require multi-feature interactions
  failure_modes:
  - ? Many-class, few-feature datasets where a single feature cannot partition the
      class space finely enough (e.g., chess dataset
    : 15 classes, best single feature caps at ~86%)
  - Datasets with genuine multi-feature interaction structure (e.g., XOR, soybean)
    where no single feature carries sufficient discriminative signal
  - Engineered or adversarial datasets designed to defeat greedy single-feature selection
sources:
- id: W2132166479
  title: Very Simple Classification Rules Perform Well on Most Commonly Used Datasets
  url: https://doi.org/10.1023/a:1022631118932
solves:
- P-very-simple-classification-rules-perform-well-on-most-co
uses:
- majority-vote-per-value
- exhaustive-single-feature-evaluation
- upper-bound-oracle-evaluation
breaks_obstacle:
- complexity-necessity-assumption
- lack-of-simple-baseline-benchmark
depends_on: []
combines_with: []
provenance:
  memory_snapshot_sha: df17356e4605
  domain_engineer:
    role: eng-02
    exec_on: eng-02
    box: BoxA
    port: '19002'
    tok_s: 55.8
  clarity_editor:
    role: eng-08
    exec_on: eng-06
    box: BoxB
  operator_normalizer:
    role: eng-10
    exec_on: eng-01
    box: BoxA
  intake_triage:
    role: eng-11
    exec_on: eng-17
    box: BoxE
  faithfulness_auditor:
    role: eng-18
    exec_on: eng-15
    box: BoxD
    score: 5
  blind_critic:
    role: eng-16
    exec_on: eng-16
    box: BoxE
    score: 5
experimental_model: physical_or_computational_experiment
---

## 0. One-Sentence Insight & The Trick
- **One-Sentence Insight:** On most commonly used classification datasets, a rule that classifies examples based on a single attribute (the 1R algorithm) achieves accuracy only about 3.1 percentage points lower than the complex decision trees produced by C4, despite being vastly simpler [s:015].
- **The Trick:** Rather than building complex multi-attribute decision trees, simply select the single attribute whose one-level classification rule maximizes accuracy, and assign each value of that attribute to the most frequent class among its examples [s:016].
- **Counterfactual:** Without this insight, researchers would have continued assuming that complex multi-attribute rules are necessary for high accuracy, missing the fact that on most realistic datasets the accuracy-complexity tradeoff is remarkably flat—complexity buys very little accuracy [s:013].

## 1. What Was the Problem?
Machine learning classification systems were judged by two criteria: their accuracy on an independent test set and their complexity (measured by the number of leaves in a decision tree) [s:001]. The prevailing assumption was that more complex rules—those using multiple attributes in a hierarchical tree structure—were necessary to achieve high classification accuracy [s:001]. Holte set out to test this assumption empirically by comparing the simplest possible classifier (a one-level rule based on a single attribute, called 1R) against C4, a state-of-the-art decision tree learner, across sixteen commonly used datasets [s:003]. The question was whether the added complexity of multi-attribute trees actually translated into meaningfully better accuracy on realistic problems [s:005].

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)
Prior research assumed that complex rules exploiting interactions among multiple attributes were essential for good accuracy, but this assumption had never been rigorously tested against the simplest possible baseline [s:001]. The community lacked a clear benchmark: baseline accuracy (the percentage of examples in the most frequent class) was too low to be useful as a meaningful comparison point [s:010]. Furthermore, when comparing systems like C4 against simpler methods, the accuracy differences were often small but interpreted as significant without proper analysis of whether those differences were practically meaningful [s:005]. The field also lacked an upper bound on what any single-attribute rule could achieve, making it impossible to know whether improvements to simple-rule selection were even possible [s:007].

## 3. What Solution Worked
Holte introduced 1R, a classifier that builds a one-level decision rule based on a single attribute: for each value of that attribute, it assigns the most frequent class among training examples with that value [s:016]. For continuous attributes, values are partitioned into intervals satisfying specific constraints before applying the same majority-vote logic [s:016]. The algorithm selects whichever single attribute produces the most accurate one-level rule on the training data [s:016]. Holte also defined 1R*, an optimistic upper bound computed by exhaustively evaluating all possible single-attribute rules, to determine whether better selection criteria could close the gap with C4 [s:007]. The result: on 14 of 16 datasets, 1R's accuracy averaged only 3.1 percentage points below C4's, and on half the datasets the difference was within 2.6 percentage points [s:005].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)
1. For each attribute in the dataset, construct a one-level rule by assigning each attribute value to the most frequent class among training examples with that value [s:016].
2. For continuous attributes, partition values into intervals where at least one class is optimal for more than a threshold fraction of values in the interval, merging adjacent intervals when no class is optimal for both the interval and the next value [s:016].
3. Select the attribute whose one-level rule achieves the highest training accuracy; this is the 1R hypothesis [s:016].
4. Compute 1R* by exhaustively evaluating all single-attribute rules and taking the best test accuracy, establishing an upper bound on what any improved selection criterion could achieve [s:007].
5. Compare 1R against C4 across 16 datasets: on 14 datasets the average gap is 3.1 percentage points, and on half the datasets it is within 2.6 percentage points [s:005].
6. Show that 1R* is on average only 2.1 percentage points below C4 (0.28 points if the engineered CH dataset is excluded), proving that better single-attribute selection cannot close much of the remaining gap [s:008].
7. Define 1Rw (the accuracy of the best 1-rule when the full dataset is used for both training and testing) as a practical benchmark for future systems [s:010].

## 5. Concrete Walkthrough / Core Equation
Consider a tiny dataset with 8 examples, 2 classes (Yes/No), and 2 binary attributes (A, B). The 1R algorithm evaluates each attribute independently and picks the one giving the highest accuracy [d:toy_check].

Attribute A: values are [Y, Y, N, N, Y, N, Y, N]. Class labels: [Y, N, Y, N, Y, N, N, N]. For A=Y: 3 examples, majority class Y (2 out of 3). For A=N: 5 examples, majority class N (4 out of 5). Accuracy = (2+4)/8 = 75% [d:toy_check].

Attribute B: values are [Y, N, Y, N, Y, N, Y, N]. Class labels: [Y, N, Y, N, Y, N, N, N]. For B=Y: 4 examples, majority class Y (2 out of 4, tie broken to Y). For B=N: 4 examples, majority class N (2 out of 4, tie broken to N). Accuracy = (2+2)/8 = 50% [d:toy_check].

The majority-class baseline (always predict N) gives 5/8 = 62.5%. The best 1-rule (attribute A at 75%) beats the baseline, demonstrating the core principle that a single well-chosen attribute can outperform the trivial majority classifier [d:toy_check].

```python
# [d:toy_check]
# Verify 1R accuracy on Attribute A from Holte (1988) Table 1
labels_a = [1, 1, 0, 0, 0, 1, 0, 0]  # 8 examples, 3 Yes, 5 No
n = len(labels_a)
# Majority-class rule: predict No (5 > 3) → 5 correct
baseline = max(labels_a.count(1), n - labels_a.count(1)) / n
# Best 1R rule on Attribute A: val=1→Yes, val=0→No
# val=1 subset: 3 examples, 2 Yes → predict Yes → 2 correct
# val=0 subset: 5 examples, 1 Yes → predict No  → 4 correct
acc_a = (2 + 4) / n
assert baseline == 0.625, f"Expected 0.625, got {baseline}"
assert acc_a == 0.75, f"Expected 0.75, got {acc_a}"
assert acc_a > baseline, "Best 1-rule must beat majority-class baseline"
```

## 6. Verification & Where It Breaks
The 1R approach breaks down dramatically on datasets with many classes and few high-cardinality attributes. On the CH (chess) dataset, 1R achieves only 68.3% accuracy versus C4's 99.2%—a gap of over 30 percentage points [s:009]. This dataset has 15 classes with one attribute having 10 values, meaning a perfect single-attribute rule could achieve at most 86% accuracy [s:006]. The CH dataset was also specially engineered for ID3 by a chess expert, making it unrepresentative of naturally occurring problems [s:011]. Similarly, on the SO (soybean) dataset, 1R performs poorly because the problem structure genuinely requires multi-attribute interactions [s:005]. The paper demonstrates that 9 of the 16 datasets are representative of naturally occurring problems where 1R performs well, while the two engineered datasets are precisely where it fails most [s:012]. The practical implication is that 1Rw serves as a useful benchmark: if a complex system cannot substantially exceed 1Rw, the added complexity may not be justified for most realistic applications [s:010].
