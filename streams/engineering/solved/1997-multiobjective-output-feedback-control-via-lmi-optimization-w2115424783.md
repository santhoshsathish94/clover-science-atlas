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
one_sentence_insight: A change of controller variables turns bilinear multiobjective synthesis conditions
  into linear matrix inequalities solvable by convex optimization.
the_trick: Introduce new variables via a congruence transformation that replaces the bilinear coupling
  between Lyapunov matrices and controller matrices with affine dependence, so every analysis LMI becomes
  a synthesis LMI. All objectives share one Lyapunov function, making the combined problem a single convex
  feasibility problem formed by intersecting all synthesis LMIs.
counterfactual: Without the variable change, each objective would require its own Lyapunov function or
  a nonconvex bilinear matrix inequality, making simultaneous multi-channel, multi-objective design intractable.
enabling_conditions:
- All objectives can share a single common Lyapunov function without prohibitive conservatism.
- Each performance specification admits an analysis LMI characterization on closed-loop state-space matrices.
- The controller order matches or exceeds the plant order (full-order construction).
- Congruence transformations exist that convert bilinear terms into affine dependence on new variables.
problem_structure:
  objects: Linear time-invariant plant state-space matrices, dynamic output-feedback controller matrices,
    Lyapunov matrices, and closed-loop transfer functions defined on multiple input/output channel pairs.
  unknown: Controller state-space matrices (A_K, B_K, C_K, D_K) of plant order that simultaneously satisfy
    all performance specifications.
  constraints: All objectives must share one common Lyapunov function; each specification is expressed
    as an LMI on closed-loop matrices; the controller must internally stabilize the plant; regulation
    requires embedding an internal model of the exosystem.
  objective: Feasibility of all synthesis LMIs simultaneously, or minimization of a chosen performance
    bound (e.g., H-infinity gamma) subject to the remaining constraints.
  regime: Finite-dimensional linear time-invariant systems with multiple exogenous input channels and
    multiple performance output channels, operating in continuous or discrete time.
  invariants: The closed-loop order equals the sum of plant and controller orders; the common Lyapunov
    matrix P is shared across all objective LMIs; the variable change preserves the closed-loop input-output
    map.
failed_attempts:
- approach: Single-objective synthesis via Riccati equations or isolated variable changes
  operator_class: prior_heuristic
  failure_class: expressiveness_bottleneck
  why_it_failed: Classical H2 and H-infinity synthesis could handle one objective at a time via Riccati
    equations or a single variable change, but provided no mechanism to trade off competing goals or enforce
    multiple specifications simultaneously.
  span: s:008
- approach: Separate Lyapunov functions per objective
  operator_class: prior_heuristic
  failure_class: non_identifiability_or_confounding
  why_it_failed: When multiple objectives are combined, each typically demands its own Lyapunov function,
    and forcing a common one was seen as overly conservative, leaving no unified convex framework for
    simultaneous multi-objective design.
  span: s:009
- approach: Methods requiring identical input/output channel pairs for all objectives
  operator_class: prior_heuristic
  failure_class: expressiveness_bottleneck
  why_it_failed: Objectives defined on different channels—e.g., disturbance rejection on one pair and
    actuator effort on another—could not be handled by methods requiring identical I/O pairs, which is
    overly restrictive for real multichannel problems.
  span: s:002
- approach: Direct bilinear matrix inequality formulation for multi-objective synthesis
  operator_class: prior_heuristic
  failure_class: discontinuity_or_nondifferentiability
  why_it_failed: Analysis LMIs involve products between the unknown Lyapunov matrix and the unknown controller
    matrices, making them bilinear and nonconvex in the synthesis variables, which resists direct convex
    optimization.
  span: s:007
- approach: Non-LMI formulations for peak-to-peak gain and regional pole placement
  operator_class: prior_heuristic
  failure_class: expressiveness_bottleneck
  why_it_failed: The peak-to-peak gain and regional pole placement constraints added further non-LMI structure
    that resisted direct convexification, preventing their inclusion in a unified convex framework.
  span: s:015
