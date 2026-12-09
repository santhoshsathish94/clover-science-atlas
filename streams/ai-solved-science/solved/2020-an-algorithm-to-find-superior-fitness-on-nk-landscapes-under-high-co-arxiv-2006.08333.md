---
schema_version: '2.1'
id: ARXIV-2006.08333
kind: solved_problem
title: 'An Algorithm to find Superior Fitness on NK Landscapes under High Complexity:
  Muddling Through'
year: 2020
streams:
- ai-solved-science
solved_by: AI+Human
epistemic_status: replicated
distillation_status: trusted
source_tier: A
license: arXiv-OA
source_sha256: f068a55cb54c0c484c73605fa05acdb1ac92eb0ef2dba42c192c80984b210a7b
one_sentence_insight: Evaluating moves by cluster-level aggregate fitness instead
  of single-node fitness lets a search traverse valleys and reach superior peaks on
  high-complexity NK landscapes.
the_trick: Partition N decision elements into clusters, then accept a node flip only
  if the sum of fitness contributions of the focal node's cluster co-members improves,
  rather than checking the single node's own fitness. Because the acceptance criterion
  is cluster-local, the walk can drift through lower-fitness configurations and access
  distant peaks that strictly ascending methods cannot reach, while tracking the best
  configuration seen along the entire path as the final answer.
counterfactual: Without clustering, single-node evaluation under high K is too myopic—steepest
  ascent and centralized search terminate at inferior local peaks, and parallel updating
  still cannot escape the same basins, leaving significant fitness on the table.
enabling_conditions:
- High complexity regime (K >= 8) where the landscape is sufficiently uncorrelated
  with many peaks and valleys
- Partition of decision elements into at least two clusters so that cluster-local
  evaluation diverges from single-node evaluation
- Tracking the best configuration encountered along the entire path, not just the
  final resting point
- Sufficient time budget (e.g., 1000 steps) for the walk to explore distant regions
problem_structure:
  objects: Binary decision configurations of N nodes (each 0 or 1), a fitness matrix
    of 2^(K+1) rows by N columns with uniform random entries, and a partition of nodes
    into clusters.
  unknown: The decision configuration (assignment of 0/1 to all N nodes) that maximizes
    total fitness, which is the sum of each node's fitness contribution divided by
    N.
  constraints: Each node's fitness depends on its own value and K other nodes (cyclic
    neighbors); the number of feasible configurations is 2^N; moves are restricted
    to single-node flips (Hamming-distance-one neighbors).
  objective: Maximize total fitness of the decision configuration, or equivalently
    find configurations of superior fitness compared to competing search algorithms.
  regime: High complexity (K >= 8) where interdependencies are pervasive, the landscape
    is highly uncorrelated, and the number of local peaks is large; N = 20 with 10,000
    landscapes averaged.
  invariants: The total number of nodes N and the interdependence parameter K are
    fixed; each node belongs to exactly one cluster; the fitness matrix is fixed for
    a given landscape instance.
failed_attempts:
- approach: Steepest Ascent (SA)
  operator_class: prior_heuristic
  failure_class: combinatorial_blowup
  why_it_failed: SA compares all Hamming-distance-one neighbors and moves to the one
    with highest fitness, but under high K the landscape has many peaks and the paths
    to the best peaks require traversing lower-fitness valleys that SA cannot accept,
    causing it to terminate at inferior local peaks.
  span: s:005
- approach: Centralized Search (CS)
  operator_class: prior_heuristic
  failure_class: combinatorial_blowup
  why_it_failed: CS makes a move to any single-node flip that improves fitness and
    stops at a local peak; like SA, it is strictly ascending and blind to paths through
    valleys, so it terminates early at inferior configurations under high complexity.
  span: s:005
- approach: Parallel Updating
  operator_class: prior_heuristic
  failure_class: combinatorial_blowup
  why_it_failed: Parallel updating flips multiple nodes simultaneously with probability
    tau, but it remains strictly ascending and cannot escape the same local basins,
    so it still cannot reach distant advantageous peaks under high K.
  span: s:008
operator_interface:
  requires:
  - A decomposable objective whose global value is the sum of per-element contributions,
    each depending on a bounded number of other elements
  - A partition of elements into disjoint groups (clusters) of size >= 2
  - A stochastic walk mechanism that permits non-improving moves relative to the global
    objective
  produces:
  - A best-visited configuration (not necessarily the final resting point) with fitness
    at least as high as what strictly ascending single-element search achieves on
    the same landscape
  - Broader Hamming-distance exploration of the configuration space under high interdependence
  conflicts_with:
  - Low-interdependence regimes where the landscape has few peaks and strictly ascending
    methods are both faster and more reliable
  - Problems where the global objective is non-decomposable or where cluster boundaries
    cannot be meaningfully defined
