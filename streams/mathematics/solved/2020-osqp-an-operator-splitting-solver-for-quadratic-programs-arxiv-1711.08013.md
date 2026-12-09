---
schema_version: '2.1'
id: ARXIV-1711.08013
kind: solved_problem
title: 'OSQP: an operator splitting solver for quadratic programs'
year: 2020
streams:
- mathematics
solved_by: Human
epistemic_status: proved
distillation_status: trusted
source_tier: A
license: OA-Verified
source_sha256: c9cd3888bcfdea3b8f6b2be0247b7fb6b70a324e3b3eaf3c2a3d03dfb504ff63
one_sentence_insight: Adding a splitting variable to the ADMM subproblem guarantees a quasi-definite KKT
  matrix that is always solvable, enabling a single factorization reused across all iterations.
the_trick: Introduce an auxiliary splitting variable x̃ into the x-update subproblem so the resulting
  KKT matrix has a positive-definite (1,1)-block and a negative-definite (2,2)-block, making it quasi-definite
  and therefore always full-rank regardless of whether P is positive definite or constraints are linearly
  independent. Because the KKT matrix coefficients stay fixed when ρ is constant, one LDL^T factorization
  suffices for every iteration—subsequent iterations need only forward and backward substitution, making
  each step division-free and extremely cheap.
counterfactual: Without the splitting variable, prior ADMM-based QP solvers required strict convexity
  of the objective or linear independence of constraints, excluding many practical problems including
  LPs where P = 0. They also could not detect primal or dual infeasibility from the iterates, forcing
  inefficient reformulation via homogeneous self-dual embedding.
enabling_conditions:
- The objective matrix P is positive semidefinite (P ∈ S^n_+), not necessarily positive definite.
- The constraint set C is a Cartesian product of intervals (box constraints), so projection onto C is
  component-wise and trivially parallelizable.
- The ADMM parameters σ and ρ are strictly positive, guaranteeing the (1,1)-block of the KKT matrix is
  positive definite and the (2,2)-block is negative definite.
- The problem data can be pre-equilibrated (symmetric matrix equilibration) to reduce condition number
  and improve convergence speed.
problem_structure:
  objects: 'Convex quadratic program: minimize (1/2)x^T P x + q^T x subject to Ax ∈ [l, u], where P is
    a positive semidefinite n×n matrix, A is an m×n constraint matrix, q is a cost vector, and l, u define
    box bounds on the constraint outputs.'
  unknown: The primal variable x ∈ R^n that minimizes the quadratic objective while satisfying the box-constrained
    linear constraints, plus the dual variable y ∈ R^m certifying optimality or infeasibility.
  constraints: Hard box constraints Ax ∈ [l, u] (each constraint output is bounded between a lower and
    upper bound). No assumption of strict convexity (P may be zero for LPs) or linear independence of
    constraint rows is required.
  objective: Minimize the convex quadratic objective (1/2)x^T P x + q^T x, while reliably detecting primal
    or dual infeasibility and converging to high-accuracy solutions via a polishing step.
  regime: Finite-dimensional convex QPs of moderate to large scale (thousands to millions of variables
    and constraints), typical of embedded model-predictive control, machine learning, and signal processing
    applications where fast per-iteration cost and warm-starting matter.
  invariants: The KKT matrix structure (quasi-definiteness) is invariant across all ADMM iterations when
    ρ is fixed, so the LDL^T factorization computed once remains valid throughout. The primal and dual
    residuals r_prim and r_dual provide monotone convergence certificates.
failed_attempts:
- approach: Active-set methods
  operator_class: prior_heuristic
  failure_class: combinatorial_blowup
  why_it_failed: Active-set methods iteratively add and drop binding constraints, but in the worst case
    they may need to investigate all possible active-sets, giving exponential complexity in the number
    of constraints.
  span: s:007
- approach: Interior-point methods
  operator_class: prior_heuristic
  failure_class: quadratic_or_superlinear_scaling
  why_it_failed: Interior-point methods require solving barrier-parameterized subproblems, are not easily
    warm started, and struggle to scale to very large problems.
  span: s:008
