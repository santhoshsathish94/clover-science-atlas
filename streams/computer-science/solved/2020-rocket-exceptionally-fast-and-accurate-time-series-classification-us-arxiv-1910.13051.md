---
schema_version: '2.1'
id: ARXIV-1910.13051
kind: solved_problem
title: 'ROCKET: exceptionally fast and accurate time series classification using random convolutional
  kernels'
year: 2020
streams:
- computer-science
solved_by: Human
epistemic_status: benchmark
distillation_status: trusted
source_tier: A
license: OA-Verified
source_sha256: 804121257c7cbf01ba29141ad3923fe585a7f5d19bca3b9e0722599e9cd23b76
raw_observation:
  what_was_getting_in_the_way: Existing state-of-the-art time series classifiers (HIVE-COTE, Shapelet
    Transform, BOSS) have training complexity quadratic or worse in both the number of training examples
    and time series length, making them slow even on small datasets and intractable for large ones [s:013][s:014].
  what_changed: The authors replace learned convolutional kernels with a massive set of random convolutional
    kernels—each with random length, weights, bias, dilation, and padding—and extract just two aggregate
    features per kernel (max and proportion of positive values), then feed those features into a simple
    linear classifier [s:028][s:029].
  what_moved: Total compute time across all 85 UCR 'bake off' datasets dropped from more than 6 days (InceptionTime
    on GPUs) and more than 11 days (Proximity Forest, TS-CHIEF) to 1 hour 50 minutes on a single CPU core
    [s:007].
one_sentence_insight: A sufficiently large and diverse set of random convolutional kernels, combined with
  a novel proportion-of-positives feature, already captures the discriminative patterns that specialized
  methods spend enormous compute to find.
the_trick: Extract two scalar features per random kernel—global max and proportion of positive values
  (ppv)—from the convolution output, where ppv is the single most critical element for accuracy [s:031][s:041].
  The max captures whether and how strongly a pattern is present, while ppv captures how much of the time
  series matches the pattern, giving the linear classifier both peak intensity and prevalence information
  [s:041][s:042]. Random dilation sampled on an exponential scale lets each kernel match patterns at different
  frequencies and scales without any learning [s:030][s:037].
counterfactual: Without the ppv feature, accuracy drops meaningfully because the classifier loses the
  ability to weight pattern prevalence rather than just peak intensity [s:031]. Without random dilation
  sampled on an exponential scale, the method loses its ability to capture patterns at multiple frequencies
  and scales, which is critical to performance [s:031][s:030].
enabling_conditions:
- A sufficiently large number of random kernels (default 10,000) to ensure collective coverage of shapes,
  frequencies, and scales despite any single kernel being approximate.
- Random dilation on an exponential scale so kernels naturally span multiple frequencies without learned
  parameters.
- A linear classifier (ridge regression or logistic regression) on the 2k extracted features, keeping
  training complexity linear in both series length and number of examples.
problem_structure:
  objects: Labeled time series of fixed length l, each a sequence of real-valued observations associated
    with one of C classes; random convolutional kernels parameterized by length, weights, bias, dilation,
    and padding.
  unknown: A mapping from each time series to a class label, learned via a linear decision boundary on
    extracted features rather than through expensive kernel learning or subseries search.
  constraints: Training complexity must be linear in both the number of training examples n and the time
    series length l; no GPU required; single CPU core; only one hyperparameter (number of kernels k).
  objective: Maximize classification accuracy on the UCR archive while keeping total compute time tractable
    (linear complexity in n and l).
  regime: Multivariate time series classification with fixed-length series, evaluated across datasets
    ranging from ~100 to ~9,000 examples and series lengths from ~20 to ~2,709, with scalability tested
    up to 1 million examples.
  invariants: The convolution operation itself is deterministic given fixed kernel parameters; the random
    kernel ensemble is fixed before training (no gradient updates to kernels); the two aggregate features
    (max, ppv) are invariant to the position of the matched pattern within the series.
