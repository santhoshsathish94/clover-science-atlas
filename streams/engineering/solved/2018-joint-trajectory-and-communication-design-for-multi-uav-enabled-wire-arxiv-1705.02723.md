---
schema_version: '2.1'
id: ARXIV-1705.02723
kind: solved_problem
title: Joint Trajectory and Communication Design for Multi-UAV Enabled Wireless Networks
year: 2018
streams:
- engineering
solved_by: Human
epistemic_status: replicated
distillation_status: trusted
source_tier: A
license: OA-Verified
source_sha256: a19fcad633188ac571dc48e41c95f7b6f6e501275bd8e108a315b2c8ad5fbc7f
one_sentence_insight: Splitting a mixed-integer non-convex joint UAV trajectory and
  communication design into three alternating blocks and applying successive convex
  approximation to each yields a provably convergent max-min fairness algorithm.
the_trick: The non-convex rate function is convex with respect to the squared distance
  between UAV and user, so a first-order Taylor expansion of this convex function
  produces a tight global lower bound at any local operating point, converting the
  trajectory sub-problem into a convex program. Similarly, the power sub-problem's
  rate is expressed as a difference of concave functions whose subtracted part is
  upper-bounded by its Taylor expansion, again yielding convexity. Block coordinate
  descent alternates scheduling (LP), trajectory (SCA), and power (SCA) until the
  non-decreasing, upper-bounded objective converges.
counterfactual: Without the SCA lower-bound construction, both the trajectory and
  power sub-problems remain non-convex and NP-hard with no tractable solver. Without
  the block-coordinate-decomposition partition, the binary scheduling variables and
  continuous trajectory/power variables cannot be decoupled, leaving the full mixed-integer
  problem intractable.
enabling_conditions:
- Line-of-sight channel model where the rate depends on squared distance in a convex
  reciprocal form
- Fixed UAV altitude reducing the 3D trajectory to a 2D optimization
- TDMA scheduling structure allowing per-slot binary assignment decoupled from continuous
  variables
- Block coordinate descent framework guaranteeing monotone non-decreasing objective
  with upper bound
- Circle-packing initialization providing a feasible starting trajectory near a good
  basin
problem_structure:
  objects: Binary user-scheduling/association matrix A (which UAV serves which user
    per time slot), continuous UAV trajectory matrix Q (horizontal positions over
    N slots), continuous transmit power matrix P, and ground user positions W.
  unknown: Joint optimal scheduling A, trajectories Q, and powers P that maximize
    the minimum average user throughput across all K ground users.
  constraints: Each UAV serves at most one user per slot; each user is served by at
    most one UAV; UAVs must satisfy periodicity (return to start), maximum speed V_max,
    inter-UAV collision avoidance at minimum distance d_min, and per-UAV maximum transmit
    power.
  objective: Maximize the minimum average rate (max-min fairness) across all ground
    users over the mission period T discretized into N slots.
  regime: Finite-horizon discrete-time multi-UAV downlink with LoS-dominant channels,
    shared frequency band, and TDMA scheduling over a bounded 2D area.
  invariants: UAV periodicity constraint (each UAV returns to its starting position
    by end of period); total number of time slots N and period T are fixed; altitude
    H is constant; the relaxed objective value is non-decreasing across iterations
    and upper-bounded.
failed_attempts:
- approach: Static UAV placement optimizing altitude or horizontal positions as a
    fixed deployment problem
  operator_class: prior_heuristic
  failure_class: expressiveness_bottleneck
  why_it_failed: Static placement ignores the mobility advantage that could dynamically
    shorten communication distances and mitigate interference, limiting achievable
    throughput compared to trajectory optimization.
  span: s:004
- approach: Single-UAV trajectory design for point-to-point or relay scenarios
  operator_class: prior_heuristic
  failure_class: expressiveness_bottleneck
  why_it_failed: Single-UAV designs cannot handle multi-user scheduling, co-channel
    interference, or the throughput-access-delay tradeoff inherent in multi-UAV multi-user
    systems.
  span: s:005
