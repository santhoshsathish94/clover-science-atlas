---
schema_version: '2.1'
id: W1885639605
kind: solved_problem
title: 'The coordination of arm movements: an experimentally confirmed mathematical
  model'
year: 1985
streams:
- neuroscience
solved_by: Human
epistemic_status: replicated
distillation_status: trusted
source_tier: A
license: cc-by-nc-sa
source_sha256: 3b5ac868637693b7955264f2ce62974c8f17ffba6e9e3a6c33347391b2221a59
one_sentence_insight: Voluntary planar arm movements are planned in Cartesian hand-space
  by minimizing the integral of squared jerk, yielding a unique fifth-order polynomial
  trajectory that matches real movement kinematics.
the_trick: Instead of modeling joint torques or neural input signals, Flash and Hogan
  defined a single scalar cost function—the time-integral of squared jerk magnitude
  of the hand—and solved the resulting dynamic optimization problem. The unique optimal
  trajectory automatically reproduces bell-shaped speed profiles, curvature–velocity
  coupling, and via-point timing without any additional assumptions about neural commands.
counterfactual: Without this minimum-jerk principle, curved and straight movements
  would each require separate ad-hoc trajectory generators, and the observed invariance
  under translation, rotation, time scaling, and amplitude scaling would remain unexplained.
  No single unifying criterion could generate all observed movement features from
  one optimization principle.
enabling_conditions:
- Variational calculus (Euler–Lagrange equations) applicable to the jerk-integral
  cost function
- Fixed boundary conditions at start and end (position, zero velocity, zero acceleration)
  yielding six constraints per Cartesian coordinate
- Cartesian (extracorporeal) hand-space coordinates rather than joint-angle coordinates
- Lagrange multiplier framework for handling interior via-point equality constraints
problem_structure:
  objects: Two-dimensional Cartesian hand-position functions x(t) and y(t) parameterized
    over movement duration T_f, along with their time derivatives (velocity, acceleration,
    jerk).
  unknown: The optimal time-parameterized hand trajectory (position as a function
    of time) in each Cartesian coordinate that minimizes the jerk cost subject to
    boundary conditions.
  constraints: Fixed start and end positions; zero velocity and zero acceleration
    at both endpoints (six boundary conditions per coordinate); optional interior
    via-point equality constraints; solution must be a smooth function of time.
  objective: Minimize C = integral from 0 to T_f of (x'''(t)^2 + y'''(t)^2) dt, the
    time-integral of squared jerk magnitude of the hand.
  regime: Finite-duration, single-planar voluntary arm movements in the range of hundreds
    of milliseconds to a few seconds, with moderate to large amplitudes.
  invariants: The optimal trajectory is invariant under translation, rotation, time
    scaling, and amplitude scaling of the movement; the solution is always a fifth-order
    polynomial in time for each Cartesian coordinate.
failed_attempts:
- approach: Neural input signal specification models
  operator_class: prior_heuristic
  failure_class: non_identifiability_or_confounding
  why_it_failed: Models that attempted to explain movement kinematics by specifying
    the form of neural input signals could not account for the observed invariance
    of hand trajectories under coordinate transformations, because the mapping from
    neural commands to Cartesian hand paths is many-to-one and confounded by musculoskeletal
    redundancy.
  span: s:009
- approach: Joint-level torque pattern models
  operator_class: prior_heuristic
  failure_class: expressiveness_bottleneck
  why_it_failed: Models operating at the joint-torque level could not reproduce the
    observed Cartesian hand-path invariance and required separate trajectory generators
    for each movement type, lacking a single unifying criterion function.
  span: s:009
- approach: Sequential stroke models (e.g., handwriting)
  operator_class: prior_heuristic
  failure_class: missing_observable
  why_it_failed: Models of sequential strokes did not clarify how succeeding strokes
    overlap in time and offered no explanation for the isochrony principle—the empirical
    observation that submovements tend to take roughly equal time—leaving a key observable
    phenomenon unaccounted for.
  span: s:008