- approach: First-order operator splitting methods (ADMM without splitting variable)
  operator_class: prior_heuristic
  failure_class: non_identifiability_or_confounding
  why_it_failed: Existing ADMM-based QP approaches could not detect primal or dual infeasibility from
    the iterates and imposed assumptions such as strict convexity of the objective or linear independence
    of constraints, which excluded many practical problems including LPs.
  span: s:011
- approach: First-order methods with manual step-size tuning
  operator_class: prior_heuristic
  failure_class: ill_conditioning
  why_it_failed: The number of ADMM iterations required to converge depended heavily on the problem data
    and the user's choice of step-size parameters ρ and σ, and no reliable general-purpose recipe existed
    for selecting them.
  span: s:011
operator_interface:
  requires:
  - Convex objective with positive-semidefinite Hessian (P ∈ S^n_+)
  - Constraints expressible as affine membership in a separable convex set (e.g., box or polyhedral)
  - Fixed algorithm parameters σ > 0 and ρ > 0 chosen before factorization
  produces:
  - A single LDL^T factorization of a quasi-definite KKT matrix valid for all iterations
  - Certified primal or dual infeasibility detection from iterate divergence
  - Warm-startable solution with cached factorization across parametrized problem families
  conflicts_with:
  - Non-convex objective (P not positive semi-definite)
  - Non-separable or non-convex constraint sets requiring non-projection z-update
  - Extremely ill-conditioned problem data without prior equilibration preconditioning
operator_card:
  operator_class: convex_or_lagrangian_duality
  abstract_form: 'Introduce a splitting variable into the primal update of a Lagrangian-based iterative
    solver so that the resulting KKT system matrix is quasi-definite (positive-definite upper-left block,
    negative-definite lower-right block), guaranteeing a well-defined LDL^T factorization reusable across
    all iterations without assumptions on problem data.

    '
  before_state: 'A convex optimization problem whose KKT or normal-equation matrix may be singular or
    near-singular due to a semi-definite (possibly zero) objective Hessian, linearly dependent constraints,
    or both—blocking direct factorization-based iterative solvers.

    '
  obstacle: 'Existing operator-splitting (ADMM) approaches to this problem class require strict convexity
    of the objective or linear independence of constraints to ensure the subproblem KKT matrix is invertible;
    without these assumptions the factorization breaks down, and infeasibility cannot be detected from
    the iterates.

    '
  transformation: 'Add a splitting variable x̃ to the primal x-update subproblem, contributing a σI term
    to the (1,1)-block of the KKT matrix. This guarantees the (1,1)-block is positive definite (P + σI
    ≻ 0) and the (2,2)-block is negative definite (−ρI ≺ 0), yielding a quasi-definite matrix with a unique
    LDL^T factorization regardless of rank deficiency in P or A. Factor once; reuse for all iterations.

    '
  invariant_exploited: 'Quasi-definiteness: a symmetric matrix with a positive-definite (1,1)-block and
    negative-definite (2,2)-block always admits a full-rank LDL^T factorization (Fortin & Glowinski, 1983).
    The splitting variable ensures this structural signature is imposed by construction, independent of
    the original problem''s conditioning or constraint rank.

    '
  cost_paid: 'One additional variable x̃ per iteration (modest memory overhead); one-time LDL^T factorization
    of the (n+m)×(n+m) KKT matrix (O(n^3) dense or O(nnz·fill) sparse); first-order convergence rate sensitive
    to data conditioning, mitigated by symmetric equilibration preconditioning; solution polishing requires
    identification of the active set from dual iterates and a secondary linear solve.

    '
  preconditions:
  - Objective Hessian P is positive semi-definite (P ∈ S^n_+)
  - Constraint set C is a separable convex set admitting a closed-form projection (e.g., box, polyhedral)
  - Algorithm parameters σ > 0 and ρ > 0 are fixed before factorization so the KKT matrix is iteration-invariant
  failure_modes:
  - Non-convex objective (P has negative eigenvalues) destroys quasi-definiteness of the (1,1)-block
  - Non-separable or non-convex constraint set prevents closed-form projection in the z-update
  - Extremely ill-conditioned problem data slows first-order convergence; without equilibration preconditioning,
    iteration count can become prohibitive
  - Solution polishing fails if the guessed active set from dual iterates is incorrect (mitigated by regularization
    δ ≈ 10^{-6} and iterative refinement)
  - For very large sparse problems where direct KKT factorization is infeasible, an iterative (conjugate
    gradient) fallback trades direct-solve guarantees for scalability