- approach: Direct joint optimization of all variables without decomposition
  operator_class: prior_heuristic
  failure_class: combinatorial_blowup
  why_it_failed: The joint coupling of binary scheduling, continuous trajectories,
    and continuous powers creates a mixed-integer non-convex program where optimizing
    any one variable set changes the optimal solution of the others, and no standard
    method efficiently solves this combined difficulty.
  span: s:021
operator_interface:
  requires:
  - A mixed-integer non-convex objective that can be partitioned into alternating
    blocks where fixing all but one block yields a tractable sub-problem
  - At least one non-convex sub-block whose non-convexity arises from a convex function
    of a reparameterized variable (e.g., a ratio 1/u where u > 0), enabling a first-order
    Taylor lower bound
  - A monotonically non-decreasing, upper-bounded scalar objective across iterations
  produces:
  - A locally optimal solution to the relaxed (continuous) problem with a provable
    convergence guarantee (monotone + bounded)
  - A feasible binary solution recovered by sub-slot rounding at controlled granularity
    cost
  conflicts_with:
  - Problems requiring global optimality guarantees (SCA yields only local optima)
  - Sub-blocks where the non-convexity is not expressible as a convex function of
    a reparameterized variable, preventing tight Taylor lower bounds
  - Highly non-stationary or adversarial environments where fixed initialization and
    deterministic alternating updates cannot track optima
operator_card:
  operator_class: divide_and_conquer_or_multiscale
  abstract_form: 'Decompose a coupled mixed-integer non-convex optimization into three
    alternating sub-problems (one discrete, two continuous), relax the discrete block
    to continuous, and solve each continuous sub-block by constructing a tight first-order
    Taylor lower bound on the non-convex component (exploiting convexity in a reparameterized
    variable), iterating until monotone convergence.

    '
  before_state: 'A joint optimization over discrete assignment variables and continuous
    decision variables, coupled through a non-convex objective whose non-convexity
    arises from a ratio involving squared distances (or norms) in the denominator
    of a rate/quality function.

    '
  obstacle: 'The simultaneous presence of (1) binary combinatorial constraints making
    the problem mixed-integer and (2) non-convexity from squared-distance terms in
    SINR denominators prevents any single convex solver from handling the full problem;
    no standard method decouples both difficulties.

    '
  transformation: '(a) Relax binary variables to [0,1] continuous, yielding an upper-bound
    problem. (b) Partition variables into three blocks and apply block coordinate
    descent. (c) For each continuous sub-block, identify a reparameterized variable
    (e.g., squared distance) in which the non-convex rate function is convex, then
    replace the rate by its first-order Taylor expansion at the current iterate—producing
    a globally valid lower bound that is tight at the current point—reducing each
    sub-block to a convex program. (d) Iterate until the objective stops increasing.
    (e) Round relaxed discrete variables via sub-slot refinement.

    '
  invariant_exploited: 'Convexity of 1/u for u > 0: the non-convex rate denominator
    is a convex function of the squared-distance variable, so its first-order Taylor
    expansion is a global lower bound that is exact at the linearization point, guaranteeing
    monotone non-decreasing objective updates.

    '
  cost_paid: 'Only local optimality (not global) is guaranteed; convergence rate depends
    on initialization quality; the sub-slot rounding for binary recovery introduces
    a granularity loss proportional to 1/τ; each iteration requires solving three
    convex programs (LP + two CVX problems), incurring O(N) convex solves per outer
    iteration.

    '
  preconditions:
  - The non-convex sub-objective must be expressible as a convex function of some
    reparameterized variable (enabling a tight Taylor lower bound)
  - The overall objective must be upper-bounded and non-decreasing under the alternating
    update rule
  - Sub-problems with all-but-one variable block fixed must be solvable in closed
    form or by a standard convex solver
  failure_modes:
  - If the non-convexity cannot be captured as convexity in any reparameterized variable,
    the Taylor lower bound is not globally valid and monotonicity breaks
  - Poor initialization can trap the algorithm in a bad local optimum with no escape
    mechanism
  - The continuous relaxation of binary variables may yield fractional solutions far
    from any feasible binary assignment, making sub-slot rounding suboptimal
  - The method assumes a fixed channel model; model mismatch (e.g., non-LoS fading)
    invalidates the convexity structure of the rate function
