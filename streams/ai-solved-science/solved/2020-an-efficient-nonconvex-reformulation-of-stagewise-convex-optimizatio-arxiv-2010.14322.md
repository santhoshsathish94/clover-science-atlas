---
schema_version: '2.1'
id: ARXIV-2010.14322
kind: solved_problem
title: An efficient nonconvex reformulation of stagewise convex optimization problems
year: 2020
streams:
- ai-solved-science
solved_by: AI+Human
epistemic_status: proved
distillation_status: trusted
source_tier: A
license: arXiv-OA
source_sha256: ea6d6348d0ee5dbb85bf234e7df32c8badab99bb2c854d6323b1b870d2ebbce1
one_sentence_insight: Replacing interval inequality constraints with convex-combination
  parameters on [0,1] converts stagewise convex problems into box-constrained nonconvex
  problems solvable by fast projected gradient descent.
the_trick: Each constrained variable z_i is rewritten as z_i = (1−θ_i)·μ_i + θ_i·η_i,
  where θ_i ∈ [0,1] is a new free parameter; this turns hard inequality constraints
  into trivial box constraints whose projection is clipping. The composed objective
  ψ₀(s,θ) is smooth and its gradient is computed by a single backward recursion through
  the stages, enabling standard projected gradient descent with provable global convergence
  under a nondegeneracy condition.
counterfactual: Without the reformulation, first-order methods like PDHG require at
  least n−1 iterations even on the simplest stagewise chain, and second-order methods
  face dense factorizations that scale prohibitively with problem size, making large
  instances like neural network verification intractable.
enabling_conditions:
- Inductive feasibility (Assumption 4) guaranteeing μ_i ≤ η_i at every stage for all
  feasible upstream variables
- Smoothness of the component functions f, μ_i, and η_i so that backpropagation through
  the stagewise recursion yields exact gradients
- Nondegeneracy condition (or modified PGD variant) ensuring that stages with near-degenerate
  intervals do not create spurious local minimizers
problem_structure:
  objects: A stagewise convex optimization problem with variables (s, z) where s ∈
    S is a convex decision variable and z ∈ ℝⁿ is a vector of stage variables, each
    constrained by convex lower bounds μ_i(s, z_{1:i−1}) and concave upper bounds
    η_i(s, z_{1:i−1}).
  unknown: The optimal values of s and z that minimize the objective f(s, z) subject
    to all stagewise interval constraints.
  constraints: Each stage i must satisfy μ_i(s, z_{1:i−1}) ≤ z_i ≤ η_i(s, z_{1:i−1}),
    where μ_i is convex and η_i is concave in (s, z_{1:i−1}), and S is a convex set;
    inductive feasibility (μ_i ≤ η_i for all feasible upstream values) must hold.
  objective: Minimize f(s, z) over the feasible set defined by the stagewise convex
    constraints.
  regime: Finite-dimensional, large-n regime where the number of stages n can be very
    large (e.g., neural network verification with thousands of activation variables),
    and where dense second-order factorizations are infeasible.
  invariants: The global optimum value is preserved under the nonconvex reformulation
    (Theorem 1); all first-order stationary points of the reformulated problem are
    global minimizers under nondegeneracy (Theorem 2).
failed_attempts:
- approach: First-order methods (mirror prox, PDHG, subgradient methods)
  operator_class: prior_heuristic
  failure_class: asymptotic_or_regime_breakdown
  why_it_failed: These methods have cheap per-iteration cost but converge arbitrarily
    slowly on stagewise problems; a concrete hard instance (minimize −x_n subject
    to x₁ ∈ [0,1] and −1 ≤ x_i ≤ x_{i−1}) requires at least n−1 iterations for PDHG
    or mirror-prox to propagate information from x₁ to x_n, even though the optimal
    solution is trivially x = 1.
  span: s:005
- approach: Second-order methods (interior point, simplex)
  operator_class: prior_heuristic
  failure_class: quadratic_or_superlinear_scaling
  why_it_failed: These methods rely on factorizing a linear system at each iteration,
    which becomes prohibitively expensive when dense layers force dense factorizations—as
    occurs in neural network verification where the constraint matrix has dense blocks—making
    them intractable for large-scale instances.
  span: s:006
- approach: Prior nonconvex reformulations for semi-definite programs
  operator_class: prior_heuristic
  failure_class: expressiveness_bottleneck
  why_it_failed: Existing nonconvex reformulations targeted semi-definite programs
    and focused on memory reduction rather than convergence speed, and their landscapes
    contained saddle points rather than the spurious local minimizers that arise in
    stagewise convex problems, so they did not address the core difficulty.
  span: s:007
