---
schema_version: '2.1'
id: ARXIV-1910.12490
kind: solved_problem
title: Same-Cluster Querying for Overlapping Clusters
year: 2019
streams:
- computer-science
solved_by: Human
epistemic_status: replicated
distillation_status: staged
source_tier: A
license: arXiv-OA
source_sha256: 5197060144c437ce4b2a8cfe0aad2bffd52c04d7db05aa283ddea861af106990
one_sentence_insight: Overlapping cluster memberships can be recovered from a small number of pairwise
  same-cluster queries by exploiting the low-rank structure of the similarity matrix and solving a linear
  system once a full-rank basis is found.
the_trick: Sample a small subset of elements, query all pairs within it, and identify k linearly independent
  membership vectors that form a basis of R^k. Then query every remaining element against just those k
  basis vectors, yielding a k-variable linear system whose unique solution gives the element's full membership
  vector. For noisy oracles, triangle-count statistics aggregate many weak pairwise signals into reliable
  similarity estimates.
counterfactual: Without the low-rank factorization insight, one would need to query all binomial(n,2)
  pairs to determine membership, making the problem intractable for large n. The paper shows that Theta(n
  log n) queries suffice when k = O(log n), a dramatic reduction from the quadratic baseline.
enabling_conditions:
- The similarity matrix A A^T has rank k, enabling linear-algebraic recovery once a full-rank basis is
  identified.
- Each element belongs to at most Delta clusters with Delta << k, so the number of unknowns per element
  is small.
- Under the uniform or i.i.d. ensemble with k >= 2*Delta - 2 and sufficiently many elements, the factorization
  A A^T is unique up to column permutation.
- For noisy oracles, the gap between expected triangle-count levels for different similarity values is
  large enough to distinguish them with high probability.
problem_structure:
  objects: An n × k binary membership matrix A where each row is a membership vector of Hamming weight
    Delta, and an oracle that answers pairwise same-cluster queries (direct, quantized, or dithered).
  unknown: The full membership matrix A (equivalently, each element's k-dimensional binary membership
    vector), recoverable up to column permutation.
  constraints: Each element belongs to at least 1 and at most Delta clusters (Hamming weight Delta). Queries
    are pairwise and binary or noisy. Recovery is only up to column permutation of A. Uniqueness of factorization
    requires k >= 2*Delta - 2 under the uniform ensemble.
  objective: Minimize the number of pairwise queries |Omega| needed to recover A exactly, and prove matching
    information-theoretic lower bounds.
  regime: Large-n regime with k = O(log n) clusters and Delta << k. Query complexity scales as Theta(n
    log n) for quantized responses and Theta(nk) for direct responses.
  invariants: The similarity matrix A A^T encodes all pairwise overlap counts. The rank of A is exactly
    k. The set of possible similarity values between any two elements is {0, 1, ..., Delta}, giving Delta
    + 1 distinct levels.
failed_attempts:
- approach: Querying algorithms and lower bounds designed for flat (disjoint) clustering
  operator_class: prior_heuristic
  failure_class: non_identifiability_or_confounding
  why_it_failed: All prior querying algorithms assumed each element belongs to exactly one cluster, so
    the similarity matrix was a simple partition indicator. This structure does not extend to overlapping
    clusters, where even perfect knowledge of A A^T does not always uniquely determine A up to column
    permutation.
  span: s:004
- approach: Standard low-rank matrix completion theory
  operator_class: prior_heuristic
  failure_class: expressiveness_bottleneck
  why_it_failed: Generic low-rank matrix completion results give weaker guarantees because the specific
    binary structure of A A^T is not captured by standard completion theory, which does not exploit the
    combinatorial constraints of binary membership vectors.
  span: s:010
- approach: 1-bit matrix completion with dither noise assumptions
  operator_class: prior_heuristic
  failure_class: non_identifiability_or_confounding
  why_it_failed: Existing 1-bit matrix completion results rely on dither noise assumptions that may not
    hold in the overlapping cluster setting, leaving a gap between what those methods guarantee and what
    is needed here.
  span: s:010
operator_interface:
  requires:
  - A pairwise same-cluster oracle (direct, quantized, or dithered) over n elements belonging to k clusters
    with bounded overlap Delta
  - A random ensemble (uniform or i.i.d.) guaranteeing that a random subset of sufficient size contains
    k linearly independent membership vectors with high probability
  - Knowledge or estimability of k and Delta (or a grouping procedure to infer Delta from observed count
    levels)
  produces:
  - Exact or high-probability recovery of the n x k binary membership matrix A up to column permutation
  - Order-optimal query complexity Theta(nk) for direct responses or Theta(n polylog n) for quantized
    responses when k = O(log n)
  conflicts_with:
  - Adversarial or worst-case cluster structures where no cluster has a private fraction exceeding alpha*n
    of elements
  - Regimes where the sampled subset S is too small to contain k linearly independent vectors (|S| below
    the threshold set by k, Delta, and noise)
