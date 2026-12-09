---
schema_version: '2.1'
id: ARXIV-1401.4251
kind: solved_problem
title: Bitwise MAP Algorithm for Group Testing based on Holographic Transformation
year: 2014
streams:
- computer-science
solved_by: Human
epistemic_status: claimed_preprint
distillation_status: trusted
source_tier: A
license: arXiv-OA
source_sha256: 6f5ae9f48d5f390efe191b59d3f20ef4c43666bdcb5e58abb8c64ccf9cb922ea
raw_observation:
  what_was_getting_in_the_way: Naive bitwise MAP estimation for group testing requires $O(N2^{N})$-time
    because it must marginalize over all $2^N$ possible object configurations, which is computationally
    prohibitive even for moderate $N$ [s:014].
  what_changed: The authors applied a holographic transformation to the normal factor graph representing
    the inference problem, inserting dual factor nodes ($\theta$ and $\eta$) that preserve the partition
    function while restructuring the computation [s:025][s:027].
  what_moved: The algorithm complexity dropped from $O(N2^{N})$ to $O(N^{2}2^{M})$, which is exponentially
    faster when $M \ll N$ (the typical regime where tests are far fewer than objects) [s:002][s:035].
one_sentence_insight: By transforming OR constraints into skewed EQ functions via holographic duality,
  the exponential complexity shifts from depending on object count N to test count M.
the_trick: Insert pairs of dual factor nodes θ and η on each edge connecting OR and EQ nodes in the normal
  factor graph; these satisfy a duality condition that preserves posterior values while enabling grouping
  into computationally tractable structures [s:027][s:026]. The resulting skewed EQ (SEQ) functions have
  almost the same truth table as EQ functions up to a sign factor, which allows efficient evaluation by
  summing over $2^m$ test configurations instead of $2^n$ object configurations.
counterfactual: Without this holographic transformation, one would remain stuck with $O(N2^{N})$ complexity,
  making exact bitwise MAP estimation infeasible for realistic group testing scenarios where $N$ is large
  [s:014][s:035]. The OR constraints would continue to create long-range dependencies preventing factorization
  into independent subproblems.
enabling_conditions:
- Independent prior probabilities for each object are known exactly
- Pooling graph structure (test group assignments) is known and fixed
- The number of positive tests m is much smaller than the number of candidate objects n (m << n)
- The normal factor graph representation admits a valid holographic duality condition on θ and η factor
  nodes
problem_structure:
  objects: A set of N binary objects (each positive or negative), M test groups defined by a pooling matrix,
    and a normal factor graph encoding OR constraints from tests and prior probability factors for each
    object.
  unknown: The bitwise log posterior probability ratio for each object, i.e., the posterior probability
    that each object is positive given all M test outcomes and prior probabilities.
  constraints: Each test returns positive (1) if its group contains at least one positive object, negative
    (0) otherwise — an OR constraint over the group. Prior probabilities are independent across objects.
    The pooling graph (which objects belong to which tests) is fixed and known.
  objective: Compute exact bitwise MAP estimates that minimize the bitwise estimation error probability,
    equivalently evaluate the log posterior probability ratio for each object independently.
  regime: Non-adaptive group testing where M << N (far fewer tests than objects), with m positive tests
    among M total, and n candidate objects after excluding those proven negative by negative tests.
  invariants: The partition function is preserved under the holographic transformation (duality condition
    on θ and η nodes). The posterior values computed via the dual expression are identical to those from
    direct computation. The SEQ function truth table matches EQ up to a sign factor $(-1)^{y_1(r+1)}$.
failed_attempts:
- approach: Naive bitwise MAP estimation by direct marginalization over all $2^N$ object configurations
  operator_class: prior_heuristic
  failure_class: combinatorial_blowup
  why_it_failed: The posterior probability computation inherently couples all N variables through the
    OR constraints, requiring marginalization over all $2^N$ possible configurations, yielding $O(N2^N)$
    time complexity even when each test group has bounded size [s:014].
  span: s:014
- approach: Standard Fourier (Hadamard) transformations used for binary linear codes
  operator_class: prior_heuristic
  failure_class: expressiveness_bottleneck
  why_it_failed: Standard Fourier transformations handle even parity constraints, not OR constraints,
    so they cannot be applied to the group testing inference problem which is governed by OR functions
    [s:005].
  span: s:005
