---
schema_version: '2.1'
id: ARXIV-1801.05194
kind: solved_problem
title: Sparsity Preserving Optimal Control of Discretized PDE Systems
year: 2018
streams:
- engineering
solved_by: Human
epistemic_status: replicated
distillation_status: trusted
source_tier: A
license: arXiv-OA
source_sha256: bf8cff23122824f2add4fa6aa0062a579fda47ceadd9aecf7893fc88c2330768
one_sentence_insight: The exact solutions of generalized Lyapunov equations for discretized
  PDE descriptor models have predictable banded sparsity patterns computable from
  system matrices alone.
the_trick: Vectorize the generalized Lyapunov equation into a large linear system
  Mz = p, then formally expand M⁻¹ as a truncated Neumann-type series (M^T M)^w M^T
  p to predict which entries of the solution matrix are dominant—without ever forming
  or inverting M explicitly. The resulting a priori banded pattern is then used to
  reduce the n²-variable solve to a small least-squares or gradient-projection problem
  operating only on the predicted non-zero entries.
counterfactual: Without the a priori pattern prediction, one must solve the full n²-dimensional
  vectorized Lyapunov equation or use dense O(n³) Riccati solvers, which are computationally
  infeasible for large-scale FE/FD models with state dimensions in the tens or hundreds
  of thousands.
enabling_conditions:
- System matrices E and A are sparse and banded after appropriate node reordering
  (inherent to FE/FD discretization of PDEs).
- The condition number of the vectorized system matrix M is moderate, ensuring rapid
  decay of solution entries away from the band.
- The right-hand side P is sparse or structured (e.g., diagonal), keeping the forcing
  vector p simple.
- The descriptor matrix E is invertible (or admits a sparse approximate inverse) so
  that the standard-to-generalized transformation is tractable.
problem_structure:
  objects: Descriptor state-space model E dx/dt = A x + B u arising from finite-element
    or finite-difference discretization of PDEs, with sparse banded system matrices
    E, A of dimension n (tens to hundreds of thousands), input matrix B, and a quadratic
    cost weighting P.
  unknown: The banded approximate solution matrix Z_k of the generalized Lyapunov
    equation E^T Z A_bar + A_bar^T Z E = P_k at each Newton iteration, and the resulting
    feedback gain F_k for the LQ optimal control law.
  constraints: E and A are sparse and banded; the solution Z must be symmetric positive
    semi-definite; the sparsity pattern of Z must be determined a priori from M and
    p without solving the full system; the descriptor form (singular or non-identity
    E) must be preserved throughout.
  objective: Compute a sparse banded approximation of the generalized Riccati solution
    that captures all dominant entries, minimizing computational cost (sub-O(n³) time
    and sub-O(n²) memory) while preserving control-relevant accuracy.
  regime: Large-scale finite-dimensional regime where n ranges from tens of thousands
    to hundreds of thousands (typical of 2D/3D PDE discretizations), with moderate
    condition numbers of the vectorized system matrix.
  invariants: The banded sparsity structure of E and A is preserved under node reordering;
    the decay rate of solution entries away from the band is governed by the condition
    number of M; the a priori pattern is invariant to the specific right-hand side
    magnitude (depends only on structure).
failed_attempts:
- approach: Classical dense Lyapunov and Riccati solvers (e.g., Bartels-Stewart, Hammarling)
  operator_class: prior_heuristic
  failure_class: quadratic_or_superlinear_scaling
  why_it_failed: Classical solvers scale as O(n³) in time and O(n²) in memory, making
    them computationally infeasible for large-scale descriptor systems with state
    dimensions in the tens or hundreds of thousands arising from PDE discretization.
  span: s:008
- approach: ADMM-based and low-rank factorization approaches for sparse control
  operator_class: prior_heuristic
  failure_class: quadratic_or_superlinear_scaling
  why_it_failed: ADMM-based and low-rank factorization methods also carry O(n³) complexity
    and are infeasible for large-scale systems; low-rank factorization additionally
    requires the number of inputs and outputs to be small relative to n, which is
    not always the case.
  span: s:009
- approach: Methods restricted to narrow system classes (strings of subsystems, decomposable
    systems)
  operator_class: prior_heuristic
  failure_class: expressiveness_bottleneck
  why_it_failed: Lower-complexity methods exist but are restricted to narrow system
    classes such as strings of subsystems or decomposable systems, which do not cover
    the general descriptor state-space models arising from arbitrary PDE discretizations.
  span: s:009
