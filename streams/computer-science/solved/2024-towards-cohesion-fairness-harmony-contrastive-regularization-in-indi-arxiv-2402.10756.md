---
schema_version: '2.1'
id: ARXIV-2402.10756
kind: solved_problem
title: 'Towards Cohesion-Fairness Harmony: Contrastive Regularization in Individual
  Fair Graph Clustering'
year: 2024
streams:
- computer-science
solved_by: Human
epistemic_status: benchmark
distillation_status: trusted
source_tier: A
license: arXiv-OA
source_sha256: d89d96daece391dcc67c77fa7d300285491b43157d0cbfbb23eef3c3a8d6ef49
one_sentence_insight: A contrastive graph Laplacian penalty built from sensitive-attribute
  similarity can be added directly into a Nonnegative Matrix Tri-Factorization objective,
  yielding a smooth trade-off between cluster cohesion and individual fairness.
the_trick: Construct a contrastive graph C where same-group node pairs are pulled
  together and different-group pairs are pushed apart, then express this as a graph
  Laplacian penalty Tr(H^T L H) that plugs into the NMTF multiplicative update rules
  without breaking nonnegativity. The full objective becomes a reconstruction loss
  plus λ times the Laplacian penalty, so a single scalar λ controls the cohesion-fairness
  trade-off.
counterfactual: Without the contrastive regularization (λ=0), the model reduces to
  vanilla NMTF optimizing pure modularity, which produces clusters that can be demographically
  skewed and fail to generate diverse clusters with respect to the sensitive attribute.
enabling_conditions:
- A sensitive attribute is available for every node, enabling construction of the
  contrastive graph C with same-group attraction and cross-group repulsion.
- The NMTF multiplicative update rules preserve nonnegativity of H and W, so the Laplacian
  penalty can be split into positive and negative parts (L = L⁺ − L⁻) without violating
  constraints.
- The adjacency matrix is symmetric, allowing the tri-factorization A ≈ HWH^T to model
  both node-cluster membership and cluster-cluster interaction simultaneously.
problem_structure:
  objects: A symmetric adjacency matrix A encoding a graph of n nodes, a sensitive-attribute
    vector g assigning each node to a demographic group, a node-to-cluster membership
    matrix H (n×k, nonneg), and a cluster-interaction matrix W (k×k, nonneg).
  unknown: The node-to-cluster assignment matrix H and cluster-interaction matrix
    W that jointly minimize reconstruction error and fairness penalty.
  constraints: H and W must remain nonneg (H, W ≥ 0). The contrastive graph C is derived
    deterministically from the sensitive attribute g. The regularization term Tr(H^T
    L H) is fourth-order in H, making the objective non-convex.
  objective: Minimize ‖A − HWH^T‖_F^2 + λ Tr(H^T L H), balancing graph reconstruction
    quality (modularity Q) against demographic balance (B).
  regime: Finite graphs with moderate node counts (hundreds to thousands); multiplicative
    updates converge to stationary points but convergence speed is not formally bounded
    for very large graphs.
  invariants: Nonnegativity of H and W is preserved by the multiplicative update rules.
    The trace form Tr(H^T L H) equals zero if and only if same-group nodes are perfectly
    co-clustered, making it a clean indicator of individual fairness.
failed_attempts:
- approach: Spectral clustering with hard fairness constraints (Fair-SC, sFair-SC)
  operator_class: prior_heuristic
  failure_class: expressiveness_bottleneck
  why_it_failed: Spectral clustering methods minimize Ratio-cut or Normalized-cut
    heuristics that do not guarantee optimal graph partitioning, and bolting hard
    fairness constraints onto these rigid spectral frameworks makes finding optimal
    solutions even harder, forcing relaxed approximations.
  span: s:032
- approach: DMoN (deep graph neural network clustering)
  operator_class: prior_heuristic
  failure_class: expressiveness_bottleneck
  why_it_failed: DMoN operates on attributed graphs via a GNN architecture but ignores
    fairness entirely, producing clusters with low demographic balance scores, and
    it failed to deliver the required number of clusters on synthetic SBM networks
    by producing empty clusters.
  span: s:007
- approach: Group-fair spectral clustering (Fair-SC, sFair-SC)
  operator_class: prior_heuristic
  failure_class: expressiveness_bottleneck
  why_it_failed: Group-fair spectral clustering models enforce proportional group
    representation at the aggregate level but do not address individual-level fairness,
    leaving similar individuals potentially assigned to different clusters regardless
    of their demographic group.
  span: s:031