operator_interface:
  requires:
  - A scalar objective functional defined as the time-integral of a squared higher-order
    derivative of a Cartesian trajectory
  - Fixed boundary conditions (position, velocity, acceleration) at start and end
    of the movement interval
  - A known or specified movement duration T_f
  produces:
  - A unique closed-form polynomial trajectory (per Cartesian coordinate) minimizing
    the chosen derivative-order cost
  - Bell-shaped velocity profiles with peaks and minima determined solely by boundary
    geometry and duration
  - Predicted via-point timing ratios from interior-constraint optimization
  conflicts_with:
  - Tasks requiring non-smooth or discontinuous trajectories (e.g., impulsive contacts)
  - Systems where the cost functional is not convex in the trajectory derivatives
    (multiple local minima)
  - Movements where boundary conditions at endpoints are not fixed or are time-varying
operator_card:
  operator_class: variational_or_energy_minimization
  abstract_form: 'Define a scalar cost as the integral of a squared higher-order time-derivative
    of a trajectory in Cartesian coordinates, then solve the resulting Euler–Lagrange
    boundary-value problem to obtain a unique smooth polynomial trajectory that reproduces
    observed kinematic features without specifying intermediate control signals.

    '
  before_state: 'A multijoint system with known start and end positions in a Cartesian
    workspace and a specified movement duration, but no principled criterion for selecting
    among the infinite family of kinematically feasible trajectories connecting them.

    '
  obstacle: 'The space of feasible trajectories is underdetermined—infinitely many
    paths satisfy the boundary conditions—and prior approaches required separate ad-hoc
    generators for each movement type (straight, curved, via-point), with no unifying
    criterion and no coordinate-free formulation.

    '
  transformation: 'Impose a scalar objective C = ∫ |d^n x/dt^n|^2 dt (here n=3, jerk)
    over the full movement interval, apply variational calculus to derive the Euler–Lagrange
    equations (a 2n-th order ODE whose general solution is a polynomial of degree
    2n−1), and solve the resulting two-point boundary-value problem with fixed position,
    velocity, and acceleration at both endpoints; for via-point constraints, augment
    with Lagrange multipliers allowing co-state discontinuities at interior points.

    '
  invariant_exploited: 'The minimum-jerk cost is invariant under translation, rotation,
    uniform time scaling, and amplitude scaling of the Cartesian trajectory, ensuring
    that the optimal path shape depends only on the geometric relationship between
    start, end, and any via-points—not on the coordinate frame or joint configuration
    used to execute it.

    '
  cost_paid: 'The solution is a fixed-degree polynomial determined entirely by boundary
    conditions, so it cannot represent submovements, reactive corrections, or endpoint
    irregularities (e.g., terminal "hooks"); the smoothness order n must be chosen
    a priori, and higher-order costs increase the polynomial degree and the number
    of boundary conditions needed.

    '
  preconditions:
  - The trajectory is parameterized in a Cartesian (extracorporeal) coordinate system,
    not joint angles
  - Start and end positions (and optionally velocity and acceleration) are fixed and
    known
  - Movement duration T_f is specified or estimable
  - The cost functional is a positive-definite quadratic form in the chosen derivative
    order
  failure_modes:
  - Terminal submovements or corrections near the target produce small irregularities
    not captured by the single-polynomial solution
  - When multiple via-points or obstacle constraints are dense, the piecewise-polynomial
    solution may require many Lagrange multipliers and become computationally or neurally
    implausible
  - If the true cost functional includes higher-order or cross-derivative terms (e.g.,
    jerk squared plus torque squared), the pure minimum-jerk polynomial is no longer
    optimal
sources:
- id: W1885639605
  title: 'The coordination of arm movements: an experimentally confirmed mathematical
    model'
  url: https://doi.org/10.1523/jneurosci.05-07-01688.1985