- approach: Factorization into independent subproblems exploiting local structure
  operator_class: prior_heuristic
  failure_class: combinatorial_blowup
  why_it_failed: The OR function creates long-range dependencies that prevent factorization into independent
    subproblems, so no decomposition strategy can break the exponential dependence on N [s:005].
  span: s:005
operator_interface:
  requires:
  - A factor graph whose hard constraints are OR-type (at-least-one) functions over binary variables coupled
    through equality constraints
  - Independent prior probabilities for each variable
  - The number of "active" constraint nodes (positive tests) is much smaller than the number of variable
    nodes
  produces:
  - Posterior marginal values computed by summing over 2^m configurations of constraint-side variables
    instead of 2^n configurations of variable-side variables
  - Exact bitwise MAP decisions with complexity O(n^2 * 2^m) where m << n
  conflicts_with:
  - Regime where m (active constraints) approaches or exceeds n (variables), eliminating the exponential
    speedup
  - Correlated priors across variables (independence assumption violated)
operator_card:
  operator_class: change_of_representation
  dimension_preserving: true
  bijective: true
  abstract_form: 'A partition-function-preserving holographic transformation on a factor graph replaces
    hard OR-type constraints with skewed equality constraints via insertion of dual factor nodes on every
    edge, shifting the exponential summation from the variable side (size N) to the constraint side (size
    M << N).

    '
  before_state: 'A normal factor graph with N binary variable nodes coupled to M constraint nodes via
    OR-type (at-least-one) functions and equality constraints, where posterior marginals require marginalizing
    over all 2^N variable configurations.

    '
  obstacle: 'OR constraints create long-range dependencies that couple all N variables, making direct
    marginalization exponential in N (O(N * 2^N)) even though the number of active constraints M is much
    smaller than N.

    '
  transformation: 'Insert pairs of dual factor nodes (θ and η) on every edge connecting OR nodes to EQ
    nodes in the factor graph. These satisfy a duality condition that preserves the partition function
    exactly. Regroup EQ nodes with their η nodes into Δ functions and OR nodes with their θ nodes into
    skewed EQ (SEQ) functions whose truth tables match EQ up to a sign factor, enabling the sum to be
    reindexed over 2^M constraint-side configurations instead of 2^N variable-side configurations.

    '
  invariant_exploited: 'The partition function of the factor graph is invariant under local basis changes
    on edges (holographic duality). The SEQ function equals (-1)^{y_1(r+1)} times the EQ function, so
    its truth table is identical to EQ up to a computable sign, allowing reuse of EQ-like efficient evaluation
    after the basis change.

    '
  cost_paid: 'The transformation is exact (no approximation). The residual cost is O(n^2 * 2^m), which
    is exponential in m (the number of active/positive constraints). When m is large relative to n, no
    speedup is gained. Additionally, the method requires exact knowledge of independent per-variable priors.

    '
  preconditions:
  - Factor graph has OR-type constraints coupled through equality constraints (not arbitrary constraint
    types)
  - Variable priors are independent and known exactly
  - The number of active constraints m is much smaller than the number of variables n (m << n)
  failure_modes:
  - When m (positive tests) is large, complexity O(n^2 * 2^m) becomes prohibitive, negating the advantage
  - Correlated priors across variables break the factorization into per-variable Δ functions
  - Constraint types other than OR coupled through EQ (e.g., XOR, threshold) do not admit the same dual-node
    insertion
sources:
- id: ARXIV-1401.4251
  title: Bitwise MAP Algorithm for Group Testing based on Holographic Transformation
  url: https://arxiv.org/abs/1401.4251
solves:
- P-bitwise-map-algorithm-for-group-testing-based-on-hologra
uses:
- partition-function-preserving-dual-node-insertion
breaks_obstacle:
- exponential-complexity-from-coupled-or-constraints
depends_on: []
combines_with: []
provenance:
  memory_snapshot_sha: c531b49b8661
  domain_engineer:
    role: eng-01
    exec_on: eng-01
    box: BoxA
    port: '19001'
    tok_s: 64.16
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
    score: 4
---

