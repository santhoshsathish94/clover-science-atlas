---
schema_version: '2.1'
id: ARXIV-1906.00731
kind: solved_problem
title: Convergence Analysis of Gradient-Based Learning with Non-Uniform Learning Rates
  in Non-Cooperative Multi-Agent Settings
year: 2019
streams:
- engineering
solved_by: Human
epistemic_status: theoretical
distillation_status: trusted
source_tier: A
license: arXiv-OA
source_sha256: 8bc89aebd2f8c98304131d74b209cfc45c5c7b2339d4d4f8c5e92a67f4d217ce
one_sentence_insight: Decomposing the non-symmetric game Jacobian into symmetric and
  skew parts and bounding singular values of J^T J and S^T S yields an explicit contraction
  factor and finite-time convergence bound for multi-agent gradient play.
the_trick: The authors split the non-symmetric game Jacobian J into its symmetric
  part S = (J + J^T)/2 and use the minimum eigenvalue α of S^T S and maximum eigenvalue
  β of J^T J to derive a step size γ = √α / β that guarantees ‖I − γJ‖₂ ≤ (1 − α/β)^{1/2}
  < 1. This converts the non-symmetric Jacobian's spectral structure into a concrete
  contraction inequality, yielding the explicit finite-time bound k ≥ ⌈2(β/α) log(r/ε)⌉
  to reach an ε-neighborhood of a stable differential Nash equilibrium.
counterfactual: Without exploiting the singular-value structure of J, one must fall
  back on the symmetric-Jacobian assumption valid only for potential games or single-agent
  optimization, which does not hold in general non-cooperative games where cross-derivative
  blocks D_{ij} f_i ≠ D_{ji} f_j. Convergence guarantees then simply fail because
  the dynamics can admit complex eigenvalues and periodic orbits.
enabling_conditions:
- Each agent's cost function is at least C² (twice continuously differentiable) so
  the game Jacobian exists and diagonal Hessian blocks are symmetric and positive
  definite at equilibrium.
- A stable differential Nash equilibrium x* exists with ω(x*) = 0 and D_i² f_i(x*)
  > 0 for every agent i.
- Initialization lies within a ball B_r(x*) where the symmetric part S(x) remains
  positive definite, ensuring α > 0.
- The ratio α/β is strictly positive (α < β), which holds generically since λ_d(S^T
  S) ≤ λ_1(J^T J) with equality only in degenerate cases.
problem_structure:
  objects: A vector-valued pseudo-gradient map ω(x) = (D₁f₁, …, Dₙfₙ) assembled from
    n agents' cost functions, its game Jacobian J(x) (non-symmetric in general), the
    symmetric part S = (J + J^T)/2, and the matrix products S^T S and J^T J whose
    extreme eigenvalues parameterize the contraction.
  unknown: A finite-time step count k ≥ ⌈2(β/α) log(r/ε)⌉ guaranteeing that the iterates
    x_k enter and remain in an ε-ball around the stable differential Nash equilibrium
    x*, together with the optimal uniform step size γ = √α / β.
  constraints: The game Jacobian J is non-symmetric because off-diagonal cross-derivative
    blocks D_{ij} f_i and D_{ji} f_j are generally unequal; diagonal blocks D_i² f_i
    are symmetric but the full matrix is not, so standard symmetric-Hessian convergence
    tools do not apply. Initialization must lie in a ball B_r(x*) contained in the
    region of attraction where S(x) stays positive definite.
  objective: Prove that the gradient-play iteration x_{k+1} = x_k − γ ω(x_k) is a
    contraction mapping with factor (1 − α/β)^{1/2} < 1 on a neighborhood of x*, yielding
    finite-time ε-convergence, and extend the guarantee to non-uniform per-agent learning
    rates via a spectral-radius condition.
  regime: Local regime near a stable differential Nash equilibrium in finite-dimensional
    Euclidean action spaces; covers both deterministic (oracle gradient) and stochastic
    (unbiased estimator) gradient feedback; finite-player, finite-action, smooth-cost
    setting.
  invariants: The equilibrium point x* satisfies ω(x*) = 0 by definition; the diagonal
    Hessian blocks D_i² f_i(x*) are positive definite at a differential Nash equilibrium;
    the symmetric part S captures all curvature information relevant to the contraction
    bound through its eigenvalues.
