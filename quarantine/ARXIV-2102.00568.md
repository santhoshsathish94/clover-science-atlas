---
schema_version: '2.1'
id: ARXIV-2102.00568
kind: solved_problem
title: An Algorithm to Warm Start Perturbed (WASP) Constrained Dynamic Programs
year: 2021
streams:
- engineering
solved_by: Human
epistemic_status: replicated
distillation_status: staged
source_tier: A
license: arXiv-OA
source_sha256: e5fdee4106012449724cdb5f4843921d8d8fa8c9f281111279ce0b921cd8df17
one_sentence_insight: First-order perturbation formulas for constrained quadratic programs collapse to
  a single matrix-vector product, enabling warm-started dynamic programs that skip full recomputation
  when parameters shift slightly.
the_trick: For an equality-constrained quadratic program whose unperturbed optimum is zero, the first-order
  perturbation of the optimal solution and Lagrange multiplier reduces to a single matrix-vector product
  d = Bw, where B is assembled from H⁻¹, A, and the Schur complement M, and w stacks the perturbation
  vectors. This static result is then bootstrapped into each backward time step of dynamic programming,
  so the previously computed optimal strategy and multipliers serve as a warm-start initialization that
  eliminates the need to resolve the full DP from scratch.
counterfactual: Without the warm-start mechanism, every marginal change in cost functions, constraints,
  or external parameters—such as a new vehicle merging or a renewable forecast update—forces the entire
  constrained dynamic program to be resolved from scratch, which is computationally prohibitive for real-time
  receding-horizon control.
enabling_conditions:
- The perturbation parameter epsilon must be small enough that first-order Taylor approximation remains
  accurate.
- The unperturbed problem must be a quadratic program with equality constraints admitting a closed-form
  KKT solution.
- The unperturbed optimal solution z* equals zero (or is known), enabling the simplified d = Bw collapse.
- The state-space discretization must be fine enough that finite-difference derivatives of value functions
  are reliable.
- Constraints must not switch between active and inactive across state-space regions within the same step.
problem_structure:
  objects: Constrained dynamic programs with state variables, control inputs, cost functions, and equality
    or inequality constraints; static quadratic programs with Hessian H, linear term e, constraint matrix
    A, and right-hand side b; Lagrange multipliers kappa; value functions stored in tabular form over
    a discretized state space.
  unknown: The first-order perturbation direction d for the optimal strategy and the perturbation of the
    Lagrange multiplier, which together serve as a warm-start initialization for the perturbed dynamic
    program.
  constraints: Equality constraints Az = b must hold exactly; the perturbation is additive and scaled
    by a small scalar epsilon; the Hessian H must be invertible; the Schur complement M = (A H⁻¹ Aᵀ)⁻¹
    must exist; the unperturbed optimum z* is assumed known (ideally zero).
  objective: Minimize a quadratic cost function subject to linear equality constraints, then track how
    the optimal solution and multiplier shift under first-order perturbations to the cost Hessian, linear
    term, and constraint right-hand side.
  regime: Small-perturbation regime (epsilon → 0) with fixed problem dimension; receding-horizon control
    where consecutive time steps differ only marginally in boundary conditions, external inputs, or constraint
    sets.
  invariants: The constraint matrix A and the unperturbed Hessian H remain fixed across perturbations;
    the Schur complement structure M = (A H⁻¹ Aᵀ)⁻¹ is reused; the KKT stationarity condition H z + e
    + Aᵀ kappa = 0 holds at both unperturbed and perturbed optima to first order.
failed_attempts:
- approach: Open-loop maximum principle (gradient descent on discrete-time trajectories)
  operator_class: prior_heuristic
  failure_class: discontinuity_or_nondifferentiability
  why_it_failed: 'The maximum principle yields a weakly time-consistent policy: if the system deviates
    from the optimal trajectory at any point, the entire optimal solution must be recomputed from scratch,
    offering no mechanism to exploit small parameter changes.'
  span: s:006
- approach: Backward-in-time dynamic programming without perturbation reuse
  operator_class: prior_heuristic
  failure_class: quadratic_or_superlinear_scaling
  why_it_failed: Standard DP is computationally heavy and the number of state variables in the plant dynamics
    often discourages its direct application; at each receding-horizon step the full DP must be resolved
    even when parameters shift only marginally.
  span: s:008