failed_attempts:
- approach: Shapelet Transform
  operator_class: prior_heuristic
  failure_class: quadratic_or_superlinear_scaling
  why_it_failed: Shapelet Transform must search for discriminative subseries across all possible lengths
    and positions, requiring quartic complexity in series length ($O(n^2 \cdot l^4)$), making it prohibitively
    slow even on moderate datasets [s:012].
  span: s:012
- approach: BOSS (Bag of Scaled Symbols)
  operator_class: prior_heuristic
  failure_class: quadratic_or_superlinear_scaling
  why_it_failed: BOSS builds a frequency-based dictionary with quadratic complexity in both dataset size
    and series length ($O(n^2 \cdot l^2)$), limiting scalability [s:011].
  span: s:011
- approach: HIVE-COTE
  operator_class: prior_heuristic
  failure_class: quadratic_or_superlinear_scaling
  why_it_failed: HIVE-COTE ensembles multiple expensive methods including Shapelet Transform, inheriting
    its quartic complexity bottleneck and making it bound by the slowest component [s:013].
  span: s:013
- approach: InceptionTime (deep convolutional neural network)
  operator_class: prior_heuristic
  failure_class: quadratic_or_superlinear_scaling
  why_it_failed: InceptionTime requires GPU training and still takes more than 6 days total across all
    85 UCR datasets, with training complexity that scales poorly on both large datasets and long series
    [s:007].
  span: s:007
- approach: Single-representation methods (shape-only, frequency-only, or variance-only)
  operator_class: prior_heuristic
  failure_class: expressiveness_bottleneck
  why_it_failed: Existing methods each focus on a single type of feature—shape, frequency, or variance—requiring
    their own specialized expensive machinery, rather than using a single mechanism that can capture many
    feature types simultaneously [s:004][s:010].
  span: s:004
operator_interface:
  requires:
  - Input is a fixed-length sequential signal (real-valued vector of length L)
  - A sufficiently large ensemble of random projection kernels can be generated (k >> 1)
  - A linear or near-linear decision boundary is adequate in the extracted feature space
  produces:
  - A fixed-size feature vector of dimension 2k with linear training complexity in both sequence length
    and number of examples
  - Discriminative features capturing shape, frequency, and scale information without learned parameters
  conflicts_with:
  - Tasks requiring exact temporal ordering or precise subsequence localization beyond aggregate statistics
  - Regimes where the number of training examples is extremely small relative to 2k features and ridge
    regularization is insufficient
operator_card:
  operator_class: randomized_or_monte_carlo_sampling
  abstract_form: 'Replace a learned feature extractor with a large ensemble of randomly parameterized
    projection kernels, compress each projection output to a fixed number of aggregate scalar statistics,
    and classify via a simple linear model—achieving linear complexity by trading parameter learning for
    sampling diversity.

    '
  before_state: 'A sequential input of length L must be classified into discrete categories. The most
    accurate feature extractors require learned parameters optimized via expensive search (gradient descent,
    subseries enumeration, or dictionary construction), yielding training complexity quadratic or worse
    in both L and the number of examples n.

    '
  obstacle: 'High-accuracy classifiers couple their discriminative power to computationally expensive
    parameter learning or exhaustive search over candidate features, making training intractable when
    both n and L are large.

    '
  transformation: 'Generate k random projection kernels with diverse lengths, weights, biases, and dilation
    factors sampled from fixed distributions. Apply each kernel as a dilated sliding dot-product (no nonlinearity)
    to the input, then extract exactly two scalar aggregates per kernel: the global maximum of the feature
    map and the proportion of positive values (ppv). Concatenate all 2k scalars into a fixed-length feature
    vector and train a linear classifier (ridge regression or SGD logistic regression) on it.

    '
  invariant_exploited: 'A sufficiently diverse ensemble of random linear projections collectively spans
    the space of discriminative patterns (shapes, frequencies, scales) without any single kernel needing
    to be optimal; the ppv statistic captures pattern prevalence (a distributional property) that the
    max statistic alone cannot, and together they provide a sufficient two-moment summary of each projection''s
    output.

    '
  cost_paid: 'Feature dimensionality scales linearly with k (2k features), requiring k to be large enough
    (default 10,000) for coverage; the linear classifier must regularize over a potentially high-dimensional
    feature space relative to n; individual kernel quality is sacrificed for ensemble diversity, so tasks
    requiring exact subsequence localization or precise temporal reasoning may lose accuracy.

    '
  preconditions:
  - Input sequences are real-valued vectors of fixed length (or can be padded/truncated to fixed length)
  - The discriminative signal is capturable by linear projections followed by aggregate statistics (not
    requiring nonlinear feature interactions within a single kernel)
  - A linear decision boundary in the 2k-dimensional aggregate feature space is sufficient for the classification
    task
  failure_modes:
  - When k is too small, the random ensemble lacks diversity and misses discriminative patterns, causing
    accuracy to degrade toward random
  - When the task requires precise temporal localization or exact subsequence matching rather than aggregate
    prevalence, the two-statistic compression discards critical positional information
  - When the number of training examples is very small relative to 2k features, the linear classifier
    overfits despite ridge regularization
