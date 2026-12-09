---
schema_version: '2.1'
id: W7161939507
kind: solved_problem
title: 'Clarabel: An interior-point solver for conic programs with quadratic objectives'
year: 2026
streams:
- mathematics
solved_by: Human
epistemic_status: benchmark
distillation_status: trusted
source_tier: A
license: cc-by
source_sha256: 97e6a000b3ae5d3d382113bf5a202529fdf26ae9e5efcb1ad7f7f7a6857d69c4
raw_observation:
  what_was_getting_in_the_way: The standard workaround for quadratic objectives was to eliminate the quadratic
    term via an epigraph reformulation, adding an extra second-order cone constraint and a new variable,
    which bloated the KKT system's coefficient matrix and destroyed sparsity structure [s:005].
  what_changed: The authors specialized the homogeneous self-dual embedding (HSDE) directly to problems
    with quadratic objectives, keeping the quadratic term inside the embedded system rather than reformulating
    it away [s:004][s:006].
  what_moved: The condensed linear system solved at each Newton iteration is smaller and sparser than
    the epigraph alternative, and the LDL factorization's sparsity pattern depends only on the original
    problem's sparsity, making the method allocation-free after the first factorization [s:017].
one_sentence_insight: Embedding the quadratic objective directly into a homogeneous self-dual framework
  avoids the structural cost of epigraph reformulation while still handling general symmetric and nonsymmetric
  cones.
the_trick: The homogeneous embedding introduces scaling variables (τ, κ) that absorb the quadratic term
  into a nonlinear system whose Newton linearization yields a compact KKT matrix with a quasidefinite
  structure, enabling efficient sparse LDL^T factorization [s:006][s:017]. Because the quadratic term
  stays inside the embedded system, no auxiliary epigraph variable or extra second-order cone is needed,
  so the sparsity pattern of the factorization depends only on the original problem structure.
counterfactual: Without this direct embedding, every quadratic objective would require an extra second-order
  cone and auxiliary variable, inflating the KKT system and forcing denser factorizations, especially
  damaging for large sparse problems [s:005][s:017]. When P is rank deficient, the epigraph approach additionally
  requires regularization to avoid loss of definiteness in floating-point arithmetic [s:005].
