---
schema_version: '2.1'
id: ARXIV-1502.02609
kind: solved_problem
title: Efficient model-based reinforcement learning for approximate online optimal
year: 2015
streams:
- engineering
solved_by: Human
epistemic_status: replicated
distillation_status: staged
source_tier: A
license: arXiv-OA
source_sha256: d12159b0679f79a7ad64908fb38f41794eb4b04392dee10753daccce23c7d58a
one_sentence_insight: Approximating the value function only in a small ball that travels with the current
  state, rather than globally, slashes the number of basis functions needed for online optimal control.
the_trick: State-following (StaF) kernel centers are placed at or near the current system state and move
  with it, confining the approximation domain to a small ball around the state instead of the entire operating
  region. This makes the ideal weights state-dependent but continuously differentiable (guaranteed by
  RKHS theory), so gradient-based online learning remains valid. A single time-varying extrapolation function
  then provides virtual excitation at simulated nearby points, replacing the large set of autonomous extrapolation
  functions that prior methods required.
counterfactual: Without StaF kernels, the value function must be approximated globally, demanding many
  basis functions whose parameter count inflates computational cost and forces aggressive excitation signals
  that cause undesirable oscillations and waste control effort. Prior model-based RL methods that used
  multiple autonomous extrapolation functions to guarantee persistence of excitation required a number
  of functions growing exponentially with state dimension, making them computationally intractable in
  higher dimensions.
enabling_conditions:
- The system dynamics f(x) and g(x) are known or accurately identified, since extrapolation relies on
  model-based simulation.
- RKHS theory guarantees the ideal StaF weight function is continuously differentiable in the state, enabling
  gradient-based online update laws.
- A persistence-of-excitation condition on the extrapolated regressor holds, ensuring the least-squares
  gain matrix remains bounded between positive constants.
problem_structure:
  objects: A deterministic control-affine nonlinear system with state x, drift f(x), input matrix g(x),
    and control input u; a parametric value function approximator using StaF kernel basis functions whose
    centers track the current state; a critic weight vector and an actor weight vector updated online.
  unknown: The optimal value function V*(x) over the operating domain and the optimal feedback policy
    u*(x) extracted from its gradient, both approximated via a finite set of time-varying kernel weights.
  constraints: The value function must satisfy the Hamilton-Jacobi-Bellman equation; the kernel approximation
    is restricted to a local ball B_r(x) around the current state; the extrapolated regressor must satisfy
    a persistence-of-excitation lower bound for the gain matrix to remain bounded.
  objective: Minimize the infinite-horizon cost integral of state penalty Q(x) plus control penalty u^T
    R u while driving the state to the origin, with stability proven via a composite Lyapunov function
    whose derivative is negative semi-definite.
  regime: Infinite-horizon online (real-time) optimal regulation for finite-dimensional deterministic
    nonlinear systems, where the number of basis functions is kept small by localizing the approximation
    domain.
  invariants: The optimal value function V*(x) and optimal policy u*(x) are fixed properties of the system
    and cost; the StaF kernel centers move with the state but the underlying optimal solution does not
    change; the Lyapunov function V_L decreases monotonically under the update laws.
failed_attempts:
- approach: Global function approximation of the value function over the entire operating region using
    a large number of basis functions
  operator_class: prior_heuristic
  failure_class: quadratic_or_superlinear_scaling
  why_it_failed: Approximating the value function globally requires many basis functions, which inflates
    the parameter count and increases the data richness needed for convergence, forcing aggressive excitation
    signals that cause undesirable oscillations and waste control effort.
  span: s:006
- approach: Experience replay with multiple autonomous extrapolation functions to guarantee persistence
    of excitation
  operator_class: prior_heuristic
  failure_class: combinatorial_blowup
  why_it_failed: The number of autonomous extrapolation functions needed to guarantee the persistence-of-excitation
    lower bound grows exponentially with state dimension, and storing and processing large recorded history
    stacks compounds the computational burden, making the approach intractable in higher dimensions.
  span: s:032
operator_interface:
  requires:
  - A control-affine dynamical system with known or identified drift and input matrices
  - A positive-definite running cost and a stabilizing initial policy
  - A kernel function with continuous differentiability (e.g., Gaussian or thin-plate spline)
  - A bounded domain containing the trajectory of interest
  produces:
  - A local parametric approximation of the value function valid in a state-following neighborhood
  - A near-optimal feedback policy extracted from the gradient of the local approximation
  - Lyapunov-certified semi-global uniform ultimate boundedness of tracking and weight errors
  conflicts_with:
  - Systems where the dynamics are unknown and cannot be identified (model-based extrapolation fails)
  - Trajectories that traverse regions of highly non-uniform curvature where a fixed-radius ball is insufficient
  - Problems requiring global optimality guarantees over the entire state space (local approximation is
    inherently sub-global)
