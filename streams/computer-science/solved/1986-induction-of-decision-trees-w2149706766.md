---
schema_version: '2.1'
id: W2149706766
kind: solved_problem
title: Induction of Decision Trees
year: 1986
streams:
- computer-science
solved_by: Human
epistemic_status: replicated
distillation_status: trusted
source_tier: A
license: OA-Verified
source_sha256: 239656487da6595e73c2160981ad4fa664f8c55853f4bed7cc0fe377eaea8004
one_sentence_insight: ID3 builds decision trees by greedily picking the attribute
  that maximizes information gain, avoiding exponential tree search.
the_trick: At each node, compute the information gain of every candidate attribute
  as the difference between the current set's entropy and the weighted average entropy
  of its partitions, then select the attribute with the largest gain. This greedy
  criterion replaces an intractable exhaustive search over all possible trees with
  a polynomial-time per-node computation, and recursion on each partition subset builds
  the full tree top-down.
counterfactual: Without the greedy information-gain criterion, one would need to enumerate
  all decision trees that correctly classify the training set and select the simplest,
  a search whose size is finite but astronomically large, feasible only for very small
  problems.
enabling_conditions:
- Training objects described by discrete, mutually exclusive attributes with known
  class labels
- Entropy (information measure) is computable in closed form for any class distribution
- Greedy attribute selection is sufficient to produce useful trees in practice despite
  no global optimality guarantee
- Chi-square statistical test available to filter out irrelevant attributes under
  noise
problem_structure:
  objects: A finite training set C of objects, each described by a vector of discrete
    mutually exclusive attributes and belonging to one of a set of mutually exclusive
    classes.
  unknown: A decision tree (hierarchical partitioning rule) that correctly classifies
    both training and unseen objects by capturing a genuine relationship between class
    and attribute values.
  constraints: Attributes are discrete and mutually exclusive; classes are mutually
    exclusive; real-world data may contain measurement noise, subjective judgement
    variation, and misclassified training objects; some attribute values may be unknown.
  objective: Minimize the expected remaining information (entropy) needed to classify
    a set of objects by greedily maximizing information gain at each node, equivalently
    maximizing mutual information between the chosen attribute and the class.
  regime: Finite discrete datasets with moderate numbers of attributes and objects;
    computational cost scales as O(|C|·|A|) per node with no exponential blow-up,
    applicable to large induction tasks.
  invariants: Each recursive partition strictly reduces the subset size; a leaf is
    reached when all objects in a subset share one class or no attribute passes the
    relevance test; the total information gain across all splits is bounded by the
    initial entropy of the full set.
failed_attempts:
- approach: Exhaustive enumeration of all decision trees that correctly classify the
    training set, then selecting the simplest
  operator_class: prior_heuristic
  failure_class: combinatorial_blowup
  why_it_failed: The number of decision trees that correctly classify a given training
    set is finite but very large, making exhaustive enumeration feasible only for
    very small induction tasks.
  span: s:016
- approach: Earlier TDIDT systems like CLS that minimized a cost function combining
    measurement cost and misclassification cost
  operator_class: prior_heuristic
  failure_class: expressiveness_bottleneck
  why_it_failed: These systems were limited in the attribute types they could handle,
    restricting their applicability to broader classification problems.
  span: s:010
- approach: Naive information-gain maximization without noise filtering
  operator_class: prior_heuristic
  failure_class: non_identifiability_or_confounding
  why_it_failed: Even a purely random attribute will produce an apparent nonzero information
    gain unless class proportions happen to match exactly across all partitions, causing
    the algorithm to overfit to noise and build unnecessarily complex trees.
  span: s:028
- approach: Treating unknown attribute values as a distinct separate value during
    partitioning
  operator_class: prior_heuristic
  failure_class: non_identifiability_or_confounding
  why_it_failed: Treating unknown as a separate value can paradoxically increase an
    attribute's apparent information gain, a result entirely opposed to common sense,
    because it artificially inflates the number of partitions.
  span: s:042