sources:
- id: ARXIV-1711.08013
  title: 'OSQP: an operator splitting solver for quadratic programs'
  url: https://doi.org/10.1007/s12532-020-00179-2
solves:
- P-osqp-an-operator-splitting-solver-for-quadratic-programs
uses:
- admm-splitting-variable-kkt-regularization
- unified-solver-abstraction-layer
breaks_obstacle:
- admm-kkt-singularity-under-degenerate-data
- first-order-infeasibility-blindness
depends_on: []
combines_with: []
provenance:
  memory_snapshot_sha: 67d12d6715a6
  domain_engineer:
    role: eng-00
    exec_on: eng-19
    box: BoxE
    port: '19019'
    tok_s: 61.43
  clarity_editor:
    role: eng-08
    exec_on: eng-15
    box: BoxD
  operator_normalizer:
    role: eng-10
    exec_on: eng-14
    box: BoxD
  intake_triage:
    role: eng-11
    exec_on: eng-19
    box: BoxE
  faithfulness_auditor:
    role: eng-18
    exec_on: eng-17
    box: BoxE
    score: 5
  blind_critic:
    role: eng-16
    exec_on: eng-16
    box: BoxE
    score: 5
---

## 0. One-Sentence Insight & The Trick
- **One-Sentence Insight:** By introducing a splitting variable $\tilde{x}$ into the ADMM subproblem for QPs, the resulting KKT matrix is always quasi-definite and therefore always solvable—regardless of whether $P$ is positive definite or the constraints are linearly independent—so a single matrix factorization suffices for every iteration [s:021][s:023].
- **The Trick:** The splitting variable $\tilde{x}$ guarantees the $(1,1)$-block of the KKT matrix is positive definite and the $(2,2)$-block is negative definite, yielding a quasi-definite matrix with a well-defined $LDL^T$ factorization that never breaks down, even for LPs where $P=0$ [s:019][s:023].
- **Counterfactual:** Without this splitting, prior ADMM-based QP approaches imposed assumptions such as strict convexity of the cost function or linear independence of the constraints, and could not reliably detect primal or dual infeasibility from the algorithm iterates [s:011][s:021].

## 1. What Was the Problem?
Convex quadratic programs—minimizing a quadratic objective with a positive semidefinite matrix $P$ subject to constraints $Ax \in \mathcal{C}$ where $\mathcal{C}$ is a nonempty, closed, convex set—arise pervasively in engineering, finance, operations research, machine learning, control, and signal processing [s:003][s:005]. They have been studied since the 1950s, and multiple algorithm families exist: active-set methods, interior-point methods, and first-order methods [s:006][s:007][s:008][s:009]. Each family has a critical weakness for certain application domains. Active-set methods have worst-case complexity that grows exponentially with the number of constraints [s:007]. Interior-point methods are not easily warm started and do not scale well for very large problems [s:008]. First-order methods, while cheap per iteration, historically could not detect primal or dual infeasibility and their convergence depended heavily on step-size parameters with no clear selection rule [s:011]. The challenge was to build a single general-purpose solver that is robust to arbitrary problem data, fast per iteration, capable of detecting infeasibility, and suitable for warm-starting and factorization caching across parametrized problem families [s:002][s:012].

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)
Active-set methods iteratively add and drop binding constraints, but in the worst case they may need to investigate all possible active-sets, giving exponential complexity in the number of constraints [s:007]. Interior-point methods, while polynomial-time and effective for many problems, require solving barrier-parameterized subproblems and are not easily warm started; they also struggle to scale to very large problems [s:008]. First-order operator splitting methods like ADMM are computationally cheap per iteration and converge reliably to modest accuracy, but they had two critical gaps. First, they could not detect primal or dual infeasibility—the only workaround was reformulating the QP as a conic program via homogeneous self-dual embedding, which is computationally inefficient [s:011]. Second, the number of ADMM iterations required to converge depends heavily on the problem data and the user's choice of step-size parameters $\rho$ and $\sigma$, and no reliable general-purpose recipe existed for selecting them [s:011]. Crucially, existing ADMM-based QP approaches imposed assumptions such as strict convexity of the cost function or linear independence of the constraints, which excluded many practical problems including LPs [s:021].

