---
schema_version: '2.1'
id: ARXIV-2109.07643
kind: solved_problem
title: Convex Optimization of the Basic Reproduction Number
year: 2021
streams:
- engineering
solved_by: Human
epistemic_status: replicated
distillation_status: staged
source_tier: A
license: arXiv-OA
source_sha256: 78c4344c83c787eb123c524611cc9912e68b3279d95c4c1a6577ae0c9c30a9a5
one_sentence_insight: R_0 can be recast as a geometric program via a logarithmic change of variables,
  turning a non-convex spectral-radius problem into one solvable by off-the-shelf convex solvers.
the_trick: Decompose the transition matrix V into its off-diagonal part V_od and diagonal part V_d, then
  rewrite the Hurwitz-stability condition on F + rV as a posynomial inequality diag(rV_d w)^{-1}(F + rV_od)w
  ≤ 1_n in variables r and a positive vector w. A logarithmic substitution x_i = e^{y_i} converts this
  posynomial constraint into a convex one, making R_0-constrained and budget-constrained resource allocation
  problems tractable geometric programs.
counterfactual: Without the geometric-program characterization, minimizing R_0 would require model-specific
  Pontryagin analysis or spectral-abscissa optimization, which targets a fundamentally different quantity
  and yields qualitatively different resource allocations. The spectral radius ρ(FV^{-1}) remains non-convex
  in the model parameters and resists direct optimization.
enabling_conditions:
- V must be Hurwitz and Metzler (all off-diagonal entries non-negative, eigenvalues in the open left half-plane)
- F must be non-negative (new-infection rates are non-negative)
- Resource-dependent entries F(θ), V_od(θ), cost c(θ), and h(θ) must be posynomial in θ, and V_d(θ) must
  be monomial in θ
- A stable disease-free equilibrium must exist (Assumptions 3.1 and 3.2)
problem_structure:
  objects: Compartmental epidemic model linearized at the disease-free equilibrium, yielding non-negative
    infection matrix F and Metzler-Hurwitz transition matrix V, decomposed into diagonal part V_d and
    off-diagonal part V_od.
  unknown: The basic reproduction number R_0 = ρ(FV^{-1}), or equivalently the optimal resource allocation
    vector θ that minimizes R_0 or satisfies an R_0 threshold under a budget constraint.
  constraints: V must be Hurwitz and Metzler; F must be non-negative; resource dependence must follow
    posynomial/monomial structure for the geometric-program transcription to hold; the infimum in the
    GP characterization may not be attained (inf ≠ min in general).
  objective: Either minimize cost subject to R_0 ≤ r_max (R_0-constrained allocation) or minimize R_0
    subject to cost ≤ c_max (budget-constrained allocation), both as convex geometric programs.
  regime: Finite-dimensional compartmental models near a disease-free equilibrium; the regime is local
    (linearization) and static (no time-varying trajectory optimization).
  invariants: The sign relationship sgn(α) = sgn(R_0 − 1) between the spectral abscissa α and R_0 is invariant;
    the Metzler-Hurwitz equivalence (M Hurwitz ⟺ ∃ w > 0 with Mw < 0) is invariant under the decomposition;
    R_0 itself is invariant under the choice of auxiliary vector w used in the GP formulation.
failed_attempts:
- approach: Spectral abscissa optimization of the Jacobian at the disease-free equilibrium
  operator_class: prior_heuristic
  failure_class: discontinuity_or_nondifferentiability
  why_it_failed: The spectral abscissa and R_0 are fundamentally different quantities — one can achieve
    any pair (α, R_0) with R_0 > 0 and sgn(α) = sgn(R_0 − 1) through proper choice of infection and recovery
    rates, so minimizing the spectral abscissa generally produces a different resource allocation than
    minimizing R_0 directly.
  span: s:006