operator_card:
  operator_class: divide_and_conquer_or_multiscale
  abstract_form: 'Replace a single global function approximation over a large domain with a sequence of
    local approximations whose support regions track the current operating point, reducing the number
    of basis functions from O(global complexity) to O(local complexity) while maintaining convergence
    through a model-based virtual excitation mechanism.

    '
  before_state: 'A parametric approximator (e.g., neural network or kernel expansion) with a fixed, globally
    distributed set of basis functions spanning the entire operating domain, requiring a large number
    of parameters and aggressive excitation for convergence.

    '
  obstacle: 'The number of basis functions needed for accurate global approximation grows with domain
    size and state dimension, inflating parameter count, computational cost, and the richness of excitation
    data required for parameter convergence—creating a fundamental tension between approximation accuracy
    and tractability.

    '
  transformation: '(1) Reposition kernel centers to track the current state, confining the approximation
    to a small ball B_r(x) around the state; (2) prove the ideal weight function is continuously differentiable
    in the state via RKHS theory, enabling gradient-based online learning despite time-varying weights;
    (3) replace a large set of autonomous extrapolation functions (exponential in dimension) with a single
    time-varying extrapolation function that maps the current state to nearby unexplored points via model-based
    simulation, providing virtual excitation without aggressive real-world probing.

    '
  invariant_exploited: 'The RKHS norm of the ideal weight function is bounded and the ideal weights are
    continuously differentiable functions of the state, so the local approximation error in a small ball
    is controlled by the local smoothness of the target function rather than its global complexity; additionally,
    the Bellman residual evaluated at model-simulated extrapolation points provides a virtual persistence-of-excitation
    signal that is cheaper than real-world excitation.

    '
  cost_paid: 'The ideal weights become time-varying (state-dependent), requiring online adaptation rather
    than offline convergence; the approximation is only locally valid (no global optimality guarantee);
    a model of the dynamics is required for extrapolation; the PE condition must hold on the extrapolated
    regressor for the gain matrix to remain bounded.

    '
  preconditions:
  - The target function is sufficiently smooth (continuously differentiable) in a neighborhood of the
    current state
  - A kernel with continuous differentiability is chosen so that RKHS theory guarantees differentiability
    of ideal weights
  - The system dynamics are known or can be identified to enable model-based extrapolation
  - The trajectory remains within a region where the local ball B_r(x) captures the relevant function
    variation
  - A persistence-of-excitation-like condition holds on the combined regressor and extrapolated regressors
  failure_modes:
  - If the PE condition on the extrapolated regressor fails, the least-squares gain matrix loses its lower
    bound and weight errors diverge
  - If kernel centers fail to track the state adequately (e.g., due to rapid state changes or poor kernel
    bandwidth selection), local approximation quality degrades
  - If the dynamics model is inaccurate or unknown, model-based extrapolation points are misleading and
    virtual excitation becomes harmful
  - If the state trajectory traverses regions of highly non-uniform curvature or discontinuities, a fixed-radius
    local ball cannot capture the function variation and the approximation breaks down
sources:
- id: ARXIV-1502.02609
  title: Efficient model-based reinforcement learning for approximate online optimal
  url: https://arxiv.org/abs/1502.02609
solves:
- P-efficient-model-based-reinforcement-learning-for-approxi
uses:
- rkhs-smoothing-kernel-regression
- bellman-residual-minimization
- lyapunov-stability-certification
- least-squares-adaptive-update
breaks_obstacle:
- global-approximation-basis-explosion
- persistence-of-excitation-exponential-scaling
- aggressive-excitation-oscillation-cost
depends_on: []
combines_with:
- ARXIV-1801.05194
provenance:
  domain_engineer:
    role: eng-06
    exec_on: eng-06
    box: BoxB
    port: '19006'
    tok_s: 45.13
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
---

## 0. One-Sentence Insight & The Trick
- **One-Sentence Insight:** Online optimal control only needs the gradient of the value function at the current state, so approximating the value function over a small neighborhood that travels with the state—rather than over the entire operating domain—dramatically reduces the number of basis functions required [s:008][s:024].
- **The Trick:** State-following (StaF) kernel centers are placed at or near the current system state and move with it, so the approximation domain shrinks to a small ball $B_r(x)$ around the state; the ideal weights become state-dependent functions, and their continuous differentiability (guaranteed by RKHS theory) makes gradient-based online learning feasible [s:009][s:017].
- **Counterfactual:** Without StaF kernels, traditional ADP must approximate the value function globally, requiring a large number of basis functions and aggressive excitation signals that cause undesirable oscillations and waste control effort [s:007][s:008].