sources:
- id: ARXIV-1910.13051
  title: 'ROCKET: exceptionally fast and accurate time series classification using random convolutional
    kernels'
  url: https://doi.org/10.1007/s10618-020-00701-z
solves:
- P-rocket-exceptionally-fast-and-accurate-time-series-class
uses:
- random-projection-feature-extraction
- aggregate-statistic-feature-compression
breaks_obstacle:
- quadratic-training-complexity-in-sequential-data
depends_on: []
combines_with: []
provenance:
  memory_snapshot_sha: a2f8cd38b8f3
  domain_engineer:
    role: eng-01
    exec_on: eng-04
    box: BoxB
    port: '19004'
    tok_s: 63.28
  clarity_editor:
    role: eng-08
    exec_on: eng-07
    box: BoxB
  operator_normalizer:
    role: eng-10
    exec_on: eng-03
    box: BoxA
  intake_triage:
    role: eng-11
    exec_on: eng-04
    box: BoxB
  faithfulness_auditor:
    role: eng-18
    exec_on: eng-07
    box: BoxB
    score: 5
  blind_critic:
    role: eng-16
    exec_on: eng-07
    box: BoxB
    score: 5
---

## 0. One-Sentence Insight & The Trick

- **What Was Getting In The Way:** Existing state-of-the-art time series classifiers (HIVE-COTE, Shapelet Transform, BOSS) have training complexity quadratic or worse in both the number of training examples and time series length, making them slow even on small datasets and intractable for large ones [s:013][s:014].
- **What Changed:** The authors replace learned convolutional kernels with a massive set of *random* convolutional kernels—each with random length, weights, bias, dilation, and padding—and extract just two aggregate features per kernel (max and proportion of positive values), then feed those features into a simple linear classifier [s:028][s:029].
- **What Moved:** Total compute time across all 85 UCR 'bake off' datasets dropped from more than 6 days (InceptionTime on GPUs) and more than 11 days (Proximity Forest, TS-CHIEF) to 1 hour 50 minutes on a single CPU core [s:007].
- **One-Sentence Insight:** You do not need to learn good convolutional features; a sufficiently large and diverse set of random kernels, combined with a novel proportion-of-positives feature, already captures the discriminative patterns that specialized methods spend enormous compute to find [s:005][s:031].
- **The Trick:** Extract two scalar features per random kernel—global max and proportion of positive values (ppv)—from the convolution output, where ppv is the single most critical element for accuracy [s:031][s:041].
- **Counterfactual:** Without the ppv feature, accuracy drops meaningfully; without random dilation sampled on an exponential scale, the method loses its ability to capture patterns at multiple frequencies and scales, which is critical to performance [s:031][s:030].

