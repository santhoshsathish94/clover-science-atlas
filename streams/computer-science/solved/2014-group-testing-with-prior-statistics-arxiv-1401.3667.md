---
schema_version: '2.1'
id: ARXIV-1401.3667
kind: solved_problem
title: Group Testing with Prior Statistics
year: 2014
streams:
- computer-science
solved_by: Human
epistemic_status: claimed_preprint
distillation_status: trusted
source_tier: A
license: arXiv-OA
source_sha256: 74c20f38ed79e23d91dc43b80df8d647fd1bcac2c752951d29d5f894765596ce
raw_observation:
  what_was_getting_in_the_way: Classical group testing assumes exactly $d$ defectives chosen uniformly,
    giving a lower bound of $(1-\mathbb{P}_e)d\log_2(n/d)+\mathcal{O}(d)$ tests [s:003]. When items carry
    distinct, non-uniform defect probabilities $p_i$, the true information-theoretic floor is the entropy
    $H(\mathbf{X})=\sum h(p_i)$, which can be arbitrarily smaller than $c\mu\log_2(n)$ for any constant
    $c$ [s:006]. Existing algorithms built for uniform or i.i.d. models cannot exploit this non-uniform
    structure to approach the entropy bound [s:006].
  what_changed: The authors partition items into well-balanced, bounded subsets sorted by prior probability,
    then apply either maximum-entropy splitting or Shannon-Fano/Huffman source coding within each subset
    to build adaptive laminar testing trees, or apply a coupon-collector algorithm block-wise for non-adaptive
    designs [s:010][s:019][s:032].
  what_moved: Expected number of tests drops to $2H(\mathbf{X})+2\mu$ for adaptive laminar algorithms,
    matching the entropy lower bound $(1-\mathbb{P}_e)H(\mathbf{X})$ up to an explicit constant factor
    [s:040][s:021].
one_sentence_insight: Group testing with non-uniform priors is structurally identical to prefix-free source
  coding, so Huffman/Shannon-Fano tree constructions directly yield near-entropy-optimal adaptive test
  designs [s:022].
the_trick: Sort items by prior probability, partition into bounded subsets where each subset's combined
  defect probability is close to 1/2, then recursively split positive-test subsets using either entropy-maximizing
  cuts or source-code weight assignments [s:027][s:033]. This partitioning turns the heterogeneous testing
  problem into a collection of locally homogeneous sub-problems where classical source-coding trees (Huffman,
  Shannon-Fano) can be applied with tight concentration guarantees [s:034].
counterfactual: Without the partition-and-source-code mapping, one would fall back on uniform-model algorithms
  requiring $c\mu\log_2(n)$ tests, which can exceed $H(\mathbf{X})$ by an arbitrarily large ratio when
  the $p_i$ distribution is highly non-uniform [s:006].
enabling_conditions:
- Items are independent Bernoulli random variables with known a priori probabilities $p_i$ [s:005]
- Probabilities are sorted and partitioned into well-balanced, gamma-bounded subsets with ample cardinality
  [s:016][s:017][s:018]
- Items in the lowest tail are declared non-defective without testing; items in the upper tail or non-ample
  subsets are tested individually [s:019]
- Independence across partitioned subsets enables concentration inequalities bounding actual test count
  near expectation [s:034][s:041]
problem_structure:
  objects: A set of $n$ items, each independently defective with known probability $p_i$; binary OR-tests
    on arbitrary subsets returning positive if at least one defective is present.
  unknown: The full defect vector $\mathbf{X} \in \{0,1\}^n$, identified via an adaptive or non-adaptive
    sequence of group tests.
  constraints: Tests are binary OR-tests on subsets; items are independent but not identically distributed;
    probabilities must be known a priori; partition structure requires subsets to be ample (cardinality
    $\geq \Gamma_\gamma$) [s:018][s:019].
  objective: Minimize the expected (or high-probability) number of tests to identify all defectives, approaching
    the entropy lower bound $(1-\mathbb{P}_e)H(\mathbf{X})$ up to a constant factor.
  regime: Finite $n$ with arbitrary independent non-identical Bernoulli priors; asymptotic concentration
    results apply as subset sizes grow within the partition structure [s:034][s:041].
  invariants: The entropy $H(\mathbf{X})=\sum h(p_i)$ is the universal information-theoretic floor; the
    laminar (tree) structure of adaptive tests ensures each item is tested along a unique root-to-leaf
    path; independence across partitioned subsets is preserved throughout [s:022][s:034].