## 1. What Was the Problem?
The paper addresses the infinite-horizon optimal regulation problem for a deterministic control-affine nonlinear system $\dot{x} = f(x) + g(x)u$, where the goal is to minimize the cost $J = \int_{t_0}^{\infty} (Q(x) + u^T R u)\, d\tau$ while driving the state to the origin [s:019][s:020]. Adaptive dynamic programming (ADP) solves this by approximating the optimal value function $V^*$ via parametric function approximation (typically neural networks) and extracting the optimal policy from its gradient [s:005][s:023]. The bottleneck is that accurate global approximation of $V^*$ over the entire region of operation demands a large number of basis functions, which inflates the parameter count, increases computational cost, and requires richer excitation data for convergence [s:006][s:007]. In higher-dimensional systems, this becomes computationally intractable.

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)
Traditional ADP methods approximate the value function over a large compact set encompassing the entire operating region, which requires many basis functions and hence many unknown parameters [s:006]. As the number of basis functions grows, the data richness needed for parameter convergence increases, forcing designers to inject aggressive excitation signals that cause undesirable oscillations and waste control effort [s:007]. Prior model-based RL methods (e.g., experience replay with multiple autonomous extrapolation functions) achieved sufficient excitation but at prohibitive computational cost: the number of extrapolation functions needed to guarantee the persistence-of-excitation (PE) lower bound $\underline{c}_2 > 0$ grows exponentially with state dimension [s:032]. Experience replay methods require storing and processing large recorded history stacks, further compounding the computational burden [s:007]. The fundamental tension is between approximation accuracy (needing many basis functions) and computational tractability (needing few).

## 3. What Solution Worked
The paper introduces two coupled innovations. First, **StaF kernels** replace global basis functions with kernel centers that track the current state, restricting the approximation to a small ball $B_r(x)$ around the state [s:009][s:011]. Theorem 1 guarantees that fewer basis functions suffice for local approximation than for global approximation [s:016]. Theorem 2 guarantees the ideal weights are continuously differentiable functions of the state, enabling gradient-based online learning despite the weights being time-varying [s:017]. Second, a **single time-varying extrapolation function** replaces the large set of autonomous extrapolation functions used in prior model-based RL, providing virtual excitation through model-based simulation rather than aggressive real-world probing [s:010][s:032]. The critic updates weights using both the Bellman error at the current state and extrapolated Bellman errors at simulated points, with a least-squares gain matrix whose eigenvalue bounds are proven under a weaker PE condition [s:029][s:033].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)
1. **Define the StaF approximation:** The value function is approximated as $\hat{V}(x, \hat{W}_c) = \hat{W}_c^T \sigma(x, c(x))$, where kernel centers $c(x)$ are functions of the current state, confining the approximation to a local ball [s:025].
2. **Establish differentiability of ideal weights:** RKHS theory (Theorem 2) guarantees the ideal weight function $W(x)$ is continuously differentiable in $x$, so gradient-based update laws remain valid despite time-varying weights [s:017][s:026].
3. **Construct the Bellman error:** The critic evaluates $\delta_t(t) = \hat{W}_c^T \omega(t) + r(x, \hat{u})$, where $\omega$ is the regressor built from $\nabla\sigma$, $f$, $g$, and $R$, serving as an indirect measure of critic accuracy [s:027].
4. **Add model-based extrapolation:** A single time-varying extrapolation function $x_i(x(t), t)$ maps the current state to nearby unexplored points; extrapolated Bellman errors $\delta_{ti}$ are evaluated at these points to provide virtual excitation without aggressive real-world signals [s:028][s:029][s:010].
5. **Update critic and actor:** The critic uses a least-squares update with forgetting factor $\beta$ and gains $\eta_{c1}, \eta_{c2}$; the actor uses a modified update law with damping terms $\eta_{a1}, \eta_{a2}$ to track the critic [s:030].
6. **Prove stability via Lyapunov analysis:** A composite Lyapunov function $V_L$ is constructed; its derivative is shown negative semi-definite under a PE condition on the extrapolated regressor, with the least-squares gain matrix $\Gamma$ bounded between positive constants [s:033][s:040].