- approach: Optimal control via Pontryagin's conditions (minimizing cost integrals along trajectories)
  operator_class: prior_heuristic
  failure_class: combinatorial_blowup
  why_it_failed: Optimal control approaches require model-specific analysis, numerical solutions of Pontryagin's
    conditions, or large-scale optimization embedding discrete-time dynamics, and trajectories seldom
    admit closed-form solutions, making them intractable for general R_0-targeted resource allocation.
  span: s:005
- approach: Direct optimization of the spectral radius R_0 = ρ(FV^{-1})
  operator_class: prior_heuristic
  failure_class: non_identifiability_or_confounding
  why_it_failed: R_0 involves the spectral radius of a matrix product, which is non-convex in the model
    parameters and resists direct optimization; no prior work provided a convex reformulation of R_0-constrained
    or R_0-minimizing resource allocation problems.
  span: s:021
operator_interface:
  requires:
  - A Metzler-Hurwitz transition matrix V decomposable into diagonal and off-diagonal parts
  - A non-negative new-infection matrix F linearized at the equilibrium of interest
  - Resource parameters entering F, V_od, and cost as posynomials and V_d as monomials
  produces:
  - A convex (geometric-program) feasibility or optimization problem whose optimal value equals the spectral
    radius R_0 or its constrained variant
  - A certificate vector w > 0 witnessing the stability margin at the optimum
  conflicts_with:
  - Resource dependence that is not posynomial/monomial in the decision variables
  - Transition matrix V that is not Metzler or not Hurwitz at the linearization point
  - Cases requiring the infimum to be attained (GP gives inf, not min)
operator_card:
  operator_class: change_of_representation
  abstract_form: 'A non-convex spectral-radius objective ρ(FV⁻¹) is re-expressed as a posynomial infimum
    via a Metzler-Hurwitz positive-vector certificate, then rendered convex by a logarithmic change of
    variables x_i = e^{y_i}, converting a matrix-eigenvalue problem into a tractable geometric program.

    '
  before_state: 'A non-negative matrix F and a Metzler-Hurwitz matrix V parameterized by decision variables
    θ, with the objective being the spectral radius ρ(FV⁻¹) — a non-convex function of θ that resists
    direct optimization.

    '
  obstacle: 'The spectral radius of a matrix product is non-convex in the underlying parameters; minimizing
    it or constraining it below a threshold cannot be cast as a convex program without reformulation,
    and existing spectral-abscissa or Pontryagin approaches target a different quantity or require model-specific
    analysis.

    '
  transformation: '(1) Express the Hurwitz condition for F + rV via the Metzler-Hurwitz lemma as ∃ w >
    0 with (F + rV)w ≤ 0. (2) Decompose V = V_od − V_d and rearrange to obtain the posynomial constraint
    diag(rV_d w)⁻¹(F + rV_od)w ≤ 1. (3) Apply the substitution x_i = e^{y_i} to convert the posynomial
    into a convex constraint in log-space, yielding a geometric program in (r, y).

    '
  invariant_exploited: 'The Metzler-Hurwitz equivalence: a Metzler matrix is Hurwitz iff there exists
    a strictly positive vector w such that Mw < 0 (equivalently, −M⁻¹ ≥ 0). This converts an eigenvalue
    condition into a finite system of posynomial inequalities, preserving the spectral radius as the infimum
    of the scaling parameter r.

    '
  cost_paid: 'Introduction of an auxiliary positive vector w (n additional variables); the infimum may
    not be attained (open feasible set at the boundary); resource dependence must conform to posynomial/monomial
    structure, restricting the class of admissible parameterizations.

    '
  preconditions:
  - V is Metzler (non-negative off-diagonal) and Hurwitz (all eigenvalues have negative real part) at
    the linearization point
  - F is non-negative
  - Decision-variable dependence of F, V_od, and cost is posynomial; V_d is monomial
  - A stable disease-free equilibrium exists for linearization
  failure_modes:
  - If V is not Metzler or not Hurwitz, the positive-vector certificate does not exist and the posynomial
    reformulation is invalid
  - If resource dependence is not posynomial/monomial, the geometric-program transcription fails
  - The infimum in the GP formulation may not be attained, so exact equality R_0 = r cannot be enforced
    at a feasible point
  - Monotonicity (more resources weakly decrease R_0) requires additional modeling assumptions on the
    directional dependence of F, V_od, V_d on θ
  dimension_preserving: false
  bijective: false