## 3. What Solution Worked
The authors introduce a novel operator splitting for QPs based on ADMM that adds a splitting variable $\tilde{x}$ to the $x$-update subproblem [s:019]. This simple modification ensures the KKT matrix arising at each iteration is quasi-definite—positive definite in the $(1,1)$-block and negative definite in the $(2,2)$-block—so it always has a well-defined $LDL^T$ factorization regardless of whether $P$ is positive definite or the constraints are linearly independent [s:021][s:023]. Because the KKT matrix coefficients remain the same at every iteration when $\rho$ is fixed, only a single factorization is needed; subsequent iterations require only forward and backward substitution, making each iteration division-free and extremely cheap [s:012][s:022]. The method also reliably detects primal and dual infeasibility from the algorithm iterates via certificates derived from the theorem of strong alternatives [s:017][s:030]. For high-accuracy solutions, a solution polishing step identifies active constraints from the final dual iterates and solves a single smaller linear system, optionally with iterative refinement [s:013][s:034][s:036]. The algorithm supports factorization caching and warm starting, making it efficient for parametrized QPs [s:014].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)
1. **Reformulate the QP** by introducing an auxiliary variable $z \in \mathbf{R}^m$ so the constraint becomes $Ax = z$, $z \in \mathcal{C}$, separating the quadratic objective from the constraint set [s:016].
2. **Apply ADMM** to the reformulated problem, introducing a splitting variable $\tilde{x}$ in the $x$-update so that the subproblem involves minimizing a quadratic in $\tilde{x}$ subject to $A\tilde{x} = z^{k+1}$ [s:019][s:020].
3. **Solve the KKT system** arising from the $x$-update: the coefficient matrix is quasi-definite and always full-rank thanks to the positive parameters $\sigma$ and $\rho$, so it is always solvable without any assumptions on $P$ or $A$ [s:021]. Factor the matrix once via $LDL^T$; reuse factors at every iteration [s:022][s:023].
4. **Update $z$ and $y$** via projection onto $\mathcal{C}$ and dual ascent—these steps involve only vector operations and box projections, which are component-wise separable and easily parallelized [s:027].
5. **Monitor convergence** via primal and dual residuals $r_{\text{prim}}^k$ and $r_{\text{dual}}^k$; if the problem is infeasible, the iterates $\delta y^k$ or $\delta x^k$ converge to certificates of primal or dual infeasibility [s:029][s:030].
6. **Polish the solution** by identifying active constraints from the final dual iterate $y$, solving a smaller linear system of dimension at most $n$, and applying iterative refinement with regularization $\delta \approx 10^{-6}$ to handle degeneracy [s:034][s:035][s:036].
7. **Precondition** the problem data via symmetric matrix equilibration—scaling rows of the problem matrix $M$ to equal $\ell_p$ norm—to reduce the condition number and speed up convergence [s:040][s:042].

## 5. Concrete Walkthrough / Core Equation
[d:toy_check] Consider a tiny QP: minimize $\frac{1}{2}x^2$ subject to $x \in [0, 2]$, so $P = [1]$, $q = [0]$, $A = [1]$, $l = [0]$, $u = [2]$. The KKT matrix from the ADMM $x$-update (with $\sigma = 1$, $\rho = 1$) is:

$$K = \begin{bmatrix} P + \sigma I & A^T \\ A & -\rho I \end{bmatrix} = \begin{bmatrix} 2 & 1 \\ 1 & -1 \end{bmatrix}$$

This matrix is quasi-definite: the $(1,1)$-block is $2 > 0$ and the $(2,2)$-block is $-1 < 0$ [d:toy_check]. We verify that $LDL^T$ factorization exists and that solving $K t = g$ recovers the correct solution [d:toy_check]. For $g = [1, 0]^T$, we get $\tilde{x} = 1/3$, $\nu = 1/3$ [d:toy_check]. We also verify the ADMM $z$-update: projecting $v = A\tilde{x} + y/\rho$ onto $[0,2]$ gives the correct $z$ [d:toy_check].

```python
# [d:toy_check]
import numpy as np

# Tiny QP: min 0.5*x^2 s.t. x in [0,2], P=[1], q=[0], A=[[1]], l=[0], u=[2]
P = np.array([[1.0]])
A = np.array([[1.0]])
sigma, rho = 1.0, 1.0

# KKT matrix from ADMM x-update (eq. 24 in the paper)
# K = [[P + sigma*I, A^T], [A, -rho*I]]
K = np.block([[P + sigma * np.eye(1), A.T],
              [A, -rho * np.eye(1)]])

# Verify quasi-definite: (1,1)-block > 0, (2,2)-block < 0
assert K[0, 0] > 0 and K[1, 1] < 0, "Quasi-definite check failed"

# Verify KKT matrix is full-rank (always solvable)
assert np.linalg.matrix_rank(K) == 2, "KKT matrix not full rank"

# Solve K @ t = g for g = [1, 0]
# K = [[2, 1], [1, -1]], det(K) = -3
# K^{-1} = (1/-3) * [[-1, -1], [-1, 2]] = [[1/3, 1/3], [1/3, -2/3]]
# t = K^{-1} @ [1, 0] => x_tilde = 1/3, nu = 1/3
g = np.array([1.0, 0.0])
t = np.linalg.solve(K, g)
x_tilde, nu = t[0], t[1]
assert np.allclose(x_tilde, 1.0 / 3.0), f"Expected x_tilde=1/3, got {x_tilde}"
assert np.allclose(nu, 1.0 / 3.0), f"Expected nu=1/3, got {nu}"

# Verify z-update: project v = A @ x_tilde + y/rho onto [0, 2]
y = np.array([0.0])
v = A @ x_tilde.reshape(-1, 1) + y / rho
z = np.clip(v, 0.0, 2.0)
assert np.allclose(z, 1.0 / 3.0), f"Expected z=1/3, got {z}"
```

## 6. Verification & Where It Breaks
The authors benchmarked OSQP against state-of-the-art interior-point and active-set solvers over a benchmark library of 1400 problems from 7 different classes and over the hard QPs Maros-Mészáros test set, finding up to an order of magnitude computational time improvements in a wide variety of applications [s:015]. The method's robustness is verified by the fact that the KKT matrix is always full-rank thanks to the positive parameters $\sigma$ and $\rho$, requiring no assumptions on problem data such as strong convexity or linear independence of constraints [s:021]. Infeasibility detection is certified through the theorem of strong alternatives: if the problem is primal infeasible, $\delta y^k$ converges to a certificate; if dual infeasible, $\delta x^k$ does [s:030]. However, the method has known weaknesses. First-order methods are typically unable to deal effectively with ill-conditioned problems, and convergence rate varies significantly when data are badly scaled, motivating the matrix equilibration preconditioning step [s:038][s:040]. The solution polishing step can fail if the guessed active set is incorrect, though regularization with $\delta \approx 10^{-6}$ and iterative refinement mitigate this [s:035][s:036]. For very large-scale QPs where factoring the KKT matrix is prohibitive, an indirect conjugate gradient method on the reduced positive-definite system is available, though it trades direct-solve guarantees for scalability [s:025][s:026].