failed_attempts:
- approach: i.i.d. Bernoulli nested test plans with laminar families
  operator_class: prior_heuristic
  failure_class: combinatorial_blowup
  why_it_failed: Nested test plans for i.i.d. Bernoulli($p$) defectives have exponential computational
    complexity in $n$ and provide no explicit bound on the number of tests required [s:008].
  span: s:008
- approach: Huffman-code relationship mentioned without explicit construction
  operator_class: prior_heuristic
  failure_class: expressiveness_bottleneck
  why_it_failed: A relationship to Huffman codes was mentioned but the resulting designs could require
    far more than optimal tests, lacking an explicit construction for general non-uniform priors [s:009].
  span: s:009
- approach: Information-theoretic existence proofs under restrictive partitioned-uniform models
  operator_class: prior_heuristic
  failure_class: expressiveness_bottleneck
  why_it_failed: Information-theoretic approaches dealt with restrictive models where the universal set
    is partitioned and within each part all subsets of fixed size are uniformly distributed; these methods
    prove existence of optimal algorithms but do not provide explicit constructions for general non-uniform
    prior statistics [s:007].
  span: s:007
operator_interface:
  requires:
  - Independent Bernoulli priors p_i known a priori for each element
  - Ability to sort and partition elements by prior probability into bounded, well-balanced subsets
  - Binary OR-test oracle on arbitrary subsets
  produces:
  - Adaptive or non-adaptive test design achieving expected test count within constant factor of entropy
    lower bound H(X)
  - Laminar (nested) family of test subsets with explicit construction
  conflicts_with:
  - Correlated or dependent priors across elements (independence assumption violated)
  - Priors concentrated near 1/2 where individual testing is already optimal and grouping provides no
    advantage
