---
schema_version: '2.1'
id: ARXIV-1608.01828
kind: solved_problem
title: Energy-Efficient UAV Communication With Trajectory Optimization
year: 2017
streams:
- engineering
solved_by: Human
epistemic_status: theoretical
distillation_status: trusted
source_tier: A
license: OA-Verified
source_sha256: b7d0cbf20a162460a6a84d3b8104c3fa5ce9b2d5daae9270f170b7cba2afc8e5
one_sentence_insight: Jointly optimizing UAV flight speed and turning radius on a
  circular orbit yields strictly positive, duration-independent energy efficiency,
  unlike hovering or straight-line flight which both drive efficiency to zero.
the_trick: Derive a physics-grounded propulsion energy model that depends on both
  speed and acceleration (not just speed), then show that for a circular trajectory
  the optimal speed decouples from the radius and equals the energy-minimum speed
  V_em = (c2/(3c1))^(1/4). This decoupling reduces the energy-efficiency maximization
  to a single-variable problem in z = r² whose objective vanishes at both endpoints,
  guaranteeing a finite positive optimum always exists.
counterfactual: Without the full velocity-and-acceleration energy model, the centrifugal
  drag penalty c2‖a‖²/‖v‖² is invisible, making tight slow turns appear free and leading
  one to conclude that hovering or minimum-power straight-line flight are viable energy-efficient
  strategies. Both strategies actually yield vanishing bits-per-Joule as mission duration
  grows, so the optimization problem becomes unsolvable without the acceleration-aware
  model.
enabling_conditions:
- Fixed-wing UAV with steady level flight so the aerodynamic propulsion model (parasitic
  + induced drag) applies
- Dominant line-of-sight free-space path-loss channel with constant altitude H
- Communication-related energy negligible compared to propulsion energy
- Constant UAV mass over the mission horizon
- Circular trajectory geometry centered at the ground terminal
problem_structure:
  objects: Continuous 3D trajectory q(t) of a fixed-wing UAV at constant altitude
    H, parameterized by velocity v(t) and acceleration a(t); ground terminal at the
    origin; free-space LoS channel gain dependent on distance.
  unknown: The optimal trajectory (speed profile and turning radius) that maximizes
    total throughput divided by total propulsion energy over a finite horizon T.
  constraints: Propulsion energy is an integral of c1‖v‖³ + c2‖a‖²/‖v‖² plus kinetic
    energy change; speed and acceleration are bounded; boundary conditions on position
    and velocity may be imposed; energy efficiency is a ratio of two integrals over
    the trajectory function (functional optimization).
  objective: Maximize energy efficiency (bits/Joule) defined as total communication
    throughput divided by total propulsion energy consumption over the mission duration
    T.
  regime: Finite mission duration T with fixed-wing aerodynamics; energy efficiency
    is duration-independent for circular orbits but vanishes as T→∞ for both rate-maximizing
    and energy-minimizing strategies.
  invariants: Optimal speed on a circular orbit equals V_em = (c2/(3c1))^(1/4) regardless
    of radius; energy efficiency for circular flight is independent of mission duration
    T; the single-variable efficiency function η(z) satisfies η(0)=0 and η(∞)=0.
failed_attempts:
- approach: Rate maximization (hover UAV at closest point to ground terminal)
  operator_class: prior_heuristic
  failure_class: asymptotic_or_regime_breakdown
  why_it_failed: Hovering requires zero velocity, which makes the induced drag term
    c2‖a‖²/‖v‖² diverge to infinity for fixed-wing UAVs, so energy consumption becomes
    infinite and energy efficiency collapses to zero.
  span: s:020
- approach: Energy minimization (fly straight at minimum-power speed V_em)
  operator_class: prior_heuristic
  failure_class: asymptotic_or_regime_breakdown
  why_it_failed: Straight-line flight at minimum power saturates throughput to a constant
    while energy grows linearly with mission duration T, so energy efficiency vanishes
    as T→∞.
  span: s:024