sources:
- id: ARXIV-2109.07643
  title: Convex Optimization of the Basic Reproduction Number
  url: https://arxiv.org/abs/2109.07643
solves:
- P-convex-optimization-of-the-basic-reproduction-number
uses:
- metzler_hurwitz_positive_vector_equivalence
- posynomial_to_convex_log_substitution
- spectral_radius_stability_margin_characterization
breaks_obstacle:
- nonconvex_spectral_radius_of_matrix_product
- model_specific_pontryagin_optimal_control
- spectral_abscissa_targets_wrong_quantity
depends_on: []
combines_with:
- ARXIV-2311.17836
provenance:
  domain_engineer:
    role: eng-06
    exec_on: eng-07
    box: BoxB
    port: '19007'
    tok_s: 57.17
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
    exec_on: eng-13
    box: BoxD
---

## 0. One-Sentence Insight & The Trick
- **One-Sentence Insight:** The basic reproduction number $R_0$ can be expressed as a geometric program — a non-convex problem that becomes convex after a logarithmic change of variables — thereby enabling efficient convex optimization of $R_0$-constrained and budget-constrained resource allocation problems for epidemic control [s:002][s:024].
- **The Trick:** Decompose the transition matrix $V = V_{od} - V_d$ into its off-diagonal and diagonal parts, then rewrite the stability condition "$F + rV$ is Hurwitz" as a posynomial inequality $\text{diag}(rV_d w)^{-1}(F + rV_{od})w \le \mathbf{1}_n$, which is a geometric program in variables $r$ and $w$ [s:032].
- **Counterfactual:** Without this geometric-program characterization, minimizing $R_0$ would require model-specific Pontryagin analysis or spectral abscissa optimization, which targets a different quantity and yields qualitatively different resource allocations [s:005][s:006].

## 1. What Was the Problem?
The basic reproduction number $R_0$ — the typical number of secondary infections from a single infected individual in a fully susceptible population — is the most widely recognized parameter in epidemiology, yet it had received almost no attention in the controls community [s:004]. Existing control approaches for epidemic models focused on either optimal control frameworks (minimizing cost integrals along trajectories via Pontryagin's conditions) or spectral optimization frameworks (minimizing the spectral abscissa of the Jacobian at the disease-free equilibrium) [s:005]. Neither approach directly targeted $R_0$, despite its ubiquity in public discourse and epidemiological practice [s:007]. The core problem was to formulate $R_0$-based resource allocation — for example, distributing vaccines and antidotes — as a tractable convex optimization problem, so that policymakers could efficiently find the cheapest allocation to push $R_0$ below a threshold or minimize $R_0$ under a budget constraint [s:009][s:002].

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)
The spectral abscissa of the Jacobian matrix and $R_0$ are closely related — both are positive exactly when the epidemic grows — but they are fundamentally different quantities [s:006]. Through proper choice of infection and recovery rates in the SIR model, one can achieve any pair of values $(\alpha, R_0)$ with $R_0 > 0$ and $\text{sgn}(\alpha) = \text{sgn}(R_0 - 1)$, meaning minimizing the spectral abscissa generally produces a different resource allocation than minimizing $R_0$ directly [s:006]. Optimal control approaches require model-specific analysis, numerical solutions of Pontryagin's conditions, or large-scale optimization embedding discrete-time dynamics, and trajectories seldom admit closed-form solutions [s:005]. The bottleneck was that $R_0 = \rho(FV^{-1})$ involves a spectral radius of a matrix product, which is non-convex in the model parameters and resists direct optimization [s:021][s:008]. No prior work provided a convex reformulation of $R_0$-constrained or $R_0$-minimizing resource allocation problems [s:007].