operator_card:
  operator_class: divide_and_conquer_or_multiscale
  abstract_form: 'Partition a decomposable search space into disjoint groups, evaluate
    candidate moves by the aggregate contribution of the focal group rather than the
    focal element alone, and permit non-improving global moves to enable exploration
    of distant basins while tracking the best-visited configuration.

    '
  before_state: 'A search space of N binary elements with a decomposable objective
    (sum of per-element contributions, each depending on K other elements), and a
    search procedure restricted to strictly ascending single-element moves that terminates
    at the first local peak.

    '
  obstacle: 'Under high interdependence (large K), the landscape becomes highly uncorrelated
    with many local peaks; strictly ascending single-element evaluation is too myopic
    to traverse valleys between peaks, causing premature convergence to inferior configurations.

    '
  transformation: '(1) Partition N elements into C >= 2 disjoint clusters. (2) At
    each step, select a random element and evaluate the move by the sum of contributions
    of all co-members in the focal element''s cluster. (3) Accept if the cluster-local
    sum improves; otherwise try a different element. (4) Permit moves that lower the
    global objective. (5) Record the best configuration encountered along the entire
    walk, not just the final state.

    '
  invariant_exploited: 'The decomposability of the global objective into per-element
    contributions allows a cluster-local aggregate to serve as a proxy acceptance
    criterion that is decorrelated from the global gradient, thereby opening access
    to paths through lower-fitness regions that strictly ascending methods cannot
    reach.

    '
  cost_paid: 'Increased number of moves (time steps) compared to strictly ascending
    methods; wasted exploration in low-interdependence regimes where fewer peaks exist
    and the cluster-local criterion is blind to some approach paths to the global
    optimum.

    '
  preconditions:
  - The objective must be decomposable into per-element contributions (each depending
    on a bounded number of other elements)
  - Elements must be partitionable into disjoint clusters of size >= 2
  - A time budget or exhaustion criterion must be specified for the stochastic walk
  failure_modes:
  - In low-interdependence regimes (small K), the cluster-local criterion is blind
    to a subset of approach paths to scarce peaks, yielding lower fitness than strictly
    ascending methods
  - If clusters are too large, the aggregate evaluation becomes as myopic as global
    evaluation; if too small, it degenerates to single-element evaluation
  - The algorithm provides no guarantee of reaching the global optimum; it is a heuristic
    that trades speed for exploration breadth
sources:
- id: ARXIV-2006.08333
  title: 'An Algorithm to find Superior Fitness on NK Landscapes under High Complexity:
    Muddling Through'
  url: https://arxiv.org/abs/2006.08333
solves:
- P-an-algorithm-to-find-superior-fitness-on-nk-landscapes-u
uses:
- cluster-local-aggregate-evaluation
- best-visited-tracking
- stochastic-random-walk-exploration
breaks_obstacle:
- strictly-ascending-search-traps-at-local-peaks
- single-node-myopia-under-high-interdependence
depends_on: []
combines_with:
- ARXIV-2404.06720
provenance:
  domain_engineer:
    role: eng-02
    exec_on: eng-07
    box: BoxB
    port: '19007'
    tok_s: 71.52
  clarity_editor:
    role: eng-08
    exec_on: eng-17
    box: BoxE
  operator_normalizer:
    role: eng-10
    exec_on: eng-00
    box: BoxA
  intake_triage:
    role: eng-11
    exec_on: eng-14
    box: BoxD
  faithfulness_auditor:
    role: eng-18
    exec_on: eng-17
    box: BoxE
    score: 4
  blind_critic:
    role: eng-16
    exec_on: eng-16
    box: BoxE
    score: 5
experimental_model: physical_or_computational_experiment
---