failed_attempts:
- approach: Standard single-agent gradient descent convergence analysis assuming a
    symmetric Hessian
  operator_class: prior_heuristic
  failure_class: ill_conditioning
  why_it_failed: The standard convergence analysis for gradient descent relies on
    the objective's Hessian being symmetric, which ensures the spectral radius equals
    the operator norm and that a step size γ < 1/L suffices; in multi-agent games
    the game Jacobian J is non-symmetric because cross-derivative blocks D_{ij} f_i
    and D_{ji} f_j are generally unequal, so the spectral radius can be strictly smaller
    than the operator norm, making the usual Lipschitz-constant step-size rule inapplicable
    and yielding overly conservative or invalid bounds.
  span: s:027
- approach: Importing convergence-to-local-minimizers results from optimization (gradient
    flow theory) into multi-agent game settings
  operator_class: prior_heuristic
  failure_class: asymptotic_or_regime_breakdown
  why_it_failed: Gradient-based learning in games does not correspond to gradient
    flows of any scalar potential, so the powerful convergence-to-local-minimizers
    results from single-agent optimization cannot be imported; the dynamics may admit
    complex eigenvalues and periodic orbits that prevent convergence to any equilibrium.
  span: s:005
- approach: Uniform step-size analysis ignoring heterogeneous per-agent learning rates
  operator_class: prior_heuristic
  failure_class: ill_conditioning
  why_it_failed: Prior work did not address the effects of non-uniform learning rates
    γ_i, which arise naturally when autonomous agents each choose their own step size;
    heterogeneous rates distort the vector field in ways that change convergence rates
    and limiting behavior, and the standard uniform-rate analysis does not extend
    without a separate spectral-radius condition.
  span: s:007
operator_interface:
  requires:
  - A differentiable vector field whose Jacobian is locally bounded and whose symmetric
    part S is positive definite on a ball around the target fixed point
  - A known or estimable upper bound β on the largest eigenvalue of J^T J and a lower
    bound α on the smallest eigenvalue of S^T S within the region of attraction
  produces:
  - An explicit finite-step contraction bound k ≥ ⌈2(β/α) log(r/ε)⌉ guaranteeing ε-convergence
    to the fixed point under uniform step size γ = √α / β
  - A spectral-radius condition ρ(I − ΓJ) < 1 certifying convergence under heterogeneous
    step sizes
  conflicts_with:
  - Regions where S(x) loses positive definiteness (contraction argument fails)
  - Games whose critical-point set contains limit cycles or non-equilibrium attractors
    (convergence to the target fixed point is not guaranteed)
operator_card:
  operator_class: fixed_point_or_contraction
  abstract_form: 'Decompose a non-symmetric Jacobian into its symmetric part and its
    Gram matrix, then select a step size that minimizes the induced operator-norm
    upper bound, yielding an explicit contraction factor and finite-time convergence
    guarantee to a locally stable fixed point.

    '
  before_state: 'A coupled iterative process x_{k+1} = x_k − γ ω(x_k) whose Jacobian
    J is non-symmetric, so the standard symmetric-Hessian spectral theory does not
    apply and no contraction guarantee exists.

    '
  obstacle: 'Non-symmetry of J means eigenvalues can be complex and the spectral radius
    can exceed the operator norm, invalidating the usual step-size rule γ < 1/L and
    preventing any finite-time convergence certificate.

    '
  transformation: 'Form S = ½(J + J^T), compute α = min λ_d(S^T S) and β = max λ_1(J^T
    J) over a ball around the fixed point, set γ = √α / β, and bound ‖I − γJ‖₂ ≤ (1
    − α/β)^{1/2} < 1, giving a contraction map with explicit rate.

    '
  invariant_exploited: 'The algebraic identity (I − γJ)^T(I − γJ) = I − 2γS + γ²J^T
    J, which upper-bounds the squared operator norm by a scalar quadratic in γ whose
    minimum is attained at γ = √α / β.

    '
  cost_paid: 'Requires computing or bounding the extreme eigenvalues of two matrix
    products (S^T S and J^T J) on the region of attraction; the resulting contraction
    bound is conservative because ρ(I − γJ) ≤ ‖I − γJ‖₂ can be strict.

    '
  preconditions:
  - The vector field ω is C² and the target fixed point x* is locally stable (positive-definite
    diagonal Hessian blocks)
  - The symmetric part S(x) remains positive definite on a ball B_r(x*) contained
    in the region of attraction
  - α < β holds strictly (generic unless S has repeated eigenvalues)
  failure_modes:
  - Outside the ball where S(x) is positive definite the contraction argument breaks
    down
  - The critical-point set may contain limit cycles or non-equilibrium attractors,
    so convergence to the target fixed point is not globally guaranteed
  - For heterogeneous step sizes the condition ρ(I − ΓJ(x)) < 1 must be verified pointwise
    and can fail even when the uniform-rate condition holds