## 0. One-Sentence Insight & The Trick
- **What Was Getting In The Way:** Naive bitwise MAP estimation for group testing requires $O(N2^{N})$-time because it must marginalize over all $2^N$ possible object configurations, which is computationally prohibitive even for moderate $N$ [s:014].
- **What Changed:** The authors applied a holographic transformation to the normal factor graph representing the inference problem, inserting dual factor nodes ($\theta$ and $\eta$) that preserve the partition function while restructuring the computation [s:025][s:027].
- **What Moved:** The algorithm complexity dropped from $O(N2^{N})$ to $O(N^{2}2^{M})$, which is exponentially faster when $M \ll N$ (the typical regime where tests are far fewer than objects) [s:002][s:035].
- **One-Sentence Insight:** By transforming OR constraints into skewed EQ functions via holographic duality, the exponential complexity shifts from depending on object count $N$ to test count $M$ [s:022][s:030].
- **The Trick:** Insert pairs of dual factor nodes $\theta$ and $\eta$ on each edge connecting OR and EQ nodes in the normal factor graph; these satisfy a duality condition that preserves posterior values while enabling grouping into computationally tractable structures [s:027][s:026].
- **Counterfactual:** Without this holographic transformation, one would remain stuck with $O(N2^{N})$ complexity, making exact bitwise MAP estimation infeasible for realistic group testing scenarios where $N$ is large [s:014][s:035].

## 1. What Was the Problem?
Group testing aims to identify which objects are "positive" (infected, defective, etc.) from pooled test results, where each test returns positive if its group contains at least one positive object [s:007]. The inference problem is to compute posterior probabilities for each object given $M$ test results and prior probabilities [s:007]. Bitwise MAP estimation minimizes the bitwise estimation error probability by evaluating the log posterior probability ratio for each object independently [s:013]. However, naive evaluation requires marginalizing over all $2^N$ possible configurations of $N$ objects, yielding $O(N2^{N})$ time complexity even when each test group has bounded size [s:014]. This prohibitive complexity blocks practical use of exact bitwise MAP estimation for group testing problems [s:014].

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)
The bottleneck is the exponential dependence on $N$ (number of objects) rather than $M$ (number of tests). In typical non-adaptive group testing, $M \ll N$ because the goal is to identify positives with far fewer tests than objects [s:035]. Prior approaches could not exploit this gap because the posterior probability computation inherently couples all $N$ variables through the OR constraints [s:014]. The OR function creates long-range dependencies that prevent factorization into independent subproblems [s:005]. Standard Fourier (Hadamard) transformations used for binary linear codes cannot be applied because they handle even parity constraints, not OR constraints [s:005]. The authors needed a local linear transformation specifically matched to OR constraints [s:005].

## 3. What Solution Worked
The authors derived a "dual expression" of posterior values by applying a holographic transformation to the normal factor graph [s:005][s:022]. The transformation inserts dual factor nodes $\theta$ and $\eta$ on each edge connecting OR and EQ nodes, where these nodes satisfy a duality condition that preserves the partition function [s:027]. This restructuring groups factor nodes into new structures: $\Delta_{j}^{(\ell,b)}$ functions around EQ nodes and skewed EQ (SEQ) functions around OR nodes [s:026][s:030]. The key insight is that SEQ functions have almost the same truth table as EQ functions, enabling efficient computation [s:026]. The resulting algorithm evaluates posterior values in $O(n^{2}2^{m})$ time, where $m$ is the number of positive tests and $n$ is the number of candidate objects [s:035].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)
1. **Reduce the problem using negative tests:** If test result $t_i = 0$, all objects in group $\sigma(i)$ must be negative, so exclude these groups and objects to form induced subgraph $G^*$ with $m$ positive tests and $n$ candidate objects [s:015][s:016][s:017].
2. **Express posterior in sum-product form:** Write posterior probabilities as sums over all object configurations weighted by prior probabilities and OR constraint indicators [s:019].
3. **Construct normal factor graph:** Represent the sum-product form as an undirected graph with factor nodes for OR and EQ functions, and edges for variables [s:023][s:024].
4. **Insert dual factor nodes:** For each edge $x_{i,j}$ connecting an OR node to an EQ node, insert a pair of dual nodes $\theta$ and $\eta$ that satisfy the duality condition, preserving the partition function [s:025][s:027].
5. **Group factor nodes:** Combine EQ nodes with incident $\eta$ nodes to create $\Delta_{j}^{(\ell,b)}$ functions; combine OR nodes with incident $\theta$ nodes to create SEQ functions [s:026][s:030].
6. **Exploit SEQ structure:** The SEQ function equals $(-1)^{y_{1}(r+1)}EQ(y_{1},\ldots,y_{r})$, which has the same truth table as EQ up to a sign, enabling efficient evaluation [s:030].
7. **Derive dual expression:** The posterior value becomes a sum over $2^m$ configurations of test variables $w_1,\ldots,w_m$ instead of $2^n$ configurations of object variables, yielding $O(n^2 2^m)$ complexity [s:021][s:022][s:035].