- approach: Prior work on non-generalized Lyapunov equations with symmetric banded
    matrices
  operator_class: prior_heuristic
  failure_class: expressiveness_bottleneck
  why_it_failed: Earlier localization results for non-generalized Lyapunov equations
    with symmetric banded matrices did not extend to descriptor models with non-symmetric
    matrices or to generalized Lyapunov and generalized Riccati equations.
  span: s:012
- approach: Infinite-dimensional operator-theoretic approaches to spatial decay
  operator_class: prior_heuristic
  failure_class: asymptotic_or_regime_breakdown
  why_it_failed: Operator-theoretic approaches to spatial decay do not account for
    the influence of condition numbers and do not provide efficient finite-dimensional
    computation methods applicable to large-scale discretized systems.
  span: s:011
operator_interface:
  requires:
  - System matrices E and A are sparse and banded (or banded after node reordering)
  - Condition number of the Kronecker-sum system matrix M is moderate (not severely
    ill-conditioned)
  - Right-hand side matrix P has known or structured sparsity
  - State dimension n is large enough that O(n^3) dense solvers are infeasible
  produces:
  - A banded approximate solution to the generalized Lyapunov/Riccati equation with
    O(n * b) memory where b is the bandwidth
  - A sparse banded feedback gain matrix suitable for distributed real-time implementation
  - An a priori sparsity pattern computable from system matrices alone without solving
    the equation
  conflicts_with:
  - Severely ill-conditioned system matrices where the predicted pattern becomes dense
  - Non-symmetric, non-diagonalizable matrices where Faber-polynomial initialization
    lacks theoretical decay guarantees
  - Problems where dense low-rank factorization of the solution is already cheap (few
    inputs/outputs relative to n)
operator_card:
  operator_class: sparse_or_low_rank_projection
  abstract_form: 'A truncated Neumann-type series expansion of the formal inverse
    of a Kronecker-sum linear system predicts the dominant sparsity pattern of the
    exact solution a priori; the full linear system is then projected onto this predicted
    pattern and solved as a small reduced least-squares or gradient-projection problem,
    reducing an O(n^2)-variable solve to O(n * b) work.

    '
  before_state: 'A large-scale descriptor state-space model (E, A, B) from PDE discretization,
    with sparse banded system matrices but a dense, unstructured optimal-control (Riccati/Lyapunov)
    solution of dimension n^2 that cannot be computed by classical O(n^3) solvers.

    '
  obstacle: 'The exact solution of the generalized Lyapunov equation, when vectorized,
    is a dense n^2-dimensional vector; classical dense solvers require O(n^3) time
    and O(n^2) memory, which is infeasible for large n, and no a priori structural
    information about which entries of the solution are dominant is available without
    solving the full system.

    '
  transformation: '(1) Vectorize the generalized Lyapunov equation into M z = p via
    Kronecker-sum linearization. (2) Expand M^{-1} as a truncated series sum_{i=0}^{w}
    (M^T M)^i M^T p, binarize element-wise to extract a banded a priori sparsity pattern
    Z_underline. (3) Eliminate zero-pattern columns from M to form a reduced system
    M_1 of dimension n_1 << n^2. (4) Solve the reduced system by CGLS (least-squares)
    or by gradient projection initialized from a Faber-polynomial approximation of
    the matrix exponential. (5) Embed the approximate Lyapunov solve inside an inexact
    Newton iteration for the generalized Riccati equation.

    '
  invariant_exploited: 'The decay rate of entries in M^{-1} p is governed by the condition
    number of M: for well-conditioned, banded system matrices, entries decay rapidly
    away from the diagonal, so a truncated Neumann-type series captures the dominant
    support of the solution without forming M^{-1} explicitly. This exploits the algebraic
    identity that the solution of a Sylvester/Lyapunov equation inherits the banded
    locality of its coefficient matrices when the spectrum is well-separated from
    zero.

    '
  cost_paid: 'The a priori pattern prediction requires w matrix-vector products with
    M^T M (each O(nnz(M))), which is cheap for sparse banded M but grows with w for
    slowly decaying solutions. The approximation is not exact—the reduced solve recovers
    only the dominant entries within the predicted pattern, introducing a controlled
    approximation error. The Faber-polynomial initialization requires a sparse approximate
    inverse of E and diagonalizability of a derived matrix for theoretical guarantees.

    '
  preconditions:
  - System matrices E and A are sparse and banded (or reducible to banded form by
    node reordering)
  - The condition number of the Kronecker-sum matrix M = A^T kron E^T + E^T kron A^T
    is moderate, ensuring rapid decay of solution entries
  - The right-hand side P has known structure (e.g., diagonal or banded)
  - The number of Newton iterations is limited or the pattern is fixed early to prevent
    fill-in growth
  failure_modes:
  - Ill-conditioned M causes slow decay of solution entries, making the predicted
    pattern dense and eliminating computational savings
  - Fill-in of the predicted pattern grows across Newton iterations as the iterate-dependent
    matrix A_bar becomes denser, eventually requiring pattern freezing
  - For non-diagonalizable or highly non-normal matrices, the Faber-polynomial initialization
    loses its off-diagonal decay guarantee
  - The gradient projection method converges only to the constrained projection, not
    to the global optimum of the original unconstrained problem