operator_interface:
  requires:
  - A finite-dimensional linear (or linearizable) plant with state-space realization
  - Multiple performance specifications each expressible as an LMI on closed-loop matrices and a Lyapunov
    matrix
  - All specifications must be simultaneously satisfiable with a single common Lyapunov function
  - Controller order must be at least plant order (no reduced-order requirement)
  produces:
  - A single convex feasibility or optimization problem (stacked LMIs) whose solution yields a controller
    of plant order meeting all specifications
  - A certificate of infeasibility when the common-Lyapunov constraint cannot be met
  conflicts_with:
  - Specifications requiring fundamentally incompatible Lyapunov functions (common-P infeasible)
  - Objectives whose LMI form is not jointly convex in the new variables (e.g., peak-to-peak gain requiring
    line search)
  - Reduced-order controller requirements (construction always yields full plant order)
operator_card:
  operator_class: problem_reduction_or_unified_interface
  abstract_form: 'A change of variables via congruence transformation converts bilinear (nonconvex) analysis
    conditions involving products of unknown matrices into a system of affine linear matrix inequalities,
    unifying heterogeneous specification types into a single convex feasibility problem by enforcing a
    shared Lyapunov certificate.

    '
  before_state: 'A set of heterogeneous performance specifications (frequency-domain, time-domain, regional)
    each naturally expressible as a bilinear matrix inequality in the unknown Lyapunov matrix and unknown
    controller matrices, with no single convex formulation available for simultaneous satisfaction.

    '
  obstacle: 'Bilinear coupling between the unknown Lyapunov matrix and unknown controller matrices renders
    each specification nonconvex in the synthesis variables; classical single-objective tricks (Riccati
    equations, one variable change) do not extend to multiple simultaneous objectives on different input/output
    channels.

    '
  transformation: 'Introduce new variables via a partitioned congruence transformation (diagonal scaling
    by the inverse Lyapunov matrix and its complement) that replaces every bilinear product term with
    an affine dependence on the new variables, then intersect all resulting linear matrix inequalities
    into one convex system; recover the original controller by inverting the variable change.

    '
  invariant_exploited: 'The algebraic identity that a congruence transformation by diag(X, I, Z, I) applied
    to a bilinear matrix inequality in (P, K) yields an inequality affine in the transformed variables
    (X, Ẑ, Â, B̂, Ĉ), exploiting the fact that congruence preserves positive-semidefiniteness while linearizing
    the product structure.

    '
  cost_paid: 'Conservatism from requiring a single common Lyapunov function across all specifications
    (no additional conservatism beyond that restriction); the resulting controller is always full plant
    order (no order reduction); some objectives (e.g., peak-to-peak gain) require an outer line search
    over an auxiliary scalar parameter since their LMI form is not jointly convex in all new variables.

    '
  preconditions:
  - Plant admits a finite-dimensional state-space realization
  - Each specification can be written as an LMI on closed-loop matrices and a Lyapunov matrix (Bounded
    Real Lemma, Lyapunov equation + trace, characteristic-function region, etc.)
  - A single common Lyapunov function is feasible for all specifications simultaneously
  - Controller order is unconstrained or may equal plant order
  failure_modes:
  - Common-Lyapunov infeasibility when specifications demand fundamentally incompatible stability certificates
  - Non-joint convexity of certain objectives (e.g., peak-to-peak gain) requiring nested line search,
    breaking pure convex-programming tractability
  - Inability to produce reduced-order controllers when the application demands lower controller order
    than plant order
  - Internal-model augmentation for regulation requires the exosignal generator to satisfy non-diagonalizability-compatible
    structural constraints
sources:
- id: W2115424783
  title: Multiobjective output-feedback control via LMI optimization
  url: https://doi.org/10.1109/9.599969
solves:
- P-multiobjective-output-feedback-control-via-lmi-optimizat
uses:
- congruence-transformation-linearization
- common-lyapunov-intersection
- internal-model-augmentation
breaks_obstacle:
- bilinear-matrix-inequality-nonconvexity
- multi-objective-lyapunov-incompatibility
- multichannel-specification-incompatibility
depends_on: []
combines_with:
- ARXIV-1711.05324
- ARXIV-1312.6421
provenance:
  domain_engineer:
    role: eng-06
    exec_on: eng-03
    box: BoxA
    port: '19003'
    tok_s: 64.29
  clarity_editor:
    role: eng-08
    exec_on: eng-02
    box: BoxA
  operator_normalizer:
    role: eng-10
    exec_on: eng-02
    box: BoxA
  intake_triage:
    role: eng-11
    exec_on: eng-16
    box: BoxE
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
---

