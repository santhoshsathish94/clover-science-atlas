---
schema_version: '2.1'
id: ARXIV-2005.00795
kind: solved_problem
title: Structure-Preserving Interpolation of Bilinear Control Systems
year: 2020
streams:
- engineering
solved_by: Human
epistemic_status: replicated
distillation_status: trusted
source_tier: A
license: arXiv-OA
source_sha256: 32a88f199efe34e45c8bbea526718dded336391768d9aed669ec750cf3d33d17
one_sentence_insight: Recursive resolvent-based projection bases built from structured
  matrix functions let bilinear control systems be reduced while preserving their
  original physical algebraic form.
the_trick: The method defines a unified matrix-function framework (K(s), B(s), N(s),
  C(s)) that subsumes second-order, delay, and classical bilinear systems, then builds
  projection bases V and W recursively via v_j = K(σ_j)^{-1} N(σ_{j-1}) v_{j-1} and
  its conjugate-transpose dual. This recursive construction interpolates k-th order
  multivariate transfer functions using only lower-order resolvent evaluations, avoiding
  explicit derivative sampling and preserving the original system's algebraic structure
  through Petrov-Galerkin projection.
counterfactual: Without structure preservation, converting second-order or delay systems
  to first-order companion form doubles the system dimension and destroys physical
  properties like symmetry, sparsity, and passivity, leading to higher computational
  cost and potential loss of stability guarantees in the reduced model.
enabling_conditions:
- The bilinear system can be expressed via structured matrix functions K(s), B(s),
  N(s), C(s) encompassing the specific physical form
- The matrix function K(σ_j) is nonsingular at all chosen interpolation points (full-rank
  resolvent assumption)
- The bilinear term N(s) is frequency-independent (or Hermite matching uses explicit
  derivative evaluation)
- The system is SISO or admits scalar interpolation conditions for the recursive basis
  construction
problem_structure:
  objects: High-dimensional bilinear dynamical systems described by structured matrix
    functions K(s), B(s), N(s), C(s) representing second-order mechanical, time-delay,
    or classical bilinear forms, along with their multivariate transfer functions
    G_1, ..., G_k.
  unknown: Reduced-order projection bases V and W (subspaces of dimension ℓ) such
    that the Petrov-Galerkin projected model matches prescribed interpolation conditions
    on G_1 through G_k at specified complex frequencies.
  constraints: The reduced model must retain the exact algebraic structure of the
    original system matrices (e.g., second-order form, delay structure). Projection
    bases must be constructed from resolvent evaluations of K(s) at interpolation
    points without explicit derivative sampling. K(s) must be nonsingular at all interpolation
    points.
  objective: Construct projection bases V and W that simultaneously interpolate k-th
    order multivariate transfer functions at specified points while preserving the
    structured matrix decomposition of the original bilinear system.
  regime: Finite-dimensional structured bilinear systems (SISO focus) with moderate
    to high state dimension n, operating in the rational interpolation regime over
    complex frequency domain.
  invariants: The algebraic structure of the system matrices (second-order form, delay
    structure, sparsity pattern) is preserved under projection. The Petrov-Galerkin
    projection W^H K(s) V maintains the same functional dependence on s as the original
    K(s).
failed_attempts:
- approach: Conversion of structured bilinear systems to unstructured first-order
    companion form before applying standard model reduction
  operator_class: prior_heuristic
  failure_class: expressiveness_bottleneck
  why_it_failed: Rewriting structured bilinear systems (second-order mechanical or
    delay systems) into classical unstructured first-order form completely loses the
    original physical structure, leading to doubled system dimension, destroyed symmetry
    and sparsity, and degraded accuracy, stability, and physical interpretability
    of the reduced model.
  span: s:006
- approach: Direct application of linear interpolatory model reduction (Krylov subspace
    methods) to bilinear systems
  operator_class: prior_heuristic
  failure_class: expressiveness_bottleneck
  why_it_failed: Bilinear systems have multivariate transfer functions G_k(s_1, ...,
    s_k) rather than single-variable transfer functions, so standard Krylov subspace
    constructions from linear theory do not generalize straightforwardly to preserve
    structure while matching higher-order transfer functions.
  span: s:013