operator_interface:
  requires:
  - A stagewise problem where each variable is bounded by convex lower and concave
    upper functions of prior variables
  - Inductive feasibility — lower bound ≤ upper bound at every stage for all feasible
    prior variables
  - Smoothness of the outer objective and of the bounding functions (for gradient-based
    optimization)
  produces:
  - A smooth nonconvex objective over box-constrained variables whose global minimizers
    coincide with the original convex problem's global minimizers
  - A convergence guarantee for projected gradient descent under a nondegeneracy condition
    on stage interval widths
  - A modified PGD variant guaranteeing global convergence without nondegeneracy
  conflicts_with:
  - Inductive feasibility violated (lower bound exceeds upper bound at some stage
    for some feasible prior variables)
  - Exponentially large smoothness constant from chained degenerate stages, requiring
    the modified PGD variant
operator_card:
  operator_class: problem_reduction_or_unified_interface
  abstract_form: 'Replace a sequence of coupled inequality constraints (each bounding
    a variable between two functions of prior variables) with an equivalent unconstrained
    parameterization via convex-combination coefficients in [0,1], reducing the feasible
    set to a product of simple boxes while preserving all global optima.

    '
  before_state: 'A sequential optimization problem over variables z_1,…,z_n where
    each z_i is constrained by μ_i(z_{1:i-1}) ≤ z_i ≤ η_i(z_{1:i-1}), with μ_i convex
    and η_i concave, coupled to an outer convex set S on auxiliary variables s.

    '
  obstacle: 'The stagewise inequality constraints couple all variables through nested
    convex/concave bounding functions, making projection onto the feasible set non-trivial;
    first-order methods on the original formulation require Ω(n) iterations even on
    trivial instances due to sequential dependency, and second-order methods suffer
    dense factorizations at scale.

    '
  transformation: 'Substitute each constrained variable z_i = (1−θ_i)·μ_i + θ_i·η_i
    with θ_i ∈ [0,1], converting the inequality-constrained problem into a smooth
    nonconvex problem over (s, θ) with only box constraints θ_i ∈ [0,1]; the composed
    objective ψ(s,θ) = f(s, Forward(s,θ)) is differentiable by backward recursion
    through stages.

    '
  invariant_exploited: 'The convex-combination parameterization is a bijection between
    θ_i ∈ [0,1] and z_i ∈ [μ_i, η_i] whenever μ_i ≤ η_i, so the feasible set is exactly
    preserved; the sequential (stagewise) structure ensures the forward map is computable
    stage-by-stage and its gradient by a single backward pass.

    '
  cost_paid: 'The reformulated problem is nonconvex (introducing θ variables), and
    the smoothness constant L of the composed objective can grow exponentially in
    the number of stages (e.g., L = 4^n for chained degenerate stages), though under
    nondegeneracy PGD converges in a bounded number of iterations independent of n.

    '
  preconditions:
  - Each stage's lower bound function μ_i must be convex and upper bound function
    η_i must be concave in the prior variables
  - Inductive feasibility — μ_i(s, z_{1:i-1}) ≤ η_i(s, z_{1:i-1}) for all feasible
    (s, z_{1:i-1})
  - The outer objective f and bounding functions μ_i, η_i must be smooth (differentiable
    with computable gradients)
  failure_modes:
  - If inductive feasibility is violated (μ_i > η_i at some stage), the reformulation
    admits solutions infeasible for the original problem, breaking equivalence
  - At degenerate stages where η_i = μ_i, spurious local minimizers can appear in
    the nonconvex landscape, requiring a modified PGD variant to escape
  - Exponentially large smoothness constants from chained degenerate stages can slow
    standard PGD, though the modified variant removes the nondegeneracy requirement
sources:
- id: ARXIV-2010.14322
  title: An efficient nonconvex reformulation of stagewise convex optimization problems
  url: https://arxiv.org/abs/2010.14322
solves:
- P-an-efficient-nonconvex-reformulation-of-stagewise-convex
uses:
- convex-combination-constraint-elimination
- stagewise-backward-gradient-recursion
- projected-gradient-on-box-feasible-set
breaks_obstacle:
- stagewise-inequality-constraint-scaling
- dense-factorization-second-order-scaling
- slow-first-order-convergence-on-chained-constraints
depends_on: []
combines_with: []
provenance:
  domain_engineer:
    role: eng-02
    exec_on: eng-09
    box: BoxC
    port: '19009'
    tok_s: 53.31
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
    exec_on: eng-09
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
- **One-Sentence Insight:** A stagewise convex optimization problem with interval constraints $\mu_i \le z_i \le \eta_i$ can be reformulated as a nonconvex problem with only box constraints by replacing each $z_i$ with a convex-combination parameter $\theta_i \in [0,1]$, enabling fast projected gradient descent [s:018].
- **The Trick:** Substitute $z_i = (1-\theta_i)\mu_i(s, z_{1:i-1}) + \theta_i \eta_i(s, z_{1:i-1})$, which converts hard inequality constraints into simple box constraints on $\theta_i$, making projection trivial and gradients computable by backpropagation [s:018][s:020].
- **Counterfactual:** Without this reformulation, standard first-order methods require at least $n-1$ iterations on even the simplest stagewise problem, and second-order methods suffer dense factorizations on large-scale instances like neural network verification [s:005][s:006].