operator_card:
  operator_class: sparse_or_low_rank_projection
  abstract_form: 'Recover a low-rank binary factor matrix from a minimal set of pairwise inner-product
    queries by identifying a full-rank basis subset via random sampling, then projecting all remaining
    rows onto that basis and solving a small linear system per row.

    '
  before_state: 'An unknown n x k binary membership matrix A whose rows have bounded Hamming weight Delta,
    accessible only through a noisy or quantized pairwise oracle revealing inner products A_i^T A_j for
    queried pairs.

    '
  obstacle: 'The similarity matrix A A^T does not uniquely determine A up to column permutation under
    generic low-rank completion theory, and exhaustive pairwise querying costs O(n^2), making full recovery
    intractable without exploiting the specific binary structure.

    '
  transformation: '(1) Sample a random subset S of size O(k log k), query all pairs within S, and extract
    k linearly independent membership vectors forming a basis T. (2) For each remaining element i, query
    its inner products with the k basis vectors to form a k-variable linear system v = A_i^T T, then solve
    A_i^T = v T^{-1} and round to binary. For noisy oracles, replace raw queries with triangle-count statistics
    T_{ij} = sum_{r in S} 1[Y_{ir}=1 & Y_{jr}=1] and group counts into Delta+1 discrete levels.

    '
  invariant_exploited: 'The rank-k factorization A = A T T^{-1}: once a full-rank k x k submatrix T of
    membership vectors is known, every row of A lies in the row space of T, so k inner-product queries
    per row suffice to determine it uniquely via linear algebra.

    '
  cost_paid: 'O(|S|^2) queries for the exhaustive pairwise phase within the sampled subset S, plus O(nk)
    queries for the basis-projection phase; total Theta(n log n) when k = O(log n). Requires |S| large
    enough (depending on k, Delta, noise) to guarantee a full-rank basis with high probability.

    '
  preconditions:
  - Each element belongs to at most Delta clusters with Delta << k (bounded overlap)
  - The ensemble of membership vectors is random (uniform over weight-Delta binary vectors or i.i.d. Bernoulli)
    ensuring a random subset of sufficient size contains a full-rank basis
  - The oracle responses are either noiseless or have noise levels that produce Delta+1 distinguishable
    count levels (even if the noise parameter is unknown)
  failure_modes:
  - Sampled subset S is too small to contain k linearly independent membership vectors, causing the linear
    system to be underdetermined
  - Worst-case adversarial cluster structures where no cluster has a private fraction of elements exceeding
    a threshold, making basis identification impossible
  - Even with perfect knowledge of A A^T, the factorization is non-unique for adversarial matrices outside
    the uniform or i.i.d. ensemble (uniqueness requires k >= 2Delta - 2 and sufficient n)
  - Noise level so high that the Delta+1 count levels merge, making it impossible to distinguish different
    overlap values
sources:
- id: ARXIV-1910.12490
  title: Same-Cluster Querying for Overlapping Clusters
  url: https://arxiv.org/abs/1910.12490
solves:
- P-same-cluster-querying-for-overlapping-clusters
uses:
- linear-system-solve-from-basis-projections
- random-subset-sampling-for-rank-certification
- triangle-count-statistic-grouping-for-noise-resilience
breaks_obstacle:
- overlapping-membership-recovery-from-pairwise-oracle
- query-complexity-reduction-via-low-rank-factorization
depends_on: []
combines_with:
- ARXIV-2501.13093
provenance:
  domain_engineer:
    role: eng-01
    exec_on: eng-12
    box: BoxD
    port: '19012'
    tok_s: 50.51
  clarity_editor:
    role: eng-08
    exec_on: eng-08
    box: BoxC
  operator_normalizer:
    role: eng-10
    exec_on: eng-12
    box: BoxD
  intake_triage:
    role: eng-11
    exec_on: eng-11
    box: BoxC
---

## 0. One-Sentence Insight & The Trick
- **One-Sentence Insight:** Overlapping cluster membership can be recovered from a small number of pairwise same-cluster queries by exploiting the low-rank structure of the similarity matrix $\mathbf{A}\mathbf{A}^T$ and solving a linear system once a full-rank basis of membership vectors is found [s:006][s:020].
- **The Trick:** Sample a small subset $\mathcal{S}$, query all pairs within it to find $k$ linearly independent membership vectors, then query every remaining element against those $k$ basis vectors to solve for its membership via a $k$-variable linear system [s:020].
- **Counterfactual:** Without the low-rank factorization insight, one would need to query all $\binom{n}{2}$ pairs, making the problem intractable for large $n$; the paper shows $\Theta(n\log n)$ queries suffice when $k=O(\log n)$ [s:032].