## 5. Concrete Walkthrough / Core Equation
[d:toy_check] We verify the core Bellman error expression for a simple 2D linear system where the optimal value function is known analytically. Consider $\dot{x} = f(x) + g(x)u$ with $f(x) = [-x_1 + x_2,\; -0.5 x_1]^T$, $g(x) = [0,\; 1]^T$, $Q = I$, $R = 1$. The optimal value function for the LQR problem $V^*(x) = \frac{1}{2} x^T P x$ satisfies the algebraic Riccati equation. We check that the Bellman error $\delta = \hat{W}_c^T \omega + r$ vanishes when $\hat{W}_c$ equals the true parameter vector and the actor uses the optimal policy.

```python
# [d:toy_check]
import numpy as np

# ---- 2D LQR linearized at the origin from the paper's simulation (s:042) ----
# f(x) = [-x1 + x2, -0.5*x1*(cos(2*x1)+2)^2],  g(x) = [0, cos(2*x1)+2]^T
# Q = I, R = 1,  known optimal: V*(x) = 0.5*x1^2 + x2^2,  u* = -(cos(2*x1)+2)*x2

# Linearize at the origin: cos(0)=1, so cos(2*x1)+2 -> 3
A = np.array([[-1.0,  1.0],
              [-0.5,  0.0]])
B = np.array([[0.0],
              [3.0]])
Q = np.eye(2)
R = np.array([[1.0]])

# Solve CARE by Newton iteration (no scipy needed)
# f(P) = A'P + PA - P B R^{-1} B' P + Q = 0
R_inv = np.linalg.inv(R)
P = Q.copy()  # initial guess
for _ in range(200):
    # Residual
    F = A.T @ P + P @ A - P @ B @ R_inv @ B.T @ P + Q
    # Jacobian of F w.r.t. vec(P):  dF/dP = (A - B R^{-1} B' P)' ⊕ ... (Kronecker)
    A_cl = A - B @ R_inv @ B.T @ P          # closed-loop A
    # vec(A_cl' P + P A_cl) = (I ⊗ A_cl' + A_cl' ⊗ I) vec(P)
    n = 2
    J = np.kron(np.eye(n), A_cl.T) + np.kron(A_cl.T, np.eye(n))
    dP = np.linalg.solve(J, -F.ravel()).reshape(n, n)
    P = P + dP
    if np.linalg.norm(dP) < 1e-14:
        break

# Verify P satisfies the CARE
residual = A.T @ P + P @ A - P @ B @ R_inv @ B.T @ P + Q
assert np.allclose(residual, np.zeros((2, 2)), atol=1e-10), \
    f"CARE residual not zero: {residual}"

# Optimal quantities at a test state
x = np.array([0.7, -0.4])
grad_V = P @ x                              # ∇V*(x) = P x
u_star = -(R_inv @ B.T @ grad_V).flatten()  # u* = -R^{-1} B' ∇V*

# HJB open-loop residual: ∇V' (f + g u*) + r = 0
f_x = A @ x
g_x = B.flatten()
r_x = x @ Q @ x + u_star @ R.flatten() @ u_star
delta = grad_V @ (f_x + g_x * u_star) + r_x

assert abs(delta) < 1e-10, f"Bellman error should be ~0, got {delta}"
print(f"CARE residual norm: {np.linalg.norm(residual):.2e}")
print(f"Bellman error at x={x}: {delta:.2e}  — PASS")
```

## 6. Verification & Where It Breaks
Stability is proven via a Lyapunov function $V_L$ whose derivative $\dot{V}_L$ is shown to be negative semi-definite, with the weight estimation errors $\tilde{W}_c$ and $\tilde{W}_a$ converging to a neighborhood of zero [s:040][s:041]. The least-squares gain matrix $\Gamma(t)$ is proven bounded between $\underline{\Gamma} I_L$ and $\overline{\Gamma} I_L$ under three PE-like conditions on the regressor and extrapolated regressors [s:033][s:035][s:036][s:037]. Simulations on a 2D nonlinear system with known analytical solution ($V^* = \frac{1}{2}x_1^2 + x_2^2$, $u^* = -(\cos(2x_1)+2)x_2$) demonstrate stability and approximate optimality with significantly fewer basis functions than global methods [s:042][s:002]. The method breaks down if: (1) the PE condition on the extrapolated regressor fails, causing $\Gamma$ to lose its lower bound; (2) the kernel centers fail to track the state adequately, degrading local approximation quality; or (3) the system dynamics $f, g$ are unknown and not identified, since the extrapolation relies on model-based simulation [s:010][s:018].