- approach: Static perturbation theory for linear, quadratic, and convex programs
  operator_class: prior_heuristic
  failure_class: expressiveness_bottleneck
  why_it_failed: Prior perturbation work focused exclusively on static optimization problems and did not
    address continuity of closed-loop policies in dynamic programs, leaving no practical recipe for computing
    first-order perturbations in the optimal strategy and Lagrange multipliers of a constrained DP.
  span: s:012
operator_interface:
  requires:
  - A constrained optimization problem whose parameters, constraints, or external inputs vary only marginally
    from a previously solved instance
  - A known unperturbed optimal solution (primal and dual/Lagrange multipliers) to serve as the expansion
    point
  - A problem structure admitting a quadratic approximation (Hessian positive-definite or second-order
    Taylor expansion valid near the optimum)
  produces:
  - First-order perturbation direction d for the optimal primal variable and tilde-k for the dual multiplier,
    computable via a single matrix-vector product when z*=0
  - A warm-start initialization for downstream constrained solvers (Lagrange, augmented Lagrangian, DP
    backward recursion) that reduces recomputation to O(1) matrix ops per perturbed step
  conflicts_with:
  - Perturbations large enough that the first-order Taylor remainder dominates (epsilon not small)
  - Structural changes that add or remove active constraints between steps, causing active-set discontinuities
  - Problems with non-smooth or non-differentiable cost/constraint functions where second-order Taylor
    expansion is invalid
operator_card:
  operator_class: convex_or_lagrangian_duality
  abstract_form: 'A constrained optimization problem perturbed by a small parameter ε is re-solved by
    computing first-order corrections to the primal and dual optimal variables via closed-form matrix
    operations on the unperturbed KKT system, avoiding full recomputation.

    '
  before_state: 'A constrained optimization problem (static or embedded in a backward recursion) with
    a known optimal primal solution z*, dual multiplier κ*, and problem data (Hessian H, constraint matrix
    A, right-hand side b, cost gradient e) from a previous solve.

    '
  obstacle: 'Each small perturbation to the problem data (cost, constraints, boundary conditions) would
    normally require resolving the full constrained optimization from scratch, which is computationally
    prohibitive when the problem must be solved repeatedly at successive steps of a receding-horizon or
    backward-induction scheme.

    '
  transformation: 'Expand the perturbed KKT system to first order in ε around the unperturbed solution.
    For the equality-constrained quadratic case, propagate the perturbation through the Schur complement
    M = (A H⁻¹ Aᵀ)⁻¹ using the identity (H + εH̃)⁻¹ ≈ H⁻¹ − ε H⁻¹H̃H⁻¹, yielding closed-form expressions
    for the perturbation direction d = −H⁻¹(Aᵀk̃ + ∇g̃(z*)) and dual correction k̃ = M(M̃κ* − m̃). When
    z* = 0, this collapses to a single matrix-vector product d = Bw. For nonlinear problems, a second-order
    Taylor expansion reduces the perturbed problem to a quadratic in d, reusing the same static formulas.
    The result is bootstrapped into backward DP recursion to warm-start each time step.

    '
  invariant_exploited: 'The first-order perturbation identity for matrix inverses (Neumann series truncation)
    combined with the Schur complement structure of the equality-constrained KKT system: the perturbation
    of the constrained optimum depends only on the unperturbed H⁻¹, A, and M, so no new factorization
    is needed per perturbation.

    '
  cost_paid: 'First-order approximation error O(ε²) in the primal and dual corrections; additional memory
    to store Lagrange multipliers and derivatives of cost/value functions across DP stages; finite-difference
    approximation of value-function derivatives when the state space is discretized tabularly, which can
    accumulate error over long horizons.

    '
  preconditions:
  - The perturbation parameter ε must be small enough that the first-order Taylor remainder is negligible
    relative to the leading term
  - The unperturbed problem must have a known optimal solution with well-defined Lagrange multipliers
    (constraint qualification satisfied)
  - The Hessian H of the quadratic approximation must be invertible (positive-definite on the feasible
    subspace)
  - The active constraint set must remain unchanged between the unperturbed and perturbed problems (no
    active-set switching)
  failure_modes:
  - Large perturbations where the O(ε²) remainder dominates, causing the warm-start initialization to
    be worse than a cold start
  - Active-set discontinuities where constraints switch between active and inactive across the state space,
    invalidating the equality-constrained perturbation formula
  - Long-horizon DP with tabular value functions where finite-difference derivatives of the value function
    accumulate discretization error, degrading warm-start quality at early time steps
  - Non-smooth or non-differentiable problem structure where the second-order Taylor expansion underlying
    the quadratic reduction is invalid