## 1. What Was the Problem?

Time series classification requires detecting discriminative patterns—shapes, frequencies, subseries—within sequences associated with different classes [s:009]. The most accurate methods on the UCR archive (HIVE-COTE, Shapelet Transform, BOSS) achieve high accuracy but at prohibitive computational cost: Shapelet Transform has training complexity $O(n^2 \cdot l^4)$, BOSS has $O(n^2 \cdot l^2)$, and HIVE-COTE is bound by Shapelet Transform's complexity [s:011][s:012][s:013]. Even the more scalable methods—Proximity Forest, TS-CHIEF, InceptionTime—require days of compute across the 85 'bake off' datasets [s:007]. The problem is that high accuracy and high computational complexity have been coupled: methods that focus on a single representation (shape, frequency, or variance) each require their own specialized, expensive machinery [s:004][s:010].

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)

The bottleneck is not accuracy but computational complexity scaling with both dataset size and time series length [s:014]. Shapelet Transform must search for discriminative subseries, requiring quartic complexity in series length [s:012]. BOSS builds a frequency-based dictionary with quadratic complexity in both dimensions [s:011]. HIVE-COTE ensembles these expensive methods together [s:013]. Even InceptionTime, a deep convolutional neural network, requires GPU training and still takes more than 6 days total across all 85 datasets [s:007]. The deeper issue is that existing methods focus on a single type of feature—shape, frequency, or variance—each requiring its own specialized technique, rather than using a single mechanism that can capture many feature types simultaneously [s:004][s:010]. Convolutional kernels can capture shapes, frequency information, and scale-invariant patterns all in one mechanism, but learning good kernels via gradient descent is expensive and difficult on small datasets [s:020][s:021][s:023].

## 3. What Solution Worked

ROCKET transforms each time series using a large number (default 10,000) of random convolutional kernels, where every aspect of each kernel is random: length sampled from {7, 9, 11}, weights from $\mathcal{N}(0,1)$ (mean-centered), bias from $\mathcal{U}(-1,1)$, dilation sampled exponentially on a scale up to the input length, and padding decided randomly [s:028][s:035][s:036][s:037][s:038]. From each kernel's feature map, ROCKET extracts exactly two scalar features: the maximum value (equivalent to global max pooling) and the proportion of positive values (ppv) [s:041]. These $2k$ features are then fed into a ridge regression classifier (or logistic regression for very large datasets) [s:028]. The method requires only a single CPU core, uses no GPU, and has training complexity linear in both time series length and number of training examples [s:008].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)

1. **Generate random kernels with maximal diversity.** Each kernel gets a random length from {7, 9, 11}, random weights from a normal distribution (mean-centered), random bias from $\mathcal{U}(-1,1)$, random dilation on an exponential scale $d = \lfloor 2^x \rfloor$ where $x \sim \mathcal{U}(0, A)$, and a random decision on whether to pad [s:035][s:036][s:037][s:038]. This massive variety ensures that even though any single random kernel captures only approximate features, the ensemble collectively covers shapes, frequencies, and scales [s:005][s:029].

2. **Convolve each kernel with each time series.** The convolution is a sliding dot product with stride 1 and no nonlinearity applied [s:039][s:041]. Dilation spreads the kernel over the input, allowing it to match patterns at different scales—larger dilations capture lower frequencies, smaller dilations capture higher frequencies [s:021][s:037].

3. **Extract two aggregate features per kernel.** The maximum of the feature map captures whether and how strongly a pattern is present (analogous to global max pooling). The proportion of positive values (ppv) captures how much of the time series matches the pattern [s:041][s:042]. The ppv is the single most critical element for accuracy—it lets the classifier weight the prevalence of a pattern, not just its peak intensity [s:031].