- approach: Prior UAV communication models ignoring propulsion energy or using speed-only
    energy models
  operator_class: prior_heuristic
  failure_class: expressiveness_bottleneck
  why_it_failed: Existing models either ignored propulsion energy entirely or considered
    only the speed parameter, missing the critical acceleration-dependent centrifugal
    drag penalty that makes turning flight energetically costly and fundamentally
    changes the optimal trajectory structure.
  span: s:007
- approach: Trajectory optimization with constant speed and heading-only optimization
    or genetic algorithms
  operator_class: prior_heuristic
  failure_class: expressiveness_bottleneck
  why_it_failed: Prior trajectory studies assumed constant speed and optimized only
    heading direction, or used heuristic search over visiting sequences, but none
    jointly considered the full propulsion energy model with both velocity and acceleration
    dependencies, leaving the true energy-efficiency trade-off unexplored.
  span: s:010
operator_interface:
  requires:
  - A convex or quasi-convex channel-gain function of distance (monotonically decreasing
    in distance) so that throughput is a concave function of the radial variable
  - A propulsion power model expressible as a sum of a superlinear speed term and
    an inverse-speed or acceleration-over-speed-squared term
  - Constant-altitude (or constant-parameter) constraint so that the energy model
    depends only on velocity and acceleration, not absolute position
  produces:
  - A strictly positive, duration-independent energy-efficiency lower bound for any
    mission duration T > 0
  - A decoupled optimal speed independent of the geometric parameter (radius), reducing
    a functional optimization to a single-variable problem
  - A sequence of convex subproblems whose KKT points converge to a local optimum
    of the original non-convex ratio functional
  conflicts_with:
  - Trajectories requiring significant speed variation where the constant-speed energy
    upper bound becomes loose
  - Domains where the communication or sensing energy is comparable to propulsion
    energy (the ratio objective no longer dominates)
  - Rotary-wing or non-level flight regimes where the parasitic-plus-induced drag
    model does not hold
operator_card:
  operator_class: variational_or_energy_minimization
  abstract_form: 'A ratio-of-integrals functional (throughput over energy) is minimized
    by exploiting a separability property that decouples the optimization variable
    into an independent inner minimization (yielding a closed-form optimal parameter)
    and an outer single-variable maximization over a geometric parameter, guaranteeing
    a finite positive optimum via boundary vanishing.

    '
  before_state: 'A continuous trajectory function to be optimized over a finite horizon,
    with a non-convex ratio objective coupling a concave throughput functional (depending
    on a geometric parameter) to a convex energy functional (depending on speed and
    acceleration).

    '
  obstacle: 'Both natural extremes—maximizing throughput (driving speed to zero) and
    minimizing energy (driving throughput to saturation)—yield vanishing efficiency
    as the horizon grows, because the ratio objective has no interior stationary point
    in the naive joint formulation.

    '
  transformation: '(1) Derive a physics-grounded energy model as a sum of a superlinear
    speed term and an acceleration-over-speed-squared term. (2) Restrict to a symmetric
    trajectory family (circular orbit) where the energy separates into a speed-only
    term and a geometry-only term, allowing the speed to be optimized in closed form
    independent of geometry. (3) Substitute the optimal speed back, reducing the ratio
    to a single-variable function of a squared geometric parameter that vanishes at
    both boundaries, guaranteeing a finite positive optimum by continuity. (4) For
    general constrained trajectories, discretize via linear state-space approximation,
    introduce slack variables to convexify norm constraints, and apply first-order
    Taylor underestimators to build a sequence of convex subproblems.

    '
  invariant_exploited: 'Separability of the energy functional into speed-dependent
    and geometry-dependent additive terms under a symmetric trajectory constraint,
    combined with the boundary-vanishing property of the reduced single-variable efficiency
    function (η(0) = 0, η(∞) = 0), which guarantees an interior maximum by the extreme
    value theorem.

    '
  cost_paid: 'Restriction to a symmetric trajectory family (circular orbit) sacrifices
    global optimality for the general case; the sequential convex optimization for
    general trajectories finds only a local KKT point and depends on initialization
    quality; the constant-speed energy upper bound used in the general formulation
    is tight only for constant-speed segments.

    '
  preconditions:
  - Energy model must decompose into additive speed-power and acceleration-power terms
    with known positive coefficients
  - Channel gain must be a monotonically decreasing function of distance so that throughput
    is concave in the geometric parameter
  - The trajectory must be restricted to a family where speed and geometry decouple
    (e.g., constant-speed circular orbit) for the closed-form decoupling to hold
  failure_modes:
  - If the energy model does not separate (e.g., position-dependent drag or wind),
    the speed-radius decoupling breaks and no closed-form optimal speed exists
  - If the channel gain is non-monotonic in distance (e.g., multipath fading), the
    reduced single-variable function may have multiple local optima or no interior
    maximum
  - For trajectories with large speed variation, the constant-speed energy upper bound
    becomes loose, degrading the quality of the sequential convex optimization solution
  - The sequential convex optimization converges to a local optimum only; poor initialization
    or highly non-convex constraint landscapes may yield suboptimal trajectories
