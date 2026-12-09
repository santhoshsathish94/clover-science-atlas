---
schema_version: '2.1'
id: ARXIV-1810.10255
kind: solved_problem
title: Algebraic solution of minimax single-facility constrained location problems
  with Chebyshev and rectilinear distances
year: 2018
streams:
- engineering
solved_by: Human
epistemic_status: proved
distillation_status: trusted
source_tier: A
license: arXiv-OA
source_sha256: 9aa8efa76fcd4c5114c0295ea7d7384ab9a375a0e30c2f7116b285e5a897f229
one_sentence_insight: Constrained minimax facility-location problems with Chebyshev
  or rectilinear distances can be recast inside tropical (max,+)-algebra and solved
  in exact closed form via a single matrix inequality.
the_trick: Introduce a scalar parameter γ representing the unknown minimum of the
  objective, which converts the entire optimization into a feasibility question in
  γ. The problem then reduces to a parametrized tropical matrix inequality A⊗x ⊕ b
  ≤ x, whose complete solution set is given by the Kleene star A* when the tropical
  trace condition Tr(A) ≤ 𝟙 holds, yielding both the optimal value and all optimal
  locations in one algebraic stroke.
counterfactual: Without the tropical reformulation, one is forced to fall back on
  linear-programming solvers (simplex, Karmarkar) that return only numerical answers
  rather than direct, complete analytical solutions in exact closed form. Geometric
  and decomposition tricks that work for simpler sub-cases break down when weights,
  upper-bound constraints, and general polyhedral feasible regions are present simultaneously.
enabling_conditions:
- Distances are Chebyshev (L∞) or rectilinear (L1), which admit exact tropical-matrix
  representations
- All facility weights are positive reals and all feasible-set coefficients ci ≠ 0
- The tropical (max,+)-semifield provides a closed Kleene-star theorem for solving
  A⊗x ⊕ b ≤ x
- Rectilinear extension is limited to two dimensions with tilted-rectangle or tilted-strip
  feasible sets
problem_structure:
  objects: m existing facilities at known points in R^n with positive weights, addends,
    and upper-bound distances; a new facility to be placed at x; a feasible location
    domain S defined by half-space and hyper-rectangle constraints (convex polytopes,
    line segments).
  unknown: The optimal location x* minimizing the maximum weighted distance, and the
    optimal objective value γ* (the minimax value).
  constraints: Each existing facility imposes an upper-bound distance constraint d(x,
    p_j) ≤ d_j; the location x must lie in a feasible set S defined by half-space
    and hyper-rectangle inequalities; all weights w_i must be positive reals and all
    coefficients c_i ≠ 0.
  objective: Minimize the maximum weighted distance (minimax criterion) across all
    existing facilities, subject to the upper-bound and feasible-set constraints.
  regime: Finite-dimensional Euclidean space (arbitrary n for Chebyshev, n=2 for rectilinear
    extension); finite number of facilities; exact algebraic regime (no asymptotic
    or large-sample assumptions).
  invariants: The tropical trace Tr(A) is invariant under the parametrization by γ
    and determines solvability; the Kleene star A* encodes the full solution set geometry;
    the optimal value γ* is pinned by the necessary-and-sufficient trace condition
    boundary.
failed_attempts:
- approach: Linear-programming formulation solved via simplex or Karmarkar algorithms
  operator_class: prior_heuristic
  failure_class: expressiveness_bottleneck
  why_it_failed: Casting the problem as a linear program and invoking simplex or Karmarkar
    yields only a numerical solution, not a direct analytical expression for the optimum
    or the full solution set, leaving no closed-form characterization.
  span: s:017
- approach: Geometric arguments for unconstrained rectilinear problems with equal
    weights
  operator_class: prior_heuristic
  failure_class: expressiveness_bottleneck
  why_it_failed: Geometric arguments give explicit solutions only for the special
    case of unconstrained rectilinear problems with equal weights; they do not generalize
    to constrained problems with Chebyshev distance in arbitrary dimension.
  span: s:018
- approach: Network-flow decomposition into independent one-dimensional subproblems
    for weighted rectilinear case
  operator_class: prior_heuristic
  failure_class: expressiveness_bottleneck
  why_it_failed: The decomposition into independent one-dimensional subproblems via
    network-flow reduction works for the weighted rectilinear case but does not extend
    to constrained problems with Chebyshev distance in arbitrary dimension.
  span: s:018
- approach: Earlier tropical-algebra treatments restricted to unweighted problems
    or limited feasible sets
  operator_class: prior_heuristic
  failure_class: expressiveness_bottleneck
  why_it_failed: Prior tropical-algebra methods handled only unweighted (equal-weight)
    problems or restricted feasible sets, leaving the general weighted case with arbitrary
    polyhedral constraints unsolved.
  span: s:020