sources:
- id: ARXIV-1705.02723
  title: Joint Trajectory and Communication Design for Multi-UAV Enabled Wireless
    Networks
  url: https://doi.org/10.1109/twc.2017.2789293
solves:
- P-joint-trajectory-and-communication-design-for-multi-uav-
uses:
- successive-convex-approximation-via-first-order-taylor-lower-bound
- block-coordinate-descent-alternating-optimization
- binary-to-continuous-relaxation
breaks_obstacle:
- mixed-integer-nonconvex-coupled-optimization
- nonconvexity-of-ratio-in-squared-distance
depends_on: []
combines_with:
- ARXIV-1805.06146
provenance:
  domain_engineer:
    role: eng-06
    exec_on: eng-06
    box: BoxB
    port: '19006'
    tok_s: 55.01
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
- **One-Sentence Insight:** By partitioning the mixed-integer non-convex joint optimization into three alternating blocks—user scheduling/association, UAV trajectory, and transmit power—and applying successive convex approximation (SCA) to each non-convex sub-block, the paper achieves a provably convergent algorithm that maximizes the minimum user throughput in a multi-UAV wireless network. [s:002] [s:008] [s:035]
- **The Trick:** The key insight is that the non-convex rate function $\hat{R}_{k,m}[n]$ is convex with respect to the squared distance $\|\mathbf{q}_j[n]-\mathbf{w}_k\|^2$, so a first-order Taylor expansion of this convex function yields a tight global lower bound at any local point, converting the trajectory sub-problem into a convex program solvable by CVX. [s:026] [s:027]
- **Counterfactual:** Without the SCA lower-bound construction, the trajectory and power sub-problems remain non-convex and NP-hard; without the block coordinate descent partition, the binary scheduling variables and continuous trajectory/power variables cannot be decoupled, leaving the full mixed-integer problem intractable. [s:021] [s:029]

## 1. What Was the Problem?

Multiple UAV-mounted aerial base stations fly at a fixed altitude $H$ over a 2D area to serve $K$ ground users via downlink TDMA on a shared frequency band. [s:011] [s:012] The goal is to maximize the minimum average rate across all users—ensuring fairness—by jointly optimizing three coupled variable sets: binary user scheduling/association $\mathbf{A}$, continuous UAV trajectories $\mathbf{Q}$, and continuous transmit powers $\mathbf{P}$, all over $N$ discrete time slots within a period $T$. [s:020] [s:002]

The problem is a mixed-integer non-convex program: the scheduling variables $\alpha_{k,m}[n]$ are binary (each UAV serves at most one user per slot, each user is served by at most one UAV), and even with scheduling fixed, the rate constraints involving $\|\mathbf{q}_m[n]-\mathbf{w}_k\|^2$ in the denominator of the SINR are non-convex in the trajectory variables. [s:021] [s:017] [s:018] UAV trajectories must satisfy periodicity (return to start), maximum speed $V_{\max}$, and inter-UAV collision avoidance at distance $d_{\min}$. [s:013] [s:014]

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)

Prior work on static UAV placement optimized altitude or horizontal positions as fixed deployment problems, ignoring the mobility advantage that could dynamically shorten communication distances and mitigate interference. [s:004] [s:005] Single-UAV trajectory designs existed for point-to-point or relay scenarios but could not handle multi-user scheduling, co-channel interference, or the throughput-access-delay tradeoff inherent in multi-UAV systems. [s:005] [s:006]

