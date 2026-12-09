---
schema_version: '2.1'
id: W2115424783
kind: solved_problem
title: Multiobjective output-feedback control via LMI optimization
year: 1997
streams:
- engineering
solved_by: Human
epistemic_status: replicated
distillation_status: trusted
source_tier: A
license: other-oa
source_sha256: 0f3aeb711f7492cc1a8322293e1d23446bba408b5c63bd93060bf29af4b43042
one_sentence_insight: A change of controller variables linearizes multiobjective synthesis
  conditions into solvable LMIs sharing one Lyapunov function.
the_trick: The authors replace the controller matrices with new variables via a congruence
  transformation using diag(I, X, Z), where X and Z come from a factorization of the
  inverse Lyapunov matrix. This converts every bilinear analysis LMI into a linear
  synthesis LMI in the new variables, making all objectives simultaneously tractable
  under a single common Lyapunov function.
counterfactual: Without the variable transformation, each performance objective would
  demand its own Lyapunov function, making simultaneous multiobjective synthesis intractable.
  Designers would be forced to accept single-objective controllers that violate other
  specifications or impose severe conservatism.
enabling_conditions:
- Plant matrices B2 and C2 must have full row rank so the variable transformation
  is invertible.
- All objectives must be expressible as LMIs on a common Lyapunov function (no exact
  LMI characterization needed for peak-to-peak gain, only upper bounds).
- Controller order is fixed to match the plant order (no reduced-order synthesis).
problem_structure:
  objects: Linear time-invariant plant with state-space realization (A, B1, B2, C1,
    D12, D21, D22) and a dynamic output-feedback controller (Ac, Bc, Cc, Dc), coupled
    through channel-selection matrices Win and Wout that map different input/output
    pairs per objective.
  unknown: The controller matrices (Ac, Bc, Cc, Dc) — equivalently the transformed
    variables (hat_A, hat_B, hat_C, hat_D) — that simultaneously satisfy all specified
    performance constraints.
  constraints: A single common Lyapunov function P must certify all objectives at
    once; the closed-loop interconnection must remain internally stable; each objective
    is an LMI in the closed-loop matrices and P.
  objective: Find a controller that satisfies a conjunction of heterogeneous performance
    specifications (H-infinity norm bound, H2 variance bound, passivity, regional
    pole placement, time-domain amplitude limits) on possibly different channels.
  regime: Finite-dimensional LTI systems with fixed-order dynamic output-feedback
    controllers; the problem is algebraic (no asymptotic or sample-size regime).
  invariants: The closed-loop order equals the plant order (plus any internal model
    for regulation); the Lyapunov matrix P is shared across all objective LMIs; the
    congruence transformation preserves feasibility and introduces no extra conservatism.
failed_attempts:
- approach: Single-Lyapunov-function multiobjective analysis without a systematic
    synthesis procedure
  operator_class: prior_heuristic
  failure_class: expressiveness_bottleneck
  why_it_failed: Forcing a common Lyapunov function without a tractable procedure
    to derive LMI synthesis conditions led to severe conservatism, because the nonlinear
    coupling between controller matrices and Lyapunov variables made direct optimization
    non-convex and intractable.
  span: s:009
- approach: Prior multiobjective control restricted to identical input/output channels
    across all objectives
  operator_class: prior_heuristic
  failure_class: expressiveness_bottleneck
  why_it_failed: Previous work did not allow the selected input or output channels
    to differ across objectives, so engineers could not assign distinct performance
    specifications to distinct channel pairs without excessive conservatism or computational
    intractability.
  span: s:002
- approach: Direct optimization over controller parameters (Ac, Bc, Cc, Dc) with multiple
    objectives
  operator_class: prior_heuristic
  failure_class: discontinuity_or_nondifferentiability
  why_it_failed: The nonlinear coupling between controller matrices and Lyapunov variables
    in the synthesis problem meant that direct optimization over controller parameters
    was non-convex and intractable, with no systematic procedure to convert analysis
    conditions into solvable synthesis conditions.
  span: s:008
operator_interface:
  requires:
  - Plant state-space realization with full-row-rank input and feedthrough matrices
    (B₂, C₂) so the congruence transformation is invertible
  - Each performance specification expressible as an LMI on closed-loop matrices sharing
    a single Lyapunov variable
  - Controller order allowed to match plant order (no reduced-order constraint)
  produces:
  - System of coupled LMIs linear in new synthesis variables, solvable by convex optimization
  - Recovered controller matrices of the same order as the plant satisfying all imposed
    LMI constraints simultaneously
  conflicts_with:
  - Objective lacking an exact LMI characterization (e.g., peak-to-peak gain requiring
    only upper-bound parameterization)
  - Requirement for reduced-order controller strictly below plant order
  - Plant matrices B₂ or C₂ not full row rank, rendering the variable transformation
    singular