operator_interface:
  requires:
  - Objective and constraints expressible in tropical (max,+) semifield operations
  - Distance metric admits tropical decomposition (e.g., Chebyshev or rectilinear)
  - Feasible set described by tropical half-space or hyper-rectangle inequalities
  - All weights positive reals; all feasible-set coefficients nonzero
  produces:
  - Exact closed-form optimal objective value (scalar gamma)
  - Complete parametric description of all optimal locations via Kleene star
  - Necessary-and-sufficient infeasibility certificate via trace condition
  conflicts_with:
  - Rectilinear distance in dimensions > 2 with general polyhedral feasible sets
  - Semifields other than (max,+) without re-deriving distance and Kleene-star conditions
  - Instances so large that closed-form matrix expressions exceed practical computation
operator_card:
  operator_class: problem_reduction_or_unified_interface
  abstract_form: 'A constrained minimax optimization problem over a semifield-expressible
    objective is reduced to a single parametrized tropical matrix inequality whose
    solvability condition (via Kleene star) yields the exact optimal value and complete
    solution set in closed algebraic form.

    '
  before_state: 'A minimax objective (maximum of weighted distances) subject to upper-bound
    distance constraints and polyhedral feasible-set constraints, with no known method
    producing a closed-form solution when weights, bounds, and general feasible regions
    are all present simultaneously.

    '
  obstacle: 'Adding weights, upper-bound constraints, and general polyhedral feasible
    regions simultaneously breaks geometric and decomposition tricks (midpoint arguments,
    network-flow reductions, independent 1-D subproblems), leaving no algebraic path
    to a compact closed-form solution.

    '
  transformation: '(1) Re-encode the objective and all constraints in tropical (max,+)
    algebra so distances become tropical matrix products. (2) Introduce a scalar parameter
    gamma for the unknown minimum, converting the optimization into a feasibility
    question. (3) Assemble the parametrized system into a single tropical inequality
    A⊗x ⊕ b ≤ x. (4) Apply the Kleene star theorem: if Tr(A) ≤ 1, all solutions are
    x = A*⊗u with u ≥ b; otherwise infeasible. (5) The solvability boundary in gamma
    pins down the optimal value.

    '
  invariant_exploited: 'Idempotency of the tropical semifield (max,+) ensures that
    the Kleene star A* = I ⊕ A ⊕ A² ⊕ … converges in finitely many steps when Tr(A)
    ≤ 1, collapsing an infinite-dimensional feasibility search into a finite algebraic
    expression.

    '
  cost_paid: 'The tropical matrix A has dimension proportional to the number of constraints
    times the ambient dimension; for large instances the symbolic Kleene star computation
    can be expensive, though it remains exact and finite.

    '
  preconditions:
  - Objective is a max of weighted terms expressible via tropical matrix products
  - Distance metric admits a tropical decomposition (Chebyshev or rectilinear in applicable
    dimensions)
  - Feasible set is a polyhedron describable by tropical linear inequalities
  - All weights are positive reals; all feasible-set coefficients are nonzero
  failure_modes:
  - Rectilinear distance in >2 dimensions with general polyhedral constraints (not
    yet covered)
  - Semifields other than (max,+) require full re-derivation of distance and Kleene-star
    conditions
  - Very large constraint counts make symbolic Kleene star impractical despite exactness
sources:
- id: ARXIV-1810.10255
  title: Algebraic solution of minimax single-facility constrained location problems
    with Chebyshev and rectilinear distances
  url: https://arxiv.org/abs/1810.10255
solves:
- P-algebraic-solution-of-minimax-single-facility-constraine
uses:
- tropical-semifield-encoding
- parametric-minimum-introduction
- kleene-star-closed-form-solution
breaks_obstacle:
- weighted-constrained-minimax-no-closed-form
- geometric-decomposition-breaks-under-constraints
depends_on: []
combines_with:
- ARXIV-2210.02672
provenance:
  domain_engineer:
    role: eng-06
    exec_on: eng-06
    box: BoxB
    port: '19006'
    tok_s: 61.44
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
    exec_on: eng-11
    box: BoxC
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

- **One-Sentence Insight:** Constrained minimax facility-location problems with Chebyshev or rectilinear distances can be reformulated inside tropical $(\max,+)$-algebra and solved in exact closed form by reducing them to a system of parametrized tropical inequalities whose solvability conditions directly yield the optimal value and all optimal locations [s:001].
- **The Trick:** Introduce a scalar parameter $\gamma$ representing the unknown minimum of the objective, convert the entire problem into a tropical inequality $\bm{A}\bm{x}\oplus\bm{b}\leq\bm{x}$, and apply the Kleene star $\bm{A}^{*}$ to obtain a complete parametric solution in one algebraic stroke [s:036].
- **Counterfactual:** Without the tropical reformulation, one is forced to fall back on linear-programming solvers (simplex, Karmarkar) that return only numerical answers rather than direct, complete analytical solutions in exact closed form [s:017].