- approach: Approximation of internal time-delay systems into classical bilinear form
    before reduction
  operator_class: prior_heuristic
  failure_class: expressiveness_bottleneck
  why_it_failed: Systems with internal time-delays cannot be represented in the classical
    bilinear form without introducing approximations that break the delay structure,
    making structure-preserving reduction impossible within that framework.
  span: s:016
operator_interface:
  requires:
  - A bilinear (or structured linear) dynamical system expressible via matrix-valued
    functions K(s), B(s), N(s), C(s)
  - Chosen interpolation points where K(s) is invertible (non-singular resolvent)
  - SISO or MIMO-compatible input-output specification with known transfer function
    order k
  produces:
  - A reduced-order model of identical algebraic structure (same matrix-function form)
    with dimension equal to the projection subspace size
  - Exact interpolation of first through k-th order transfer functions at specified
    complex frequencies
  - Implicit Hermite (derivative) matching when identical interpolation points are
    used on both sides
  conflicts_with:
  - Systems where K(s) is singular or near-singular at all candidate interpolation
    points
  - Frequency-dependent N(s) when implicit Hermite matching is desired (explicit derivative
    evaluation required instead)
  - MIMO systems where scalar recursive formulas do not directly generalize without
    matrix interpolation extensions
operator_card:
  operator_class: sparse_or_low_rank_projection
  abstract_form: 'A high-dimensional structured multilinear system is projected onto
    a recursively constructed low-dimensional subspace via Petrov-Galerkin projection,
    yielding a reduced model that exactly matches multivariate transfer functions
    at chosen interpolation points while preserving the original algebraic structure
    of the system matrices.

    '
  before_state: 'A high-dimensional dynamical system described by structured matrix-valued
    functions K(s), B(s), N(s), C(s) whose multivariate transfer functions G_1, ...,
    G_k encode input-output behavior, where direct simulation or control design is
    computationally prohibitive due to system dimension.

    '
  obstacle: 'Converting the structured system to unstructured first-order form to
    apply standard Krylov methods destroys the algebraic structure (symmetry, sparsity,
    second-order form, delay structure), doubling dimension and losing physical interpretability
    and stability guarantees; moreover, standard linear Krylov subspaces cannot interpolate
    multivariate transfer functions inherent to bilinear systems.

    '
  transformation: 'Construct right projection basis V recursively via v_1 = K(σ_1)^{-1}
    B(σ_1), v_j = K(σ_j)^{-1} N(σ_{j-1}) v_{j-1}, and left basis W recursively via
    w_1 = K(σ_k)^{-H} C(σ_k)^H, w_j = K(σ_{k-j+1})^{-H} N(σ_{k-j+1})^H w_{j-1}, then
    apply Petrov-Galerkin projection K_hat = W^H K V, B_hat = W^H B, C_hat = C V,
    N_hat = W^H N V to obtain a structure-preserving reduced model of dimension dim(V)
    = dim(W).

    '
  invariant_exploited: 'The recursive resolvent structure of the Volterra (transfer
    function) hierarchy: each successive transfer function G_k is obtained by composing
    resolvents K(s)^{-1} with the bilinear coupling N(s), so that a subspace built
    by chaining resolvent evaluations at distinct interpolation points automatically
    captures the interpolation conditions for all orders up to k without explicit
    derivative computation.

    '
  cost_paid: 'One matrix inversion (or linear solve) of K(σ_j) per interpolation point
    per side, totaling O(k) solves of dimension n; the reduced model dimension equals
    the number of interpolation points times transfer function order, which is typically
    far smaller than n but grows with k; numerical conditioning degrades when interpolation
    points approach poles of K(s)^{-1}.

    '
  preconditions:
  - The system must be expressible in the structured matrix-function form K(s), B(s),
    N(s), C(s) encompassing its physical structure
  - K(σ_j) must be invertible at all chosen interpolation points σ_j
  - For implicit Hermite matching, N(s) must be frequency-independent (constant in
    s)
  - For SISO recursive construction, scalar interpolation points suffice; MIMO requires
    matrix-valued interpolation extensions
  failure_modes:
  - K(s) becomes singular at or near chosen interpolation points, causing resolvent
    blow-up and loss of interpolation accuracy
  - Frequency-dependent N(s) breaks the recursive subspace construction for Hermite
    interpolation, requiring explicit partial derivatives of matrix functions
  - MIMO extension requires matrix interpolation rather than scalar recursion, complicating
    basis construction beyond the SISO formulas
  - Ill-conditioning of K(σ_j)^{-1} near poles degrades accuracy in finite-precision
    arithmetic, inherent to all rational interpolation