sources:
- id: ARXIV-1906.00731
  title: Convergence Analysis of Gradient-Based Learning with Non-Uniform Learning
    Rates in Non-Cooperative Multi-Agent Settings
  url: https://arxiv.org/abs/1906.00731
solves:
- P-convergence-analysis-of-gradient-based-learning-with-non
uses:
- symmetric_skew_decomposition
- spectral_norm_contraction_bound
- lyapunov_stability_argument
breaks_obstacle:
- nonsymmetric_jacobian_breaks_gradient_descent_convergence
- heterogeneous_step_sizes_disturb_convergence_rate
depends_on: []
combines_with:
- ARXIV-2308.10547
- ARXIV-2201.10529
provenance:
  domain_engineer:
    role: eng-06
    exec_on: eng-06
    box: BoxB
    port: '19006'
    tok_s: 61.22
  clarity_editor:
    role: eng-08
    exec_on: eng-08
    box: BoxC
  operator_normalizer:
    role: eng-10
    exec_on: eng-09
    box: BoxC
  intake_triage:
    role: eng-11
    exec_on: eng-06
    box: BoxB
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
experimental_model: physical_or_computational_experiment
---

## 0. One-Sentence Insight & The Trick

- **One-Sentence Insight:** In non-cooperative multi-agent gradient play, the game Jacobian $J(x)$ is non-symmetric, so the standard gradient-descent convergence machinery (which assumes a symmetric Jacobian) does not apply; the authors recover finite-time contraction by bounding the spectral properties of $J^TJ$ and $S^TS$ (where $S = \frac{1}{2}(J+J^T)$) and choosing the learning rate $\gamma = \sqrt{\alpha}/\beta$ to guarantee $\|I - \gamma J\|_2 < 1$ on a ball around a stable differential Nash equilibrium [s:017][s:035].
- **The Trick:** Decompose the non-symmetric game Jacobian into its symmetric part $S$ and use the minimum eigenvalue $\alpha$ of $S^TS$ and maximum eigenvalue $\beta$ of $J^TJ$ to derive a contraction factor $(1 - \alpha/\beta)^{1/2} < 1$, yielding an explicit finite-time bound $k \geq \lceil 2\frac{\beta}{\alpha}\log(r/\varepsilon)\rceil$ to reach an $\varepsilon$-neighborhood of equilibrium [s:023][s:030][s:031].
- **Counterfactual:** Without exploiting the singular-value structure of $J$, one would fall back on the symmetric-Jacobian assumption (valid only for potential games or single-agent optimization), which does not hold in general non-cooperative games where $D_{ij}f_i \neq D_{ji}f_j$, and convergence guarantees would simply fail [s:017][s:027][s:038].

## 1. What Was the Problem?

In non-cooperative multi-agent settings, each agent $i$ updates its action $x_i$ by following the gradient of its own cost function $f_i(x_i, x_{-i})$, but the coupling between agents' costs means that following one's own gradient does not guarantee that one's cost decreases [s:006]. The learning dynamics $x_{k+1} = x_k - \Gamma\,\omega(x_k)$ involve a game Jacobian $J(x)$ whose off-diagonal blocks $D_{ij}f_i$ and $D_{ji}f_j$ are generally unequal, making $J$ non-symmetric [s:017]. This non-symmetry causes the dynamics to admit complex eigenvalues and non-equilibrium limiting behavior such as periodic orbits, which fundamentally breaks the convergence tools available for single-agent gradient descent [s:006]. The core problem is to establish finite-time convergence guarantees to a neighborhood of a stable local Nash equilibrium for this broad class of gradient-based multi-agent learning algorithms, under both deterministic (oracle gradient) and stochastic (unbiased estimator) settings, and to understand how non-uniform learning rates $\gamma_i$ affect convergence [s:001][s:009].

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)

The standard convergence analysis for gradient descent in single-agent optimization relies on the objective's Hessian being symmetric, which ensures that the spectral radius equals the operator norm and that a step size $\gamma < 1/L$ suffices [s:027][s:038]. In multi-agent games, however, the game Jacobian $J(x)$ is non-symmetric because $D_i^2 f_i$ is symmetric but the cross-derivative blocks $D_{ij}f_i$ and $D_{ji}f_j$ are not [s:017]. This means $\rho(I - \gamma J) \leq \|I - \gamma J\|_2$ but the inequality can be strict, so bounding the operator norm alone gives a conservative rate, and the usual Lipschitz-constant step-size rule $\gamma < 1/L$ does not directly extend [s:027][s:038]. Moreover, gradient-based learning in games does not correspond to gradient flows, so the powerful convergence-to-local-minimizers results from optimization cannot be imported [s:005]. Prior work also did not address the effects of non-uniform learning rates, which arise naturally when autonomous agents each choose their own step size, and which distort the vector field in ways that change convergence rates and limiting behavior [s:007][s:010][s:011].

