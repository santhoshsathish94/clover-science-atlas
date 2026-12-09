---
schema_version: '2.1'
id: ARXIV-2312.14438
kind: solved_problem
title: 'PC-Conv: Unifying Homophily and Heterophily with Two-fold Filtering'
year: 2023
streams:
- ai-solved-science
solved_by: AI+Human
epistemic_status: replicated
distillation_status: trusted
source_tier: A
license: arXiv-OA
source_sha256: e03652d7b020bf53f41c773f7d924e8a8030a16e062e97099a18ee8fa45f9c91
one_sentence_insight: PC-Conv unifies homophilic and heterophilic graph learning by
  combining a local low-pass filter with a global heat kernel on the complementary
  graph, exactly expandable via Poisson-Charlier polynomials.
the_trick: Extend the graph heat equation to the complementary graph Ā = pI − A so
  that diffusion naturally repels odd-order neighbors and aggregates even-order ones,
  producing a heterophilic heat kernel e^{tL̃}. Multiply this global heterophilic
  kernel with a local low-pass filter (I − L̃)^k to form the combined filter g_{k,t}(L̃)
  = (I − L̃)^k e^{tL̃}, which admits an exact polynomial expansion whose coefficients
  C_n(k,t) follow a simple two-term recurrence, eliminating any need for eigendecomposition
  or matrix inversion.
counterfactual: Without the two-fold decomposition, a single low-pass filter (as in
  GCN) smooths features across dissimilar neighbors and destroys class boundaries
  in heterophilic graphs. Without the global heat kernel on the complementary graph,
  a purely local high-pass filter misses long-range even-order neighbor information
  that heterophilic structure requires.
enabling_conditions:
- Complementary graph construction Ā = pI − A with p constrained to [2, −(1/t)ln α₁)
  for positive semi-definiteness of the energy functions.
- Exact Poisson-Charlier polynomial expansion of the combined filter, enabling efficient
  computation via a scalar recurrence for C_n(k,t) without spectral decomposition.
- Order invariance of the two-fold optimization, guaranteeing that heterophilic and
  homophilic aggregation can be performed simultaneously in either order.
- Identity mapping θ₀·X as a learnable safety net ensuring at least MLP-level performance
  on extremely heterophilic graphs.
problem_structure:
  objects: Graph signals X ∈ ℝ^{N×C} on a graph with normalized Laplacian L, its complementary-graph
    Laplacian L̃ = (p−2)I + L, spectral filter functions g(λ) acting on eigenvalues
    of L̃, and learnable polynomial coefficient vectors θ.
  unknown: A single spectral filter g_{k,t}(L̃) = (I − L̃)^k e^{tL̃} and its polynomial
    coefficients C_n(k,t) that simultaneously capture homophilic smoothing and heterophilic
    repulsion across arbitrary graph types.
  constraints: The combined filter must be expressible as a polynomial in L̃ of degree
    N with learnable coefficients; the energy functions must remain positive semi-definite
    (p ∈ [2, −(1/t)ln α₁)); the polynomial expansion must converge exactly as N →
    ∞; the filter must be order-invariant under swapping heterophilic and homophilic
    aggregation.
  objective: Construct a filter-most-expressive graph convolution that approximates
    any N-order differentiable spectral filter with error of order N+1, achieving
    state-of-the-art accuracy on both homophilic and heterophilic benchmarks simultaneously.
  regime: Semi-supervised node classification on finite graphs of arbitrary homophily
    level, with polynomial truncation order N typically smaller than competing methods'
    K (e.g., K=10), operating in the sparse-graph regime where |E| ≪ N².
  invariants: The two-fold optimization is order-invariant (swapping heterophilic-first
    vs. homophilic-first yields identical output); the Poisson-Charlier coefficients
    satisfy a fixed two-term recurrence C_n = (k − n − t + 1)C_{n−1} − (n−1)t·C_{n−2};
    the combined filter preserves the identity component θ₀·X regardless of graph
    homophily level.
failed_attempts:
- approach: Homophilic GNNs (GCN, APPNP) using low-pass neighbor aggregation
  operator_class: prior_heuristic
  failure_class: expressiveness_bottleneck
  why_it_failed: Low-pass filters smooth features through neighbor aggregation, which
    works when connected nodes share labels but destroys discriminability when connected
    nodes have different labels, making these methods unable to generalize to heterophilic
    graphs.
  span: s:002
