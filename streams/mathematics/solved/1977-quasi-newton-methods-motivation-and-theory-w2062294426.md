---
schema_version: '2.1'
id: W2062294426
kind: solved_problem
title: Quasi-Newton Methods, Motivation and Theory
year: 1977
streams:
- mathematics
solved_by: Human
epistemic_status: proved
distillation_status: trusted
source_tier: A
license: cc-by
source_sha256: 34fe75ab9e8991c5d08313a4a8cfcaf9a41aa44ff808078d61eba50098ca5a6c
one_sentence_insight: Quasi-Newton methods replace the exact Jacobian in Newton's method with a cheaply
  updated approximation that matches the true derivative only along the step directions actually taken,
  guaranteeing superlinear convergence without ever computing second derivatives.
the_trick: Broyden's key insight is that if a matrix B already satisfies Bs = y (the secant condition),
  there is no justification for B to differ from the true Jacobian on the orthogonal complement of s,
  so the update B_+ = B + (y - Bs)s^T / (s,s) is the unique minimal-change correction that preserves the
  secant condition. This rank-one update costs only O(n^2) arithmetic per iteration instead of O(n^3),
  and the minimal-change principle ensures errors do not compound arbitrarily.
counterfactual: Without the secant-condition-plus-minimal-change principle, one would have to either pay
  O(n^3) per iteration for exact Jacobians or accept only linear convergence from fixed-Jacobian strategies,
  losing the superlinear rate that makes Newton-type methods practical for large-scale problems.
enabling_conditions:
- The mean-value theorem guarantees an average Jacobian exists along each step segment, so the secant
  condition B_+ s = y is always consistent with some true derivative.
- The initial approximation B_0 must be sufficiently close to the true Jacobian F'(x*) for local convergence
  (Theorem 5.1).
- The step directions must asymptotically align with the Newton direction for superlinear convergence
  (Theorem 3.1).
- For minimization, the line search must satisfy both an Armijo-type sufficient-decrease condition and
  a curvature condition to prevent unreasonably small step lengths.
problem_structure:
  objects: A nonlinear map F from R^n to R^n (or a scalar objective f from R^n to R), its Jacobian F'(x)
    or Hessian, and a sequence of approximate Jacobians B_k maintained iteratively.
  unknown: The root x* satisfying F(x*) = 0 (or the minimizer of f), together with a superlinearly convergent
    sequence of iterates approaching it.
  constraints: Each iterate must use only n scalar function evaluations and O(n^2) arithmetic; the approximate
    Jacobian B_k must remain nonsingular; the secant condition B_+ s = y must hold at every step.
  objective: Prove superlinear convergence of the iterate sequence, i.e., that the residual phi_k = ||B_k
    s_k - F'(x*) s_k|| / ||s_k|| tends to zero, which by Theorem 3.1 is equivalent to superlinear convergence.
  regime: Local regime where the initial guess is close enough to the solution that F is well-approximated
    by its linearization; finite-dimensional R^n with n potentially large.
  invariants: The secant condition B_+ s = y is preserved exactly at each update; the correction B_+ -
    B is always rank-one; the inverse update formula maintains H_{k+1} = H_k + (s - H_k y)(s - H_k y)^T
    / (s^T H_k y) with O(n^2) cost.
failed_attempts:
- approach: Exact Newton's method (full Jacobian and factorization at every iteration)
  operator_class: prior_heuristic
  failure_class: quadratic_or_superlinear_scaling
  why_it_failed: Each Newton step requires computing n^2 + n scalar function evaluations and O(n^3) arithmetic
    operations to factor and solve the linear system, making it prohibitive when n is large or F is expensive
    to evaluate.
  span: s:004
- approach: Finite-difference Newton's method (numerically approximated Jacobian)
  operator_class: prior_heuristic
  failure_class: quadratic_or_superlinear_scaling
  why_it_failed: Although it avoids analytic derivatives, it still requires n^2 scalar evaluations to
    build the Jacobian by finite differences and the same O(n^3) linear solve, so the dominant cost remains
    unchanged.
  span: s:006
- approach: Modified Newton with fixed Jacobian held over multiple iterations
  operator_class: prior_heuristic
  failure_class: asymptotic_or_regime_breakdown
  why_it_failed: Holding the Jacobian fixed for several iterations reduces per-step cost but degrades
    the convergence rate, and there is no principled way to decide how long to hold it fixed before updating.
  span: s:006