## 1. What Was the Problem?
Given $n$ elements that belong to $k$ possibly overlapping clusters, and an oracle that answers pairwise queries about whether two elements share a cluster, recover the full clustering matrix $\mathbf{A}$ (an $n \times k$ binary membership matrix) using the minimum number of queries [s:002]. Each element can belong to multiple clusters simultaneously, so the membership vector $\mathbf{A}_i$ has Hamming weight $\Delta \geq 1$ [s:012]. The oracle can provide direct responses (the exact number of shared clusters), quantized binary responses (same-cluster or not, possibly noisy), or dithered responses (Gaussian noise before quantization) [s:008]. The goal is to find a query set $\Omega$ of minimum size $|\Omega|$ that allows exact recovery of $\mathbf{A}$ up to column permutation [s:012].

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)
All prior querying algorithms and lower bounds were designed exclusively for flat (disjoint) clustering where each element belongs to exactly one cluster [s:004][s:009]. None of the existing techniques extend to overlapping clusters because the similarity matrix $\mathbf{A}\mathbf{A}^T$ is no longer a simple partition indicator — even knowing $\mathbf{A}\mathbf{A}^T$ perfectly does not always uniquely determine $\mathbf{A}$ up to column permutation [s:006][s:013]. Standard low-rank matrix completion results give weaker guarantees because the specific binary structure of $\mathbf{A}\mathbf{A}^T$ is not captured by generic completion theory, and 1-bit matrix completion results rely on dither noise assumptions that may not hold here [s:010].

## 3. What Solution Worked
The authors design a two-phase algorithm: (1) sample a subset $\mathcal{S}$ of elements, query all pairs within $\mathcal{S}$, and identify $k$ linearly independent membership vectors forming a basis of $\mathbb{R}^k$; (2) query each remaining element against these $k$ basis vectors to obtain $k$ linear equations that uniquely determine its membership vector [s:020]. For noisy quantized responses, the algorithm uses triangle-count statistics $T_{ij} = \sum_{r \in \mathcal{S}} \mathds{1}[Y_{ir}=1 \cap Y_{jr}=1]$ to infer the unquantized similarity values, grouping counts into $\Delta+1$ clusters by their expected values [s:025][s:026]. The algorithm works even when the noise parameter $q$ is unknown, by grouping observed counts into distinct levels without prior knowledge of their expected values [s:024]. Matching information-theoretic lower bounds via Fano's inequality prove the algorithms are order-optimal [s:028][s:029].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)
1. **Sample subset $\mathcal{S}$:** Draw $|\mathcal{S}|$ elements uniformly at random from $\mathcal{N}$ and perform all $\binom{|\mathcal{S}|}{2}$ pairwise queries within $\mathcal{S}$ [s:019][s:020].
2. **Find a rank-$k$ basis:** Among the $|\mathcal{S}|$ sampled elements, identify a subset $\mathcal{T}$ of $k$ elements whose membership vectors are linearly independent (form a basis of $\mathbb{R}^k$). Under the uniform ensemble with $k \geq 3\Delta$, choosing $|\mathcal{S}|$ large enough ensures this happens with high probability [s:020][s:021].
3. **Query remaining elements:** For each of the $n - |\mathcal{S}|$ unsampled elements, query it against all $k$ basis elements, yielding $k$ linearly independent equations in $k$ unknowns (the membership vector) [s:020].
4. **Solve the linear system:** Solve the $k \times k$ system to recover the exact membership vector of each remaining element [s:020].
5. **Handle noise via triangle counts:** For quantized/noisy oracles, compute $T_{ij} = \sum_{r \in \mathcal{S}, r \neq i,j} \mathds{1}[Y_{ir}=1 \cap Y_{jr}=1]$ and group these counts into $\Delta+1$ levels corresponding to the possible values of $\mathbf{A}_i^T\mathbf{A}_j \in \{0,1,\ldots,\Delta\}$ [s:025][s:026].
6. **Total query complexity:** $|\Omega| = \binom{|\mathcal{S}|}{2} + |\mathcal{S}| \cdot (n - |\mathcal{S}|)$, which scales as $\Theta(n \log n)$ for $k = O(\log n)$ and $\Delta \ll k$ [s:032].