operator_interface:
  requires:
  - A finite training set of objects described by discrete, mutually exclusive attributes
    and belonging to mutually exclusive classes
  - A computable entropy function I(p, n) over class-count pairs
  - A statistical relevance test (e.g., chi-square) with a tunable confidence threshold
    to gate attribute selection
  produces:
  - A decision tree whose internal nodes are labeled by attributes and whose leaves
    are labeled by classes, built greedily by maximal information gain
  - A partition of the input space into axis-aligned regions, each associated with
    a predicted class
  conflicts_with:
  - Continuous or high-cardinality attributes without discretization, since gain computation
    assumes discrete partitions
  - Regimes where noise exceeds ~50%, where the chi-square filter still passes irrelevant
    attributes and the tree overfits
operator_card:
  operator_class: divide_and_conquer_or_multiscale
  abstract_form: 'Recursively partition a labeled dataset by greedily selecting, at
    each node, the discrete attribute that maximizes the reduction in expected remaining
    entropy, terminating when a subset is pure or no attribute passes a statistical
    relevance test.

    '
  before_state: 'A finite set of objects, each described by a tuple of discrete attribute
    values and labeled with one of several mutually exclusive classes, with no known
    partitioning structure.

    '
  obstacle: 'Exhaustively enumerating all possible partition trees to find the globally
    simplest one is computationally infeasible because the number of candidate trees
    grows exponentially with the number of attributes and objects; additionally, noise
    causes even irrelevant attributes to exhibit nonzero apparent information gain,
    and unknown attribute values can paradoxically inflate gain.

    '
  transformation: 'At each node, compute gain(A) = I(p, n) − E(A) for every candidate
    attribute A, where I is the entropy of the current class distribution and E(A)
    is the weighted average entropy of the partitions induced by A; select the attribute
    with maximal gain, partition the data accordingly, and recurse on each non-empty
    subset. Apply a chi-square relevance test to exclude attributes whose association
    with the class label is not statistically significant. Distribute objects with
    unknown attribute values proportionally across known values to prevent gain inflation.

    '
  invariant_exploited: 'The additivity of information across independent partitions:
    the total information required to classify a set equals the information of the
    set minus the mutual information gained by any attribute, so greedily maximizing
    mutual information at each node monotonically reduces the expected remaining information
    without revisiting prior decisions.

    '
  cost_paid: 'Greedy selection sacrifices global optimality for polynomial-time tractability;
    per-node cost is O(|C| · |A|) where |C| is the subset size and |A| is the number
    of attributes. The chi-square filter introduces a confidence threshold that trades
    off false-negative attribute rejection against false-positive noise acceptance.

    '
  preconditions:
  - Attributes must be discrete or discretizable into a finite number of mutually
    exclusive values
  - Class labels must be mutually exclusive and assigned to every training object
  - A statistical test with adjustable confidence level must be available to gate
    attribute relevance under noise
  failure_modes:
  - Greedy selection cannot guarantee the globally simplest or most accurate tree;
    better trees may be overlooked
  - At very high noise levels (~50%), the chi-square filter may still pass irrelevant
    attributes, producing trees that perform at chance on unseen data
  - Attributes with many distinct values are biased toward higher gain, potentially
    requiring correction (e.g., gain ratio) not present in the base operator
  - The operator assumes axis-aligned partitions and cannot represent diagonal or
    rotated decision boundaries without additional attribute engineering
sources:
- id: W2149706766
  title: Induction of Decision Trees
  url: https://doi.org/10.1007/bf00116251