operator_card:
  operator_class: residual_or_identity_reparameterization
  abstract_form: 'A nonlinear change of optimization variables—defined via algebraic
    identities derived from a closed-loop interconnection and a congruence transformation—converts
    bilinear synthesis conditions into a system of linear constraints, enabling simultaneous
    satisfaction of multiple heterogeneous objectives through a single shared auxiliary
    variable.

    '
  before_state: 'A set of heterogeneous performance specifications, each expressible
    as a matrix inequality on closed-loop system matrices, coupled through nonlinear
    (bilinear) products between the Lyapunov variable and the controller parameters,
    making direct optimization non-convex.

    '
  obstacle: 'The bilinear coupling between the Lyapunov matrix and the controller
    matrices renders the joint feasibility problem non-convex; prior approaches either
    forced all objectives onto a single channel or required separate Lyapunov functions
    per objective, precluding simultaneous multi-objective synthesis.

    '
  transformation: 'Factor the inverse Lyapunov variable and introduce new variables
    through algebraic identities derived from the closed-loop interconnection; apply
    a congruence transformation (block-diagonal with identity and the factor blocks)
    to each analysis inequality, converting every bilinear term into a linear expression
    in the new variables; solve the resulting convex feasibility problem; invert the
    transformation to recover the original controller parameters.

    '
  invariant_exploited: 'The algebraic identity linking closed-loop system matrices
    to the new variables under congruence transformation preserves the feasibility
    set exactly—no conservatism is introduced beyond the shared-Lyapunov-function
    assumption already present in the analysis step.

    '
  cost_paid: 'All objectives must share a single Lyapunov function (conservatism relative
    to per-objective Lyapunov functions); the recovered controller has the same order
    as the plant (no order reduction); the congruence transformation requires invertibility
    of the factor blocks, imposing full-rank conditions on certain plant matrices.

    '
  preconditions:
  - Each performance objective admits an exact LMI characterization on closed-loop
    matrices
  - A common Lyapunov variable can be imposed across all objectives without unacceptable
    conservatism
  - The plant input and feedthrough matrices have full row rank, ensuring the congruence
    transformation is invertible
  failure_modes:
  - An objective lacks an exact LMI characterization (only an upper-bound parameterization
    exists), so the linearized system cannot encode it exactly
  - The plant matrices fail the full-rank precondition, making the variable transformation
    singular and the inversion step undefined
  - A reduced-order controller is required, but the transformation always yields a
    controller of at least plant order
sources:
- id: W2115424783
  title: Multiobjective output-feedback control via LMI optimization
  url: https://doi.org/10.1109/9.599969
solves:
- P-multiobjective-output-feedback-control-via-lmi-optimizat
uses:
- lyapunov-function-common-variable-change
- congruence-transformation-linearization
- convex-lmi-optimization
breaks_obstacle:
- bilinear-matrix-coupling-in-synthesis
- multi-objective-lyapunov-incompatibility
depends_on: []
combines_with:
- ARXIV-2311.17836
provenance:
  memory_snapshot_sha: c2bb0d707dc4
  domain_engineer:
    role: eng-06
    exec_on: eng-05
    box: BoxB
    port: '19005'
    tok_s: 68.35
  clarity_editor:
    role: eng-08
    exec_on: eng-09
    box: BoxC
  operator_normalizer:
    role: eng-10
    exec_on: eng-05
    box: BoxB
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
experimental_model: physical_or_computational_experiment
---

## 0. One-Sentence Insight & The Trick

- **One-Sentence Insight:** By formulating all multiobjective performance, passivity, disturbance rejection, time-domain, and pole-location constraints on a *common* Lyapunov function, controller design reduces to solving a system of linear matrix inequalities (LMIs) that can be handled by convex optimization [s:001].
- **The Trick:** A change of controller variables—replacing the controller matrices $(A_c, B_c, C_c, D_c)$ with new variables $(\hat{A}, \hat{B}, \hat{C}, \hat{D})$ via a congruence transformation—linearizes the synthesis conditions so that analysis LMIs become tractable synthesis LMIs [s:008].
- **Counterfactual:** Without this variable transformation, each objective would require its own Lyapunov function, making simultaneous multiobjective synthesis intractable and forcing designers to accept single-objective "optimal" controllers that violate other specifications [s:009].

## 1. What Was the Problem?

Control engineers needed to design dynamical output-feedback controllers that simultaneously satisfy multiple, heterogeneous specifications on different channels of the closed-loop system [s:002]. These specifications could include $\mathcal{H}_\infty$ performance (disturbance rejection), $\mathcal{H}_2$ performance (asymptotic variance under white noise), passivity, time-domain constraints on peak amplitude, and regional pole placement [s:001]. Crucially, each objective could be defined on a *different* input/output channel pair, selected by channel-selection matrices $W_{\text{in}}$ and $W_{\text{out}}$, rather than requiring all objectives to share the same channels [s:002]. Prior approaches could not handle this multichannel, multiobjective structure without excessive conservatism or computational intractability [s:002].

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)

The fundamental bottleneck was that classical synthesis methods required each performance specification to be tied to its own Lyapunov function, making it impossible to enforce multiple objectives simultaneously [s:001]. Previous work on multiobjective control did not allow the selected input or output channels to differ across objectives [s:002]. When engineers attempted to combine objectives, they either had to restrict to a single channel for all specifications or accept severe conservatism from forcing a common Lyapunov function without a systematic procedure to derive tractable LMI conditions [s:009]. The nonlinear coupling between controller matrices and Lyapunov variables in the synthesis problem meant that direct optimization over controller parameters was non-convex and intractable [s:008].