sources:
- id: ARXIV-2005.00795
  title: Structure-Preserving Interpolation of Bilinear Control Systems
  url: https://arxiv.org/abs/2005.00795
solves:
- P-structure-preserving-interpolation-of-bilinear-control-s
uses:
- petrov_galerkin_projection
- recursive_krylov_subspace_construction
- multivariate_transfer_function_interpolation
- structured_matrix_function_resolvent
breaks_obstacle:
- structure_loss_via_unstructured_companion_form
- multivariate_interpolation_impossible_with_linear_krylov
- delay_systems_not_expressible_in_classical_bilinear_form
depends_on: []
combines_with:
- ARXIV-2310.17832
provenance:
  domain_engineer:
    role: eng-06
    exec_on: eng-06
    box: BoxB
    port: '19006'
    tok_s: 48.59
  clarity_editor:
    role: eng-08
    exec_on: eng-05
    box: BoxB
  operator_normalizer:
    role: eng-10
    exec_on: eng-16
    box: BoxE
  intake_triage:
    role: eng-11
    exec_on: eng-09
    box: BoxC
  faithfulness_auditor:
    role: eng-18
    exec_on: eng-13
    box: BoxD
    score: 5
  blind_critic:
    role: eng-16
    exec_on: eng-12
    box: BoxD
    score: 5
experimental_model: physical_or_computational_experiment
---

## 0. One-Sentence Insight & The Trick
- **One-Sentence Insight:** Structure-preserving interpolatory model reduction for bilinear control systems is achieved by constructing projection bases $V$ and $W$ from recursive formulas involving the structured matrix functions $\mathcal{K}(s), \mathcal{B}(s), \mathcal{N}(s), \mathcal{C}(s)$, ensuring the reduced-order model retains the original system's physical structure while matching multivariate transfer functions at selected interpolation points [s:014][s:020].
- **The Trick:** The method exploits a recursive subspace construction where $v_j = \mathcal{K}(\sigma_j)^{-1}\mathcal{N}(\sigma_{j-1})v_{j-1}$ for right projection and $w_j = \mathcal{K}(\sigma_{k-j+1})^{-\herm}\mathcal{N}(\sigma_{k-j+1})^{\herm}w_{j-1}$ for left projection, allowing interpolation of $k$-th order transfer functions using only evaluations of lower-order resolvents without explicit derivative sampling [s:020][s:022].
- **Counterfactual:** Without structure preservation, converting second-order or delay systems to first-order companion form doubles system dimension and destroys physical properties like symmetry, sparsity, or passivity, leading to higher computational cost and potential loss of stability guarantees in the reduced model [s:006][s:015][s:041].