operator_interface:
  requires:
  - '{''A differentiable map F'': ''R^n -> R^n whose Jacobian is expensive to evaluate or factor''}'
  - An initial approximation B_0 sufficiently close to the true Jacobian at the solution (||B_0 - F'(x*)||
    < delta)
  - Consecutive iterates yielding step s_k and function-difference y_k = F(x_{k+1}) - F(x_k) with (s_k,
    s_k) > 0
  produces:
  - A sequence of rank-one Jacobian approximations B_k satisfying the secant condition B_k s_k = y_k at
    each step
  - Superlinear convergence of the iterate sequence to the solution, provided the residual phi_k -> 0
  - O(n^2) arithmetic per iteration instead of O(n^3), with n function evaluations per step
  conflicts_with:
  - When (s_k, H_k y_k) = 0 the updated matrix becomes singular and the method breaks down
  - When the initial approximation is far from the true Jacobian, global convergence is not guaranteed
  - When errors in B_k are never corrected (non-self-correcting), the residual phi_k may fail to tend
    to zero
operator_card:
  operator_class: unclassified_novel
  proposed_operator_class: secant_condition_minimal_rank_one_update
  abstract_form: 'Replace an expensive-to-compute linear operator with a sequence of rank-one corrections,
    each uniquely determined by enforcing agreement with the true operator along the single direction
    actually traversed while minimizing the Frobenius-norm change from the previous approximation.

    '
  before_state: 'A linear operator B_k approximating the true derivative of a map F at the current iterate,
    with no constraint tying B_k to observed function differences along actual step directions.

    '
  obstacle: 'Computing and factoring the exact Jacobian costs O(n^3) per iteration plus O(n^2) function
    evaluations, making Newton-type methods infeasible for large n; holding the Jacobian fixed degrades
    convergence to linear with no principled update rule.

    '
  transformation: 'At each step, given s_k = x_{k+1} - x_k and y_k = F(x_{k+1}) - F(x_k), apply the unique
    Frobenius-norm-minimal rank-one correction B_{k+1} = B_k + (y_k - B_k s_k) s_k^T / (s_k, s_k) that
    satisfies the secant condition B_{k+1} s_k = y_k, reducing per-step cost to O(n^2).

    '
  invariant_exploited: 'The mean-value theorem guarantees y_k = A s_k for some average Jacobian A on the
    segment [x_k, x_{k+1}], so enforcing B s = y forces agreement with the true derivative in exactly
    the direction taken; among all matrices satisfying this single linear constraint, the Frobenius-norm-minimal
    solution is unique and rank-one, preserving maximal information from all prior steps.

    '
  cost_paid: 'Convergence degrades from quadratic (Newton) to superlinear; the approximation is never
    self-correcting—errors in B_k accumulate because each update depends on all predecessors; a damping
    parameter is needed to avoid singularity when (s_k, H_k y_k) = 0.

    '
  preconditions:
  - The map F is differentiable in a neighborhood of the solution x*
  - The initial approximation B_0 satisfies ||B_0 - F'(x*)|| < delta for some threshold delta ensuring
    local convergence
  - Step directions s_k are nonzero and asymptotically align with the Newton direction (phi_k -> 0)
  - For the minimization variant, the line search satisfies both a sufficient-decrease condition and a
    curvature condition
  failure_modes:
  - Non-self-correcting error accumulation—individual entries of B_k can remain permanently wrong because
    each update depends on all prior corrections
  - Singularity of B_{k+1} when (s_k, H_k y_k) = 0, requiring explicit damping or safeguarding
  - Degradation to linear convergence when the curvature condition is violated in the line search, causing
    step lengths to become unreasonably small
  - No global convergence guarantee when the initial guess is far from the solution and the Jacobian approximation
    is poor
sources:
- id: W2062294426
  title: Quasi-Newton Methods, Motivation and Theory
  url: https://doi.org/10.1137/1019005