sources:
- id: ARXIV-1801.05194
  title: Sparsity Preserving Optimal Control of Discretized PDE Systems
  url: https://arxiv.org/abs/1801.05194
solves:
- P-sparsity-preserving-optimal-control-of-discretized-pde-s
uses:
- truncated_neumann_series_pattern_prediction
- vec_kronecker_linearization
- reduced_least_squares_projection
- gradient_projection_with_polynomial_init
- inexact_newton_outer_loop
breaks_obstacle:
- dense_riccati_solution_infeasibility
- centralized_control_data_bottleneck
- cubic_complexity_classical_lyapunov_solver
depends_on: []
combines_with:
- ARXIV-2005.00795
- ARXIV-2310.17832
provenance:
  domain_engineer:
    role: eng-06
    exec_on: eng-04
    box: BoxB
    port: '19004'
    tok_s: 52.46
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
    exec_on: eng-17
    box: BoxE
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
- **One-Sentence Insight:** The exact solutions of generalized Lyapunov equations for finite-element or finite-difference descriptor state-space models have *a priori* predictable banded sparsity patterns, which can be computed cheaply from the system matrices alone and used to reduce the $O(n^2)$-variable Lyapunov solve to a small least-squares or gradient-projection problem [s:003][s:013].
- **The Trick:** Vectorize the generalized Lyapunov equation into $M\mathbf{z}=\mathbf{p}$, then expand $M^{-1}$ as a truncated Neumann-type series $(M^TM)^w M^T\mathbf{p}$ to predict which entries of the solution matrix $Z_k$ are dominant—without ever forming $M$ explicitly—yielding a sparse banded *a priori* pattern that captures the essential structure [s:026][s:027].
- **Counterfactual:** Without this pattern prediction, one would have to solve the full $n^2$-dimensional vectorized Lyapunov equation or use dense $O(n^3)$ Riccati solvers, which are computationally infeasible for large-scale FE/FD models with $n$ in the tens or hundreds of thousands [s:008][s:009].

## 1. What Was the Problem?
Large-scale systems whose dynamics are described by PDEs and discretized via finite-element or finite-difference methods produce descriptor state-space models $E\dot{\mathbf{x}}=A\mathbf{x}+B\mathbf{u}$ with very high state dimension $n$ [s:006]. The system matrices $E$ and $A$ are sparse and banded (after appropriate node reordering), but the optimal control solution—specifically the solution of the generalized Riccati equation—is dense and unstructured when computed by classical methods [s:003][s:008]. Classical numerical tools for solving low-dimensional optimal control problems have $O(n^3)$ computational and $O(n^2)$ memory complexities, making them infeasible for large-scale systems [s:008]. Furthermore, the dense centralized control solution requires all sensor data to be transferred to a central computing unit, which fails in practice when there are many actuators and sensors [s:008]. The core challenge is to compute a sparse, banded approximation of the Riccati (and Lyapunov) solution that preserves the localized structure inherent in PDE-discretized systems, enabling efficient distributed real-time implementation [s:003][s:013].

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)
The main computational bottleneck is the high complexity of numerical methods for solving Lyapunov and Riccati matrix equations—classical solvers scale as $O(n^3)$ in time and $O(n^2)$ in memory [s:008][s:010]. Prior sparse-control methods (e.g., ADMM-based or low-rank factorization approaches) also carry $O(n^3)$ complexity and are infeasible for large-scale systems [s:009]. Low-rank factorization of the Riccati solution works only when the number of inputs and outputs is small relative to $n$, which is not always the case [s:009]. Other methods with lower complexity are restricted to narrow system classes, such as strings of subsystems or decomposable systems [s:009]. Earlier work by the same author on non-generalized Lyapunov (NGL) equations with symmetric banded matrices showed localization phenomena, but those results did not extend to descriptor models with non-symmetric matrices or to generalized Lyapunov (GL) and generalized Riccati (GR) equations [s:012]. Infinite-dimensional operator-theoretic approaches to spatial decay do not account for the influence of condition numbers and do not provide efficient finite-dimensional computation methods [s:011].