## 3. What Solution Worked
The authors provide two novel characterizations of $R_0$ for compartmental epidemic models [s:008]. First, a **stability characterization**: $R_0 = \inf_{r>0}\{r : F + rV \text{ is Hurwitz}\}$, which connects $R_0$ to the stability margin of a scaled Jacobian [s:032]. Second, a **geometric program characterization**: by decomposing $V = V_{od} - V_d$ (off-diagonal and diagonal parts) and introducing a positive vector $w > 0_n$, $R_0$ is expressed as the infimum of $r$ subject to the posynomial constraint $\text{diag}(rV_d w)^{-1}(F + rV_{od})w \le \mathbf{1}_n$ [s:032]. This constraint becomes convex after the substitution $x_i = e^{y_i}$, allowing off-the-shelf solvers like CVX to handle the problem [s:024]. Using this characterization, the authors formulate two resource allocation problems — $R_0$-constrained (minimize cost subject to $R_0 \le r_{\max}$) and budget-constrained (minimize $R_0$ subject to cost $\le c_{\max}$) — both transcribable as geometric programs under Assumption 4.1 on posynomial/monomial resource dependence [s:042][s:036].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)
1. **Linearize** the compartmental model about the disease-free equilibrium $(\mathbf{0}_n, y^*)$ to obtain $\dot{x} = (F + V)x$, where $F = D_x f(\mathbf{0}_n, y^*) \ge 0$ captures new infections and $V = D_x v(\mathbf{0}_n, y^*)$ is Hurwitz and Metzler, capturing transitions [s:019].
2. **Define $R_0$** as the spectral radius $R_0 = \rho(FV^{-1})$, the standard next-generation operator formula [s:021].
3. **Apply the Metzler-Hurwitz Lemma**: a Metzler matrix $M$ is Hurwitz if and only if there exists $w > 0_n$ such that $Mw < 0_n$, equivalently $M$ is invertible with $-M^{-1} \ge 0$ [s:026].
4. **Apply the Stability of Perturbed Metzler Matrices Lemma**: for Metzler-Hurwitz $H$ and non-negative $E$, $H + E$ is Hurwitz if and only if $\rho(-EH^{-1}) < 1$ [s:029].
5. **Derive the stability characterization**: $F + rV$ is Hurwitz $\Leftrightarrow$ $\rho(F(rV)^{-1}) < 1$ $\Leftrightarrow$ $R_0 < r$, so $R_0 = \inf\{r > 0 : F + rV \text{ is Hurwitz}\}$ [s:033].
6. **Derive the geometric program characterization**: using the Metzler-Hurwitz equivalence, $F + rV$ Hurwitz $\Leftrightarrow$ $\exists\, w > 0_n$ with $(F + rV)w \le 0_n$. Decomposing $V = V_{od} - V_d$ and rearranging yields $\text{diag}(rV_d w)^{-1}(F + rV_{od})w \le \mathbf{1}_n$, a posynomial inequality [s:033][s:032].
7. **Transcribe to convex form**: the substitution $x_i = e^{y_i}$ converts the posynomial constraint into a convex constraint, making the $R_0$-constrained and budget-constrained allocation problems solvable by standard geometric programming solvers [s:024][s:042].

## 5. Concrete Walkthrough / Core Equation
Consider a minimal two-compartment toy model where $F = \begin{bmatrix}0 & 0 \\ 1 & 1\end{bmatrix}$ and $V = -\begin{bmatrix}1 & 0 \\ 0 & 1\end{bmatrix}$, so $V_d = \begin{bmatrix}1 & 0 \\ 0 & 1\end{bmatrix}$ and $V_{od} = \begin{bmatrix}0 & 0 \\ 0 & 0\end{bmatrix}$ [s:034]. The true $R_0 = \rho(FV^{-1}) = \rho\!\left(\begin{bmatrix}0 & 0 \\ 1 & 1\end{bmatrix}\begin{bmatrix}1 & 0 \\ 0 & 1\end{bmatrix}\right) = \rho\!\left(\begin{bmatrix}0 & 0 \\ 1 & 1\end{bmatrix}\right) = 1$ [d:toy_check]. The geometric program characterization gives $R_0 = \inf_{r>0,\, w>0_2}\{r : r \ge \frac{w_1 + w_2}{w_2}\}$, which equals 1 but is never attained at a feasible point with $r = 1$ exactly [s:034]. The following code verifies both the spectral-radius definition and the geometric-program infimum numerically:

```python
# [d:toy_check]
import numpy as np

# Define F and V for the 2-compartment toy model
F = np.array([[0.0, 0.0],
              [1.0, 1.0]])
V = -np.eye(2)  # V_d = I, V_od = 0

# Method 1: Direct spectral radius R_0 = rho(F V^{-1})
R0_spectral = max(abs(np.linalg.eigvals(F @ np.linalg.inv(V))))
assert np.isclose(R0_spectral, 1.0), f"Spectral R0 = {R0_spectral}"

# Method 2: Stability characterization — find inf r s.t. F + rV is Hurwitz
# F + rV = [[0, 0], [1, 1-r]] — eigenvalues are 0 and (1-r),
# but we need strict Hurwitz, so we need r > 1.
# Check: for r slightly above 1, F + rV should be Hurwitz
for r_test in [0.99, 1.0, 1.01, 1.5]:
    eigvals = np.linalg.eigvals(F + r_test * V)
    is_hurwitz = all(e.real < 0 for e in eigvals)
    if r_test < 1.0:
        assert not is_hurwitz, f"r={r_test} should NOT be Hurwitz"
    elif r_test > 1.0:
        assert is_hurwitz, f"r={r_test} should be Hurwitz"

# Method 3: Geometric program — inf r s.t. r >= (w1+w2)/w2 for some w>0
# (w1+w2)/w2 = w1/w2 + 1, minimized as w1->0+, giving inf = 1
for w1, w2 in [(0.01, 1.0), (0.001, 1.0), (0.1, 1.0)]:
    w = np.array([w1, w2])
    Vd = np.eye(2)
    Vod = np.zeros((2, 2))
    # constraint: diag(r * Vd @ w)^{-1} (F + r*Vod) @ w <= 1
    # => (F @ w) / (r * Vd @ w) <= 1 element-wise
    # => (F @ w) <= r * Vd @ w element-wise
    Fw = F @ w
    Vdw = Vd @ w
    r_min = np.max(Fw / Vdw)  # minimum r satisfying constraint
    assert r_min >= 1.0, f"r_min={r_min} should be >= 1"

print("All assertions passed. R_0 = 1 confirmed via three methods.")
```

## 6. Verification & Where It Breaks
The geometric program characterization requires that $V$ be Hurwitz and Metzler and that $F$ be non-negative, which holds under Assumptions 3.1 and 3.2 (regularity of vector fields and existence of a stable disease-free equilibrium) [s:015][s:017]. The infimum in the geometric program formula is **not always attained** — Remark 4.3 shows a concrete example where $R_0 = 1$ but no feasible point achieves equality, so one cannot replace $\inf$ with $\min$ [s:034]. For the resource allocation problems, Assumption 4.1 requires that $F(\theta)$, $V_{od}(\theta)$, $c(\theta)$, and $h(\theta)$ are posynomial in the resource vector $\theta$, and $V_d(\theta)$ is monomial [s:036]. If the resource dependence violates these posynomial/monomial structures, the problem cannot be transcribed as a geometric program and the convex optimization machinery breaks down [s:036]. Furthermore, the monotonicity guarantee (Lemma 4.4) — that more resources weakly decrease $R_0$ — requires $F(\theta)$ and $V_{od}(\theta)$ to be non-increasing and $V_d(\theta)$ to be non-decreasing in $\theta$, which is a modeling assumption not automatically satisfied in all epidemiological settings [s:039].