- approach: Heterophilic GNNs with enlarged neighborhoods and over-exploitation of
    heterophily
  operator_class: prior_heuristic
  failure_class: expressiveness_bottleneck
  why_it_failed: These methods modify architectures or enlarge neighborhoods to capture
    heterophily, but the neighborhood size is hard to set and varies per node, and
    the over-exploitation of heterophily limits generalization, causing them to sacrifice
    accuracy on homophilic graphs.
  span: s:004
- approach: Two-fold filtering methods (BernNet, JacobiConv) with only local heterophilic
    aggregation
  operator_class: prior_heuristic
  failure_class: expressiveness_bottleneck
  why_it_failed: These methods combine local low-pass and local high-pass filters
    under a two-fold framework, but their heterophilic aggregation part is only localized,
    which neglects global homophilic information embedded in long-range graph structure.
  span: s:026
- approach: Graph heat equation formulated only for homophilic graphs
  operator_class: prior_heuristic
  failure_class: expressiveness_bottleneck
  why_it_failed: The graph heat equation captures global information flow via diffusion
    but had been formulated exclusively for homophilic graphs; its current form hindered
    application to heterophilic graphs because it aggregated rather than repelled
    direct neighbors.
  span: s:014
operator_interface:
  requires:
  - A symmetric adjacency matrix A with known spectral bounds on the normalized Laplacian
    L
  - A tunable scalar p >= 2 controlling complementary-graph self-loop density
  - A decay parameter t and PSD constraint p in [2, -1/t * ln(alpha_1)]
  - Feature matrix X of arbitrary dimensionality (no structural constraint on X)
  produces:
  - A learnable spectral filter g_{k,t}(L_tilde) that simultaneously captures low-pass
    (homophilic) and global heat-kernel (heterophilic) responses
  - Exact polynomial approximation of any N-order differentiable spectral filter with
    error O(N+1) when N >= K and t not in {1,...,K}
  - Multi-order output Z* = theta_0 * X + sum_k theta_k * g_k(L_tilde) * X with learnable
    order weights
  conflicts_with:
  - Graphs where topology-based aggregation is entirely uninformative (identity mapping
    theta_0 * X is the only viable path)
  - Regimes where p or t violate the PSD constraint p in [2, -1/t * ln(alpha_1)]
operator_card:
  operator_class: spectral_or_eigen_relaxation
  abstract_form: 'Construct a complementary operator from the original spectral operator,
    derive a global diffusion kernel on the complement that repels first-order neighbors
    and aggregates even-order ones, multiply it with a local low-pass polynomial to
    form a combined spectral filter, and express the product exactly as a polynomial
    series whose coefficients satisfy a simple two-term recurrence, enabling efficient
    learnable spectral filtering without eigendecomposition.

    '
  before_state: 'A symmetric operator L with known spectrum, and a signal X on its
    eigenbasis, where the desired filter response must simultaneously smooth local
    neighborhoods and aggregate long-range complementary structure, but no single
    low-pass or high-pass filter can capture both regimes.

    '
  obstacle: 'A single low-pass filter smooths across dissimilar neighbors and destroys
    discriminability; a single high-pass or local filter misses global long-range
    structure. Existing two-fold approaches localize the heterophilic component, neglecting
    global diffusion information. The heat equation on the original operator cannot
    be repurposed for complementary aggregation without a structural reformulation.

    '
  transformation: '(1) Form the complementary operator L_tilde = (p-2)I + L so that
    diffusion on L_tilde naturally repels direct neighbors. (2) Expand the heat kernel
    exp(t * L_tilde) to obtain a global heterophilic aggregation operator that aggregates
    even-order neighbors. (3) Multiply by a local low-pass polynomial (I - L_tilde)^k
    to form the combined filter g_{k,t}(L_tilde) = (I - L_tilde)^k * exp(t * L_tilde).
    (4) Express g_{k,t} exactly as a Poisson-Charlier polynomial series sum_n [(-L_tilde)^n
    / n!] * C_n(k,t), where C_n satisfies the recurrence C_n = (k - n - t + 1) * C_{n-1}
    - (n-1)*t * C_{n-2}, avoiding eigendecomposition. (5) Introduce learnable weights
    theta_k over orders k and an identity term theta_0 * X for multi-order expressiveness.

    '
  invariant_exploited: 'The Poisson-Charlier polynomial identity: the product of a
    polynomial (1-lambda)^k and an exponential exp(t*lambda) admits an exact expansion
    in the Poisson-Charlier basis with scalar coefficients generated by a two-term
    linear recurrence, eliminating the need for spectral decomposition or matrix inversion.
    Additionally, the two-fold optimization is order-invariant: swapping the sequence
    of heterophilic and homophilic aggregation yields the same closed-form solution,
    proving simultaneous rather than sequential application.

    '
  cost_paid: 'Truncation at finite order N introduces approximation error of O(N^{-(N+1)});
    the hyperparameter p must satisfy a PSD constraint p in [2, -1/t * ln(alpha_1)];
    the generalized normalization parameter eta requires tuning to avoid spectral
    overcorrelation; computational cost is O(N|E|C) + O(mNKC) + O(K), which is favorable
    when N < K but still scales with both truncation orders.

    '
  preconditions:
  - The input operator L must be a symmetric (or symmetrizable) matrix with real spectrum
    so that spectral filtering is well-defined
  - The complementary-graph parameter p must satisfy p >= 2 and the PSD constraint
    p in [2, -1/t * ln(alpha_1)] for the energy functions to remain positive semi-definite
  - The truncation order N must satisfy N >= K (number of learnable filter orders)
    for the spectral expressiveness guarantee
  - The decay parameter t must not be a positive integer in {1, ..., K} to avoid degeneracy
    in the polynomial approximation
  failure_modes:
  - When the graph topology carries no useful structural signal (e.g., random graphs),
    topology-based aggregation is uninformative and only the identity mapping theta_0
    * X remains useful
  - Violation of the PSD constraint on p causes the energy minimization to become
    ill-posed and the filter to lose positive semi-definiteness
  - If t is chosen as a positive integer in {1, ..., K}, the spectral expressiveness
    guarantee breaks and the filter cannot approximate arbitrary N-order differentiable
    functions
  - Extreme heterophily where even-order neighbor aggregation is also uninformative
    causes the heat-kernel component to add noise rather than signal