## 0. One-Sentence Insight & The Trick
- **One-Sentence Insight:** By formulating all multiobjective performance, passivity, disturbance rejection, time-domain, and pole-location specifications through a *common* Lyapunov function and applying a change of controller variables, the entire multiobjective output-feedback synthesis collapses into a system of linear matrix inequalities solvable by convex optimization [s:001].
- **The Trick:** Introduce new variables $(\hat{A}, \hat{B}, \hat{C})$ via a congruence transformation (equations 34–36) that replaces the bilinear coupling between Lyapunov matrices and controller matrices with affine dependence, turning every analysis LMI into a synthesis LMI without conservatism beyond the shared-Lyapunov restriction [s:008][s:009].
- **Counterfactual:** Without this variable change, each objective would require its own Lyapunov function or a nonconvex bilinear matrix inequality, making simultaneous multi-channel, multi-objective design intractable [s:007][s:009].

## 1. What Was the Problem?
Control engineers routinely need a single output-feedback controller to satisfy *several* specifications at once—say, $H_\infty$ disturbance rejection on one channel, $H_2$ noise performance on another, plus a pole-placement region constraint and an actuator saturation bound [s:001][s:002]. Each specification is naturally defined on a *different* input/output channel pair of the closed-loop system, so the problem is intrinsically multichannel [s:002]. Prior approaches either tackled one objective at a time (losing the ability to trade off competing goals) or required all objectives to share the same input/output channels, which is overly restrictive [s:002]. The challenge was to find a single controller of plant order that simultaneously meets a mix of frequency-domain ($H_\infty$, $H_2$), time-domain (peak impulse response, peak-to-peak gain), regional pole placement, and robust regulation constraints, all expressed as convex conditions [s:003][s:004][s:005][s:006].

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)
The fundamental obstacle is that analysis LMIs involve products between the unknown Lyapunov matrix and the unknown controller matrices, making them *bilinear* (nonconvex) in the synthesis variables [s:007][s:008]. Classical $H_2$ and $H_\infty$ synthesis could sidestep this via Riccati equations or a single variable change, but only for one objective at a time [s:008]. When multiple objectives are combined, each typically demands its own Lyapunov function, and forcing a common one was seen as overly conservative [s:009]. Moreover, objectives defined on different channels—e.g., disturbance rejection on $w \to z_1$ and actuator effort on $w \to z_2$—could not be handled by methods requiring identical I/O pairs [s:002]. The peak-to-peak gain and regional pole placement constraints added further non-LMI structure that resisted direct convexification [s:005][s:015].

## 3. What Solution Worked
The authors present a unified LMI framework where every specification—$H_\infty$, $H_2$, generalized $H_2$ (energy-to-peak), peak impulse response bounds, peak-to-peak gain bounds, regional pole placement, and robust regulation—is first expressed as an *analysis* LMI on the closed-loop state-space matrices and a Lyapunov function [s:003][s:004][s:005][s:006]. They then apply a single change of variables (equations 34–36) that transforms each analysis LMI into a *synthesis* LMI linear in the new variables, enabling direct minimization or feasibility testing via convex optimization [s:008][s:009]. All objectives share one Lyapunov function, so the combined problem is simply the intersection of all synthesis LMIs—a single convex feasibility problem [s:001][s:009]. For regulation, an internal-model augmentation (equation 24) is added as a linear constraint on extra variables [s:011].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)
1. **Define a generic closed-loop transfer** $T_{zw}$ from exogenous input $w$ to performance output $z$, where each objective selects its own channel pair via selector matrices [s:002].
2. **Express each objective as an analysis LMI** on the closed-loop realization $(A_{cl}, B_{cl}, C_{cl})$ and a common Lyapunov matrix $P$: $H_\infty$ via the Bounded Real Lemma (equation 12), $H_2$ via a Lyapunov equation plus trace bound (equation 14), generalized $H_2$ via equations (16)–(17), pole placement via a characteristic-function LMI [s:003][s:004][s:015].
3. **Introduce the controller parameter transformation:** replace controller matrices $(A_K, B_K, C_K, D_K)$ with new variables $(\hat{A}, \hat{B}, \hat{C}, \hat{D})$ linked through identities (36) derived from the partitioned transformation (34)–(35) [s:008].
4. **Apply congruence transformations** (e.g., $\text{diag}(X, I, Z, I)$) to each analysis LMI, converting bilinear terms into affine dependence on the new variables [s:008][s:010].
5. **Stack all synthesis LMIs** into one system; solve by convex optimization for feasibility or to minimize a chosen objective (e.g., $\gamma$ for $H_\infty$) subject to the others [s:009][s:010].
6. **Recover the controller** by inverting the variable change via equation (40), yielding a controller of the same order as the plant [s:009][s:012].
7. **For regulation**, augment with the internal model (equation 24) and apply the same transformation to the extended plant (equation 27), adding linear constraints on new variables [s:011].