solves:
- P-quasi-newton-methods-motivation-and-theory
uses:
- newton-iteration
breaks_obstacle:
- jacobian-computation-and-factorization-cost
depends_on: []
combines_with: []
provenance:
  memory_snapshot_sha: 6ad6e44aaa52
  domain_engineer:
    role: eng-00
    exec_on: eng-12
    box: BoxD
    port: '19012'
    tok_s: 59.62
  clarity_editor:
    role: eng-08
    exec_on: eng-01
    box: BoxA
  operator_normalizer:
    role: eng-10
    exec_on: eng-01
    box: BoxA
  intake_triage:
    role: eng-11
    exec_on: eng-12
    box: BoxD
  faithfulness_auditor:
    role: eng-18
    exec_on: eng-18
    box: BoxE
    score: 4
  blind_critic:
    role: eng-16
    exec_on: eng-16
    box: BoxE
    score: 5
---

## 0. One-Sentence Insight & The Trick

- **One-Sentence Insight:** Quasi-Newton methods replace the exact Jacobian (or Hessian) in Newton's method with a cheaply updated approximation that matches the true derivative only along the step directions actually taken, which is sufficient to guarantee superlinear convergence without ever computing second derivatives. [s:007]
- **The Trick:** Broyden's key insight is that if a matrix $B$ already satisfies $Bs = y$ (the quasi-Newton equation), there is no justification for $B$ to differ from the true Jacobian on the orthogonal complement of $s$—so the update $B_+ = B + \frac{(y - Bs)s^T}{(s,s)}$ is the unique minimal-change correction that preserves the secant condition. [s:010]
- **Counterfactual:** Without this secant-condition-plus-minimal-change principle, one would have to either pay $O(n^3)$ per iteration for exact Jacobians or accept only linear convergence from fixed-Jacobian strategies, losing the superlinear rate that makes Newton-type methods practical. [s:006]

## 1. What Was the Problem?

Nonlinear systems $F(x) = 0$ in $\mathbb{R}^n$ are generally solved by iteration, and Newton's method is the best-known approach but carries two major costs: it requires $n^2 + n$ scalar function evaluations per step and $O(n^3)$ arithmetic operations to solve the linear system at each iteration. [s:004] [s:009] For large-scale problems these costs are prohibitive—computing and factoring the Jacobian dominates the work. [s:006] Davidon (1959) and Broyden (1965) independently introduced iterative methods that avoided these costs while still mimicking Newton's fast convergence, sparking a large body of research in the late 1960s and early 1970s. [s:002] The central question was: can one construct a sequence of approximate Jacobians $B_k$ that converges superlinearly to the solution without ever forming $F'(x_k)$ explicitly? [s:009]

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)

Newton's method converges quadratically under a Lipschitz condition on $F'$, but each step demands the full Jacobian matrix and its factorization—$O(n^3)$ operations plus $n^2+n$ function evaluations. [s:004] [s:009] Finite-difference Newton's method avoids analytic derivatives but still requires $n^2$ scalar evaluations and the same $O(n^3)$ linear solve. [s:006] Holding the Jacobian fixed for several iterations reduces cost but degrades the convergence rate, and there is no principled way to decide how long to hold it fixed. [s:006] The fundamental bottleneck was that all these variants still required solving a full $n \times n$ linear system at every iteration, making them impractical when $n$ is large or when $F$ is expensive to evaluate. [s:006] [s:009]

## 3. What Solution Worked

Broyden's method (1965) approximates the Jacobian by a rank-one update that satisfies the secant equation $B_+ s = y$ while changing as little as possible from the previous approximation—specifically, it is the unique Frobenius-norm-minimal correction. [s:010] [s:009] This reduces each iteration to $n$ function evaluations and $O(n^2)$ arithmetic, an order-of-magnitude saving over Newton's method. [s:009] The price is a reduction from quadratic to superlinear convergence, but Theorem 3.1 shows superlinear convergence holds whenever the step directions asymptotically align with the Newton direction. [s:007] [s:009] For unconstrained minimization, four specific updates—Broyden's, Powell's symmetric Broyden, Davidon-Fletcher-Powell, and Broyden-Fletcher-Goldfarb-Shanno—are globally and superlinearly convergent for linear problems and locally superlinearly convergent for nonlinear problems. [s:003]

## 4. How & Why It Worked (Step-by-Step, Zero Noise)