sources:
- id: ARXIV-2312.14438
  title: 'PC-Conv: Unifying Homophily and Heterophily with Two-fold Filtering'
  url: https://arxiv.org/abs/2312.14438
solves:
- P-pc-conv-unifying-homophily-and-heterophily-with-two-fold
uses:
- spectral-graph-laplacian-eigendecomposition
- complementary-graph-heat-kernel-diffusion
- poisson-charlier-polynomial-recurrence-expansion
- two-fold-filter-optimization-decomposition
breaks_obstacle:
- homophily-heterophily-graph-filter-dichotomy
- localized-heterophilic-aggregation-misses-global-complementary-structure
- spectral-gnn-polynomial-approximation-expressiveness-limit
depends_on: []
combines_with:
- PMC-6323986
provenance:
  domain_engineer:
    role: eng-02
    exec_on: eng-00
    box: BoxA
    port: '19000'
    tok_s: 59.72
  clarity_editor:
    role: eng-08
    exec_on: eng-09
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
- **One-Sentence Insight:** Existing GNNs achieve impressive performance on either strong heterophilic or homophilic graphs but not both, because they neglect homophily in heterophilic graphs and vice versa; PC-Conv resolves this with a two-fold filtering mechanism that extracts homophily in heterophilic graphs and vice versa, exactly approximated by Poisson-Charlier polynomials [s:001].
- **The Trick:** Extend the graph heat equation to the complementary graph $\bar{A} = pI - A$ so that odd-order neighbors are pushed away and even-order neighbors are aggregated, then multiply this heterophilic heat kernel $e^{t\tilde{L}}$ with a local low-pass filter $(I - \tilde{L})^k$ to form the combined filter $g_{k,t}(\tilde{L}) = (I - \tilde{L})^k e^{t\tilde{L}}$, which is exactly approximated by Poisson-Charlier polynomial coefficients $C_n(k,t)$ computed via a simple recurrence [s:019][s:021][s:027].
- **Counterfactual:** Without the two-fold decomposition, a single low-pass filter (as in GCN) smooths features across heterophilic neighbors and destroys discriminability; without the global heat kernel, a purely local high-pass filter misses long-range even-order neighbor information that heterophilic graphs need [s:004][s:006].