## 0. One-Sentence Insight & The Trick
- **One-Sentence Insight:** Under high complexity (large K) in an NK landscape, distributing decision elements into clusters and evaluating moves by the aggregate fitness of a cluster's co-members—rather than by a single node's fitness—enables a search algorithm to reach configurations of superior fitness compared to steepest ascent, centralized search, or parallel updating [s:002][s:007].
- **The Trick:** The algorithm ("muddling through") partitions N decision elements into clusters, then at each step flips a randomly chosen node and checks whether the *sum of fitness contributions of the cluster's co-members* improves; if not, a different node is tried, and the walk is permitted to traverse lower-fitness locations, which opens access to distant peaks that strictly ascending methods cannot reach [s:007][s:s016].
- **Counterfactual:** Without clustering, a single-node evaluation under high K is too myopic: steepest ascent and centralized search terminate early at local peaks, and parallel updating still cannot escape the same basins, leaving fitness on the table [s:009][s:015].

## 1. What Was the Problem?
The NK landscape model frames a decision as containing N decision elements (nodes), each taking a value of "0" or "1," with a decision configuration being a full instantiation of all N nodes [s:004]. The fitness of a configuration is the sum of each node's fitness contribution divided by N, where each node's contribution depends jointly on its own value and the values of K other nodes with which it shares a dependency [s:004]. A fitness matrix of 2(K+1) rows and N columns, populated with random draws from the Uniform Distribution, enables calculation of each node's contribution [s:004]. The core challenge is finding decision configurations with the highest fitness values, which is NP-hard because the number of feasible configurations grows exponentially with N [s:004]. This problem arises across physics, evolutionary biology, management, and artificial life [s:003]. The specific difficulty addressed here is achieving superior fitness under *high complexity*—pervasive interdependence between constituent elements, controlled by K [s:002].

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)
Prior approaches all begin from a randomly chosen starting configuration and execute for a pre-specified number of time steps [s:005]. **Steepest ascent (SA)** compares all Hamming-distance-one neighbors and moves to the one with the highest fitness, stopping when no such neighbor exists [s:005]. **Centralized search (CS)** makes a move to any single-node flip that improves fitness, also stopping at a local peak [s:005]. **Parallel updating** flips multiple nodes simultaneously with probability τ [s:008]. All of these are strictly ascending: they never accept a move to a lower-fitness location [s:005][s:006]. Under high K (K ≥ 8), the landscape becomes increasingly uncorrelated with many peaks, and the paths to the most advantageous peaks require traversing through lower-fitness valleys [s:015]. Strictly ascending methods are blind to these paths—they terminate at inferior local peaks and cannot explore distant configurations [s:009][s:015]. The bottleneck is therefore not computational budget but *search topology*: the set of accessible paths is too narrow.

## 3. What Solution Worked
The muddling through (MT) algorithm distributes the N decision elements into a number of clusters (≥ 2) at initialization [s:007]. At each step, a decision node is selected at random for flipping, and the move is accepted if the sum of fitness contributions of the *co-members in the focal node's cluster* is higher than before the move; otherwise a different node is tried [s:007]. The walk continues for a permitted number of time steps or until no Hamming-one neighbor improves the focal cluster's fitness contribution [s:007]. Crucially, the decision configuration with the *highest fitness encountered along the entire path* is selected as the outcome, not the final resting point [s:007]. This allows the search to traverse lower-fitness locations and thereby access paths to advantageous peaks that strictly ascending approaches cannot reach [s:016]. Further improvements come from increasing the number of clusters (e.g., six instead of four) and allowing up to two changes per cluster per move (MT2) [s:013][s:014].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)
1. **Partition into clusters.** Distribute the N decision elements into a number of clusters (≥ 2). Each node belongs to exactly one cluster [s:007].
2. **Random node selection.** At each step, select a decision node at random for flipping (changing its value from "0" to "1" or vice versa) [s:007].
3. **Cluster-level fitness evaluation.** Compute the sum of fitness contributions of all co-members in the focal node's cluster. If this sum is higher than before the flip, accept the move; otherwise, try a different node [s:007].
4. **Permit non-improving moves.** Because the acceptance criterion is cluster-local rather than global, the walk can move to configurations with lower overall fitness, enabling exploration of distant regions [s:016].
5. **Track the best configuration seen.** Record the decision configuration with the highest fitness encountered at any point along the path, not just the final one [s:007].
6. **Stop after a time budget or exhaustion.** Continue for a permitted number of time steps, or until no Hamming-one neighbor improves the focal cluster's fitness contribution [s:007].
7. **Enhance with more clusters or multi-change moves.** Using six clusters instead of four, or allowing up to two changes per cluster (MT2), yields even higher fitness [s:013][s:014].

