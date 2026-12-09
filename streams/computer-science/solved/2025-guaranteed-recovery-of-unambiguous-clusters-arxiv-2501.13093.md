---
schema_version: '2.1'
id: ARXIV-2501.13093
kind: solved_problem
title: Guaranteed Recovery of Unambiguous Clusters
year: 2025
streams:
- computer-science
solved_by: Human
epistemic_status: theoretical
distillation_status: trusted
source_tier: A
license: arXiv-OA
source_sha256: 5e06c2d0ef6f4a4d1894ae312c30bccd17d9f3dd5098d549241b15d9b5680afc
one_sentence_insight: A K-clustering is provably recoverable by a density-based algorithm
  if and only if it satisfies weak separability and local maximum separability together.
the_trick: 'Instead of optimizing a global clustering objective, the algorithm first
  extracts K seeds of decreasing density from a dendrogram, then greedily expands
  each seed by assigning unclustered points to the nearest seed cluster. Recovery
  is guaranteed whenever two information-theoretic conditions hold: weak separability
  (each cluster is ε-connected below the inter-cluster threshold) and local maximum
  separability (no intra-cluster sub-region looks more separated than true cluster
  boundaries).'
counterfactual: Without these two conditions, a dataset can admit multiple weakly
  separable K-clusterings, making it impossible to guarantee recovery of the intuitively
  correct one using density alone. No algorithm can provably succeed when sub-regions
  within a cluster are more separated than true inter-cluster boundaries.
enabling_conditions:
- Weak separability — each cluster is ε-connected for some ε strictly less than the
  minimum inter-cluster ε-distance, equivalent to the clustering being a dendrogram
  clustering.
- Local maximum separability — for every local maximum in the dataset, the relative
  separability to any same-or-higher-density point within its cluster is smaller than
  the relative separability of any highest-density point in a cluster to another cluster.
problem_structure:
  objects: A finite dataset X of points in a metric space, a target K-clustering C
    partitioning X into K groups, a sparsity parameter N_p controlling local density
    estimation, and a unique dendrogram G encoding the hierarchical ε-cluster structure
    of X.
  unknown: Whether a given K-clustering C is unambiguously recoverable, and the complete
    clustering assignment produced by the two-phase seed-and-expand algorithm.
  constraints: Density is estimated via k-nearest-neighbor sparsity (ε_Np(x) = distance
    to (Np-1)th nearest neighbor). Clusters may have arbitrary shapes, arbitrary density
    variation among and within clusters, and arbitrarily many separated high-density
    regions. The two separability conditions must hold simultaneously for guaranteed
    recovery.
  objective: Prove that the two-phase density-based algorithm provably recovers C
    if and only if both weak separability and LM-separability hold, providing an information-theoretic
    characterization of clustering ambiguity.
  regime: Finite-sample regime with arbitrary dimensionality, arbitrary cluster shapes,
    and arbitrary density variation; guarantees are non-asymptotic and hold for any
    dataset satisfying the two conditions.
  invariants: The dendrogram G is unique for a given dataset X and parameter N_p.
    The sparsity ε_Np(x) of each point is determined solely by the data geometry.
    The relative separability A(x,y) = ε(x,y)/ε_Np(x) is invariant to monotone rescaling
    of density.
failed_attempts:
- approach: Spectral clustering (dimensionality reduction followed by K-means)
  operator_class: prior_heuristic
  failure_class: non_identifiability_or_confounding
  why_it_failed: Spectral clustering performs dimensionality reduction and then runs
    K-means on the low-dimensional representation, but most widely used density-based
    algorithms do not come with theoretical guarantees on when a clustering is recoverable,
    leaving the fundamental ambiguity question unanswered.
  span: s:010
- approach: DBSCAN and its successors (OPTICS, HDBSCAN)
  operator_class: prior_heuristic
  failure_class: non_identifiability_or_confounding
  why_it_failed: DBSCAN was the first widely-used density-based algorithm, and subsequent
    methods like OPTICS and HDBSCAN improved handling of varying density, but none
    provided recovery guarantees establishing when a K-clustering is unambiguously
    recoverable.
  span: s:011