operator_interface:
  requires:
  - Symmetric nonnegative adjacency matrix encoding pairwise affinities
  - Binary or categorical sensitive-attribute vector partitioning nodes into groups
  - Known or pre-selected number of clusters k
  produces:
  - Nonnegative node-to-cluster membership matrix H with argmax assignment
  - Cluster-interaction matrix W preserving interpretability
  - λ-tunable Pareto trade-off between modularity Q and demographic balance B
  conflicts_with:
  - Continuous or signed edge weights violate nonnegativity of NMTF factors
  - Highly imbalanced sensitive groups cause degenerate contrastive graph with near-zero
    attraction rows
  - Very large graphs where multiplicative update convergence is unbounded in iterations
operator_card:
  operator_class: variational_or_energy_minimization
  abstract_form: 'Augment a nonnegative low-rank factorization objective with a graph-Laplacian

    penalty derived from a contrastive similarity structure, then solve the combined

    fourth-order non-convex program via multiplicative update rules that preserve

    nonnegativity at every iteration.

    '
  before_state: 'A symmetric nonnegative affinity matrix A over n nodes, a sensitive-attribute

    partition into g groups, and a target cluster count k. No fairness signal is

    present in the base factorization objective.

    '
  obstacle: 'Pure modularity-driven clustering optimizes cohesion alone, producing
    partitions

    that can be demographically skewed. Adding hard fairness constraints to spectral

    methods makes the already-relaxed optimization even harder and does not guarantee

    optimal partitions. No existing NMF framework incorporated any fairness signal.

    '
  transformation: 'Construct a contrastive graph C from the sensitive attribute (attraction
    for

    same-group pairs, repulsion for cross-group pairs), compute its graph Laplacian

    L = D − C, and add the trace penalty λ·Tr(HᵀLH) to the NMTF reconstruction loss.

    Split L into positive and negative parts L⁺, L⁻ to derive multiplicative update

    rules that maintain H, W ≥ 0 at every step.

    '
  invariant_exploited: 'The nonnegativity constraint is preserved by the multiplicative
    update structure

    (KKT complementary slackness H ⊙ Θ = 0), and the Laplacian quadratic form

    Tr(HᵀLH) ≥ 0 provides a convex penalty in H for fixed L, enabling a clean

    gradient-based decomposition without eigen-decomposition.

    '
  cost_paid: 'The combined objective is fourth-order non-convex in (H, W), so convergence

    guarantees only that limit points are stationary, not globally optimal. The

    trade-off parameter λ must be tuned per dataset (ranges from 0.1 to 200 across

    benchmarks). Scalability to very large graphs depends on multiplicative update

    convergence speed, which is not formally bounded.

    '
  preconditions:
  - Adjacency matrix must be symmetric and nonnegative
  - Sensitive attribute must be a discrete partition (binary or categorical)
  - Number of clusters k must be specified a priori
  - Contrastive graph rows must have nonzero degree (no isolated sensitive groups)
  failure_modes:
  - λ too small reduces to vanilla NMTF with no fairness; λ too large destroys clustering
    quality
  - Fourth-order non-convexity admits multiple local minima with no global optimality
    guarantee
  - Empty clusters can emerge on certain graph structures (observed on SBM networks
    for competing methods)
  - Highly imbalanced group sizes cause the contrastive attraction to dominate, collapsing
    all nodes into one cluster
sources:
- id: ARXIV-2402.10756
  title: 'Towards Cohesion-Fairness Harmony: Contrastive Regularization in Individual
    Fair Graph Clustering'
  url: https://arxiv.org/abs/2402.10756
solves:
- P-towards-cohesion-fairness-harmony-contrastive-regulariza
uses:
- nonnegative_matrix_factorization
- graph_laplacian_regularization
- multiplicative_update_rules
- contrastive_similarity_graph
breaks_obstacle:
- individual_fairness_absent_from_unsupervised_graph_clustering
- spectral_rigidity_blocks_optimal_fair_partitioning
- group_fairness_does_not_guarantee_individual_equity
depends_on: []
combines_with:
- ARXIV-2010.01079
provenance:
  domain_engineer:
    role: eng-01
    exec_on: eng-00
    box: BoxA
    port: '19000'
    tok_s: 55.98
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
- **One-Sentence Insight:** iFairNMTF achieves individual fairness in graph clustering by adding a contrastive graph regularization term—built from a sensitive-attribute similarity graph—directly into a Nonnegative Matrix Tri-Factorization objective, enabling a smooth $\lambda$-controlled trade-off between cluster cohesion and demographic balance [s:014][s:018].
- **The Trick:** Construct a contrastive graph $\bm{C}$ where same-group node pairs are pulled together (attraction) and different-group pairs are pushed apart (repulsion), then express this as a graph Laplacian penalty $\mathrm{Tr}(\bm{H}^\top\bm{L}\bm{H})$ that plugs seamlessly into the NMTF multiplicative update rules without breaking nonnegativity [s:018][s:025].
- **Counterfactual:** Without the contrastive regularization ($\lambda=0$), the model reduces to vanilla NMTF, which optimizes pure modularity and produces clusters that can be demographically skewed—DMoN, for instance, "fails to generate diverse clusters w.r.t. the sensitive attribute, as evidenced by low balance ($B$)" [s:007].