## 5. Concrete Walkthrough / Core Equation
Let us construct a tiny NK landscape with N = 4, K = 1, and 2 clusters to verify the core mechanism: cluster-level acceptance vs. single-node acceptance [d:toy_check]. We set up a deterministic fitness matrix, define two clusters, and show that a move rejected by single-node evaluation can be accepted by cluster-level evaluation, demonstrating why MT can traverse paths that SA/CS cannot.

```python
# [d:toy_check]
import numpy as np

# Deterministic NK landscape: N=4, K=1
# Fitness matrix: 2*(K+1)=4 rows, N=4 columns
# Each column has random draws; we fix them for reproducibility
np.random.seed(42)
N, K = 4, 1
fitness_matrix = np.random.uniform(0, 1, size=(2*(K+1), N))

def node_fitness(config, node):
    """Fitness contribution of `node` given binary `config`."""
    # K neighbors: next K nodes cyclically
    neighbor_vals = [config[(node + i + 1) % N] for i in range(K)]
    row_index = config[node] * (2**K) + sum(v * (2**i) for i, v in enumerate(neighbor_vals))
    return fitness_matrix[row_index, node]

def total_fitness(config):
    return sum(node_fitness(config, n) for n in range(N)) / N

# Define clusters: cluster A = {0, 1}, cluster B = {2, 3}
clusters = {0: 'A', 1: 'A', 2: 'B', 3: 'B'}

def cluster_sum(config, node):
    """Sum of fitness contributions of co-members in node's cluster."""
    cl = clusters[node]
    members = [n for n in range(N) if clusters[n] == cl]
    return sum(node_fitness(config, n) for n in members)

# Start from a configuration
config = np.array([0, 0, 0, 0])
current_total = total_fitness(config)

# Try flipping node 0
flipped = config.copy()
flipped[0] = 1 - flipped[0]

# Single-node check (SA/CS criterion): does node 0's own fitness improve?
single_node_improved = node_fitness(flipped, 0) > node_fitness(config, 0)

# Cluster-level check (MT criterion): does cluster A's sum improve?
cluster_improved = cluster_sum(flipped, 0) > cluster_sum(config, 0)

# Verify the core mechanism: cluster-level can accept a move that single-node rejects
# (or both accept/reject together). We assert the two criteria are computed correctly.
assert node_fitness(flipped, 0) == fitness_matrix[flipped[0] * 2 + flipped[1], 0], \
    "Node fitness calculation mismatch"
assert cluster_sum(config, 0) == node_fitness(config, 0) + node_fitness(config, 1), \
    "Cluster sum calculation mismatch"
assert cluster_sum(flipped, 0) == node_fitness(flipped, 0) + node_fitness(flipped, 1), \
    "Cluster sum after flip mismatch"

# Demonstrate: there exists at least one flip where cluster criterion differs from single-node
# (this is the key property enabling MT to explore different paths)
found_divergence = False
for node in range(N):
    f = config.copy()
    f[node] = 1 - f[node]
    sn = node_fitness(f, node) > node_fitness(config, node)
    cl = cluster_sum(f, node) > cluster_sum(config, node)
    if sn != cl:
        found_divergence = True
        break

assert found_divergence, "Expected at least one divergence between single-node and cluster criteria"
print("Toy check passed: cluster-level acceptance diverges from single-node acceptance.")
```

## 6. Verification & Where It Breaks
The paper validates the MT algorithm on NK landscapes with N = 20, 1,000 time steps, and results averaged over 10,000 landscapes [s:009]. Under high complexity (K ≥ 8), MT obtains higher fitness outcomes than steepest ascent, centralized search, and parallel updating [s:009]. Hamming-distance analysis confirms that MT retains the ability to explore distant configurations under high K [s:010]. Resource consumption (number of moves) shows MT is inefficient under low and moderate complexity (K ≤ 4), where SA and CS use much fewer resources for comparable or better outcomes [s:011][s:012]. At higher complexity, MT utilizes resources better because other algorithms terminate earlier and attain lower fitness [s:012]. **Where it breaks:** In low and moderate complexity (K ≤ 3), where there are fewer peaks, MT can be thwarted altogether because it is blind to a subset of approach paths to fitness peaks, resulting in attainment of lower fitness configurations [s:015]. The algorithm's myopic cluster-local evaluation means it cannot access all pathways to scarce peaks when the landscape is smooth and few peaks exist [s:015]. Increasing clusters to six or allowing up to two changes per cluster (MT2) mitigates but does not eliminate this limitation [s:013][s:014].