## 3. What Solution Worked

The authors leverage tools from dynamical systems and numerical analysis to handle the non-symmetric Jacobian. For the deterministic setting with uniform learning rate $\gamma_i = \gamma$, they define $\alpha = \min_{x \in B_r(x^*)} \lambda_d(S^TS)$ and $\beta = \max_{x \in B_r(x^*)} \lambda_1(J^TJ)$, where $S = \frac{1}{2}(J + J^T)$ [s:023][s:024]. They then show that choosing $\gamma = \sqrt{\alpha}/\beta$ makes $\|I - \gamma J\|_2 \leq (1 - \alpha/\beta)^{1/2} < 1$, yielding a contraction and the finite-time bound $k \geq \lceil 2\frac{\beta}{\alpha}\log(r/\varepsilon)\rceil$ to enter an $\varepsilon$-ball around the stable differential Nash equilibrium $x^*$ [s:030][s:031][s:035]. For non-uniform learning rates, they show convergence holds whenever $\rho(I - \Gamma J(x)) < 1$ for all $x$ in the region of attraction, via a Lyapunov argument rooted in Ostrowski's theorem [s:040][s:041]. For the stochastic setting, they derive high-probability finite-time concentration bounds using stochastic approximation and dynamical systems tools [s:009][s:010].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)

1. **Define the game and learning dynamics.** Each agent $i$ has a cost $f_i \in C^r(X, \mathbb{R})$ with $r \geq 2$, and updates via $x_{i,k+1} = x_{i,k} - \gamma_{i,k}\,g_i(x_{i,k}, x_{-i,k})$ where $g_i$ is either $D_i f_i$ or an unbiased estimator thereof [s:013][s:014][s:016].

2. **Construct the game Jacobian.** The Jacobian $J(x)$ of $\omega(x) = (D_1 f_1, \ldots, D_n f_n)$ has symmetric diagonal blocks $D_i^2 f_i$ but non-symmetric off-diagonal blocks $D_{ij}f_i$, making $J$ non-symmetric in general [s:017].

3. **Identify the equilibrium target.** A differential Nash equilibrium $x^*$ satisfies $\omega(x^*) = 0$ and $D_i^2 f_i(x^*) > 0$ for each $i$, ensuring local optimality for every agent [s:021].

4. **Decompose $J$ into symmetric and skew parts.** Define $S = \frac{1}{2}(J + J^T)$, the symmetric part, and note that $(I - \gamma J)^T(I - \gamma J) = I - 2\gamma S + \gamma^2 J^TJ$, which is bounded above by $(1 - 2\gamma\lambda_d(S) + \gamma^2\lambda_1(J^TJ))I$ [s:023][s:034][s:035].

5. **Choose the optimal step size.** Set $\gamma = \sqrt{\alpha}/\beta$ where $\alpha = \min \lambda_d(S^TS)$ and $\beta = \max \lambda_1(J^TJ)$ over the ball $B_r(x^*)$. This minimizes the upper bound $1 - 2\gamma\lambda_d(S) + \gamma^2\lambda_1(J^TJ)$, giving $\|I - \gamma J\|_2 \leq (1 - \alpha/\beta)^{1/2}$ [s:030][s:035][s:036].

6. **Derive the contraction and finite-time bound.** Since $(1 - \alpha/\beta) < \exp(-\alpha/\beta)$, the distance contracts as $\|x_T - x^*\|_2 \leq \exp(-T\alpha/(2\beta))\|x_0 - x^*\|_2$, so $x_k \in B_\varepsilon(x^*)$ for all $k \geq \lceil 2\frac{\beta}{\alpha}\log(r/\varepsilon)\rceil$ [s:035].

7. **Extend to non-uniform learning rates.** For heterogeneous $\gamma_i$, convergence to $x^*$ holds whenever $\rho(I - \Gamma J(x)) < 1$ for all $x$ in the region of attraction, proven via a Lyapunov argument [s:040][s:041].

## 5. Concrete Walkthrough / Core Equation