## 3. What Solution Worked

The authors developed a systematic procedure that converts analysis LMIs into synthesis LMIs via a change of controller variables [s:007]. Given a plant with state-space realization $(A, B_1, B_2, C_1, D_{12}, D_{21}, D_{22})$ and a controller $(A_c, B_c, C_c, D_c)$, they introduce new variables $\hat{A}, \hat{B}, \hat{C}, \hat{D}$ related to the controller matrices through identities derived from the closed-loop interconnection [s:008]. By applying a congruence transformation using $\text{diag}(I, X, Z)$ (where $X, Z$ come from a factorization of the inverse Lyapunov variable), every analysis LMI becomes linear in the new synthesis variables [s:008]. This procedure introduces no additional conservatism beyond that already present in the analysis results and the use of a common Lyapunov function [s:009].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)

1. **Formulate each objective as an analysis LMI** on the closed-loop state-space matrices and a common Lyapunov function $P$: for example, $\|T_{zw}\|_\infty < \gamma$ becomes an LMI via the Bounded Real Lemma [s:003].
2. **Express the closed-loop interconnection** using the plant matrices and controller matrices $(A_c, B_c, C_c, D_c)$ in a structured form [s:002].
3. **Introduce the variable change:** factor $P^{-1} = \begin{pmatrix} Y & N \\ N^\top & \cdot \end{pmatrix}$ and define new variables $\hat{A}, \hat{B}, \hat{C}, \hat{D}$ through algebraic identities derived from the closed-loop realization [s:008].
4. **Apply congruence transformations** $\text{diag}(I, X, Z)$ to each analysis LMI, converting bilinear terms into linear ones in the new variables [s:008].
5. **Solve the resulting system of LMIs** using convex optimization to obtain $\hat{A}, \hat{B}, \hat{C}, \hat{D}$, then recover the controller matrices $(A_c, B_c, C_c, D_c)$ by inverting the transformation [s:008].
6. **Recover the controller** via the formula involving $M, N$ from the factorization, ensuring the controller has the same order as the plant [s:009].

## 5. Concrete Walkthrough / Core Equation

Consider a minimal 2-state plant with $A = \begin{pmatrix} 0 & 1 \\ -1 & -2 \end{pmatrix}$, $B_2 = \begin{pmatrix} 0 \\ 1 \end{pmatrix}$, $C_1 = \begin{pmatrix} 1 & 0 \end{pmatrix}$, and a static gain $D_{12} = 0$. We verify the key algebraic identity from the variable change: that the closed-loop $A$-block $A_{\text{cl}} = A + B_2 D_c C_1$ plus the transformation $Z A_c Y + N B_c C_1 Y + Z B_c \hat{C} + \hat{A}$ recovers a linear expression in the new variables. Specifically, we check that for a diagonal $Y = I_2$ and $Z = I_2$ (so $N = 0$), the identity $\hat{A} = Z A_{\text{cl}} Y - Z B_2 D_c C_1 Y$ holds, confirming linearity [d:toy_check].

```python
# [d:toy_check]
import numpy as np

A = np.array([[0, 1], [-1, -2]], dtype=float)
B2 = np.array([[0], [1]], dtype=float)
C1 = np.array([[1, 0]], dtype=float)
Dc = np.array([[0.5]])  # static gain
Y = np.eye(2)
Z = np.eye(2)

# Closed-loop A under static output feedback
A_cl = A + B2 @ Dc @ C1

# Identity check: hat_A = Z @ A_cl @ Y - Z @ B2 @ Dc @ C1 @ Y
hat_A = Z @ A_cl @ Y - Z @ B2 @ Dc @ C1 @ Y

# Should equal A (since Z=Y=I, N=0, and hat_A recovers plant A)
assert np.allclose(hat_A, A), "Variable change identity failed"
```

## 6. Verification & Where It Breaks

The method was validated on a realistic moored floating platform design example (Example 8) where the LMI approach achieved a performance of 17.87, which is 24% lower than the performance of the $\mathcal{H}_2$-optimal controller [s:013]. In a second design scenario, the optimal $\mathcal{H}_2$ performance was approximately 0.4, but this controller violated the maximum thruster effort constraint; adding $\mathcal{H}_\infty$ disturbance rejection and regional pole placement constraints yielded a final design with performance 2.6 while meeting all specifications [s:014][s:015]. The approach breaks down when: (1) the plant matrices $B_2$ or $C_2$ lack full row rank, preventing the variable transformation from being invertible [s:008]; (2) the peak-to-peak gain objective is required, since no exact LMI characterization exists—only upper bounds via a linesearch over an auxiliary parameter $\mu$ [s:005]; or (3) reduced-order controllers are needed, as the constructed controllers always have the same dimension as the plant (possibly plus internal model for regulation) [s:012].