## 1. What Was the Problem?
Real-world dynamical systems in mechanics, circuits, plasma physics, and medical processes often exhibit bilinear nonlinearities where state and control variables multiply, making linear approximations insufficient for optimization and controller design [s:004]. These systems naturally arise from physical phenomena but result in high-dimensional differential equations that are computationally expensive to simulate or control [s:005]. Standard model reduction techniques either fail to preserve the underlying physical structure (e.g., second-order mechanical form or time-delay structure) or cannot handle the specific multivariate transfer function structure inherent to bilinear systems [s:006]. The challenge was to construct reduced-order models that simultaneously match the input-output behavior (transfer functions) at specified frequencies AND maintain the exact algebraic structure of the original system matrices, which is critical for physical interpretability and numerical stability [s:006][s:014]. Prior work on structured linear systems existed, but extending this to bilinear systems required new interpolation theory for multivariate transfer functions [s:006][s:012].

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)
The primary bottleneck was that rewriting structured bilinear systems (like second-order mechanical systems or systems with internal delays) into classical unstructured first-order form completely loses the original physical structure [s:006][s:015]. This structural loss leads to undesirable results in accuracy, stability, and physical interpretation of the reduced model [s:006]. Furthermore, some structured systems like those with internal time-delays cannot even be represented in the classical bilinear form $\dot{x} = Ax + \sum N_j x u_j + Bu$ without introducing approximations that break the delay structure [s:016]. Existing interpolatory model reduction methods for linear systems could not be directly applied because bilinear systems have multivariate transfer functions $G_k(s_1, \ldots, s_k)$ rather than single-variable transfer functions, requiring fundamentally different interpolation conditions [s:013][s:017]. The recursive nature of bilinear Volterra kernels meant that standard Krylov subspace constructions from linear theory did not generalize straightforwardly to preserve structure while matching higher-order transfer functions [s:009][s:013].

## 3. What Solution Worked
The solution extends structure-preserving interpolation from linear to bilinear systems by defining a general structured bilinear system via matrix functions $\mathcal{C}(s), \mathcal{K}(s), \mathcal{B}(s), \mathcal{N}_j(s)$ that encompass second-order systems, delay systems, and classical bilinear systems as special cases [s:013]. The reduced-order model is constructed via Petrov-Galerkin projection $\widehat{\mathcal{K}}(s) = W^{\herm}\mathcal{K}(s)V$, $\widehat{\mathcal{B}}(s) = W^{\herm}\mathcal{B}(s)$, etc., where bases $V$ and $W$ are built recursively from resolvents evaluated at interpolation points [s:014]. For SISO systems, the right basis $V$ is constructed via $v_1 = \mathcal{K}(\sigma_1)^{-1}\mathcal{B}(\sigma_1)$ and $v_j = \mathcal{K}(\sigma_j)^{-1}\mathcal{N}(\sigma_{j-1})v_{j-1}$ to interpolate $G_1, \ldots, G_k$ at specified points [s:020]. The dual construction for $W$ uses conjugate transposes and reversed interpolation point ordering [s:022]. Two-sided projection combines both to match interpolation conditions simultaneously [s:024]. Hermite interpolation (matching derivatives) is achieved by extending the recursive formulas with partial derivatives of the matrix functions, with implicit Hermite matching occurring when identical interpolation points are used for both $V$ and $W$ [s:027][s:032].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)
1.  **Define Structured Formulation:** Express the bilinear system's $k$-th order transfer function as $G_k(s_1, \ldots, s_k) = \mathcal{C}(s_k)\mathcal{K}(s_k)^{-1} \prod_{j=1}^{k-1} (\mathcal{N}(s_{k-j})\mathcal{K}(s_{k-j})^{-1}) \mathcal{B}(s_1)$, which unifies second-order, delay, and classical bilinear systems under one matrix function framework [s:013].
2.  **Enforce Projection Structure:** Construct reduced matrices via $\widehat{\mathcal{K}} = W^{\herm}\mathcal{K}V$, $\widehat{\mathcal{B}} = W^{\herm}\mathcal{B}$, $\widehat{\mathcal{C}} = \mathcal{C}V$, $\widehat{\mathcal{N}} = W^{\herm}\mathcal{N}V$, ensuring the reduced model has identical algebraic structure to the original, just with smaller matrices [s:014].
3.  **Construct Right Basis $V$ for Interpolation:** Build $V$ recursively starting from $v_1 = \mathcal{K}(\sigma_1)^{-1}\mathcal{B}(\sigma_1)$, then $v_j = \mathcal{K}(\sigma_j)^{-1}\mathcal{N}(\sigma_{j-1})v_{j-1}$ for $j=2,\ldots,k$, so that $\text{span}(V)$ captures the direction needed to match $G_1(\sigma_1), \ldots, G_k(\sigma_1, \ldots, \sigma_k)$ [s:020].
4.  **Construct Left Basis $W$ for Dual Interpolation:** Build $W$ recursively starting from $w_1 = \mathcal{K}(\sigma_k)^{-\herm}\mathcal{C}(\sigma_k)^{\herm}$, then $w_j = \mathcal{K}(\sigma_{k-j+1})^{-\herm}\mathcal{N}(\sigma_{k-j+1})^{\herm}w_{j-1}$, matching transfer functions at reversed interpolation points $\varsigma_\theta, \ldots, \varsigma_1$ [s:022].
5.  **Combine for Two-Sided Matching:** Use both $V$ and $W$ to simultaneously interpolate $G_1, \ldots, G_k$ at $\sigma$ points and $G_1, \ldots, G_\theta$ at $\varsigma$ points, achieving $k + \theta + k\cdot\theta$ total interpolation conditions through two-sided projection [s:024][s:025].
6.  **Extend to Derivatives (Hermite):** For derivative matching, replace resolvent evaluations with partial derivatives $\partial_{s^{j}}(\mathcal{K}^{-1}\mathcal{B})(\sigma)$ in the recursive construction, requiring minimal projection dimension $\ell + k$ for $\ell$-th derivative of $k$-th transfer function [s:027][s:028].
7.  **Exploit Implicit Hermite Matching:** When using identical interpolation points for both $V$ and $W$ constructions, the two-sided projection automatically matches first derivatives of the highest-order transfer function $G_k$ without explicitly computing them, analogous to the linear structured case [s:031][s:032].