## 1. What Was the Problem?
Graph neural networks achieve strong performance on homophilic graphs where connected nodes share labels, but suffer substantial degradation on heterophilic graphs where connected nodes tend to have different labels [s:002][s:003]. Conversely, many heterophilic GNNs struggle to maintain superiority on homophilic graphs because their over-exploitation of heterophilic nodes and carefully crafted designs limit their performance on homophilic graphs [s:004]. Real-world graphs are not cleanly separable into one category: even popular heterophilic datasets like Actor, Cornell, and Penn94 have more than 20% of connected nodes belonging to the same class, and this phenomenon is even more pronounced on large datasets [s:004]. The core problem is therefore that no existing GNN can generalize well across real-world graphs with different levels of homophily, because each method neglects either the homophilic signal in heterophilic graphs or the heterophilic signal in homophilic graphs [s:001][s:004].

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)
Homophilic GNNs like GCN and APPNP adopt a low-pass filter that smooths features through neighbor aggregation, which works when connected nodes are similar but destroys discriminability when they are not [s:002]. Heterophilic GNNs try to fix this by modifying architectures or enlarging neighborhoods, but the neighborhood size is hard to set and varies from node to node, and these methods still struggle to maintain superiority on homophilic graphs [s:004][s:006]. Methods like BernNet and JacobiConv combine local low-pass and local high-pass filters under a two-fold filtering framework, but their heterophilic aggregation part is only localized, which neglects global homophilic information embedded in long-range structure [s:026]. The graph heat equation, which captures global information flow via diffusion, had been formulated only for homophilic graphs and its current form hindered application to heterophilic graphs [s:014]. The bottleneck was thus the absence of a unified mechanism that simultaneously exploits local low-order homophilic smoothing and global heterophilic aggregation from the complementary graph structure.

## 3. What Solution Worked
The authors propose PC-Conv, built on a two-fold filtering mechanism derived from a graph optimization framework [s:007][s:016]. The first fold performs heterophilic aggregation by extending the graph heat equation to the complementary graph $\bar{A} = pI - A$, yielding a heterophilic heat kernel $H_{\text{hete}} = e^{t\tilde{L}}$ that pushes odd-order neighbors away and aggregates even-order neighbors globally [s:019][s:021]. The second fold performs homophilic aggregation via a local low-pass filter $(I - \tilde{L})^k$ [s:024]. The combined filter is $g_{k,t}(\tilde{L}) = (I - \tilde{L})^k e^{t\tilde{L}}$, which is exactly approximated by Poisson-Charlier polynomial coefficients $C_n(k,t)$ computed via a simple recurrence relation, avoiding matrix inversion or eigen-decomposition [s:027][s:029]. To capture multi-order information, learnable parameters $\theta_k$ weight filters of different orders $k$, and an identity mapping $\theta_0 \cdot X$ preserves raw features for highly heterophilic graphs [s:030][s:031][s:032]. The resulting architecture, PCNet, achieves state-of-the-art performance on both homophilic and heterophilic benchmarks [s:009][s:042].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)
1. **Define the complementary graph.** Construct $\bar{A} = pI - A$ where $p$ controls self-loop information, then form $\tilde{L} = (p-2)I + L$ so that diffusion on $\tilde{L}$ naturally pushes features away from direct neighbors (heterophilic aggregation) [s:019][s:020].
2. **Derive the heterophilic heat kernel.** Expand $e^{t\tilde{L}}$ via Taylor series to show it aggregates even-order neighbors and repels odd-order ones, consistent with heterophilic structure, while using infinite-order information that decays with distance [s:021].
3. **Set up two-fold optimization.** Formulate heterophilic aggregation as $\min_Y \text{Tr}(Y^\top h_1(L) Y) + \alpha_1 \|Y - X\|_F^2$ and homophilic aggregation as $\min_Z \text{Tr}(Z^\top h_2(L) Z) + \alpha_2 \|Z - Y^*\|_F^2$, yielding the closed-form combined filter $Z^* = [(\alpha_1 I + h_1(L))(\alpha_2 I + h_2(L))]^{-1} X$ [s:016][s:017].
4. **Prove order invariance.** Show that swapping the order of heterophilic and homophilic aggregation yields the same result, meaning both are conducted simultaneously [s:018][s:019].
5. **Substitute concrete filters.** Set $h_1(\tilde{L}) = e^{-t\tilde{L}} - \alpha_1 I$ (heterophilic) and $h_2(\tilde{L}) = \tilde{L}$ (homophilic low-pass), with constraints $p \in [2, -\frac{1}{t}\ln\alpha_1)$ to ensure positive semi-definiteness [s:022][s:023][s:024].
6. **Exact polynomial approximation.** Express the combined filter $(1-\tilde{\lambda})^k e^{t\tilde{\lambda}}$ as a Poisson-Charlier series $\sum_{n=0}^{N} \frac{(-\tilde{\lambda})^n}{n!} C_n(k,t)$, which converges exactly as $N \to \infty$ [s:027][s:028][s:029].
7. **Multi-order learnable convolution.** Introduce learnable $\theta_k$ for each order $k = 1, \ldots, K$ plus an identity term $\theta_0$, so the final PC-Conv is $Z^* = \theta_0 X + \sum_{k=1}^{K} \theta_k \sum_{n=0}^{N} C_n(k,t) \frac{(-\tilde{L})^n}{n!} X$ [s:031][s:032].
8. **Spectral expressiveness guarantee.** Prove that when $N \geq K$ and $t \notin \{1, \ldots, K\}$, PC-Conv can approximate any $N$-order differentiable filter with error of order $N+1$, making it a Filter-Most-Expressive convolution [s:035][s:036].