1. **Define the secant condition.** Given consecutive iterates $x_k, x_{k+1}$, set $s_k = x_{k+1} - x_k$ and $y_k = F(x_{k+1}) - F(x_k)$. The mean-value theorem guarantees $y_k = A s_k$ for some average Jacobian $A$ on the segment, so requiring $B_{k+1} s_k = y_k$ forces the approximation to match the true derivative in the direction actually taken. [s:010] [s:012]
2. **Impose minimal change.** Among all matrices satisfying $Bs = y$, Broyden selects the one closest to $B_k$ in Frobenius norm, yielding the rank-one update $B_{k+1} = B_k + \frac{(y_k - B_k s_k)s_k^T}{(s_k, s_k)}$. [s:010]
3. **Maintain nonsingularity.** Lemma 4.2 guarantees $B_{k+1}$ is nonsingular provided $(s_k, H_k y_k) \neq 0$, where $H_k = B_k^{-1}$, and gives an explicit inverse update formula requiring only $O(n^2)$ work. [s:011]
4. **Prove superlinear convergence.** Theorem 5.2 shows that if $\|B_0 - F'(x^*)\| < \delta$ for small enough $\delta$, then the iterates converge linearly and the residual $\varphi_k = \|B_k - F'(x^*)\|s_k\| / \|s_k\|$ tends to zero, which by Theorem 3.1 is exactly the condition for superlinear convergence. [s:014] [s:015]
5. **Extend to minimization.** For unconstrained optimization, the same secant logic applied to $\nabla f$ yields symmetric positive-definite updates (DFP, BFGS) that replace the Hessian, with line searches satisfying Wolfe conditions (6.7)–(6.8) ensuring global convergence and superlinear rate. [s:021] [s:022]

## 5. Concrete Walkthrough / Core Equation

Let us verify Broyden's rank-one update formula on a tiny $2 \times 2$ example. [d:toy_check] Suppose $B = \begin{pmatrix} 1 & 0 \\ 0 & 1 \end{pmatrix}$, $s = (1, 2)^T$, $y = (3, 1)^T$. The secant condition requires $B_+ s = y$. Broyden's update gives $B_+ = B + \frac{(y - Bs)s^T}{(s,s)}$. We compute $Bs = (1,2)^T$, so $y - Bs = (2,-1)^T$, $(s,s) = 5$, and the update matrix is $\frac{1}{5}(2,-1)^T(1,2)$. Adding to $I$ yields $B_+$. We then check that $B_+ s = y$ exactly.

```python
# [d:toy_check]
import numpy as np

B = np.eye(2)
s = np.array([1.0, 2.0])
y = np.array([3.0, 1.0])

# Broyden rank-one update: B_new = B + (y - Bs) s^T / (s, s)
Bs = B @ s
r = y - Bs
ss = s @ s
B_new = B + np.outer(r, s) / ss

# Verify secant condition: B_new @ s == y
assert np.allclose(B_new @ s, y), "Secant condition failed"

# Verify minimal Frobenius change: B_new - B is rank-one
diff = B_new - B
assert np.linalg.matrix_rank(diff) == 1, "Update is not rank-one"

# Verify explicit formula matches outer product
expected = B + np.outer(np.array([2.0, -1.0]), s) / 5.0
assert np.allclose(B_new, expected), "Formula mismatch"
```

The assertion confirms that Broyden's update satisfies the secant equation exactly and produces a rank-one correction to $B$, matching the algebraic identity in equation (4.3) of the paper. [s:010] [d:toy_check]

## 6. Verification & Where It Breaks

The theoretical guarantees rest on two pillars: local convergence (Theorem 5.1) requires $\|B_0 - F'(x^*)\|$ to be sufficiently small, and superlinear convergence (Theorem 5.2) requires the residual $\varphi_k \to 0$. [s:014] [s:015] However, Example 5.3 demonstrates a critical failure mode: Broyden's method is **not self-correcting**—the $(1,1)$ element of $B_k$ can remain permanently wrong because each $B_k$ depends on all previous updates, so errors accumulate and never get washed out. [s:015] For unconstrained minimization, the four recommended updates (Broyden symmetric, Powell symmetric, DFP, BFGS) are superlinearly convergent only when the line search satisfies both the Armijo-type condition (6.7) with $\alpha \in (0, 1/2)$ and the curvature condition (6.8) with $\beta \in (\alpha, 1)$; without the curvature condition, the step lengths $\lambda_k$ can be unreasonably small and convergence degrades. [s:020] [s:021] The method also breaks down if $(s_k, H_k y_k) = 0$, making $B_{k+1}$ singular—practical implementations use a damping parameter $\theta$ in (4.9) to avoid this. [s:012]