## 5. Concrete Walkthrough / Core Equation
Consider a minimal SISO structured bilinear system with $n=2$ states, $m=1$ input, matching $G_1$ and $G_2$ at two points $\sigma_1, \sigma_2$. Let $\mathcal{K}(s) = sI - A$, $\mathcal{B}(s) = B$, $\mathcal{N}(s) = N$, $\mathcal{C}(s) = C^T$ (constant matrices for simplicity). We construct $V$ via the recursive formula [s:020]: [d:toy_check]

$$v_1 = (\sigma_1 I - A)^{-1}B, \quad v_2 = (\sigma_2 I - A)^{-1}N v_1$$

Then $V = [v_1, v_2] \in \mathbb{C}^{2\times 2}$ gives exact interpolation of $G_1(\sigma_1)$ and $G_2(\sigma_1, \sigma_2)$. For $W$, use the dual construction with reversed points [s:022]: [d:toy_check]

$$w_1 = (\sigma_2 I - A^T)^{-1}C, \quad w_2 = (\sigma_1 I - A^T)^{-1}N^T w_1$$

The reduced transfer functions $\widehat{G}_1(s) = (W^T C)(W^T(sI-A)V)^{-1}(W^T B)$ and $\widehat{G}_2(s_1,s_2)$ will exactly match $G_1, G_2$ at the specified points by construction of the projection subspaces [d:toy_check].