4. **Train a linear classifier on the $2k$ features.** Ridge regression is used by default because it has fast cross-validation for its single regularization hyperparameter; logistic regression with SGD is used when training examples substantially exceed the number of features [s:028]. The only hyperparameter is the number of kernels $k$, with a tradeoff between accuracy and computation time [s:032].

5. **Result: linear complexity, state-of-the-art accuracy.** Training complexity is linear in both time series length and number of training examples [s:008]. On the largest dataset (ElectricDevices, 8,926 examples), ROCKET trains in 6 minutes versus 7 hours 46 minutes for InceptionTime on GPUs [s:006]. On the longest series dataset (HandOutlines, length 2,709), ROCKET trains in 4 minutes 52 seconds versus 8 hours 10 minutes for InceptionTime [s:007].

## 5. Concrete Walkthrough / Core Equation

[d:toy_check] Consider a tiny time series $X = [1, -1, 2, -2, 1]$ and a single random kernel $\omega = [1, -1, 0.5]$ with dilation $d = 1$ and no padding. The convolution slides the kernel across $X$: at position 0, the dot product is $1\cdot1 + (-1)\cdot(-1) + 0.5\cdot2 = 1 + 1 + 1 = 3$; at position 1, it is $1\cdot(-1) + (-1)\cdot2 + 0.5\cdot(-2) = -1 - 2 - 1 = -4$; at position 2, it is $1\cdot2 + (-1)\cdot(-2) + 0.5\cdot1 = 2 + 2 + 0.5 = 4.5$. The feature map is $[3, -4, 4.5]$. The max is $4.5$ and the ppv is $2/3$ (two out of three values are positive). This matches the ROCKET formula: max captures peak pattern match, ppv captures pattern prevalence [s:041][s:042].

```python
# [d:toy_check]
import numpy as np

X = np.array([1.0, -1.0, 2.0, -2.0, 1.0])
kernel = np.array([1.0, -1.0, 0.5])
d = 1  # dilation

# Dilated convolution (stride 1, no padding)
l_input = len(X)
l_kernel = len(kernel)
out_len = (l_input - (l_kernel - 1) * d - 1) + 1  # = 3
feature_map = np.zeros(out_len)
for i in range(out_len):
    indices = [i + j * d for j in range(l_kernel)]
    feature_map[i] = np.dot(X[indices], kernel)

# Verify feature map
assert np.allclose(feature_map, [3.0, -4.0, 4.5]), f"Got {feature_map}"

# ROCKET features
max_val = np.max(feature_map)
ppv = np.sum(feature_map > 0) / len(feature_map)

assert np.isclose(max_val, 4.5), f"Max should be 4.5, got {max_val}"
assert np.isclose(ppv, 2.0 / 3.0), f"PPV should be 2/3, got {ppv}"
```

## 6. Verification & Where It Breaks

ROCKET's accuracy is validated on the full 85-dataset UCR archive, with a deliberate split into 40 'development' datasets for tuning and 45 'holdout' datasets for evaluation to avoid overfitting [s:034]. The kernel parameters (length set, weight distribution, bias distribution, dilation scale) were determined on the development set, and the authors show that several alternative configurations produce similar accuracy, suggesting the method generalizes well and the parameters are relatively 'uninformative' in the Bayesian sense [s:040]. Scalability is verified up to 1 million time series, where ROCKET trains in 1 hour 15 minutes (or under 1 minute in a restricted variant at slightly lower accuracy), compared to more than 16 hours for Proximity Forest [s:008]. The method could break down when: (1) the number of kernels $k$ is too small, reducing the diversity of captured features [s:032]; (2) datasets require extremely fine-grained temporal reasoning that random kernels cannot approximate, though the authors argue the massive variety compensates [s:005]; (3) the linear classifier on $2k$ features becomes insufficient if the feature space is too high-dimensional relative to training examples, which is why they switch to logistic regression with SGD for very large datasets [s:028].