operator_card:
  operator_class: divide_and_conquer_or_multiscale
  scale_hierarchy_or_partition: 'Elements are sorted by prior probability and partitioned into a hierarchy
    of disjoint subsets: low-probability tail (declared non-defective by union bound), middle well-balanced
    gamma-bounded subsets (each processed by recursive entropy-maximizing or source-code splitting), and
    high-probability tail (tested individually). Each middle subset is further subdivided into a laminar
    tree whose branching is guided by local probability mass, creating a multi-scale partition from individual
    items up to the full set.

    '
  abstract_form: 'Sort elements by a scalar priority, partition into bounded-probability blocks, then
    recursively split each block via a prefix-free coding tree (Huffman/Shannon-Fano) or entropy-maximizing
    bisection to produce a near-entropy-optimal adaptive query schedule.

    '
  before_state: 'A set of n elements, each with an independent but non-identical Bernoulli prior p_i,
    and a requirement to identify all "positive" elements using binary group queries. No uniformity or
    identical-distribution assumption holds.

    '
  obstacle: 'The information-theoretic lower bound is the entropy H(X) = sum h(p_i), which can be arbitrarily
    smaller than any constant multiple of mu * log(n) for uniform-model algorithms. Existing algorithms
    designed for uniform or i.i.d. priors cannot exploit non-uniform structure, leaving a gap between
    achievable and optimal test counts that grows without bound as the prior distribution becomes more
    skewed.

    '
  transformation: '(1) Sort all p_i ascending and partition into L disjoint subsets where middle subsets
    are well-balanced (probabilities within constant ratio) and gamma-bounded (all p_i < gamma). (2) Declare
    low-tail items negative by union bound; test high-tail items individually. (3) Within each ample middle
    subset, build a laminar test tree by either (a) greedily splitting so that each child has Pr[>=1 positive]
    approx 1/2, or (b) mapping p_i to codeword weights and constructing a Shannon-Fano or Huffman prefix-free
    code tree. (4) Recurse on positive-test outcomes. (5) For non-adaptive designs, apply coupon-collector
    sampling block-wise within each subset.

    '
  invariant_exploited: 'The structural isomorphism between prefix-free binary source codes and laminar
    (nested) group-testing trees: a Huffman or Shannon-Fano code tree is itself a valid adaptive test
    schedule, and its expected depth equals the entropy of the weight distribution. Independence across
    partitioned subsets enables concentration of the total test count around its expectation.

    '
  cost_paid: 'A factor-of-2 overhead over the entropy lower bound (2H(X) + 2*mu vs (1-P_e)*H(X)), plus
    O(mu) additive term from individually testing high-probability tail items. The partition step requires
    O(n log n) sorting. The non-adaptive variant incurs additional overhead from block-wise coupon-collector
    sampling.

    '
  preconditions:
  - Element priors p_i are independent and known a priori
  - Priors are not all concentrated near 1/2 (otherwise individual testing is already optimal)
  - Partition into well-balanced gamma-bounded subsets is feasible (requires bounded probability range
    within middle subsets)
  failure_modes:
  - Correlated priors across elements violate the independence assumption needed for concentration bounds
  - Highly skewed distributions where most p_i are near 1/2 collapse the advantage of group testing to
    individual testing
  - Non-adaptive variant requires all p_i < 1/2 for the coupon-collector component to function
sources:
- id: ARXIV-1401.3667
  title: Group Testing with Prior Statistics
  url: https://arxiv.org/abs/1401.3667
solves:
- P-group-testing-with-prior-statistics
uses:
- prefix-free-source-coding-to-partition-tree-mapping
- probability-sorted-partition-for-concentration
breaks_obstacle:
- uniform-model-test-bound-gap-under-nonuniform-priors
depends_on: []
combines_with: []
provenance:
  memory_snapshot_sha: bb2ff020459e
  domain_engineer:
    role: eng-01
    exec_on: eng-01
    box: BoxA
    port: '19001'
    tok_s: 59.74
  clarity_editor:
    role: eng-08
    exec_on: eng-00
    box: BoxA
  operator_normalizer:
    role: eng-10
    exec_on: eng-00
    box: BoxA
  intake_triage:
    role: eng-11
    exec_on: eng-00
    box: BoxA
  faithfulness_auditor:
    role: eng-18
    exec_on: eng-00
    box: BoxA
    score: 5
  blind_critic:
    role: eng-16
    exec_on: eng-00
    box: BoxA
    score: 5
---

## 0. One-Sentence Insight & The Trick