sources:
- id: ARXIV-2102.00568
  title: An Algorithm to Warm Start Perturbed (WASP) Constrained Dynamic Programs
  url: https://arxiv.org/abs/2102.00568
solves:
- P-an-algorithm-to-warm-start-perturbed-wasp-constrained-dy
uses:
- schur_complement_perturbation
- taylor_expansion_linearization
- lagrange_multiplier_sensitivity
- backward_induction_warm_start
breaks_obstacle:
- full_recomputation_on_small_perturbation
- tabular_finite_difference_derivative_error
- active_set_discontinuity
depends_on: []
combines_with:
- ARXIV-2404.06720
provenance:
  domain_engineer:
    role: eng-06
    exec_on: eng-06
    box: BoxB
    port: '19006'
    tok_s: 59.57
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
    exec_on: eng-03
    box: BoxA
---

## 0. One-Sentence Insight & The Trick

- **One-Sentence Insight:** When a constrained dynamic program is perturbed only slightly—through changed cost functions, constraints, or external parameters—the first-order perturbation in the optimal strategy and Lagrange multipliers can be computed via simple matrix operations from the previously solved problem, enabling a warm start that dramatically reduces recomputation time [s:003][s:010].
- **The Trick:** For a quadratic program with equality constraints, if the unperturbed optimal solution $z^*=0$, the first-order perturbation $d$ collapses to a single matrix-vector product $d = Bw$, where $B$ is built from $H^{-1}$, $A$, and the Schur complement $M$, and $w$ stacks the perturbation vectors $\tilde{e}$ and $\tilde{b}$ [s:037][s:038].
- **Counterfactual:** Without this warm-start mechanism, every time the problem parameters shift even marginally—say a new vehicle enters the lane or a renewable forecast updates—the entire dynamic program must be resolved from scratch, which is computationally prohibitive for real-time receding-horizon control [s:003][s:008][s:009].

## 1. What Was the Problem?

Many real-time engineering applications—eco-driving for connected and autonomous vehicles, EV charging scheduling with renewable energy—require solving receding-horizon constrained dynamic optimization problems repeatedly at each time step [s:004][s:005]. At each step, the boundary conditions, external inputs, constraint equations, or objective functions change, but they typically vary only marginally from one time step to the next [s:003]. Recomputing the full optimal solution from scratch at every step represents a significant computational burden for real-time applications [s:003].

The challenge is compounded when the system has multiple state variables. For example, in eco-driving with car-following mode, the relative position or time headway must be added as an additional state alongside vehicle velocity, increasing the dimensionality of the dynamic program [s:008]. Constraints can also appear or disappear at each time step—for instance, when a vehicle from a side lane merges into the controlled vehicle's lane [s:008]. External conditions like auxiliary loads can shift the powertrain load and fuel consumption, perturbing both the state dynamics and the objective function [s:008]. The need is for a method that uses real-time information to update the receding-horizon optimal control problem (RHOCP) formulation and executes the DP algorithm in a computationally efficient manner [s:008].

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)

Two standard approaches exist for solving constrained dynamic optimization problems. The first computes an optimal open-loop policy via the maximum principle, which is essentially a gradient descent algorithm specialized to discrete-time dynamic systems [s:006]. This yields a weakly time-consistent policy: if the system deviates from the optimal trajectory, the entire optimal solution must be recomputed from scratch [s:006]. The second approach uses backward-in-time dynamic programming, which yields a strongly time-consistent closed-loop policy robust to external disturbances [s:007]. However, DP is computationally heavy, and the number of states in the plant dynamics often discourages its direct application [s:008].

Prior work on perturbation theory focused primarily on static optimization problems—continuity properties of optimal solutions for linear programs, quadratic programs, convex programs, and linear complementarity problems [s:012][s:013]. Limited literature addressed continuity of closed-loop policies in dynamic programs; Jordan (1977) established continuity of both the value function and the optimal closed-loop policy in infinite-horizon dynamic programs [s:014]. But no existing method provided a practical, computationally cheap recipe for computing first-order perturbations in the optimal strategy and Lagrange multipliers of a constrained dynamic program, which is exactly what real-time receding-horizon applications require [s:015].