solves:
- P-the-coordination-of-arm-movements-an-experimentally-conf
uses:
- variational_calculus_euler_lagrange
- polynomial_boundary_value_solution
- lagrange_multiplier_interior_constraints
breaks_obstacle:
- ad_hoc_trajectory_generation_per_movement_type
- joint_space_coordinate_dependence_of_planned_paths
depends_on: []
combines_with: []
provenance:
  domain_engineer:
    role: eng-15
    exec_on: eng-15
    box: BoxD
    port: '19015'
    tok_s: 67.35
  clarity_editor:
    role: eng-08
    exec_on: eng-13
    box: BoxD
  operator_normalizer:
    role: eng-10
    exec_on: eng-00
    box: BoxA
  intake_triage:
    role: eng-11
    exec_on: eng-01
    box: BoxA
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
experimental_model: observational_or_computational
---

## 0. One-Sentence Insight & The Trick
- **One-Sentence Insight:** Voluntary planar arm movements are planned in extracorporeal (Cartesian) hand-space by minimizing the integral of squared jerk (rate of change of acceleration), yielding a unique fifth-order polynomial trajectory that matches both qualitative shape and quantitative speed profiles of real movements [s:001][s:002].
- **The Trick:** Instead of modeling joint torques or neural commands, define a single scalar objective function—the time-integral of squared jerk magnitude of the hand—and solve the resulting dynamic optimization problem; the unique optimal trajectory automatically reproduces bell-shaped speed profiles, curvature–velocity coupling, and via-point timing without any additional assumptions about neural input signals [s:001][s:009].
- **Counterfactual:** Without this minimum-jerk principle, curved and straight movements would each require separate, ad-hoc trajectory generators, and the observed invariance under translation, rotation, time scaling, and amplitude scaling would remain unexplained [s:004][s:010].

## 1. What Was the Problem?
Voluntary human arm movements in a horizontal plane exhibit smooth, curved hand paths with one or more peaks in tangential velocity, and minima in speed that temporally coincide with peaks in curvature [s:002]. Prior to this work, no single mathematical principle could predict both the qualitative shape and the quantitative timing details of such multijoint movements [s:001]. The challenge was to formulate a model that, given only the extracorporeal start and end positions and the movement duration, could generate trajectories matching real hand paths, speed profiles, and acceleration components across straight, curved, via-point, and obstacle-avoidance paradigms [s:004][s:005]. The model also needed to explain why hand trajectories are planned in Cartesian coordinates rather than in terms of individual joint rotations [s:002].

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)
Earlier models attempted to explain movement kinematics by specifying the form of neural input signals or by modeling joint-level torque patterns, but these approaches could not account for the observed invariance of hand trajectories under coordinate transformations [s:009]. Models of sequential strokes (e.g., in handwriting) did not clarify how succeeding strokes overlap in time, nor did they offer any explanation for the isochrony principle—the empirical observation that submovements tend to take roughly equal time [s:008]. The bottleneck was the absence of a single, unifying criterion function that could generate all observed movement features—straight lines, curves, via-point detours, and obstacle avoidance—from one optimization principle, without requiring separate trajectory generators for each movement type [s:010][s:008].

## 3. What Solution Worked
Flash and Hogan defined the objective function as the integral over the entire movement of the squared magnitude of jerk (the rate of change of acceleration) of the hand, and applied dynamic optimization theory to find the unique trajectory minimizing this cost [s:001]. The solution is a fifth-order polynomial in time for each Cartesian coordinate: $x(t) = a_0 + a_1 t + a_2 t^2 + a_3 t^3 + a_4 t^4 + a_5 t^5$ and similarly for $y(t)$, with coefficients determined by boundary conditions (position and zero acceleration at start and end) [s:012][s:015]. For curved movements through a via point, the problem becomes an optimal control problem with interior point equality constraints, solved by allowing discontinuities in the co-state variables (Lagrange multipliers) at the via point [s:015]. This single criterion function, with appropriate boundary conditions, generates all observed movement types without any assumption about neural input signals [s:009][s:010].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)
1. **Define the cost function.** The objective is $C = \int_0^{T_f} (\dddot{x}^2 + \dddot{y}^2)\,dt$, the integral of squared jerk magnitude over the movement duration [s:012].
2. **Apply variational calculus.** The Euler–Lagrange equations for this cost yield fourth-order differential equations whose general solution is a fifth-order polynomial in $t$ for each coordinate [s:012].
3. **Impose boundary conditions.** For unconstrained point-to-point movements: position is fixed at start and end; acceleration (and higher derivatives) are zero at both endpoints, giving six conditions per coordinate that uniquely determine the six polynomial coefficients [s:014].
4. **Handle via-point constraints.** For curved movements through an intermediate target, the problem is augmented with interior point equality constraints using Lagrange multipliers, allowing discontinuities in co-state variables at the via point [s:015].
5. **Predict kinematics.** The resulting fifth-order polynomials produce bell-shaped tangential velocity profiles with a single peak for straight movements, and two peaks with a velocity minimum coinciding with maximum curvature for curved movements—matching experimental data [s:003][s:004].
6. **Predict via-point timing.** The model predicts that the ratio $t_1/(t_1+t_2)$ (time to via point over total time) should be roughly 0.5 for most via-point distances, a prediction confirmed by measurements [s:006][s:013].
7. **Validate across paradigms.** Simulated trajectories were compared to measured hand paths, speeds, and acceleration components for unconstrained, curved, via-point, and obstacle-avoidance movements, with the model accounting for the majority of kinematic features [s:006][s:007][s:008].