- approach: Lambda-density level set estimation via DBSCAN
  operator_class: prior_heuristic
  failure_class: non_identifiability_or_confounding
  why_it_failed: Recent theoretical work studied λ-density level set estimation using
    DBSCAN, but did not address the fundamental question of when a K-clustering is
    unambiguously recoverable, leaving the information-theoretic characterization
    of clustering ambiguity absent.
  span: s:012
operator_interface:
  requires:
  - A finite point set with a well-defined pairwise distance metric
  - A known target cluster count K
  - A chosen neighborhood parameter Np controlling local density estimation
  - Both weak separability and local-maximum separability verified on the target clustering
  produces:
  - A K-clustering provably identical to the target whenever both separability conditions
    hold
  - A constructive certificate (dendrogram level + seed ordering) witnessing recoverability
  conflicts_with:
  - Datasets where intra-cluster sub-regions are more separated than inter-cluster
    boundaries (neither condition holds)
  - Clusterings that are weakly separable but not local-maximum separable (multiple
    weakly separable K-clusterings exist)
  - Clusterings that are local-maximum separable but not weakly separable (clusters
    overlap in the epsilon-connectivity sense)
operator_card:
  operator_class: problem_reduction_or_unified_interface
  abstract_form: 'Reduce an ambiguous partition-recovery problem to a two-condition
    verification (global connectivity gap + local density-ratio gap) followed by a
    deterministic seed-and-expand construction that provably recovers the unique unambiguous
    partition.

    '
  before_state: 'A finite metric space of points with an unknown target partition
    into K groups, where multiple partitions may appear equally valid by density or
    connectivity heuristics, and no algorithm can certify which partition is the correct
    one.

    '
  obstacle: 'The target partition is information-theoretically ambiguous: sub-regions
    within a single group can exhibit density or connectivity profiles indistinguishable
    from genuine inter-group boundaries, so any density-only or connectivity-only
    criterion may select the wrong partition or fail to certify any partition.

    '
  transformation: '(1) Construct a hierarchical dendrogram encoding all epsilon-connected
    components at every scale. (2) Verify weak separability: each target group is
    a maximal epsilon-connected set at some epsilon strictly below the minimum inter-group
    epsilon-distance. (3) Verify local-maximum separability: for every local density
    maximum, the worst-case relative separability to a same-or-higher-density point
    within its group is strictly smaller than the best-case relative separability
    from any highest-density point in one group to another group. (4) Extract K seeds
    of decreasing density from the dendrogram. (5) Greedily assign remaining points
    to the nearest seed by epsilon-distance.

    '
  invariant_exploited: 'The strict inequality between the maximum intra-group relative
    separability (A^ell) and the minimum inter-group relative separability creates
    a density-ratio gap that is invariant to cluster shape, density variation, and
    number of sub-regions—this gap is the information-theoretic certificate of unambiguity.

    '
  cost_paid: 'Requires computing the full dendrogram (O(N^2 log N) or O(N^2) depending
    on implementation), evaluating local-maximum separability across all local maxima
    and their same-or-higher-density neighbors, and selecting the neighborhood parameter
    Np; the two-condition check is a verification cost, not an optimization cost.

    '
  preconditions:
  - The target K-clustering satisfies weak separability (each cluster is a maximal
    epsilon-connected set for some epsilon below the inter-cluster epsilon-distance)
  - The target K-clustering satisfies local-maximum separability (A^ell(C) < min inter-cluster
    relative separability from highest-density points)
  - The neighborhood parameter Np is chosen such that local density estimates are
    meaningful (Np >= 2)
  - The number of clusters K is known a priori
  failure_modes:
  - When neither weak nor local-maximum separability holds, the dataset has genuinely
    ambiguous structure and no algorithm can provably recover any particular partition
  - When weak separability holds but local-maximum separability fails, multiple weakly
    separable K-clusterings exist and the algorithm cannot distinguish the intuitively
    correct one
  - When local-maximum separability holds but weak separability fails (overlapping
    clusters), the standard seed-and-expand construction does not apply without modification
  - When Np is poorly chosen, local density estimates become degenerate and the separability
    conditions may be vacuously satisfied or violated
sources:
- id: ARXIV-2501.13093
  title: Guaranteed Recovery of Unambiguous Clusters
  url: https://arxiv.org/abs/2501.13093