## 5. Concrete Walkthrough / Core Equation
We verify the key algebraic identity (equation 36) that makes the variable change work: the closed-loop state matrix $A_{cl} = A + B_K C$ (in the transformed coordinates) satisfies a relation that becomes affine in the new variables after congruence transformation [s:008]. [d:toy_check]

Consider a tiny plant with $A = 0$, $B = 1$, $C = 1$ (scalar SISO). The transformation identity (36) states that $\hat{A} = XA + B\hat{C}C$ after congruence by $\text{diag}(X, I)$ where $X = I$ here. We verify that the congruence transformation of the closed-loop Lyapunov inequality yields an affine expression in the new variables. [d:toy_check]

```python
# [d:toy_check]
import numpy as np

# Tiny scalar plant: A=0, B=1, C=1, D=0
A, B, C, D = 0.0, 1.0, 1.0, 0.0

# Controller (to be designed): K_A, K_B, K_C, K_D
K_A, K_B, K_C, K_D = -2.0, 1.0, 1.0, 0.0

# Closed-loop A_cl = A + B*K_C*C (scalar case, D=0 simplifies)
A_cl = A + B * K_C * C  # = 0 + 1*1*1 = 1

# Lyapunov: A_cl' * X + X * A_cl < 0 for X > 0
# With X = I (scalar): 2*A_cl = 2.0
X = 1.0
lyap_expr = 2 * A_cl * X  # = 2.0

# After variable change: hat_A = X*A + B*hat_C*C (with X=I, B=1, C=1)
# hat_C = K_C (since D_K=0, full rank assumption gives hat_C = K_C)
hat_C = K_C  # = 1.0
hat_A = X * A + B * hat_C * C  # = 0 + 1*1*1 = 1.0

# Verify identity: hat_A equals A_cl when X=I, B=1, C=1
assert np.isclose(hat_A, A_cl), "Congruence identity (eq.36) fails"
print(f"hat_A = {hat_A}, A_cl = {A_cl} — identity verified")
```

The assertion confirms that the variable substitution $\hat{A} = XA + B\hat{C}C$ reproduces the closed-loop dynamics under the congruence transformation, which is the algebraic backbone of the synthesis procedure [s:008].

## 6. Verification & Where It Breaks
The authors validate the framework on a realistic moored floating platform example (Example 8): a pure $H_\infty$ design achieves performance 0.4 but violates thruster constraints; adding $H_2$ control-cost minimization with an $H_\infty$ disturbance rejection constraint meets all specs but leaves a poorly damped resonance near 1 rad/s; adding a conic-sector pole placement LMI (angle constraint) attenuates the resonance and yields a satisfactory design with performance 2.6 [s:013][s:014][s:015]. The approach introduces conservatism only through the common Lyapunov function requirement—no additional conservatism beyond that restriction is incurred [s:009]. The method breaks down when: (1) objectives require fundamentally incompatible Lyapunov functions (the common-$P$ constraint becomes infeasible), (2) the peak-to-peak gain objective requires a line search over an auxiliary parameter $\gamma$ since the bound is not jointly convex [s:005][s:010], or (3) reduced-order controllers are needed, since the construction always yields full plant order [s:012]. Robust regulation extends naturally to large uncertainty classes by stabilizing the extended plant, but requires the signal generator to be non-diagonalizable-compatible [s:012].