```python
# [d:toy_check]
import numpy as np

# Define a simple 2x2 structured bilinear system
A = np.array([[-1.0, 0.5], [0.0, -2.0]])
B = np.array([[1.0], [0.5]])
N = np.array([[0.1, 0.0], [0.0, 0.2]])
C = np.array([[1.0, 0.0]])

# Interpolation points
sigma1 = -0.5 + 1.0j
sigma2 = -1.5 + 0.5j

# Construct V via Theorem 3.1 (recursive formula)
K_sigma1_inv = np.linalg.inv(sigma1 * np.eye(2) - A)
v1 = K_sigma1_inv @ B
K_sigma2_inv = np.linalg.inv(sigma2 * np.eye(2) - A)
v2 = K_sigma2_inv @ N @ v1
V = np.hstack([v1, v2])

# Construct W via Theorem 3.2 (reversed order, conjugate transpose)
K_sigma2_invH = np.linalg.inv(sigma2 * np.eye(2) - A).conj().T
w1 = K_sigma2_invH @ C.conj().T
K_sigma1_invH = np.linalg.inv(sigma1 * np.eye(2) - A).conj().T
w2 = K_sigma1_invH @ N.conj().T @ w1
W = np.hstack([w1, w2])

# Compute original transfer functions
def G1_original(s):
    return C @ np.linalg.inv(s * np.eye(2) - A) @ B

def G2_original(s1, s2):
    K_s1_inv = np.linalg.inv(s1 * np.eye(2) - A)
    K_s2_inv = np.linalg.inv(s2 * np.eye(2) - A)
    return C @ K_s2_inv @ N @ K_s1_inv @ B

# Compute reduced transfer functions via projection
# Reduced matrices: K_hat(s) = W^H K(s) V, B_hat = W^H B, C_hat = C V, N_hat = W^H N V
M = W.conj().T @ V  # W^H V (mass-like matrix)
D = W.conj().T @ A @ V  # W^H A V
B_hat = W.conj().T @ B  # W^H B
C_hat = C @ V  # C V
N_hat = W.conj().T @ N @ V  # W^H N V

def G1_reduced(s):
    # G1_hat(s) = C_hat @ K_hat(s)^{-1} @ B_hat
    # K_hat(s) = s * M - D
    K_hat_s = s * M - D
    return C_hat @ np.linalg.solve(K_hat_s, B_hat)

def G2_reduced(s1, s2):
    # G2_hat(s1, s2) = C_hat @ K_hat(s2)^{-1} @ N_hat @ K_hat(s1)^{-1} @ B_hat
    K_hat_s1 = s1 * M - D
    K_hat_s2 = s2 * M - D
    x1 = np.linalg.solve(K_hat_s1, B_hat)
    x2 = np.linalg.solve(K_hat_s2, N_hat @ x1)
    return C_hat @ x2

# Verify interpolation conditions
G1_orig_val = G1_original(sigma1)
G1_red_val = G1_reduced(sigma1)
G2_orig_val = G2_original(sigma1, sigma2)
G2_red_val = G2_reduced(sigma1, sigma2)

# Check G1 interpolation
assert np.abs(G1_orig_val - G1_red_val) < 1e-10, f"G1 interpolation failed: {G1_orig_val} vs {G1_red_val}"

# Check G2 interpolation  
assert np.abs(G2_orig_val - G2_red_val) < 1e-10, f"G2 interpolation failed: {G2_orig_val} vs {G2_red_val}"

print("✓ Structure-preserving interpolation verified: G1 and G2 matched exactly at (σ1, σ2)")
``` [d:toy_check]

## 6. Verification & Where It Breaks
Verification relies on comparing point-wise relative errors in both time and frequency domains against unstructured first-order interpolation (FOInt) [s:038]. Numerical experiments on damped mass-spring systems demonstrate that structure-preserving interpolation (StrInt) achieves comparable or better accuracy than FOInt while maintaining the second-order mechanical structure and requiring lower computational effort due to avoiding doubled system dimension [s:040][s:041]. The method breaks down when: (1) the matrix functions $\mathcal{K}(s)$ become singular at interpolation points, violating the full-rank assumption required for resolvent evaluation [s:020][s:027]; (2) the bilinear term $\mathcal{N}(s)$ is frequency-dependent, which prevents recursive subspace construction for Hermite interpolation and requires explicit derivative evaluation instead of implicit matching [s:028]; (3) MIMO extensions require matrix interpolation rather than scalar interpolation, complicating the basis construction beyond the SISO recursive formulas [s:007][s:017]. The approach assumes exact arithmetic; in practice, ill-conditioning of $\mathcal{K}(\sigma_j)^{-1}$ near poles or near-singular configurations degrades interpolation accuracy, though this is inherent to all rational interpolation methods [s:020][s:039].