solves:
- P-guaranteed-recovery-of-unambiguous-clusters
uses:
- density-based-seed-extraction
- greedy-nearest-seed-expansion
- hierarchical-dendrogram-construction
- local-maximum-sparsity-detection
breaks_obstacle:
- clustering-ambiguity-without-recovery-guarantee
- intra-cluster-subregion-mimics-distinct-cluster
depends_on: []
combines_with: []
provenance:
  domain_engineer:
    role: eng-01
    exec_on: eng-10
    box: BoxC
    port: '19010'
    tok_s: 58.93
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
    exec_on: eng-07
    box: BoxB
    score: 5
experimental_model: physical_or_computational_experiment
---

## 0. One-Sentence Insight & The Trick

- **One-Sentence Insight:** A $K$-clustering is recoverable by a density-based algorithm whenever it satisfies two precise information-theoretic conditions—weak separability and local maximum separability—which together formalize the situation where no two high-density regions within a cluster look more like two distinct clusters than two truly distinct clusters do [s:002][s:003].
- **The Trick:** Instead of optimizing a clustering quality measure, the algorithm first identifies $K$ partial clusters (seeds) using a density-based approach by sequentially finding seeds of decreasing density, then adds unclustered points to the initial $K$ partial clusters in a greedy manner to form a complete clustering [s:003][s:013].
- **Counterfactual:** Without these conditions, a dataset often has more than one weakly separable $K$-clustering, so it is impossible to guarantee recovery of the intuitively correct one using density alone [s:028][s:033].

## 1. What Was the Problem?

Clustering is often a challenging problem because of the inherent ambiguity in what the "correct" clustering should be, and even when the number of clusters $K$ is known this ambiguity often still exists [s:002]. The ambiguity persists particularly when there is variation in density among different clusters, and when clusters have multiple relatively separated regions of high density [s:002][s:005]. These difficulties cause many algorithms to incorrectly separate a true cluster into multiple clusters, while merging true clusters or failing to detect sufficiently prominent true clusters of low density [s:005]. The problem is compounded by the well-known fact that many clustering algorithms are ineffective at identifying non-convex clusters, which are present in applications including image segmentation, geospatial data, and time series data [s:005]. The core challenge is therefore to propose an information-theoretic characterization of when a $K$-clustering is ambiguous, and to design an algorithm that recovers the clustering whenever it is unambiguous [s:002][s:006].

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)

The most widely used paradigms for finding non-convex clusters are spectral clustering and density-based clustering [s:010]. Spectral clustering algorithms perform dimensionality reduction on the data points and run a simple clustering algorithm such as $K$-means to cluster the low-dimensional data, and while spectral clustering is very well studied from a theoretical standpoint, most widely used density-based algorithms do not come with theoretical guarantees on when a clustering is recoverable [s:010]. DBSCAN was the first widely-used density-based clustering algorithm, and since then many algorithms have been designed to improve upon various aspects of DBSCAN, including OPTICS and HDBSCAN which were both designed to improve upon DBSCAN's ability to output clusters of varying density [s:011][s:012]. On the theoretical side, there has been a recent line of work studying $\lambda$-density level set estimation using DBSCAN, but the authors are not aware of any existing mathematical analysis of density-based clustering algorithms that gives guarantees similar to those presented in this work [s:012][s:014]. The bottleneck is thus the absence of a condition characterizing when a $K$-clustering is unambiguous, without which no algorithm can be guaranteed to recover it [s:006][s:014].

## 3. What Solution Worked