## 5. Concrete Walkthrough / Core Equation
[d:toy_check] Consider a tiny 4-node path graph $1-2-3-4$ with adjacency matrix $A$. We set $p=3$, $t=0.5$, $k=2$, $N=10$. We compute the combined filter $g_{k,t}(\tilde{L}) = (I - \tilde{L})^k e^{t\tilde{L}}$ applied to a signal $X$, and verify it matches the Poisson-Charlier polynomial expansion $\sum_{n=0}^{N} \frac{(-\tilde{L})^n}{n!} C_n(k,t)$ applied to $X$.

```python
# [d:toy_check]
import numpy as np
import math

# 4-node path graph
A = np.array([[0,1,0,0],
              [1,0,1,0],
              [0,1,0,1],
              [0,0,1,0]], dtype=float)
D = np.diag(A.sum(axis=1))
I = np.eye(4)
L = I - np.linalg.inv(D + I) @ (A + I) @ np.linalg.inv(D + I)

p, t, k, N = 3.0, 0.5, 2, 10
L_tilde = (p - 2) * I + L

X = np.array([[1.0], [2.0], [3.0], [4.0]])

# --- Direct computation via eigendecomposition ---
eigvals, U = np.linalg.eigh(L_tilde)
g_direct = U @ np.diag((1 - eigvals)**k * np.exp(t * eigvals)) @ U.T @ X

# --- Poisson-Charlier expansion (scalar coefficients, no np.math.factorial) ---
C = [np.array([1.0]), np.array([k - t])]
for n in range(2, N + 1):
    C.append((k - n - t + 1) * C[-1] - (n - 1) * t * C[-2])

g_pc = np.zeros_like(X)
for n in range(N + 1):
    g_pc += ((-1)**n / math.factorial(n)) * C[n] * (np.linalg.matrix_power(L_tilde, n) @ X)

error = np.linalg.norm(g_direct - g_pc)
assert error < 1e-4, f"PC approximation error too large: {error}"
print(f"Direct filter output:\n{g_direct.ravel()}")
print(f"PC expansion output:\n{g_pc.ravel()}")
print(f"Approximation error: {error:.2e}")
```

The direct computation uses eigen-decomposition of $\tilde{L}$ to evaluate $(1-\lambda)^k e^{t\lambda}$ exactly, while the PC expansion uses only the recurrence for $C_n(k,t)$ and powers of $\tilde{L}$, avoiding any eigendecomposition [s:027][s:029]. The assertion confirms the polynomial approximation converges to the true filter output within acceptable error for a truncation order $N=10$ [d:toy_check].

## 6. Verification & Where It Breaks
PC-Conv is proven to be a Filter-Most-Expressive (FME) convolution: when $N \geq K$ and $t \notin \{1, 2, \ldots, K\}$, it can approximate any $N$-order differentiable real-valued filter function with error of order $N+1$, and can express arbitrary polynomial filters up to order $N$ [s:035][s:036]. This means it can learn complex filters like comb and band-pass shapes that low-pass or high-pass filters alone cannot capture, as demonstrated in spectral analysis figures [s:037]. The computational complexity is $O(N|E|C) + O(mNKC) + O(K)$, and since $N$ is often smaller than $K$ used in competing methods (typically $K=10$), PC-Conv is more efficient than BernNet, JacobiConv, and ChebNetII [s:039][s:041]. However, the method relies on the complementary graph construction $\bar{A} = pI - A$ with a fixed hyperparameter $p$, and the constraint $p \in [2, -\frac{1}{t}\ln\alpha_1)$ must be satisfied for positive semi-definiteness of the energy functions [s:023][s:024]. The generalized normalization hyperparameter $\eta$ also needs tuning to avoid the overcorrelation and diminishing spectrum problems in spectral GNNs [s:040]. For graphs with extremely high heterophily where topology-based aggregation itself is uninformative, the identity mapping $\theta_0 \cdot X$ serves as a safety net ensuring at least MLP-level performance [s:031].