## 1. What Was the Problem?
Stagewise convex optimization problems have the structure $\min f(s,z)$ subject to $\mu_i(s, z_{1:i-1}) \le z_i \le \eta_i(s, z_{1:i-1})$ for each stage $i$, where $\mu_i$ are convex, $\eta_i$ are concave, and $S$ is a convex set [s:002]. These problems arise ubiquitously—in optimal control, finite-horizon Markov decision processes with adversarial costs, generalized isotonic regression, and neural network verification [s:003]. In neural network verification, $s$ represents the input image and $z$ the activation values, with a convex relaxation replacing exact activation constraints by interval bounds [s:003]. The challenge is that off-the-shelf solvers scale poorly because they do not exploit the stagewise structure, and the problem size $n$ (number of stages) can be very large [s:004].

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)
First-order methods (mirror prox, PDHG, subgradient methods) have cheap iterations but converge slowly on stagewise problems. A concrete hard instance—minimize $-x_n$ subject to $x_1 \in [0,1]$ and $-1 \le x_i \le x_{i-1}$—requires at least $n-1$ iterations for PDHG or mirror-prox to move $x_1$ away from zero, even though the optimal solution is $x = \mathbf{1}$ [s:005]. Second-order methods (interior point, simplex) rely on factorizing a linear system, which becomes prohibitively expensive when dense layers force dense factorizations, as occurs in neural network verification [s:006]. Prior nonconvex reformulations targeted semi-definite programs and focused on memory reduction rather than convergence speed, and their landscapes contained saddle points rather than the spurious local minimizers that arise here [s:007][s:008].

## 3. What Solution Worked
The authors reformulate the stagewise convex problem into a nonconvex problem over variables $(s, z, \theta) \in S \times \mathbb{R}^n \times [0,1]^n$, where each $z_i$ is expressed as a convex combination $z_i = (1-\theta_i)\mu_i + \theta_i\eta_i$ [s:018]. This replaces difficult inequality constraints with simple box constraints on $\theta_i$, so projected gradient descent (PGD) can be applied directly [s:018]. The composed objective $\psi_0(s,\theta)$ is smooth and its gradient is computable by backpropagation through the stagewise recursion [s:020][s:021]. The key theoretical results are: (1) the nonconvex reformulation preserves the global optimum of the original convex problem (Theorem 1) [s:024], (2) under a nondegeneracy condition, all first-order stationary points are global minimizers and PGD converges in a bounded number of iterations (Theorem 2) [s:037], and (3) a modified PGD variant handles degenerate cases without any nondegeneracy assumption [s:042].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)
1. **Reformulation:** Replace each inequality $\mu_i \le z_i \le \eta_i$ with the equality $z_i = (1-\theta_i)\mu_i + \theta_i\eta_i$ and box constraint $\theta_i \in [0,1]$, so the feasible set becomes a product of simple boxes [s:018].
2. **Equivalence guarantee:** Any feasible $(s,z)$ to the convex problem maps to a feasible $(s,z,\theta)$ with the same objective value, and vice versa when $\mu_i \le \eta_i$ (guaranteed by Assumption 4, the inductive feasibility condition) [s:024][s:016].
3. **Smoothness and gradients:** The composed function $\psi_0(s,\theta) = f(s, \text{Forward}(s,\theta))$ is smooth because it is a composition of smooth functions, and its gradient is computed by a backward recursion through stages $n, n-1, \dots, 1$ [s:020][s:021].
4. **Nondegeneracy and convergence:** Define $\mathcal{K}_\gamma(s,\theta)$ as the set of stages where $\eta_i - \mu_i \le \gamma$ and a certain gradient condition holds; if this set is empty, PGD progress $\delta_L$ upper-bounds the duality gap $\Delta$, yielding convergence in at most $1 + 2\Delta(s^1,\theta^1)/L + \mathfrak{m}(D_s\sqrt{2} + 2c\gamma^{-1})^2/\epsilon$ iterations [s:028][s:033][s:037].
5. **Handling degeneracy:** When $\eta_i = \mu_i$ at some stage, spurious local minimizers can appear; a modified PGD variant detects and escapes these, ensuring global convergence without nondegeneracy assumptions [s:027][s:042].
6. **Connection to attacks:** Freezing $\theta = \mathbf{0}$ in the algorithm yields a standard gradient-based adversarial attack on the neural network, linking the optimization to verification [s:041].