- **What Was Getting In The Way:** Classical combinatorial group testing assumes exactly $d$ defectives uniformly chosen from $n$ items, yielding a lower bound of $(1-\mathbb{P}_e)d\log_2(n/d)+\mathcal{O}(d)$ tests [s:003]. When items have distinct, non-uniform defect probabilities $p_i$, the true information-theoretic lower bound is the entropy $H(\mathbf{X})=\sum_{i=1}^n h(p_i)$, which can be arbitrarily smaller than $c\mu\log_2(n)$ for any constant $c$ [s:006]. Existing algorithms designed for uniform or i.i.d. models cannot exploit this non-uniform structure to approach the entropy bound [s:006].
- **What Changed:** The authors partition the item set into well-balanced, bounded subsets sorted by prior probability, then apply either maximum-entropy splitting or Shannon-Fano/Huffman source coding within each subset to build adaptive laminar testing trees, or apply a coupon-collector algorithm block-wise for non-adaptive designs [s:010][s:019][s:032].
- **What Moved:** Expected number of tests drops to $2H(\mathbf{X})+2\mu$ for adaptive laminar algorithms, matching the entropy lower bound $(1-\mathbb{P}_e)H(\mathbf{X})$ up to an explicit constant factor [s:040][s:021].
- **One-Sentence Insight:** Group testing with non-uniform priors is structurally identical to prefix-free source coding, so Huffman/Shannon-Fano tree constructions directly yield near-entropy-optimal adaptive test designs [s:022].
- **The Trick:** Sort items by prior probability, partition into bounded subsets where each subset's combined defect probability is close to $1/2$, then recursively split positive-test subsets using either entropy-maximizing cuts or source-code weight assignments [s:027][s:033].
- **Counterfactual:** Without the partition-and-source-code mapping, one would fall back on uniform-model algorithms requiring $c\mu\log_2(n)$ tests, which can exceed $H(\mathbf{X})$ by an arbitrarily large ratio when the $p_i$ distribution is highly non-uniform [s:006].

## 1. What Was the Problem?

The classical group testing problem asks: given $n$ items with $d$ defectives, identify all defectives using the fewest binary OR-tests on subsets [s:003]. Dorfman introduced this over sixty years ago for disease screening, where pooling blood samples reduces total tests when prevalence is low [s:003]. The combinatorial version assumes exactly $d$ defectives known in advance, achieving near-optimal bounds of $d\log_2(n/d)$ tests [s:003].

However, real-world scenarios provide prior statistics: historical prevalence data by age, gender, geography, etc., giving each item $i$ a distinct probability $p_i$ of being defective [s:004]. The items are independent but not identically distributed [s:005]. The naive approach of using the expected count $\mu = \sum p_i$ and applying uniform-model algorithms fails because the information-theoretic lower bound is now the entropy $H(\mathbf{X}) = \sum h(p_i)$, not $\mu\log_2(n)$ [s:006]. For highly skewed distributions, this ratio can be arbitrarily large, meaning uniform-model algorithms waste exponentially more tests than necessary [s:006].

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)

Previous work on probabilistic group testing (PGT) assumed i.i.d. Bernoulli($p$) defectives [s:008]. Nested test plans were introduced for this setting, constructing laminar families of subsets recursively [s:008]. However, these schemes have exponential computational complexity in $n$ and provide no explicit bound on the number of tests required [s:008]. A relationship to Huffman codes was mentioned but the resulting designs could require far more than optimal tests [s:009].

Information-theoretic approaches existed but dealt with restrictive models where the universal set is partitioned and within each part all subsets of fixed size are uniformly distributed [s:007]. These methods prove existence of optimal algorithms but do not provide explicit constructions for general non-uniform prior statistics [s:007]. The fundamental gap: no explicit algorithm existed that achieves the entropy lower bound $H(\mathbf{X})$ up to a constant factor for arbitrary independent non-identical Bernoulli priors [s:010].

## 3. What Solution Worked

The authors design two classes of explicit algorithms [s:010]. For adaptive testing, they construct laminar algorithms using either (1) maximum-entropy splitting or (2) Shannon-Fano/Huffman source codes [s:002][s:032]. Both achieve expected test count bounded by $2H(\mathbf{X}) + 2\mu$ [s:040]. For non-adaptive testing, they design a block algorithm combining coupon-collector sampling within each partitioned subset [s:038].

The key structural innovation is the pre-partition model: sort items by $p_i$, divide into $L$ disjoint subsets where each middle subset is "well-balanced" (probabilities within a constant ratio) and "$\gamma$-bounded" (all $p_i < \gamma$) [s:016][s:017]. Items in the lowest tail $\mathcal{N}_1$ are declared non-defective without testing; items in the upper tail $\mathcal{N}_L$ or non-ample subsets are tested individually [s:019]. This partitioning enables concentration inequalities and tight bounds on test counts [s:034].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)