sources:
- id: ARXIV-1608.01828
  title: Energy-Efficient UAV Communication With Trajectory Optimization
  url: https://doi.org/10.1109/twc.2017.2688328
solves:
- P-energy-efficient-uav-communication-with-trajectory-optim
uses:
- physics-grounded-propulsion-energy-model
- speed-radius-decoupling-via-separable-optimization
- sequential-convex-approximation-with-slack-and-taylor
breaks_obstacle:
- vanishing-efficiency-at-both-extremes
- non-convex-ratio-functional-over-continuous-trajectory
depends_on: []
combines_with:
- W1885639605
provenance:
  domain_engineer:
    role: eng-06
    exec_on: eng-06
    box: BoxB
    port: '19006'
    tok_s: 58.23
  clarity_editor:
    role: eng-08
    exec_on: eng-09
    box: BoxC
  operator_normalizer:
    role: eng-10
    exec_on: eng-06
    box: BoxB
  intake_triage:
    role: eng-11
    exec_on: eng-00
    box: BoxA
  faithfulness_auditor:
    role: eng-18
    exec_on: eng-17
    box: BoxE
    score: 5
  blind_critic:
    role: eng-16
    exec_on: eng-17
    box: BoxE
    score: 5
experimental_model: physical_or_computational_experiment
---

## 0. One-Sentence Insight & The Trick
- **One-Sentence Insight:** For a fixed-wing UAV communicating with a ground terminal, neither pure rate-maximization (hover at closest point) nor pure energy-minimization (fly at minimum-power speed in a straight line) yields good energy efficiency—both lead to vanishing bits/Joule as duration grows—so the key insight is to jointly optimize flight speed and turning radius on a circular orbit to achieve a strictly positive, duration-independent energy efficiency [s:002][s:020][s:025].
- **The Trick:** Derive a physics-grounded propulsion energy model as a function of speed and acceleration (not just speed), then show that for a circular trajectory the optimal speed decouples from the radius and equals the energy-minimum speed $V_{\text{em}} = (c_2/(3c_1))^{1/4}$, reducing the energy-efficiency maximization to a single-variable problem in $z = r^2$ that always has a finite positive optimum [s:022][s:030][s:031].
- **Counterfactual:** Without the full velocity-and-acceleration energy model, one would miss the centrifugal drag penalty $c_2 \|\mathbf{a}\|^2 / \|\mathbf{v}\|^2$ that makes tight, slow turns expensive, and would incorrectly conclude that hovering or straight-line flight at minimum power are viable energy-efficient strategies [s:018][s:019].

## 1. What Was the Problem?

A fixed-wing UAV communicates with a ground terminal (GT) over a finite time horizon $T$, and the goal is to maximize energy efficiency in bits/Joule by optimizing the UAV's trajectory [s:002][s:013]. UAV endurance is fundamentally limited by on-board energy due to size and weight constraints, making energy-efficient communication of paramount importance [s:005]. The problem requires jointly considering communication throughput (which favors staying close to the GT) and propulsion energy consumption (which penalizes slow or maneuvering flight) [s:006]. The UAV flies at constant altitude $H$ above the GT at the origin, with a free-space path-loss channel dominated by line-of-sight [s:014]. The total energy consumption includes communication-related energy and propulsion energy, but communication energy is much smaller and is ignored [s:016]. The propulsion energy depends on the UAV's velocity $\mathbf{v}(t)$ and acceleration $\mathbf{a}(t)$, not its absolute position [s:018]. The challenge is that the energy-efficiency objective is a ratio of two integrals over a continuous trajectory function, making it a difficult functional optimization problem [s:033].

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)