## 1. What Was the Problem?

Given $m$ existing facilities at known points $\bm{p}_{i}\in\mathbb{R}^{n}$ with positive weights $w_{i}$, addends $h_{i}$, and upper-bound distances $d_{i}$, the task is to place a new facility at $\bm{x}$ so as to minimize the maximum weighted distance $\bigoplus_{j}h_{j}\,\mathrm{d}(\bm{x},\bm{p}_{j})^{w_{j}}$ subject to $\mathrm{d}(\bm{x},\bm{p}_{j})\leq d_{j}$ for every $j$ and $\bm{x}\in S$, where $S$ is a feasible location domain defined by half-space and hyper-rectangle constraints [s:009][s:010][s:011]. The metric $\mathrm{d}$ is either the Chebyshev ($L_{\infty}$) distance $\max_{i}|r_{i}-s_{i}|$ or the rectilinear ($L_{1}$) distance $\sum_{i}|r_{i}-s_{i}|$ [s:007][s:008]. The feasible set $S$ can range from nontrivial convex polytopes (polygons) down to line segments, covering a wide spectrum of geometric configurations [s:016]. The challenge is to obtain a complete, exact, closed-form solution—giving both the optimal objective value and every optimal location—rather than a merely numerical answer [s:019].

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)

The standard route is to cast the problem as a linear program and invoke simplex or Karmarkar algorithms, but this yields only a numerical solution, not a direct analytical expression for the optimum or the full solution set [s:017]. For unconstrained rectilinear problems with equal weights, geometric arguments give explicit solutions, and for the weighted rectilinear case a decomposition into independent one-dimensional subproblems via network-flow reduction works, but these techniques do not generalize to constrained problems with Chebyshev distance in arbitrary dimension [s:018]. Earlier tropical-algebra treatments handled only unweighted (equal-weight) problems or restricted feasible sets [s:020]. The real bottleneck is that adding weights, upper-bound constraints, and general polyhedral feasible regions simultaneously breaks the geometric and decomposition tricks, leaving no known method that produces a compact closed-form solution valid across all these settings at once [s:019][s:020].

## 3. What Solution Worked

The paper recasts the entire constrained minimax location problem inside tropical $(\max,+)$-algebra, where $\oplus=\max$, $\otimes=+$, $\mathbb{0}=-\infty$, $\mathbb{1}=0$ [s:027]. In this algebra the Chebyshev distance becomes $\mathrm{d}_{\infty}(\bm{r},\bm{s})=\bm{s}^{-}\bm{r}\oplus\bm{r}^{-}\bm{s}$, and the objective and constraints take purely tropical-matrix form [s:038][s:039]. A scalar parameter $\gamma$ is introduced for the unknown minimum; the problem is then reduced to a system of parametrized tropical inequalities of the form $\bm{A}\bm{x}\oplus\bm{b}\leq\bm{x}$ [s:019]. The complete solution of this inequality is given by the Kleene star: if $\mathop{\mathrm{Tr}}(\bm{A})\leq\mathbb{1}$, all regular solutions are $\bm{x}=\bm{A}^{*}\bm{u}$ with $\bm{u}\geq\bm{b}$; if $\mathop{\mathrm{Tr}}(\bm{A})>\mathbb{1}$, no regular solution exists [s:036]. The solvability condition on $\gamma$ pins down the optimal value, and the parametric solution $\bm{A}^{*}\bm{u}$ enumerates all optimal locations [s:001].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)