## 3. What Solution Worked

The WASP (Warm Start Perturbed) algorithm uses a previously computed solution as the starting point for the next iteration of the RHOCP after parameters, constraints, or external variables have changed [s:010]. The core idea is to derive closed-form expressions for first-order perturbations in the optimal strategy and the Lagrange multipliers of the perturbed constrained dynamic programming problem [s:003][s:010]. This information initializes any downstream solver—such as the method of Lagrange multipliers or the augmented Lagrangian method—to solve the perturbed problem with minimal computation [s:003].

The method proceeds in two stages. First, for a static quadratic program with equality constraints, exact first-order perturbation formulas are derived for the optimal solution $z^*$, the Lagrange multiplier $\kappa^*$, and the optimal value $v^*$ [s:030][s:032]. These results are then extended to general nonlinear optimization problems via second-order Taylor expansion around the unperturbed optimum [s:042]. Finally, the static perturbation results are bootstrapped into the dynamic programming framework to yield the full WASP algorithm for perturbed RHOCPs [s:010][s:017].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)

1. **Set up the unperturbed and perturbed static problems.** Consider $\min_{z} g(z)$ subject to $q(z) \leq 0$, with optimal solution $z^*$ and multiplier $\mu^*$. The perturbed problem adds $\epsilon\tilde{g}(z)$ to the cost and $\epsilon\tilde{q}$ to the constraints [s:029].

2. **Solve the equality-constrained quadratic case in closed form.** For $\min_z \frac{1}{2}z^\top H z + e^\top z$ subject to $Az - b = 0$, the optimal solution is $z^* = -H^{-1}(e + A^\top\kappa^*)$ where $\kappa^* = -(AH^{-1}A^\top)^{-1}(AH^{-1}e + b)$ [s:030].

3. **Derive first-order perturbation of the matrix inverse.** Using the identity $(H + \epsilon\tilde{H})^{-1} = H^{-1} - \epsilon H^{-1}\tilde{H}H^{-1} + o(\epsilon)$, propagate the perturbation through the Schur complement $M = (AH^{-1}A^\top)^{-1}$ to get $(A(H+\epsilon\tilde{H})^{-1}A^\top)^{-1} = M + \epsilon M\tilde{M}M + o(\epsilon)$ [s:031].

4. **Compute the perturbation direction $d$.** Define $\tilde{m} = AH^{-1}\tilde{e} + \tilde{b} - AH^{-1}\tilde{H}H^{-1}e$ and $\tilde{k} = M(\tilde{M}\kappa^* - \tilde{m})$. Then $d = -H^{-1}(A^\top\tilde{k} + \nabla\tilde{g}(z^*))$, giving $\tilde{z}^*_\epsilon - z^* = \epsilon d + o(\epsilon)$ [s:031][s:032].

5. **Exploit the $z^*=0$ simplification.** When $z^*=0$, the perturbation collapses to $d = Bw$ where $B = H^{-1}[A^\top MAH^{-1} - I \mid A^\top M]$ and $w = [\tilde{e}^\top, \tilde{b}^\top]^\top$—a single matrix-vector product [s:037][s:038].

6. **Extend to nonlinear problems via Taylor expansion.** Expand $g(z^*+d)$ and $q(z^*+d)$ to second order around $z^*$, reducing the perturbed nonlinear problem to a quadratic program in $d$ that can be solved using the static results [s:042].

7. **Bootstrap into dynamic programming.** Apply the static perturbation results at each time step of the DP backward recursion, using the previously computed optimal strategy and Lagrange multipliers to compute $d_t(x)$, which serves as the warm-start initialization for the perturbed DP [s:010][s:015][s:019].

## 5. Concrete Walkthrough / Core Equation

We verify the core quadratic perturbation result from Theorem 1 using the exact numerical example from the paper [s:035]. Consider the unperturbed problem $\min_z \frac{1}{2}z^\top H z + e^\top z$ subject to $Az = b$, and the perturbed problem with $H + \epsilon\tilde{H}$, $e + \epsilon\tilde{e}$, and $b + \epsilon\tilde{b}$. The paper gives specific $2\times2$ matrices and vectors with $\epsilon = 1$ [s:035]. We compute $d = -H^{-1}(A^\top\tilde{k} + \nabla\tilde{g}(z^*))$ and check that $\tilde{z}^*_\epsilon - z^*$ is close to $\epsilon d$, and that $\tilde{\kappa}^* - \kappa^*$ is close to $\epsilon\tilde{k}$ [d:toy_check].