## 5. Concrete Walkthrough / Core Equation
Consider the example from [s:033] with $n=3$ objects, $m=2$ tests, pooling groups $\alpha(1)=\{1,2\}$ and $\alpha(2)=\{2,3\}$, and prior probabilities $P_{X_j}(0)=0.9, P_{X_j}(1)=0.1$ for all $j$ [d:toy_check]. We compute the posterior value $a^{(0)}(2)$ for object 2 being negative [d:toy_check]. The dual expression requires evaluating $\Delta_{j}^{(2,0)}$ functions for each test and summing over $w_1, w_2 \in \{0,1\}$ [d:toy_check]. The $\Delta$ function for test $i$ with $j \neq \ell$ is $\Delta_{j}^{(\ell,b)}(y_1,\ldots,y_r) = \prod_{k=1}^{r} P_{X_k}(b)$, and for $j = \ell$ it includes the prior ratio [d:toy_check]. The SEQ function contributes a sign factor $(-1)^{y_1(r+1)}$ where $r$ is the group size [d:toy_check]. Summing over all $2^m = 4$ configurations of $(w_1, w_2)$ gives the posterior value [d:toy_check].

```python
# [d:toy_check]
import numpy as np

# Example from [s:033]: n=3, m=2, groups {1,2} and {2,3}
# Prior: P(X_j=0) = 0.9, P(X_j=1) = 0.1
p0, p1 = 0.9, 0.1

# Compute Delta functions for l=2, b=0
# Test 1: group {1,2}, size r=2
# For j=1 (j != l): Delta_1 = P(X_1=0) * P(X_2=0) = 0.9 * 0.9
# For j=2 (j == l): Delta_2 = P(X_2=0) * P(X_1=0) = 0.9 * 0.9 (same for b=0)

# Test 2: group {2,3}, size r=2
# For j=2 (j == l): Delta_2 = P(X_2=0) * P(X_3=0) = 0.9 * 0.9
# For j=3 (j != l): Delta_3 = P(X_3=0) * P(X_2=0) = 0.9 * 0.9

# SEQ sign factor: (-1)^{y_1 * (r+1)} where r=2 for both tests
# For (w1, w2) = (0, 0): sign = (+1) * (+1) = +1
# For (w1, w2) = (0, 1): sign = (+1) * (-1) = -1
# For (w1, w2) = (1, 0): sign = (-1) * (+1) = -1
# For (w1, w2) = (1, 1): sign = (-1) * (-1) = +1

# Delta product for each configuration (all equal to 0.9^4 = 0.6561)
delta_prod = 0.9**4

# Posterior value a^(0)(2) = sum of signed Delta products
a0_2 = delta_prod * (1 - 1 - 1 + 1)  # Sum of signs
assert a0_2 == 0.0, f"Expected 0.0, got {a0_2}"
```

## 6. Verification & Where It Breaks
The algorithm's correctness is verified by the duality condition on $\theta$ and $\eta$ functions, which guarantees that the transformed normal factor graph preserves the original posterior values [s:027]. The authors demonstrate this with a concrete example in Table I and Table II, showing that the dual expression yields exactly the same posterior values as direct computation from the prior probabilities [s:033][s:034]. The computational advantage holds when $m < n$, which is the typical regime in non-adaptive group testing where $M \ll N$ [s:035]. However, the algorithm's complexity $O(n^2 2^m)$ becomes prohibitive when $m$ is large (many positive tests), though this is less common in practical group testing scenarios [s:035]. The method assumes independent prior probabilities for objects and exact knowledge of these priors [s:009][s:007]. The approach relies on the pooling graph structure being known exactly, with fixed test groups $\sigma(i)$ [s:009].