enabling_conditions:
- Matrix A has full row rank and strong duality holds (p* = d* with Slater's condition satisfied) [s:002]
- The cone K is a closed convex cone admitting either symmetric (Jordan-product) or nonsymmetric (gradient-based)
  complementarity formulation [s:008][s:009]
- Static regularization can be applied to ensure the KKT matrix is quasidefinite, enabling Cholesky-like
  LDL^T factorization [s:017]
- For SDPs, chordal decomposition with clique merging is available to exploit sparsity in the semidefinite
  variable [s:012]
problem_structure:
  objects: A convex quadratic objective ½x⊤Px + q⊤x with P positive semidefinite, a linear constraint
    map A, and a closed convex cone K (symmetric or nonsymmetric) with its dual cone K*.
  unknown: The primal-dual triple (x, s, z) satisfying the KKT conditions, or a certificate of primal/dual
    infeasibility.
  constraints: Linear equality Ax + s = b with cone membership s ∈ K, dual cone membership z ∈ K*, and
    complementarity s⊤z = 0; A must have full row rank and strong duality must hold.
  objective: Minimize ½x⊤Px + q⊤x subject to the conic constraints, equivalently maximize the dual −½x⊤Px
    − b⊤z.
  regime: Finite-dimensional convex optimization at high precision (tolerances ~10⁻⁸), covering dense
    and large sparse instances including SDPs with chordal structure.
  invariants: The duality gap γ = s⊤z = x⊤Px + q⊤x + b⊤z is nonnegative for feasible points and equals
    zero at optimality; the central path satisfies s⊤z/ν = μ throughout iterations.
failed_attempts:
- approach: Epigraph reformulation — eliminate the quadratic term by introducing an auxiliary variable
    w and an extra second-order cone constraint ‖[2P^(1/2)x, w−2]‖₂ ≤ w + 2, converting to a purely linear-cost
    conic program.
  operator_class: prior_heuristic
  failure_class: quadratic_or_superlinear_scaling
  why_it_failed: The epigraph reformulation adds extra variables and a second-order cone, which inflates
    the KKT coefficient matrix to a larger block structure with a denser factorization pattern, making
    each iteration computationally more expensive especially for large sparse problems [s:017]. When P
    is rank deficient, the approach additionally requires regularization to avoid loss of definiteness
    in floating-point arithmetic [s:005].
  span: s:005
- approach: Operator splitting methods (OSQP, SCS, COSMO) for quadratic objectives with conic constraints.
  operator_class: prior_heuristic
  failure_class: asymptotic_or_regime_breakdown
  why_it_failed: Operator splitting methods perform worse than interior-point methods at high precision
    and cannot support general conic constraints as naturally, limiting their applicability to problems
    requiring symmetric or nonsymmetric cone structure [s:003].
  span: s:003
- approach: Maximal monotone operator approach for first-order methods on quadratic objectives with conic
    constraints [54].
  operator_class: prior_heuristic
  failure_class: asymptotic_or_regime_breakdown
  why_it_failed: Prior first-order methods for quadratic objectives with conic constraints traded precision
    for scalability, making them unsuitable for problems requiring high-accuracy solutions [s:004].
  span: s:004
operator_interface:
  requires:
  - Convex quadratic objective with PSD Hessian P (or static regularization to enforce quasidefiniteness)
  - Closed convex cone K with computable self-concordant barrier (symmetric or nonsymmetric)
  - Full-row-rank constraint matrix A and Slater-point existence for strong duality
  produces:
  - Primal-dual optimal solution (x*, z*, s*) with certified duality gap below tolerance
  - Infeasibility or unboundedness certificate when no interior point exists
  - LDL^T factorization with sparsity pattern determined solely by original problem structure
  conflicts_with:
  - Problems requiring operator-splitting scalability at low precision where HSDE overhead is unjustified
  - Cones without computable self-concordant barriers or gradient-based complementarity
operator_card:
  operator_class: problem_reduction_or_unified_interface
  formal_reduction_or_ir: true
  target_problem_or_ir: homogeneous self-dual embedding of quadratic-objective conic programs
  abstract_form: 'Embed a nonlinear-objective feasibility problem into a homogeneous self-dual system
    whose Newton linearization yields a compact quasidefinite KKT matrix, avoiding auxiliary-variable
    reformulation that would inflate the coefficient structure.

    '
  before_state: 'A convex optimization problem with a quadratic objective and general conic constraints,
    where the standard path to interior-point solution requires an epigraph reformulation that introduces
    auxiliary variables and an extra cone constraint, bloating the KKT coefficient matrix and destroying
    sparsity.

    '
  obstacle: 'The quadratic term in the objective cannot be absorbed into a linear-cost conic framework
    without either (a) an epigraph lift that adds variables and a second-order cone, inflating the KKT
    system and densifying its factorization, or (b) a direct nonlinear treatment that lacks a unified
    homogeneous framework supporting both symmetric and nonsymmetric cones at high precision.

    '
  transformation: 'Introduce nonnegative scaling variables (τ, κ) and rescale primal/dual/slack variables
    by τ to form a homogeneous self-dual embedding that encodes the quadratic objective directly in the
    nonlinear system G(v) = 0. Newton linearization of the central-path equations produces a condensed
    linear system whose coefficient matrix has quasidefinite structure, enabling sparse LDL^T factorization
    with a sparsity pattern inherited from the original problem.

    '
  invariant_exploited: 'The homogeneous self-dual structure guarantees that the embedded system is always
    solvable (no need for strict feasibility of the original problem) and that the duality gap s⊤z equals
    the objective gap x⊤Px + q⊤x + b⊤z by the KKT substitution identity, allowing the quadratic term to
    remain inside the system without epigraph lifting.

    '
  cost_paid: 'Two additional scalar variables (τ, κ) per iteration and a nonlinear complementarity condition
    requiring gradient-based evaluation for nonsymmetric cones; static regularization of P to enforce
    quasidefiniteness may slightly perturb the original problem when P is near-singular.

    '
  preconditions:
  - Objective Hessian P is positive semidefinite (or regularizable to quasidefinite)
  - Constraint cone K admits a computable self-concordant barrier function
  - Constraint matrix A has full row rank
  - Slater condition holds (or infeasibility detection is desired)
  failure_modes:
  - Nonsymmetric cones require careful step-size control and shadow-iterate proximity metrics; poor initialization
    can stall convergence
  - Chordal decomposition for semidefinite cones relies on clique-merge heuristics that may miss optimal
    sparsity
  - Infeasibility certificate thresholds are fixed and may be sensitive to problem scaling
  - Quasidefiniteness enforcement via static regularization degrades accuracy when P is severely rank-deficient
sources:
- id: W7161939507
  title: 'Clarabel: An interior-point solver for conic programs with quadratic objectives'
  url: https://doi.org/10.1007/s12532-026-00320-7
solves:
- P-clarabel-an-interior-point-solver-for-conic-programs-wit
uses:
- homogeneous-self-dual-embedding
- quasidefinite-kkt-factorization
breaks_obstacle:
- epigraph-reformulation-sparsity-bloat
depends_on: []
combines_with:
- ARXIV-1711.08013
provenance:
  memory_snapshot_sha: b98b8c1c70b3
  domain_engineer:
    role: eng-00
    exec_on: eng-17
    box: BoxE
    port: '19017'
    tok_s: 60.16
  clarity_editor:
    role: eng-08
    exec_on: eng-12
    box: BoxD
  operator_normalizer:
    role: eng-10
    exec_on: eng-12
    box: BoxD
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
    score: 4
---

## 0. One-Sentence Insight & The Trick

- **What Was Getting In The Way:** The standard workaround for quadratic objectives was to eliminate the quadratic term via an epigraph reformulation, adding an extra second-order cone constraint and a new variable, which bloated the KKT system's coefficient matrix and destroyed sparsity structure [s:005].
- **What Changed:** The authors specialized the homogeneous self-dual embedding (HSDE) directly to problems with quadratic objectives, keeping the quadratic term inside the embedded system rather than reformulating it away [s:004][s:006].
- **What Moved:** The condensed linear system solved at each Newton iteration is smaller and sparser than the epigraph alternative, and the LDL factorization's sparsity pattern depends only on the original problem's sparsity, making the method allocation-free after the first factorization [s:017].
- **One-Sentence Insight:** By embedding the quadratic objective directly into a homogeneous self-dual framework, you avoid the structural cost of epigraph reformulation while still handling general symmetric and nonsymmetric cones [s:004][s:006].
- **The Trick:** The homogeneous embedding introduces scaling variables (τ, κ) that absorb the quadratic term into a nonlinear system whose Newton linearization yields a compact KKT matrix with a quasidefinite structure, enabling efficient sparse LDL^T factorization [s:006][s:017].
- **Counterfactual:** Without this direct embedding, every quadratic objective would require an extra second-order cone and auxiliary variable, inflating the KKT system and forcing denser factorizations, especially damaging for large sparse problems [s:005][s:017].

## 1. What Was the Problem?

The problem is solving convex optimization problems with a quadratic objective and general conic constraints, written as: minimize ½x⊤Px + q⊤x subject to Ax + s = b, s ∈ K, where K is a closed convex cone [s:002]. This formulation covers constrained optimal control, moving horizon estimation, limit analysis of engineering structures, image processing, support vector machines, lasso problems, circuit design, and portfolio optimization [s:002]. The dual problem maximizes −½x⊤Px − b⊤z subject to Px + A⊤z = −q, z ∈ K*, where K* is the dual cone [s:002]. The authors assume A has full row rank and strong duality holds (p* = d* with Slater's condition satisfied) [s:002]. The standard KKT conditions require finding (x, s, z) satisfying Ax + s = b, Px + A⊤z = −q, s⊤z = 0, with (x, s, z) in R^n × K × K* [s:004]. The duality gap γ = s⊤z is nonnegative for feasible points and zero at optimality [s:004]. The challenge is building a solver that handles this quadratic objective together with a wide variety of symmetric and nonsymmetric cones efficiently at high precision [s:003].

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)

Operator splitting methods (OSQP, SCS, COSMO) are widely used for their scalability and simplicity, but they perform worse than interior-point methods at high precision and cannot support general conic constraints as naturally [s:003]. The standard interior-point workaround for quadratic objectives was to eliminate the quadratic term by introducing an epigraph variable w and an additional second-order cone constraint ‖[2P^(1/2)x, w−2]‖₂ ≤ w + 2, converting the problem to a purely linear-cost conic program [s:005]. This epigraph reformulation adds extra variables and a second-order cone, which inflates the KKT coefficient matrix to a larger block structure [s:017]. When P is rank deficient, the epigraph approach requires regularization to avoid loss of definiteness in floating-point arithmetic [s:005]. The larger KKT matrix from the epigraph approach has a denser factorization pattern, making it computationally more expensive per iteration, especially for large sparse problems [s:017]. Prior first-order methods for quadratic objectives with conic constraints, such as the maximal monotone operator approach of [54], traded precision for scalability [s:004].

## 3. What Solution Worked

The authors adopted the homogeneous embedding method from [50, 53, 54] and specialized it to convex problems with quadratic objectives [s:004]. They introduced nonnegative scaling variables (τ, κ) and applied the change of variables x → x/τ, z → z/τ, s → s/τ to rewrite the feasibility problem as a homogeneous system H [s:005]. The key nonlinear system G(v) = 0 combines the KKT conditions with the quadratic term embedded directly, avoiding any epigraph reformulation [s:006]. The central path is defined by G(v) = μG(v₀) together with complementarity conditions s = −μ∇f*(z), z = −μ∇f(s) [s:009]. For symmetric cones, the complementarity condition simplifies to the Jordan product s ∘ z = μe [s:009]. For nonsymmetric cones (exponential, power), the gradient-based formulation is used instead [s:009][s:015]. The Newton linearization at each iteration produces a condensed linear system (16) that is smaller than the epigraph alternative, and the quasidefinite structure enables efficient sparse LDL^T factorization [s:014][s:017]. The solver supports symmetric cones (zero cone, nonnegative orthant, second-order cone, semidefinite cone) and nonsymmetric cones (exponential, power) [s:008]. Chordal decomposition with clique merging is implemented for semidefinite programs following the COSMO strategy [s:012].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)