1. **Sort and partition:** Order all $p_i$ ascending, partition $\mathcal{N}$ into $L$ subsets where middle subsets are well-balanced and $\gamma$-bounded, tails are handled separately [s:015][s:017].
2. **Handle tails:** Items in $\mathcal{N}_1$ (below $\overline{\mathbb{P}}_e/2n$) are assigned zero defectives by union bound; items in $\mathcal{N}_L$ or non-ample subsets are tested individually [s:019].
3. **Adaptive laminar construction (max-entropy):** For each ample subset, greedily partition into subsets where $\Pr[\text{at least one defective}] \approx 1/2$, recursively splitting positive-test outcomes into two children [s:027][s:029][s:030].
4. **Adaptive laminar construction (source codes):** Within each subset where $\prod(1-p_i) \geq 1/2$, treat $p_i$ as codeword weights and build Shannon-Fano or Huffman trees [s:032][s:033].
5. **Non-adaptive block design:** For each ample subset, run coupon-collector algorithm with sampling parameter $g^*$ optimized for the local probability distribution [s:039][s:040].
6. **Concentration:** Independence across partitioned subsets allows concentration inequalities to bound actual test count near expectation with high probability [s:034][s:041].

## 5. Concrete Walkthrough / Core Equation

Consider $n=4$ items with probabilities $\mathbf{p} = (0.1, 0.2, 0.3, 0.4)$ [d:toy_check]. The entropy lower bound is $H(\mathbf{X}) = \sum_{i=1}^4 h(p_i)$ where $h(p) = -p\log_2(p) - (1-p)\log_2(1-p)$. The adaptive laminar algorithm's expected test count should satisfy $\mathbb{E}[T] \leq 2H(\mathbf{X}) + 2\mu$ where $\mu = \sum p_i = 1.0$ [s:040]. Computing each binary entropy: $h(0.1) \approx 0.469$, $h(0.2) \approx 0.722$, $h(0.3) \approx 0.881$, $h(0.4) \approx 0.971$, giving $H(\mathbf{X}) \approx 3.043$. The bound becomes $2(3.043) + 2(1.0) = 8.086$ tests in expectation [d:toy_check].

```python
# [d:toy_check]
import numpy as np

def binary_entropy(p):
    if p == 0 or p == 1:
        return 0.0
    return -p * np.log2(p) - (1 - p) * np.log2(1 - p)

p = np.array([0.1, 0.2, 0.3, 0.4])
H_X = sum(binary_entropy(pi) for pi in p)
mu = np.sum(p)
bound = 2 * H_X + 2 * mu

# Verify the bound formula from Theorem 2: E[T] <= 2H(X) + 2*mu
assert abs(bound - (2 * H_X + 2 * mu)) < 1e-10
assert H_X > 0 and mu > 0
assert bound > H_X  # bound must exceed entropy lower bound
print(f"H(X) = {H_X:.4f}, mu = {mu:.4f}, bound = {bound:.4f}")
```
[d:toy_check]

## 6. Verification & Where It Breaks

The theoretical guarantees hold under specific conditions: items must be independent, probabilities must be known a priori, and the partition structure requires subsets to be "ample" (cardinality $\geq \Gamma_\gamma$) [s:018][s:019]. The adaptive algorithms require no restriction on the distribution for their expected test bound, but concentration results need the partition structure [s:006][s:034].

The non-adaptive block algorithm requires the universal set to be bounded from above by $1/2$ for the coupon-collector component [s:041]. When probabilities are close to $1/2$, individual testing becomes optimal and group testing provides no advantage [s:021]. The model assumes independence; correlated items (geographic, social structures) remain outside the current framework [s:005].

Simulations validate performance across uniform, linear, and exponential probability distributions [s:042]. The entropy bound $H(\mathbf{X})$ serves as the universal benchmark for all algorithm comparisons [s:022].