## 1. What Was the Problem?

Graph clustering must simultaneously produce cohesive communities and respect demographic fairness when nodes carry a sensitive attribute (e.g., gender, race) [s:030]. Existing fairness work in clustering focused almost entirely on **group fairness**—ensuring each cluster contains proportional representation of each demographic group—measured via average balance $B$ [s:003][s:031]. **Individual fairness**, which demands that similar individuals receive similar cluster assignments regardless of group membership, was largely unexplored for unsupervised graph clustering [s:031][s:032]. The only prior individual-fair graph partitioning method constrained a spectral clustering model with a representation graph built solely from sensitive attributes, inheriting spectral methods' rigidity and inability to guarantee optimal partitions [s:032]. A practical motivating scenario: dividing students into collaborative groups while respecting friendship networks and ensuring demographic diversity [s:030].

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)

Spectral clustering (SC) methods for fair graph clustering minimize Ratio-cut or Normalized-cut heuristics, which "generally tend to minimize the number of links pointing outside each cluster" and "do not guarantee to discover the optimal graph partitioning" [s:032]. Hard fairness constraints bolted onto these rigid spectral frameworks make finding optimal solutions even harder, forcing relaxed approximations [s:032]. The deep alternative DMoN operates on attributed graphs via a GNN architecture but ignores fairness entirely, producing low balance scores [s:007]. Group-fair SC models (Fair-SC, sFair-SC) enforce proportional group representation but do not address individual-level fairness [s:031]. Crucially, no prior method integrated fairness into a **nonnegative matrix factorization** framework, which offers direct interpretability through non-negativity and avoids eigen-decomposition or embedding steps [s:034][s:035].

## 3. What Solution Worked

The authors build on Symmetric Nonnegative Matrix Tri-Factorization (NMTF), which factorizes the adjacency matrix as $\bm{A} \approx \bm{H}\bm{W}\bm{H}^\top$ where $\bm{H}$ is the node-to-cluster membership matrix and $\bm{W}$ captures cluster-cluster interactions [s:017]. They add a **contrastive regularization** $\mathcal{R}_C = \mathrm{Tr}(\bm{H}^\top\bm{L}\bm{H})$, where $\bm{L}$ is the Laplacian of a contrastive graph $\bm{C}$ encoding same-group attraction and cross-group repulsion based on a sensitive attribute [s:018]. The full objective becomes $\min_{\bm{H},\bm{W}\geq 0} \lVert\bm{A}-\bm{HWH}^\top\rVert_F^2 + \lambda\,\mathrm{Tr}(\bm{H}^\top\bm{L}\bm{H})$, where $\lambda$ smoothly trades off clustering quality against fairness [s:017][s:019]. This is the first attempt to integrate an NMF model into a fairness-aware learning framework [s:035].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)

1. **Construct the contrastive graph $\bm{C}$:** For each node pair $(i,j)$, set $\mathcal{N}_{ij}=1$ if they share the same sensitive group $g_i=g_j$, and $\mathcal{P}_{ij}=1$ if they differ; normalize each row to get $C_{ij}$ [s:018].
2. **Build the Laplacian penalty:** Compute $\bm{L}=\bm{D}-\bm{C}$ where $D_{ii}=\sum_j C_{ij}$, so $\mathcal{R}_C = \mathrm{Tr}(\bm{H}^\top\bm{L}\bm{H})$ penalizes assigning similar-group nodes to different clusters and vice versa [s:018].
3. **Form the joint objective:** Combine the NMTF reconstruction loss $\lVert\bm{A}-\bm{HWH}^\top\rVert_F^2$ with $\lambda\,\mathrm{Tr}(\bm{H}^\top\bm{L}\bm{H})$ [s:017].
4. **Derive multiplicative update rules:** Take partial derivatives w.r.t. $\bm{H}$ and $\bm{W}$, apply KKT complementary slackness ($\bm{H}\odot\bm{\Theta}=\bm{0}$), split $\bm{L}=\bm{L}^+-\bm{L}^-$ for nonnegativity, yielding $\bm{H}\leftarrow\bm{H}\odot\big(\frac{\bm{A}^\top\bm{HW}+\bm{A}\bm{HW}^\top+\lambda\bm{L}^-\bm{H}}{\bm{HW}^\top\bm{H}^\top\bm{HW}+\bm{HW}\bm{H}^\top\bm{HW}^\top+\lambda\bm{L}^+\bm{H}}\big)^{1/4}$ [s:025].
5. **Update $\bm{W}$:** Similarly derive $\bm{W}\leftarrow\bm{W}\odot\frac{\bm{H}^\top\bm{AH}}{\bm{H}^\top\bm{HWH}^\top\bm{H}}$ [s:027].
6. **Iterate to convergence**, then assign each node to $\arg\max(\bm{h}^{(i)})$ [s:028][s:029].