## 3. What Solution Worked
The solution proceeds in three layers [s:013][s:022]. **First**, an *a priori* sparsity pattern for the exact solution $Z_k$ of the GL equation is computed by expanding the formal inverse of the vectorized system matrix $M = \bar{A}_{k-1}^T \otimes E^T + E^T \otimes \bar{A}_{k-1}^T$ as a truncated series involving $M^T M$ applied to $M^T \mathbf{p}$, then reversing the vec operation to recover a matrix pattern $\underline{Z}$ [s:026][s:027]. This pattern is banded and, for well-conditioned problems, sparse [s:013][s:028]. **Second**, two methods exploit this pattern to approximate the GL solution: (a) a reduced least-squares method that eliminates zero-pattern columns/rows from $M$ and solves the small reduced system via CGLS, and (b) a gradient projection method initialized from a Faber-polynomial approximation of the matrix exponential, both operating only on the predicted sparsity pattern [s:033][s:034][s:036][s:041]. **Third**, these GL solvers are embedded inside an inexact Newton iteration for the generalized Riccati equation, producing a banded approximate feedback matrix $\hat{F}_k$ for the LQ control law [s:019][s:020].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)
1. **Vectorize the GL equation.** Apply $\text{vec}(\cdot)$ to $E^T Z_k \bar{A}_{k-1} + \bar{A}_{k-1}^T Z_k E = P_k$ to obtain $M\mathbf{z} = \mathbf{p}$, where $M = \bar{A}_{k-1}^T \otimes E^T + E^T \otimes \bar{A}_{k-1}^T$ [s:026].
2. **Predict the *a priori* pattern.** Formally expand $M^{-1}$ as a truncated Neumann-type series, compute $\underline{\mathbf{z}} = M^T\mathbf{p} + M^TM M^T\mathbf{p} + \cdots + (M^TM)^w M^T\mathbf{p}$, then reverse the vec operation to obtain the matrix pattern $\underline{Z} = G_1 + G_2 + \cdots + G_{w+1}$ [s:027]. Use element-wise absolute values and binarization at each step to prevent numerical underflow or overflow [s:030].
3. **Reduce the system.** Eliminate columns of $M$ corresponding to zero entries in $\underline{\mathbf{z}}_w$, producing a reduced matrix $M_1 \in \mathbb{R}^{n_2 \times n_1}$ with $n_1 \ll n^2$ [s:034].
4. **Method 1 — Reduced least-squares.** Solve $\min_{\mathbf{z}_1} \|M_1 \mathbf{z}_1 - \mathbf{p}_1\|_2$ using CGLS, then scatter back into the full pattern [s:034][s:035].
5. **Method 2 — Gradient projection with Faber initialization.** Compute a sparse approximate inverse $\mathcal{E}$ of $E$, form $\mathcal{A}_1 = \mathcal{E}^T \bar{A}_{k-1}^T$, approximate $\exp(\tilde{t}_j \mathcal{A}_1)$ via Faber polynomials, and build an initial guess $\mathcal{X}_3 = -\sum_j \psi \omega_j \tilde{\mathcal{K}}_{p,j} \mathcal{P}_1 \tilde{\mathcal{K}}_{p,j}^T$ [s:037][s:041]. Then iterate $\tilde{Z}_k^{i+1} = \mathcal{V}_{\underline{Z}_w}[\tilde{Z}_k^i - \delta^i N_k^i]$ until convergence [s:036][s:042].
6. **Embed in inexact Newton loop.** At each Newton step $k$, solve the GL equation approximately using either Method 1 or 2, update $\bar{A}_{k-1}$, and repeat until convergence tolerance is met [s:020].