Prior work on UAV communication either ignored propulsion energy entirely or used heuristic energy models that considered only the speed parameter, missing the critical dependence on acceleration and heading changes [s:007][s:010]. Existing trajectory optimization studies assumed constant speed and optimized only heading direction, or used genetic algorithms for visiting sequences, but none jointly considered the full propulsion energy model with velocity and acceleration [s:010]. The paper shows that the two natural extremes—rate maximization and energy minimization—both fail: rate maximization drives the UAV to hover at zero speed, which for fixed-wing UAVs is impossible or infinitely energy-costly ($\bar{E}_{\text{rm}} \to \infty$), yielding vanishing energy efficiency [s:020][s:021]. Energy minimization drives the UAV to fly straight at the minimum-power speed $V_{\text{em}}$, but the resulting throughput saturates to a constant while energy grows linearly with $T$, so energy efficiency also vanishes as $T \to \infty$ [s:024][s:025]. The bottleneck was the lack of a physics-grounded energy model capturing both parasitic drag (cubic in speed) and induced drag (inversely proportional to speed), plus the centrifugal acceleration penalty for turning flight [s:019].

## 3. What Solution Worked

The paper's solution proceeds in three layers [s:002][s:009]. First, a theoretical propulsion energy model is derived from aerodynamic principles, expressing total energy as an integral of parasitic power ($c_1\|\mathbf{v}\|^3$) plus induced power ($c_2\|\mathbf{a}\|^2/\|\mathbf{v}\|^2$) plus a kinetic energy change term $\Delta_K$ [s:016][s:018]. Second, for a practical circular trajectory centered at the GT, the energy efficiency becomes independent of $T$, and the optimal speed is shown to be $V_{\text{em}} = (c_2/(3c_1))^{1/4}$ regardless of radius, reducing the problem to a single-variable optimization in $z = r^2$ that always has a finite positive optimum [s:029][s:030][s:031]. Third, for general constrained trajectories (with boundary conditions on position, velocity, and limits on speed and acceleration), the continuous problem is discretized via linear state-space approximation into a finite-dimensional problem, then solved by sequential convex optimization with slack variables and first-order Taylor underestimators to handle non-convexity, guaranteeing a local KKT-optimal solution [s:033][s:036][s:038][s:042].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)

1. **Derive the propulsion energy model.** For level flight, total energy is $E = \int_0^T (c_1\|\mathbf{v}\|^3 + c_2\|\mathbf{a}\|^2/\|\mathbf{v}\|^2)\,dt + \Delta_K$, where $c_1$ captures parasitic drag and $c_2$ captures lift-induced drag related to weight, wing area, and air density [s:016][s:017]. This model captures both speed-dependent and acceleration-dependent energy costs [s:018].

2. **Show both extremes fail.** Rate maximization gives $\mathbf{q}(t) = \mathbf{0}$ (hover), but $\mathbf{v} = \mathbf{0}$ makes energy infinite, so EE $\to 0$ [s:020][s:021]. Energy minimization gives straight flight at $V_{\text{em}}$, but throughput saturates while energy grows linearly in $T$, so EE $\to 0$ as $T \to \infty$ [s:024][s:025].

3. **Introduce circular trajectory.** For steady circular flight at radius $r$ and speed $V$, acceleration is purely centripetal ($\|\mathbf{a}\| = V^2/r$), and energy becomes $\bar{E}_{\text{cir}} = T(c_1 V^3 + c_2 V/r^2)$ [s:028][s:029]. Throughput is $\bar{R}_{\text{cir}} = BT\log_2(1 + \gamma_0/(r^2+H^2))$ [s:027].