The solution has two parts. First, an information-theoretic characterization defines when a $K$-clustering $C$ of $X$ is unambiguous through two conditions: **weak separability**, meaning each $c \in C$ is $\epsilon$-connected for some $\epsilon < \min_{c' \in C, c' \neq c} \epsilon(c, c')$, and **local maximum separability**, meaning $A^\ell(C) < \min_{c, c' \in C} \min_{z \in X_c^*} A(z, c')$ [s:026][s:038]. Second, the algorithm works in two phases: it identifies $K$ partial clusters (seeds) using a density-based approach by sequentially finding seeds of decreasing density, and then adds unclustered points to the initial $K$ partial clusters in a greedy manner to form a complete clustering [s:003][s:013]. This framework yields provable recovery of unambiguous $K$-clusterings that can have clusters with arbitrarily many relatively separated regions of high density, arbitrary variation in density among different clusters, arbitrary variation in density within clusters, and arbitrarily shaped clusters [s:007]. The approach is information-theoretic in the sense that the algorithm guarantees recovery of a $K$-clustering whenever the dataset warrants an unambiguous $K$-clustering in this framework, in contrast to algorithms like $K$-means that are motivated by the optimization of a clustering quality measure [s:007].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)

1. **Define sparsity.** For each point $x \in X$ with density parameter $N_p$, compute $\epsilon_{N_p}(x)$, the minimum distance $\epsilon$ such that there are $N_p$ points in $X$ at distance at most $\epsilon$ from $x$ including $x$ itself, i.e. the distance to its $(N_p-1)$th nearest neighbor; density at $x$ is $1/\epsilon_{N_p}(x)$ [s:015].
2. **Build the dendrogram.** Construct the unique dendrogram $G = (V,E)$ for dataset $X$ and parameter $N_p$, where each node $v$ corresponds to an $\epsilon$-cluster with value $\epsilon(v)$, and the children of $v$ form the smallest possible partition of the maximal cluster $c(v)$ into maximal clusters [s:020][s:021][s:022].
3. **Check weak separability.** Verify that each cluster $c \in C$ is $\epsilon$-connected for some $\epsilon < \min_{c' \in C, c' \neq c} \epsilon(c,c')$; by Lemma this holds if and only if $C$ is a dendrogram clustering, i.e. every cluster in $C$ is maximal [s:026][s:030][s:031].
4. **Identify local maxima.** A point $x \in X$ is a local maximum if $\epsilon_{N_p}(y) \geq \epsilon_{N_p}(x)$ for all $y \in X$ such that $d(x,y) \leq \epsilon_{N_p}(x)$ [s:034].
5. **Compute $A^\ell(C)$.** For every local maximum $x \in X$ where there exists a $y \in c(x)$ with $\epsilon_{N_p}(y) \leq \epsilon_{N_p}(x)$, compute $\max_{y} A(x,y)$ where $A(x,y)$ is the value of $A$ such that $A \cdot \epsilon_{N_p}(x) = \epsilon(x,y)$; then $A^\ell(C)$ is the minimum such maximum over all qualifying local maxima [s:036][s:037].
6. **Check LM-separability.** Verify $A^\ell(C) < \min_{c, c' \in C} \min_{z \in X_c^*} A(z, c')$, where $X_c^*$ is the set of all points $x$ in $c$ with $\epsilon_{N_p}(x) = \min_{y \in c} \epsilon_{N_p}(y)$, i.e. the highest-density points in $c$; if $C$ has only one local maximum per cluster it is trivially LM-separable [s:035][s:038].
7. **Extract $K$ seeds.** Sequentially find $K$ seeds of decreasing density using a density-based approach on the dendrogram, where any antichain $S \subset V$ induces a partial clustering $\{c(v) : v \in S\}$ [s:013][s:023].
8. **Greedy expansion.** Add unclustered points to the initial $K$ partial clusters in a greedy manner to form a complete clustering, where the minimum $\epsilon$-distance from a point $x$ to a cluster $c$ is $\epsilon(x,c) = \min_{y \in c} \epsilon(x,y)$ [s:003][s:019].
9. **Guaranteed recovery.** If both weak separability and LM-separability hold, the algorithm is guaranteed to recover $C$, since $C$ is a dendrogram clustering and no intra-cluster sub-region looks more separated than the true inter-cluster boundaries [s:006][s:007][s:039].

## 5. Concrete Walkthrough / Core Equation

Consider a one-dimensional dataset with $N_p = 2$ and two clusters $c_1 = \{1, 2, 3\}$ and $c_2 = \{10, 11, 12\}$, so each point's sparsity $\epsilon_2(x)$ is its distance to its nearest neighbor [d:toy_check]. For $N_p = 2$, $\epsilon_2(x)$ equals the distance to the nearest neighbor, so every point in $c_1$ and every point in $c_2$ has sparsity equal to the spacing between consecutive points, which is $1$ [d:toy_check]. Weak separability requires each cluster to be $\epsilon$-connected for some $\epsilon$ strictly less than the minimum inter-cluster $\epsilon$-distance; each cluster is $\epsilon$-connected at $\epsilon = 1$, while the minimum inter-cluster $\epsilon$-distance is $7$, so weak separability holds [s:026][d:toy_check]. For LM-separability, every point is a local maximum because all points within distance $\epsilon_{N_p}(x) = 1$ have sparsity at least $1$, and $X_{c_1}^* = X_{c_2}^*$ equals the full clusters since all points share the minimum sparsity [s:034][s:035][d:toy_check]. The relative separability $A(x,y)$ satisfies $A \cdot \epsilon_{N_p}(x) = \epsilon(x,y)$, so within a cluster the maximum relative separability to a same-or-higher-density neighbor is $1/1 = 1$, giving $A^\ell(C) = 1$ [s:036][s:037][d:toy_check]. The inter-cluster relative separability is $\min_{z \in X_{c_1}^*} A(z, c_2) = 7/1 = 7$, and since $A^\ell(C) = 1 < 7$ the clustering is LM-separable and recovery is guaranteed [s:038][d:toy_check].

```python
# [d:toy_check]
import numpy as np

# 1D dataset: two clusters {1,2,3} and {10,11,12}, density parameter Np = 2
X = np.array([1.0, 2.0, 3.0, 10.0, 11.0, 12.0])
Np = 2

# eps_Np(x) = distance to (Np-1)th nearest neighbor (including x itself in the count)
pairwise = np.sort(np.abs(X[:, None] - X[None, :]), axis=1)
eps_Np = pairwise[:, Np - 1]

# --- Weak separability (Definition, [s:026]) ---
# Each cluster must be eps-connected for some eps < min inter-cluster eps-distance.
eps_c1 = eps_Np[:3].max()          # max sparsity inside c1
eps_c2 = eps_Np[3:].max()          # max sparsity inside c2
inter_eps_dist = min(abs(X[i] - X[j]) for i in range(3) for j in range(3, 6))
assert eps_c1 < inter_eps_dist, "weak separability fails for c1"
assert eps_c2 < inter_eps_dist, "weak separability fails for c2"

# --- LM-separability (Definition, [s:038]) ---
# A(x,y) solves A * eps_Np(x) = eps(x,y); within a cluster the max relative
# separability to a same-or-higher-density neighbor is 1/1 = 1, so A^ell(C) = 1.
A_ell = 1.0

# min_{z in X_c1*} A(z, c2): relative separability of highest-density points to c2
min_inter_A = min(abs(X[i] - X[j]) / eps_Np[i] for i in range(3) for j in range(3, 6))

assert A_ell < min_inter_A, "LM-separability fails"
print(f"eps_c1={eps_c1}, eps_c2={eps_c2}, inter_eps_dist={inter_eps_dist}")
print(f"A_ell={A_ell}, min_inter_A={min_inter_A}")
print("Weak separability and LM-separability both verified -> recovery guaranteed.")
```

## 6. Verification & Where It Breaks

Verification rests on two precise conditions. Weak separability is equivalent to $C$ being a dendrogram clustering, because if $C$ is weakly separable then each cluster in $C$ is maximal, and every maximal cluster has a corresponding node in the dendrogram [s:030][s:031][s:032]. Weak separability alone is not adequate as a sufficient condition for clustering recoverability, because a dataset $X$ often has more than one weakly separable $K$-clustering, and if there are two weakly separable clusterings it is impossible to guarantee that one of them is recovered [s:028][s:033]. LM-separability supplies the missing constraint: it specifies that for every local maximum $x \in X$ where there exists a $y \in c(x)$ whose density is at least as high as that of $x$, the relative separability of $x$ to such a $y$ is smaller than the relative separability of any highest-density point in a cluster to another cluster [s:039]. The two conditions are logically independent—LM-separability does not imply weak separability, as shown by the example $C = [\{7, 8, 10, 13, 21\}, \{17, 25, 27\}]$ with $N_p = 2$, which is clearly not weakly separable because the clusters overlap but is LM-separable since $7, 8, 25, 27$ are the only local maxima [s:042]. The framework breaks down exactly when these conditions fail, since a dataset with multiple weakly separable $K$-clusterings admits no guarantee of recovering the intuitively correct one [s:033]. On the practical side, a version of the algorithm modified to effectively handle overlapping clusters requires little parameter selection and displays improved performance on many datasets compared to widely used algorithms for non-convex cluster recovery [s:004][s:008].