solves:
- P-induction-of-decision-trees
uses:
- entropy_based_attribute_scoring
- greedy_recursive_partitioning
- chi_square_relevance_filtering
- proportional_unknown_value_distribution
breaks_obstacle:
- exponential_search_over_all_possible_trees
- noise_induced_spurious_information_gain
- unknown_value_paradoxical_gain_inflation
depends_on: []
combines_with:
- W2148143831
provenance:
  domain_engineer:
    role: eng-01
    exec_on: eng-03
    box: BoxA
    port: '19003'
    tok_s: 58.09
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
    exec_on: eng-11
    box: BoxC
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
- **One-Sentence Insight:** ID3 builds a decision tree by recursively choosing the attribute that maximizes information gain—equivalently, minimizes the expected remaining information (mutual information) needed to classify a set of objects [s:022] [s:024].
- **The Trick:** At each node, compute `gain(A) = I(p, n) − E(A)` for every candidate attribute and greedily pick the one with the largest gain, then recurse on each partition subset [s:022] [s:023].
- **Counterfactual:** Without this greedy information-gain criterion, ID3 would have to enumerate all possible decision trees and select the simplest—a search whose number of trees is "finite but very large," feasible only for small induction tasks [s:016] [s:018].

## 1. What Was the Problem?

Expert systems required hundreds or thousands of rules, but knowledge acquisition by manual interview proceeded at "a few rules per man day," creating a bottleneck that could not keep pace with demand [s:006]. The task was to automatically synthesize a classification rule from a training set of objects described by discrete, mutually exclusive attributes, where each object belongs to one of a set of mutually exclusive classes [s:012] [s:013]. The induction task is to develop a rule that correctly classifies not only the training objects but also unseen objects, meaning the decision tree must capture a meaningful relationship between an object's class and its attribute values [s:015]. A further complication is that real-world data are noisy: attributes may contain measurement errors, subjective judgements may vary, and some training objects may even be misclassified [s:027].

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)

One obvious approach—generate all possible decision trees that correctly classify the training set and select the simplest—is computationally infeasible because the number of such trees is "finite but very large," making it viable only for small induction tasks [s:016] [s:018]. Earlier TDIDT systems like CLS attempted to minimize a cost function combining measurement cost and misclassification cost, but were limited in the attribute types they could handle [s:010]. A second bottleneck arises with noise: even a random attribute will produce an apparent information gain unless the class proportions in every partition happen to match the overall proportion exactly, so naive gain maximization overfits to noise and builds unnecessarily complex trees [s:028]. A third bottleneck is unknown attribute values: treating "unknown" as a separate value can paradoxically increase an attribute's apparent information gain, a result "entirely opposed to common sense" [s:042].

## 3. What Solution Worked

ID3 uses a greedy, recursive divide-and-conquer strategy: at each node it selects the attribute that maximizes information gain, partitions the training set accordingly, and recurses on each subset [s:019] [s:022]. Information gain is defined as `gain(A) = I(p, n) − E(A)`, where `I(p, n)` is the entropy of the current set and `E(A)` is the weighted average entropy of the partitions [s:020] [s:021]. To handle noise, a chi-square statistical test with `v − 1` degrees of freedom is used to reject the hypothesis that an attribute is independent of the class; attributes whose irrelevance cannot be rejected at a high confidence level (e.g., 99%) are excluded from branching [s:029]. For unknown attribute values, objects with unknown values are distributed across known values in proportion to the relative frequency of those values in the current set, rather than treating "unknown" as a distinct value [s:042].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)

1. **Start with the full training set C** containing `p` objects of class P and `n` objects of class N; compute the initial information requirement `I(p, n)` [s:022].
2. **For each candidate attribute A** with values `[A₁, A₂, …, Aᵥ]`, partition C into subsets `[C₁, C₂, …, Cᵥ]` where `Cᵢ` contains objects with value `Aᵢ`; compute `E(A)` as the weighted average of `I(pᵢ, nᵢ)` across all branches [s:020] [s:021].
3. **Select the attribute A that maximizes `gain(A) = I(p, n) − E(A)`**; this is equivalent to minimizing `E(A)`, which is the mutual information of attribute A and the class [s:024].
4. **Branch on the chosen attribute** to form the root of the decision tree, then recurse on each non-empty subset `Cᵢ` using the same procedure [s:022].
5. **Terminate** when a subset contains objects of only one class (make a leaf) or when no further attributes can be found that pass the chi-square relevance test (make a leaf labelled with the majority class) [s:019] [s:029] [s:030].
6. **Complexity per node** is `O(|C| · |A|)` where `|A|` is the number of attributes; total work is proportional to training-set size × number of attributes × number of non-leaf nodes, with no exponential growth observed [s:026].