4. **Decouple speed from radius.** The numerator of EE depends only on $r$, while the denominator is minimized over $V$ independently, giving $V^* = V_{\text{em}}$ for any $r$ [s:030]. Substituting back and setting $z = r^2$ reduces EE maximization to a single-variable problem $\max_z \eta(z)$ with $\eta(0) = 0$ and $\eta(\infty) = 0$, guaranteeing a finite positive optimum [s:031].

5. **Handle general constraints via sequential convex optimization.** Discretize the trajectory into $N+2$ slots using Taylor approximations for velocity and acceleration [s:035][s:036]. Introduce slack variables $\tau_n \geq \|\mathbf{v}[n]\|$ to convexify the denominator, then use first-order Taylor underestimators for both the convex constraint $\|\mathbf{v}[n]\|^2$ and the concave throughput function to build a sequence of convex subproblems solvable by bisection or Dinkelbach's algorithm [s:038][s:039][s:040][s:041][s:042].

## 5. Concrete Walkthrough / Core Equation

Let us verify the key identity for steady straight-and-level flight: the power consumption $P(V) = c_1 V^3 + c_2/V$ is minimized at $V_{\text{em}} = (c_2/(3c_1))^{1/4}$, and the minimum power is $P_{\min} = (3^{-3/4} + 3^{1/4})\,c_1^{1/4}\,c_2^{3/4}$ [s:019][s:022]. We pick concrete values $c_1 = 1$, $c_2 = 3$ so that $V_{\text{em}} = (3/3)^{1/4} = 1$, and verify that $P(1) = 1 + 3 = 4$ equals the closed-form $P_{\min} = (3^{-3/4} + 3^{1/4}) \cdot 1 \cdot 3^{3/4}$ [d:toy_check].

```python
# [d:toy_check]
import numpy as np

c1, c2 = 1.0, 3.0

# Optimal speed from paper: V_em = (c2 / (3*c1))^(1/4)
V_em = (c2 / (3.0 * c1)) ** 0.25

# Power at V_em via direct formula: P(V) = c1*V^3 + c2/V
P_direct = c1 * V_em**3 + c2 / V_em

# Closed-form minimum power from paper (eq. after Theorem 1):
# P_min = (3^(-3/4) + 3^(1/4)) * c1^(1/4) * c2^(3/4)
P_min_closed = (3.0**(-0.75) + 3.0**0.25) * c1**0.25 * c2**0.75

# Verify they match
assert abs(P_direct - P_min_closed) < 1e-10, f"Mismatch: {P_direct} vs {P_min_closed}"

# Verify V_em is indeed the minimizer by checking derivative is zero
# dP/dV = 3*c1*V^2 - c2/V^2 = 0  =>  V^4 = c2/(3*c1)
dP_at_Vem = 3.0 * c1 * V_em**2 - c2 / V_em**2
assert abs(dP_at_Vem) < 1e-10, f"Derivative not zero: {dP_at_Vem}"

# Verify it's a minimum (second derivative positive)
d2P_at_Vem = 6.0 * c1 * V_em + 2.0 * c2 / V_em**3
assert d2P_at_Vem > 0, "Not a minimum"
```

## 6. Verification & Where It Breaks

The circular trajectory solution guarantees strictly positive energy efficiency for any $T > 0$, which is provably superior to both rate-maximization and energy-minimization designs whose efficiency vanishes [s:031]. The sequential convex optimization algorithm for general constraints is guaranteed to satisfy KKT conditions, meaning at least a local optimum is found [s:038]. However, the approach relies on several assumptions that limit its scope. The free-space path-loss model with dominant LoS is assumed, and Doppler effects are assumed perfectly compensated [s:014]. The propulsion energy model ignores communication-related energy, which is valid only when propulsion dominates [s:016]. The UAV mass is treated as constant, ignoring fuel/battery weight reduction over time [s:017]. The energy upper bound in (33) used for the general constrained problem is tight only for constant-speed flight, so the solution quality may degrade for trajectories with significant speed variation [s:034]. The sequential convex optimization finds a local optimum, not a global one, and the quality depends on the initialization and the accuracy of the first-order Taylor approximations [s:040][s:041]. Finally, the analysis assumes fixed-wing UAVs; extending to rotary-wing UAVs would require modifying the energy consumption model accordingly [s:007].