The core bottleneck is the joint coupling: optimizing trajectories changes which UAV-user pairs achieve good channels, which changes the optimal scheduling, which changes the optimal power allocation, which in turn changes the optimal trajectories. [s:007] [s:021] The binary scheduling variables make the problem mixed-integer, and the SINR denominators involving squared distances make the continuous sub-problems non-convex. No standard method existed to solve this combined difficulty efficiently. [s:021] [s:022]

## 3. What Solution Worked

The paper proposes a three-block alternating optimization algorithm. [s:008] [s:032] First, binary scheduling variables $\alpha_{k,m}[n]$ are relaxed to continuous $[0,1]$ variables, making the relaxation problem (16) an upper bound on the original. [s:021] [s:022] Second, the three variable blocks $\{\mathbf{A}, \mathbf{Q}, \mathbf{P}\}$ are optimized alternately via block coordinate descent: scheduling is solved as a linear program (LP), while trajectory and power sub-problems are handled by successive convex approximation (SCA). [s:022] [s:032]

For the trajectory sub-problem, the non-convex rate function is lower-bounded by its first-order Taylor expansion with respect to the squared-distance variable, yielding a convex problem (28). [s:026] [s:028] For the power sub-problem, the non-convex rate is upper-bounded via Taylor expansion of a concave component, yielding convex problem (34). [s:030] [s:031] A circle-packing initialization scheme provides good starting trajectories. [s:037] [s:036] Convergence is guaranteed because the objective is non-decreasing and upper-bounded. [s:035]

## 4. How & Why It Worked (Step-by-Step, Zero Noise)

1. **Relax binary scheduling to continuous.** Replace $\alpha_{k,m}[n] \in \{0,1\}$ with $\alpha_{k,m}[n] \in [0,1]$, yielding relaxed problem (16) whose optimum is an upper bound on the original. [s:021] [s:022]

2. **Block 1 — Optimize scheduling $\mathbf{A}$ given $\{\mathbf{Q}^r, \mathbf{P}^r\}$.** With trajectories and power fixed, the rate for each user-slot pair is a constant, so the max-min fairness problem becomes a standard LP solvable by CVX. [s:023]

3. **Block 2 — Optimize trajectory $\mathbf{Q}$ given $\{\mathbf{A}^{r+1}, \mathbf{P}^r\}$.** Introduce slack variables $S_{k,j}[n] = \|\mathbf{q}_j[n]-\mathbf{w}_k\|^2$ to reformulate. [s:024] The key observation: $\hat{R}_{k,m}[n]$ is convex in $S_{k,j}[n]$, so its first-order Taylor expansion at $\mathbf{Q}^r$ gives a global lower bound $A^r_{k,j}[n] \cdot S_{k,j}[n] + B^r_{k,j}[n]$. [s:026] [s:027] Similarly, $\|\mathbf{q}_m[n]-\mathbf{q}_j[n]\|^2$ (collision avoidance) is lower-bounded by its Taylor expansion. [s:027] The resulting problem (28) is convex and solvable by CVX. [s:028]

4. **Block 3 — Optimize power $\mathbf{P}$ given $\{\mathbf{A}^{r+1}, \mathbf{Q}^{r+1}\}$.** The rate function is written as a difference of two concave functions; the subtracted concave part is upper-bounded by its first-order Taylor expansion at $\mathbf{P}^r$, yielding convex problem (34). [s:029] [s:030] [s:031]

5. **Iterate and converge.** Each block update is non-decreasing in objective value because the Taylor approximations are tight at the current point and the solved sub-problem provides a lower bound. Since the objective is upper-bounded, the algorithm converges. [s:033] [s:034] [s:035]