## 5. Concrete Walkthrough / Core Equation

We reproduce the worked example from the paper using the weather dataset. The training set C has 14 objects: 9 of class P and 5 of class N [s:022]. The initial information requirement is `I(9, 5) = −(9/14)·log₂(9/14) − (5/14)·log₂(5/14) ≈ 0.940` bits [s:022]. For the attribute `outlook` with values {sunny, overcast, rain}, the partitions yield `E(outlook) = (5/14)·I(2,3) + (4/14)·I(4,0) + (5/14)·I(3,2) = 0.694` bits, giving `gain(outlook) = 0.940 − 0.694 = 0.246` bits [s:023] [s:025]. The other attributes yield smaller gains: `gain(temperature) = 0.029`, `gain(humidity) = 0.151`, `gain(windy) = 0.048` [s:025]. Therefore `outlook` is selected as the root attribute [s:025].

```python
# [d:toy_check]
import numpy as np

def entropy(p, n):
    """Compute I(p, n) = -(p/(p+n))*log2(p/(p+n)) - (n/(p+n))*log2(n/(p+n))."""
    total = p + n
    if total == 0:
        return 0.0
    h = 0.0
    if p > 0:
        h -= (p / total) * np.log2(p / total)
    if n > 0:
        h -= (n / total) * np.log2(n / total)
    return h

# Training set: 9 class-P, 5 class-N => I(9,5)
I_pn = entropy(9, 5)
assert abs(I_pn - 0.940) < 0.001, f"I(9,5) = {I_pn:.3f}, expected ~0.940"

# Outlook partitions: sunny(2P,3N), overcast(4P,0N), rain(3P,2N)
E_outlook = (5/14)*entropy(2, 3) + (4/14)*entropy(4, 0) + (5/14)*entropy(3, 2)
assert abs(E_outlook - 0.694) < 0.001, f"E(outlook) = {E_outlook:.3f}, expected ~0.694"

gain_outlook = I_pn - E_outlook
assert abs(gain_outlook - 0.246) < 0.001, f"gain(outlook) = {gain_outlook:.3f}, expected ~0.246"

# Humidity partitions: high(3P,4N), normal(6P,1N)
E_humidity = (7/14)*entropy(3, 4) + (7/14)*entropy(6, 1)
gain_humidity = I_pn - E_humidity
assert abs(gain_humidity - 0.151) < 0.001, f"gain(humidity) = {gain_humidity:.3f}, expected ~0.151"

# Outlook has the highest gain => selected as root
assert gain_outlook > gain_humidity
print("All assertions passed — gain(outlook) is maximal at 0.246 bits.")
```

## 6. Verification & Where It Breaks

The greedy information-gain criterion does not guarantee finding the globally simplest or best decision tree; it "cannot guarantee that better trees have not been overlooked" [s:018]. Under noise, even a purely random attribute will produce a nonzero apparent information gain unless class proportions happen to match exactly across all partitions, so a chi-square cutoff at high confidence (e.g., 99%) is needed to prevent overfitting [s:028] [s:029]. When noise reaches approximately 50%, the algorithm may still find "relevant" attributes even though the resulting tree's performance on unseen noisy data is essentially random, producing a peak in error rates [s:033]. For unknown attribute values, treating "unknown" as a separate value can artificially inflate an attribute's information gain, so the recommended strategy distributes unknown-value objects proportionally across known values [s:042]. The computational cost scales as `O(|C| · |A|)` per node with no exponential blow-up observed, making the method applicable to large tasks [s:026].