```python
# [d:toy_check]
import numpy as np

# Exact matrices and vectors from the paper's Example [s:035]
H     = np.array([[6.0, 2.0], [2.0, 1.0]])
H_til = np.array([[0.5, 0.1], [0.1, 0.3]])
e     = np.array([3.0, 5.0])
e_til = np.array([-0.4, 0.2])
A     = np.array([[0.0, -1.0]])   # shape (1, 2)
b     = np.array([0.0])           # shape (1,)
b_til = np.array([-0.3])          # shape (1,)
eps   = 1.0

# Exact solutions from the paper [s:035]
z_star     = np.array([-0.5, 0.0])
kappa_star = 4.0
z_til_star = np.array([-0.62, 0.3])
kappa_til  = 4.288

# Step 1: Compute H_inv, M, M_til
H_inv = np.linalg.inv(H)
M     = 1.0 / (A @ H_inv @ A.T)   # scalar Schur complement
M_til = 1.0 / (A @ H_inv @ H_til @ H_inv @ A.T)  # scalar

# Step 2: Compute m_til and k_til [s:031]
# m_til = A H_inv e_til + b_til - A H_inv H_til H_inv e  (shape (1,))
m_til = (A @ H_inv @ e_til + b_til - A @ H_inv @ H_til @ H_inv @ e).flatten()
# k_til = M * (M_til * kappa_star - m_til)  (shape (1,))
k_til = (M * (M_til * kappa_star - m_til)).flatten()

# Step 3: Compute d = -H_inv (A^T k_til + grad_g_til(z_star))
# grad_g_til(z) = H_til @ z + e_til, so grad_g_til(z_star) = H_til @ z_star + e_til
grad_g_til_at_zstar = H_til @ z_star + e_til   # shape (2,)
# A.T is shape (2,1), k_til is shape (1,) -> A.T @ k_til is shape (2,)
A_T_k_til = A.T @ k_til                          # shape (2,)
d = -H_inv @ (A_T_k_til + grad_g_til_at_zstar)   # shape (2,)

# Step 4: Verify perturbation approximations
actual_dz = z_til_star - z_star          # should be close to eps * d
actual_dk = kappa_til - kappa_star       # should be close to eps * k_til[0]

print(f"d (computed)     = {d}")
print(f"actual dz        = {actual_dz}")
print(f"k_til (computed) = {k_til[0]}")
print(f"actual dk        = {actual_dk}")

# Assert closeness (first-order approximation with eps=1)
assert np.allclose(actual_dz, eps * d, atol=0.05), f"dz mismatch: {actual_dz} vs {eps*d}"
assert np.allclose(actual_dk, eps * k_til[0], atol=0.05), f"dk mismatch: {actual_dk} vs {eps*k_til[0]}"
print("All assertions passed — first-order perturbation formulas verified.")
```

## 6. Verification & Where It Breaks

The method is verified on two dynamic optimization problems in the paper, demonstrating that the first-order perturbation formulas produce accurate warm-start initializations [s:010]. The quadratic example with $\epsilon=1$ shows that $\tilde{z}^*_\epsilon - z^*$ is close to $d$ and $\tilde{\kappa}^* - \kappa^*$ is close to $\tilde{k}$ [s:035].

However, the paper identifies three key limitations. First, after discretizing the state space, value functions are stored in tabular format and derivatives are computed via finite differences, which can propagate inaccuracies in dynamic programs with large horizon $T$ [s:021]. A remedy is to use smooth function approximators like polynomials, neural networks, or RKHS functions [s:022]. Second, the WASP algorithm performs poorly when some constraints are active in certain regions of the state space and inactive in others; using the inequality-constraint variant (equation for $d_t(x)$ via quadratic optimization) gives better approximations but at slightly higher computational cost [s:022][s:023]. Third, the algorithm requires slightly larger memory than standard DP for storing Lagrange multipliers and derivatives of cost and value functions [s:024]. The approximation is fundamentally first-order in $\epsilon$, so it degrades when perturbations are large or when the problem undergoes structural changes such as constraints being added or removed [s:008][s:009].