1. **Homogeneous embedding:** Introduce scaling variables (τ, κ) and rescale (x, s, z) by τ to form the homogeneous system H, which encodes both feasibility and optimality in a single framework [s:005].
2. **Central path definition:** Define the central path as solutions to G(v) = μG(v₀) with complementarity s = −μ∇f*(z), z = −μ∇f(s), ensuring s⊤z/ν = μ [s:009].
3. **Newton linearization:** At each iteration, linearize the central path equations to produce a linear system in (Δx, Δz, Δτ, Δs, Δκ), which condenses to a smaller system (16) with coefficient matrix [PA⊤; A −H] [s:014].
4. **Quasidefinite factorization:** Apply static regularization to ensure the KKT matrix is quasidefinite, enabling Cholesky-like LDL^T factorization whose sparsity pattern depends only on the problem structure, making the method allocation-free after the first factorization [s:017].
5. **Predictor-corrector steps:** Compute an affine (predictor) step to eliminate linear residuals, then a combined (corrector) step with centering correction σ = (1 − α_aff)³ for acceleration [s:016][s:018].
6. **Scaling matrices:** For symmetric cones, use the CVXOPT-style scaling; for nonsymmetric cones, use the secant-equation-based scaling from [64] with shadow iterates [s:015].
7. **Initialization:** For symmetric cones, follow CVXOPT initialization; for nonsymmetric cones, use unit initialization solving min_z ½z² + f*(z) [s:010][s:011].
8. **Termination:** Check infeasibility certificates using unscaled variables with thresholds ε_{i,r} = ε_{i,a} = 10⁻⁸, and optimality via duality gap and residual tolerances [s:013].
9. **Chordal decomposition:** For SDPs, apply clique-tree or clique-graph merge strategies with edge weight e(Cᵢ, Cⱼ) = |Cᵢ|³ + |Cⱼ|³ − |Cᵢ ∪ Cⱼ|³, reformulating via compact/range-space conversion [s:012].