## 5. Concrete Walkthrough / Core Equation
Consider $n=6$ elements, $k=3$ clusters, $\Delta=2$ (each element in exactly 2 clusters). Let the true membership matrix be:
$$\mathbf{A} = \begin{bmatrix} 1 & 1 & 0 \\ 1 & 0 & 1 \\ 0 & 1 & 1 \\ 1 & 0 & 1 \\ 1 & 1 & 0 \\ 0 & 1 & 1 \end{bmatrix}$$
The similarity matrix $\mathbf{A}\mathbf{A}^T$ has entries $(\mathbf{A}\mathbf{A}^T)_{ij} = \mathbf{A}_i^T\mathbf{A}_j$ counting shared clusters [s:013]. Suppose we pick $\mathcal{S} = \{1,2,3\}$ as our basis set. Their membership vectors are $(1,1,0)$, $(1,0,1)$, $(0,1,1)$ — these are linearly independent over $\mathbb{R}$. For element 4 with membership $(1,0,1)$, we solve: $a \cdot 1 + b \cdot 1 + c \cdot 0 = 1$, $a \cdot 0 + b \cdot 0 + c \cdot 1 = 0$, $a \cdot 1 + b \cdot 0 + c \cdot 1 = 1$ — wait, we need to set up the system correctly using the similarity values. The query of element 4 against basis elements gives $\mathbf{A}_4^T \mathbf{A}_j$ for $j \in \mathcal{T}$, which equals $\mathbf{A}_4^T \mathbf{T}$ where $\mathbf{T}$ is the $k \times k$ submatrix of basis rows. Solving $\mathbf{A}_4^T \mathbf{T} = \mathbf{v}$ gives $\mathbf{A}_4^T = \mathbf{v}^T \mathbf{T}^{-1}$ [d:toy_check].

```python
# [d:toy_check]
import numpy as np

# True membership matrix: n=6, k=3, Delta=2
A = np.array([
    [1, 1, 0],
    [1, 0, 1],
    [0, 1, 1],
    [1, 0, 1],
    [1, 1, 0],
    [0, 1, 1]
], dtype=float)

# Similarity matrix
S = A @ A.T

# Basis set S = {0, 1, 2} (elements 1,2,3 in 0-indexed)
basis_idx = [0, 1, 2]
T = A[basis_idx, :]  # k x k matrix of basis membership vectors

# Verify T is full rank
assert np.linalg.matrix_rank(T) == 3, "Basis must be full rank"

# For element 3 (0-indexed), query similarity with basis elements
v = S[3, basis_idx]  # v_j = A_3^T A_{basis_j}

# Solve: v = A_3^T @ T  =>  A_3^T = v @ T^{-1}
recovered = np.linalg.solve(T.T, v)

# Round to nearest integer (binary membership)
recovered_binary = np.round(recovered).astype(int)

# Verify recovery matches ground truth
assert np.array_equal(recovered_binary, A[3, :]), f"Expected {A[3]}, got {recovered_binary}"

# Verify for all non-basis elements
for i in range(3, 6):
    v_i = S[i, basis_idx]
    rec_i = np.round(np.linalg.solve(T.T, v_i)).astype(int)
    assert np.array_equal(rec_i, A[i, :]), f"Element {i} mismatch"

print("All membership vectors recovered correctly via linear system solve.")
```
[d:toy_check]

## 6. Verification & Where It Breaks
The algorithm achieves order-optimal query complexity: for direct responses, both upper and lower bounds are $\Theta(nk)$; for quantized responses, both are $\Theta(n \cdot \text{polylog}\, n)$ when $k = O(\log n)$ and $\Delta \ll k$ [s:032]. Experiments on the MovieLens dataset with 3470 movies across 5 categories ($\Delta=2$) show the algorithm recovers clusters using approximately 2,948,935 queries out of 12 million possible, with theoretical $|\mathcal{S}|=245$ [s:035]. The method breaks when: (1) the basis set $\mathcal{S}$ is too small to contain $k$ linearly independent vectors — this requires $|\mathcal{S}|$ to exceed a threshold depending on $k$, $\Delta$, and noise $q$ [s:021]; (2) in the worst-case model, if no cluster has a "private" fraction exceeding $\alpha \cdot n$ of elements, the algorithm cannot guarantee recovery [s:031]; (3) even with perfect knowledge of $\mathbf{A}\mathbf{A}^T$, the factorization may not be unique for adversarial matrices — uniqueness is guaranteed only under the uniform ensemble ($k \geq 2\Delta - 2$, $n > c\binom{k}{\Delta}\log\binom{k}{\Delta}$) or i.i.d. ensemble ($n > \frac{c\log n + \log k}{1 - p(1-p)^k}$) [s:013][s:015].