## 5. Concrete Walkthrough / Core Equation
Consider the single-stage example from the paper: $S = [-1,1]$, $f(s_1, z_1) = z_1$, $\eta_1(s_1) = 1 - s_1^2$, $\mu_1(s_1) = s_1^2 - 1$ [s:027]. The convex problem is $\min z_1$ subject to $s_1^2 - 1 \le z_1 \le 1 - s_1^2$, $s_1 \in [-1,1]$. The optimal solution is $s_1 = 0, z_1 = -1$ (minimizing $z_1$). [d:toy_check]

The nonconvex reformulation gives $z_1 = (1-\theta_1)(s_1^2 - 1) + \theta_1(1 - s_1^2) = (1 - 2\theta_1)(s_1^2 - 1)$, so $\psi_0(s_1, \theta_1) = (1-2\theta_1)(s_1^2 - 1)$ [s:027]. The gradient is $\partial\psi_0/\partial s_1 = (1-2\theta_1)(2s_1)$ and $\partial\psi_0/\partial\theta_1 = -(s_1^2 - 1) = 1 - s_1^2$ [d:toy_check]. At the global minimizer $s_1 = 0, \theta_1 = 0$: $\psi_0 = -1$, which equals $z_1 = \mu_1(0) = -1$, confirming equivalence [d:toy_check].

```python
# [d:toy_check]
import numpy as np

# Single-stage example: S=[-1,1], f=z1, eta1=1-s1^2, mu1=s1^2-1
# Reformulated: psi0(s1, theta1) = (1 - 2*theta1)*(s1^2 - 1)

def psi0(s1, theta1):
    return (1 - 2*theta1) * (s1**2 - 1)

def grad_s1(s1, theta1):
    return (1 - 2*theta1) * 2*s1

def grad_theta1(s1, theta1):
    return -(s1**2 - 1)  # = 1 - s1^2

# Global minimizer: s1=0, theta1=0 => psi0 = -1
s1_opt, theta1_opt = 0.0, 0.0
assert np.isclose(psi0(s1_opt, theta1_opt), -1.0), "Optimal value should be -1"
assert np.isclose(grad_s1(s1_opt, theta1_opt), 0.0), "Gradient w.r.t. s1 should be 0"
assert np.isclose(grad_theta1(s1_opt, theta1_opt), 1.0), "Gradient w.r.t. theta1 should be 1"

# Verify equivalence: z1 = (1-theta1)*mu1 + theta1*eta1
mu1 = s1_opt**2 - 1   # = -1
eta1 = 1 - s1_opt**2  # = 1
z1 = (1 - theta1_opt)*mu1 + theta1_opt*eta1
assert np.isclose(z1, -1.0), "z1 should equal -1 at optimum"

# Verify that at s1=0, theta1=0.5 we get a degenerate point (eta1-mu1=2, but z1=0 regardless)
# psi0(0, 0.5) = (1-1)*(0-1) = 0, which is NOT optimal
assert psi0(0.0, 0.5) == 0.0, "Degenerate midpoint gives suboptimal value"
```

## 6. Verification & Where It Breaks
The reformulation's equivalence to the original convex problem is guaranteed by Theorem 1, which requires $\mu_i \le \eta_i$ for all $i$—equivalently, Assumption 4 (inductive feasibility) [s:024][s:016]. If this assumption fails, the nonconvex reformulation can produce solutions that are infeasible for the original convex problem, as illustrated by the example where $S = [-1.5, 1.5]$ and at $s_1 = 1.2$ we get $\mu(s_1) > \eta(s_1)$ [s:025]. The convergence guarantee for PGD requires the nondegeneracy condition $\mathcal{K}_\gamma(s,\theta) = \emptyset$, which excludes stages where $\eta_i - \mu_i$ is very small and a gradient sign condition holds—these are precisely the stages that can create spurious local minimizers [s:028][s:033]. The smoothness constant $L$ of $\psi_0$ can be exponentially large (e.g., $L = 4^n$ for a chain where $\eta_i = \mu_i = 2z_{i-1}$), even when each component function is well-behaved [s:039]. The modified PGD variant that handles degeneracy removes the nondegeneracy assumption but is needed only when degenerate stages are encountered [s:042]. For neural network verification, the method achieves small duality gaps in few gradient steps, solving large-scale problems faster than off-the-shelf solvers [s:001].