6. **Reconstruct binary scheduling.** Divide each slot into $\tau$ sub-slots and round continuous $\alpha_{k,m}[n]$ to nearest integer sub-slot allocations, recovering a feasible binary solution without re-solving at higher resolution. [s:039] [s:040]

## 5. Concrete Walkthrough / Core Equation

Consider a single UAV ($M=1$) serving one user ($K=1$) at a fixed position $\mathbf{w}_1 = [0, 0]^T$. The UAV flies at altitude $H = 100$ m. In one time slot, the UAV is at horizontal position $\mathbf{q}_1 = [x, y]^T$. The squared distance is $d^2 = x^2 + y^2 + H^2$. The rate is $R = B \log_2(1 + \frac{\rho_0 \cdot p}{d^2})$ where $\rho_0$ is the reference channel gain and $p$ is transmit power. [s:016] [s:018]

The key convexity trick: $\hat{R} = \frac{1}{\ln 2 \cdot d^2}$ (the denominator part of the rate) is a convex function of $d^2$ (since $1/u$ is convex for $u > 0$). Its first-order Taylor expansion at a local point $d^{2,r}$ gives the lower bound $\frac{1}{d^{2,r}} - \frac{1}{(d^{2,r})^2}(d^2 - d^{2,r})$. [s:026] [d:toy_check]

```python
# [d:toy_check]
import numpy as np

# Parameters
H = 100.0          # altitude in meters
rho0 = 1.0         # reference channel gain (normalized)
p = 0.1            # transmit power in W

# Local point (iteration r)
x_r, y_r = 30.0, 40.0
d2_r = x_r**2 + y_r**2 + H**2   # squared distance at local point

# Verify: f(u) = 1/u is convex, so f(u) >= f(u_r) + f'(u_r)*(u - u_r)
# Test at a new point
x_new, y_new = 10.0, 10.0
d2_new = x_new**2 + y_new**2 + H**2

f_val = 1.0 / d2_new
f_lower_bound = 1.0/d2_r - (1.0/d2_r**2) * (d2_new - d2_r)

# The lower bound must be <= actual value (convexity of 1/u)
assert f_lower_bound <= f_val, f"Taylor lower bound violated: {f_lower_bound} > {f_val}"

# Verify tightness at the local point itself
f_at_r = 1.0 / d2_r
lb_at_r = 1.0/d2_r - (1.0/d2_r**2) * (d2_r - d2_r)
assert np.isclose(f_at_r, lb_at_r), "Taylor expansion not tight at local point"

print(f"d2_r={d2_r:.1f}, d2_new={d2_new:.1f}")
print(f"f(d2_new)={f_val:.8f}, lower_bound={f_lower_bound:.8f}")
print("Convexity lower bound verified and tightness confirmed.")
```
[d:toy_check]

## 6. Verification & Where It Breaks

**Convergence guarantee.** The paper proves that the objective value of the relaxed problem (16) is non-decreasing across iterations of Algorithm 1, because each block update either solves exactly (LP for scheduling) or produces a lower bound that is tight at the current point (SCA for trajectory and power). Since the objective is upper-bounded by a finite value, convergence is guaranteed. [s:033] [s:034] [s:035]

**Relaxation tightness.** The continuous relaxation of binary scheduling variables may not yield all-binary solutions. The paper addresses this by dividing each slot into $\tau$ sub-slots and rounding, which always produces a feasible binary solution at the cost of slightly reduced granularity. [s:039] [s:040]

**Where it breaks.** The algorithm converges to a local optimum, not a global one, because the SCA lower bounds are only locally tight. The quality depends heavily on initialization—the circle-packing scheme mitigates this but does not eliminate it. [s:036] [s:037] The LoS-only channel model and perfect Doppler compensation are simplifying assumptions that may not hold in dense urban or high-mobility scenarios. [s:016] The power sub-problem is noted as NP-hard for general $N$, so the SCA approximation there has no global optimality guarantee. [s:029]