## 5. Concrete Walkthrough / Core Equation
Consider a 1-D minimum-jerk movement from $x=0$ to $x=1$ over $T_f=1$ second, with boundary conditions $x(0)=0$, $x(1)=1$, $\dot{x}(0)=\dot{x}(1)=0$, $\ddot{x}(0)=\ddot{x}(1)=0$ [s:014]. The unique solution is $x(t) = 10t^3 - 15t^4 + 6t^5$, a fifth-order polynomial [s:012]. Its jerk $\dddot{x}(t) = 60 - 360t + 360t^2$ integrates to the minimum cost. We verify that this polynomial satisfies all boundary conditions and that the velocity $\dot{x}(t) = 30t^2 - 60t^3 + 30t^4$ peaks at $t=0.5$ with value $V_{\max} = 1.875$ [d:toy_check].

```python
# [d:toy_check]
import sympy as sp

t = sp.symbols('t')
x = 10*t**3 - 15*t**4 + 6*t**5

# Boundary conditions: position
assert x.subs(t, 0) == 0, "x(0) != 0"
assert x.subs(t, 1) == 1, "x(1) != 1"

# Boundary conditions: velocity (first derivative)
xd = sp.diff(x, t)
assert xd.subs(t, 0) == 0, "x'(0) != 0"
assert xd.subs(t, 1) == 0, "x'(1) != 0"

# Boundary conditions: acceleration (second derivative)
xdd = sp.diff(x, t, 2)
assert xdd.subs(t, 0) == 0, "x''(0) != 0"
assert xdd.subs(t, 1) == 0, "x''(1) != 0"

# Peak velocity at t = 1/2 equals 15/8
v_max = xd.subs(t, sp.Rational(1, 2))
assert v_max == sp.Rational(15, 8), f"V_max = {v_max}, expected 15/8"

# Minimum jerk cost: integral of jerk^2 over [0,1] equals 720
xddd = sp.diff(x, t, 3)
cost = sp.integrate(xddd**2, (t, 0, 1))
assert cost == 720, f"Cost = {cost}, expected 720"
```

## 6. Verification & Where It Breaks
The model was validated against measured hand trajectories across four experimental paradigms: unconstrained straight movements, curved movements along guides, via-point movements, and obstacle-avoidance movements [s:005][s:007]. Predicted hand paths, speed profiles, and acceleration components closely matched measured data in all cases [s:006][s:008]. The predicted via-point timing ratio $t_1/(t_1+t_2)$ versus $d_1/(d_1+d_2)$ showed strong agreement with measurements, with residual errors remaining small across the full range of via-point distances [s:013]. However, a few fine-grained details were not captured: the first velocity peak tends to be higher than predicted in certain movements, and small irregularities ("hooks") appear in hand path and speed as the hand approaches the goal target [s:007]. These discrepancies suggest that while the minimum-jerk principle captures the dominant organizing principle of arm movements, residual variability may arise from motor noise or slight changes in perceived target locations [s:011].