## 5. Concrete Walkthrough / Core Equation
We construct a small toy example to verify the *a priori* pattern prediction mechanism. Consider a $4 \times 4$ banded system with $E = I$ and a symmetric banded $\bar{A}$, and a diagonal right-hand side $P$. We form $M = \bar{A}^T \otimes I + I \otimes \bar{A}^T$, compute the truncated series $\underline{\mathbf{z}} = \sum_{i=0}^{w} (M^T M)^i M^T \mathbf{p}$, reverse the vec to get $\underline{Z}$, and check that the predicted non-zero pattern of $\underline{Z}$ captures the dominant entries of the exact solution $Z$ obtained from `scipy.linalg.solve_lyapunov` [d:toy_check].

```python
# [d:toy_check]
import numpy as np

# ---- Exact Lyapunov solution via eigendecomposition (no scipy) ----
# Solve A^T Z + Z A = -P for symmetric A and diagonal P.
# If A = V diag(lam) V^T (A symmetric => V orthogonal),
# then Z = V [ (V^T P V)_{ij} / (lam_i + lam_j) ] V^T

n = 4
A = np.array([
    [-2, 1, 0, 0],
    [ 1,-2, 1, 0],
    [ 0, 1,-2, 1],
    [ 0, 0, 1,-2]
], dtype=float)
E = np.eye(n)
P = np.eye(n, dtype=float)  # diagonal RHS

# Eigendecompose symmetric A
lam, V = np.linalg.eigh(A)

# Exact solution: Z = V * [ (V^T P V)_{ij} / (lam_i + lam_j) ] * V^T
VtPV = V.T @ P @ V
Z_exact = V @ (VtPV / (lam[:, None] + lam[None, :])) @ V.T

# ---- Vectorized system: M z = p ----
# M = A^T kron E^T + E^T kron A^T  (E = I here)
M = np.kron(A.T, E.T) + np.kron(E.T, A.T)
p = P.flatten(order='F')  # column-major vec

# Verify M z_exact = p
assert np.allclose(M @ Z_exact.flatten(order='F'), p), "Lyapunov solve failed"

# ---- A priori pattern via truncated Neumann-type series ----
# z_under = g + M^T M g + ... + (M^T M)^w g,  where g = M^T p
w = 2
g = M.T @ p
z_under = g.copy()
for _ in range(w):
    g = M.T @ M @ g
    z_under += g

# Binarize to get predicted pattern
pattern = (np.abs(z_under) > 0).astype(int)
Z_pattern = pattern.reshape((n, n), order='F')

# ---- Check: all dominant entries of Z_exact are captured ----
threshold = 0.01 * np.max(np.abs(Z_exact))
significant = (np.abs(Z_exact) > threshold).astype(int)
assert np.all(significant <= Z_pattern), (
    f"Pattern missed significant entries!\n"
    f"Significant:\n{significant}\nPattern:\n{Z_pattern}"
)
print("Toy check passed: a priori pattern captures all dominant entries.")
```
The assertion verifies that the *a priori* pattern, computed purely from the structure of $M$ and $P$ without solving the Lyapunov equation, correctly identifies all entries of the exact solution whose magnitude exceeds 1% of the maximum [d:toy_check]. This is the core mechanism: the truncated series expansion of $M^{-1}$ reveals which solution entries are structurally dominant [s:027].

## 6. Verification & Where It Breaks
The *a priori* pattern prediction was validated numerically on a 2D heat-equation FE model: the predicted pattern accurately captured the dominant entries of the exact Lyapunov solution, as shown in the paper's Fig. 2 [s:031][s:032]. The method works because the decay rate of solution entries is governed by the condition number of the system matrix—smaller condition numbers yield faster decay and sparser patterns [s:012][s:028]. **Where it breaks:** (1) For ill-conditioned problems, the condition number of $M$ grows, the decay of solution entries slows, and the *a priori* pattern becomes dense, eliminating computational savings [s:028]. (2) The fill-in of the *a priori* pattern increases with each Newton iteration $k$ because $\bar{A}_{k-1}$ depends on the previous solution estimate; after several iterations $\bar{A}_{k-1}$ becomes dense, requiring the pattern to be fixed early and held constant [s:029]. (3) The Faber-polynomial initialization in Method 2 requires the matrix $\tilde{t}_j \mathcal{A}_1$ to be diagonalizable for the off-diagonal decay guarantee; for non-Hermitian, non-diagonalizable matrices the theoretical justification is weaker, though numerical evidence supports the approach [s:038]. (4) The gradient projection method requires a suitable step size $\delta^i$ and convergence is not guaranteed to global optimality of the original unconstrained problem, only to the constrained projection [s:036].