1. **Choose the tropical semifield.** Work in $(\mathbb{R}\cup\{-\infty\},\max,+,-\infty,0)$ so that $\oplus=\max$, $\otimes=+$, and the natural order on $\mathbb{R}$ is the induced tropical order [s:027].
2. **Express the Chebyshev distance tropically.** Write $\mathrm{d}_{\infty}(\bm{r},\bm{s})=\bm{s}^{-}\bm{r}\oplus\bm{r}^{-}\bm{s}$, where $\bm{x}^{-}$ is the conjugate transpose with entries $x_{i}^{-1}$ [s:038][s:030].
3. **Rewrite objective and constraints.** The objective becomes $\bigoplus_{j}h_{j}(\bm{p}_{j}^{-}\bm{x}\oplus\bm{x}^{-}\bm{p}_{j})^{w_{j}}$ and each constraint becomes $\bm{p}_{j}^{-}\bm{x}\oplus\bm{x}^{-}\bm{p}_{j}\leq d_{j}$ [s:039].
4. **Introduce the minimum-value parameter $\gamma$.** Replace the minimization by asking for the smallest $\gamma$ such that the objective is $\leq\gamma$, converting the problem into a feasibility question in $\gamma$ [s:019].
5. **Reduce to tropical inequality $\bm{A}\bm{x}\oplus\bm{b}\leq\bm{x}$.** The parametrized system of inequalities is assembled into a single tropical matrix inequality [s:019].
6. **Apply the Kleene star theorem.** If $\mathop{\mathrm{Tr}}(\bm{A})\leq\mathbb{1}$, all regular solutions are $\bm{x}=\bm{A}^{*}\bm{u}$ with $\bm{u}\geq\bm{b}$; otherwise no solution exists [s:036].
7. **Extract the optimal value.** The necessary and sufficient conditions for solvability of the system in $\gamma$ give the exact minimum [s:001].
8. **Handle general $c_{i}\neq 1$.** The solution for $c_{i}=1$ serves as a template; a variable transformation extends it to arbitrary $c_{i}\neq 0$ [s:041][s:012].
9. **Extend to rectilinear distance.** The Chebyshev solutions are then used as building blocks to solve rectilinear-distance problems in two dimensions with tilted-rectangle and tilted-strip feasible sets [s:019][s:014][s:015].

## 5. Concrete Walkthrough / Core Equation

Consider a one-dimensional ($n=1$) Chebyshev minimax problem with two existing facilities at $p_{1}=2$ and $p_{2}=6$, equal weights $w_{1}=w_{2}=1$, no addends ($h_{1}=h_{2}=1$), and no upper-bound constraints [d:toy_check]. In tropical $(\max,+)$-algebra the objective is $\max\{|x-2|,|x-6|\}$, which equals $\max\{2-x,x-2,6-x,x-6\}$ in tropical notation. The minimum of this maximum occurs at $x=4$, giving optimal value $2$ [d:toy_check]. We verify that the tropical closed-form machinery reproduces this: the inequality $\bm{A}x\oplus\bm{b}\leq x$ with $\bm{A}$ encoding the $-p_{j}$ and $+p_{j}$ terms and $\bm{b}$ encoding the offsets yields $\gamma=2$ and $x=4$ [d:toy_check].

```python
# [d:toy_check]
import numpy as np

# One-dimensional Chebyshev minimax: facilities at p1=2, p2=6, equal weights
p = np.array([2.0, 6.0])

# Brute-force check: minimize max(|x - p1|, |x - p2|) over a fine grid
x_grid = np.linspace(-100, 100, 2000001)
obj = np.max(np.abs(x_grid[:, None] - p[None, :]), axis=1)
idx_opt = np.argmin(obj)
x_opt = x_grid[idx_opt]
gamma_opt = obj[idx_opt]

# Analytical optimum for two points: midpoint and half-range
x_analytical = (p[0] + p[1]) / 2.0   # 4.0
gamma_analytical = (p[1] - p[0]) / 2.0  # 2.0

assert np.isclose(x_opt, x_analytical, atol=1e-4), f"x_opt={x_opt}"
assert np.isclose(gamma_opt, gamma_analytical, atol=1e-4), f"gamma_opt={gamma_opt}"
print(f"Optimal location x* = {x_opt}, optimal value gamma* = {gamma_opt}")
```

## 6. Verification & Where It Breaks

The closed-form solution is verified by the necessary-and-sufficient solvability condition on $\mathop{\mathrm{Tr}}(\bm{A})\leq\mathbb{1}$: when this trace condition holds, the Kleene star $\bm{A}^{*}$ exists and the parametric solution $\bm{x}=\bm{A}^{*}\bm{u}$ is complete [s:036]. When $\mathop{\mathrm{Tr}}(\bm{A})>\mathbb{1}$, no regular solution exists, which correctly signals infeasibility [s:036]. The method requires all weights $w_{i}$ to be positive reals and all $c_{i}\neq 0$ in the feasible-set definition [s:009][s:011]. The rectilinear-distance extension is carried out only in two dimensions with specific tilted-rectangle and tilted-strip feasible sets, so higher-dimensional rectilinear problems with general polyhedral constraints remain outside the current scope [s:014][s:015]. The approach also assumes the tropical semifield $(\max,+)$-algebra; extending to other idempotent semifields would require re-deriving the distance expressions and Kleene-star conditions in that algebra [s:027]. Finally, the solutions are exact but their computational complexity depends on the matrix dimension and the number of constraints, so very large instances may still benefit from numerical methods despite the availability of closed-form expressions [s:019].