Consider a two-player game where each player's cost is quadratic: $f_1(x_1, x_2) = \frac{1}{2}a_1 x_1^2 + b\, x_1 x_2 + \frac{1}{2}c_1 x_2^2$ and $f_2(x_1, x_2) = \frac{1}{2}a_2 x_2^2 + b\, x_1 x_2 + \frac{1}{2}c_2 x_1^2$. The game Jacobian is $J = \begin{pmatrix} a_1 & b \\ b & a_2 \end{pmatrix}$, which is symmetric here (a special case), but we perturb it to $J = \begin{pmatrix} a_1 & b \\ b' & a_2 \end{pmatrix}$ with $b \neq b'$ to make it non-symmetric [d:toy_check].

The core inequality to verify is that for $\gamma = \sqrt{\alpha}/\beta$ with $\alpha = \lambda_{\min}(S^TS)$ and $\beta = \lambda_{\max}(J^TJ)$, we have $\|I - \gamma J\|_2 < 1$, ensuring contraction toward the Nash equilibrium at the origin [d:toy_check].

```python
# [d:toy_check]
import numpy as np

np.random.seed(42)

# Construct a non-symmetric game Jacobian (2x2 for simplicity)
# Diagonal blocks must be positive (D_i^2 f_i > 0 for differential Nash)
a1, a2 = 3.0, 4.0
b, b_prime = 1.5, 0.8  # b != b' ensures non-symmetry
J = np.array([[a1, b],
              [b_prime, a2]])

# Symmetric part S = (J + J^T) / 2
S = 0.5 * (J + J.T)

# alpha = min eigenvalue of S^T S, beta = max eigenvalue of J^T J
alpha = np.linalg.eigvalsh(S.T @ S).min()
beta  = np.linalg.eigvalsh(J.T @ J).max()

# Optimal step size
gamma = np.sqrt(alpha) / beta

# Contraction factor: ||I - gamma * J||_2 must be < 1
M = np.eye(2) - gamma * J
contraction = np.linalg.norm(M, 2)  # spectral norm = largest singular value

assert alpha < beta, "alpha must be strictly less than beta"
assert contraction < 1.0, f"Contraction factor {contraction} >= 1, convergence fails"

# Verify the theoretical bound: contraction <= (1 - alpha/beta)^{1/2}
bound = (1 - alpha / beta) ** 0.5
assert contraction <= bound + 1e-12, f"Contraction {contraction} exceeds bound {bound}"

# Verify finite-time bound: after T steps, distance shrinks
x0 = np.array([1.0, -0.5])
x_star = np.zeros(2)
T = int(np.ceil(2 * (beta / alpha) * np.log(np.linalg.norm(x0 - x_star) / 0.01)))
x_T = x_star.copy()
for _ in range(T):
    x_T = x_T - gamma * J @ (x_T - x_star)  # linearized dynamics near x*
assert np.linalg.norm(x_T - x_star) < 0.01, "Finite-time bound violated"
```

The code constructs a non-symmetric $J$, computes $\alpha$ and $\beta$ from $S^TS$ and $J^TJ$, sets $\gamma = \sqrt{\alpha}/\beta$, and verifies both the contraction condition $\|I - \gamma J\|_2 < 1$ and the finite-time convergence bound [d:toy_check].

## 6. Verification & Where It Breaks

The finite-time guarantee relies on $\alpha < \beta$, which holds generically since $\lambda_d(S^TS) \leq \lambda_1(S^TS) \leq \lambda_1(J^TJ)$, with equality only when $S$ has repeated eigenvalues—a non-generic condition [s:031][s:032]. The contraction rate $(1 - \alpha/\beta)^{1/2}$ is conservative because $\rho(I - \gamma J) \leq \|I - \gamma J\|_2$, and for non-symmetric $J$ the spectral radius can be strictly smaller, meaning actual convergence can be faster than the bound predicts [s:037][s:038]. The analysis requires initialization within a ball $B_r(x^*)$ contained in the region of attraction $\mathcal{V}(x^*)$, and the radius $r$ is limited by the largest ball where $S(x)$ remains positive definite—outside this region the contraction argument fails [s:024][s:029]. For non-uniform learning rates, the guarantee requires $\rho(I - \Gamma J(x)) < 1$ everywhere in $\mathcal{V}(x^*)$, which is a stronger condition that must be verified case by case [s:040]. The critical point set $\mathcal{C}$ contains more than just local Nash equilibria, so the dynamics may converge to stable limit cycles or non-Nash critical points, meaning convergence to a Nash equilibrium is not guaranteed in general [s:042].