## 5. Concrete Walkthrough / Core Equation

Let's verify the duality gap identity from the paper. The duality gap is defined as γ = x⊤Px + q⊤x + b⊤z, and the paper shows this equals s⊤z by substituting the KKT conditions [s:004]. Specifically, from Ax + s = b we get s = b − Ax, and from Px + A⊤z = −q we get A⊤z = −q − Px. Then s⊤z = (b − Ax)⊤z = b⊤z − x⊤A⊤z = b⊤z − x⊤(−q − Px) = b⊤z + q⊤x + x⊤Px = γ. [d:toy_check]

```python
# [d:toy_check]
import numpy as np

# Small concrete example: n=2, m=2, P=I, verify duality gap identity
P = np.eye(2)
q = np.array([1.0, -2.0])
A = np.array([[1.0, 0.0], [0.0, 1.0]])
b = np.array([3.0, 4.0])

# Choose a feasible point: pick x, then s = b - Ax
x = np.array([1.0, 2.0])
s = b - A @ x  # s = [2, 2]

# Choose z satisfying Px + A^T z = -q => z = -q - Px (since A=I)
z = -q - P @ x  # z = [-1,2] - [1,2] = [-2, 0]

# Compute duality gap two ways
gamma_direct = x @ P @ x + q @ x + b @ z
gamma_via_s = s @ z

# Verify identity: gamma_direct == s^T z
assert np.isclose(gamma_direct, gamma_via_s), f"Mismatch: {gamma_direct} vs {gamma_via_s}"
# Both should equal: xPx + q'x + b'z = s'z
# xPx = 1+4=5, q'x = 1-4=-3, b'z = -6+0=-6 => gamma = 5-3-6 = -4
# s'z = [2,2]·[-2,0] = -4+0 = -4 ✓
assert np.isclose(gamma_direct, -4.0), f"Expected -4.0, got {gamma_direct}"
```

## 6. Verification & Where It Breaks

The authors benchmarked Clarabel against ECOS (v2.0.8), HiGHS (v1.11.0), Mosek (v11.0.20), and Gurobi (v12.0.0) on a wide range of standard test sets [s:019]. On the Maros-Meszaros test set of 138 quadratic programs, Clarabel is clearly faster than all solvers in both numerical speed and number of problems solvable [s:021][s:022]. The benchmark methodology uses shifted geometric mean solve times with a shift of k = 1, and performance profiles showing the fraction of problems solved within τ seconds [s:020][s:021]. All benchmarks use default solver settings with pre-solve disabled for fairness, and a maximum solve time of 300 seconds [s:019]. The method handles rank-deficient P matrices through static regularization ensuring quasidefiniteness, avoiding the regularization issues that plague the epigraph reformulation [s:017]. For nonsymmetric cones, the method requires careful step-size control to keep iterates in a neighborhood of the central path using proximity metrics [s:014]. The chordal decomposition for SDPs relies on clique merging heuristics that may not always find the optimal decomposition [s:012]. The infeasibility certificates are tested using unscaled variables with fixed thresholds, which could be sensitive to problem scaling [s:013].