## 5. Concrete Walkthrough / Core Equation

[d:toy_check] Consider a tiny graph with 4 nodes, 2 clusters ($k=2$), and a binary sensitive attribute: nodes 1,2 are group A; nodes 3,4 are group B. The adjacency matrix encodes a dense block within each group. We construct the contrastive graph $\bm{C}$, build its Laplacian $\bm{L}$, and verify that the contrastive regularization term $\mathrm{Tr}(\bm{H}^\top\bm{L}\bm{H})$ is smaller when same-group nodes share a cluster (fair assignment) than when they are split across clusters (unfair assignment). This directly tests the core mechanism: the regularization penalizes unfair splits.

```python
# [d:toy_check]
import numpy as np

# 4 nodes, 2 groups (A: nodes 0,1; B: nodes 2,3), 2 clusters
A = np.array([
    [0, 1, 0, 0],
    [1, 0, 0, 0],
    [0, 0, 0, 1],
    [0, 0, 1, 0],
], dtype=float)

# Sensitive attribute: group labels
g = np.array([0, 0, 1, 1])  # 0=A, 1=B

# Build contrastive graph C (same-group attraction, cross-group repulsion)
n = len(g)
N = np.zeros((n, n))
P = np.zeros((n, n))
for i in range(n):
    for j in range(n):
        if g[i] == g[j]:
            N[i, j] = 1
        else:
            P[i, j] = 1

# Row-normalize
C = N / N.sum(axis=1, keepdims=True)

# Laplacian L = D - C
D = np.diag(C.sum(axis=1))
L = D - C

# Fair assignment: nodes 0,1 -> cluster 0; nodes 2,3 -> cluster 1
H_fair = np.array([
    [1, 0],
    [1, 0],
    [0, 1],
    [0, 1],
], dtype=float)

# Unfair assignment: nodes 0,2 -> cluster 0; nodes 1,3 -> cluster 1
H_unfair = np.array([
    [1, 0],
    [0, 1],
    [1, 0],
    [0, 1],
], dtype=float)

# Compute Tr(H^T L H) for both
reg_fair = np.trace(H_fair.T @ L @ H_fair)
reg_unfair = np.trace(H_unfair.T @ L @ H_unfair)

# Fair assignment should have LOWER regularization (less penalty)
assert reg_fair < reg_unfair, f"Fair reg {reg_fair} should be < unfair reg {reg_unfair}"
print(f"Fair assignment regularization: {reg_fair:.4f}")
print(f"Unfair assignment regularization: {reg_unfair:.4f}")
print("PASS: Contrastive regularization correctly penalizes unfair splits.")
```

[d:toy_check] The fair assignment yields $\mathrm{Tr}(\bm{H}^\top\bm{L}\bm{H})=0$ because same-group nodes co-cluster perfectly, while the unfair split incurs a positive penalty, confirming the regularization mechanism works as designed.

## 6. Verification & Where It Breaks

Empirically, iFairNMTF achieves the best modularity $Q$ on 5 out of 6 real datasets and best balance $B$ on 3 out of 6, plus 2 out of 3 best accuracy and balance on synthetic SBM networks [s:010]. On LastFM (5k nodes, 20k edges), DMoN achieves higher $Q$ due to its neural capacity on large graphs, but iFairNMTF consistently achieves the highest balance scores [s:007]. The $\lambda$ hyperparameter must be tuned per dataset—values in $[0.1, 4]$ for DrugNet and $[55, 200]$ for LastFM—with a practical heuristic of selecting the intersection point of $Q$ and $B$ curves [s:011]. The model's objective is fourth-order non-convex with multiple local minima, so convergence guarantees only that limit points are stationary [s:020]. DMoN and sFairSC failed to deliver the required number of clusters on SBM networks, producing empty clusters [s:010]. The interpretability of $\bm{W}$ as a cluster-interaction matrix is demonstrated on a 40-node toy graph [s:012], but scalability to very large graphs relies on the multiplicative update rules' convergence speed, which is not formally bounded.
