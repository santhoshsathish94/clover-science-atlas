---
schema_version: '2.1'
id: ARXIV-1705.03415
kind: solved_problem
title: 3-D Placement of an Unmanned Aerial Vehicle Base Station (UAV-BS) for Energy-Efficient
  Maximal Coverage
year: 2017
streams:
- engineering
solved_by: Human
epistemic_status: replicated
distillation_status: trusted
source_tier: A
license: OA-Verified
source_sha256: 53c7f42312dffc39a221941e741ebb232a2cdaf6b036f9cf2bd5c8b29e99524a
one_sentence_insight: The optimal UAV elevation angle depends only on the environment,
  not user positions, so vertical and horizontal placement can be solved independently
  without losing optimality.
the_trick: After computing the altitude h₁ that maximizes coverage radius R₁ at the
  environment-determined optimal elevation angle θ_opt, the algorithm solves a minimum-enclosing-circle
  SOCP to shrink the radius from R₁ to R₂ while covering the same users, then lowers
  the altitude to h* = max(h_min, R₂ tan θ_opt) to reduce path loss and transmit power.
  This two-phase decoupling transforms a coupled 3-D MINLP into a clean vertical optimization
  followed by a convex horizontal sub-problem.
counterfactual: Without the decoupling and power-shrinking step, a UAV-BS transmitting
  at full power at a random horizontal placement covers only 22 users at 30 dBm, whereas
  the proposed method covers 70 users at just 25.5 dBm. The excess transmit power
  is pure waste that drains the battery by up to 16% of UAV flight time.
enabling_conditions:
- The optimal elevation angle θ_opt is a function of environment constants (path-loss
  exponents, LoS/NLoS probabilities) only, not user locations, which makes the vertical-horizontal
  decoupling lossless.
- The air-to-ground channel follows a probabilistic LoS/NLoS path-loss model whose
  coverage region is a circular disk on the ground plane for any fixed altitude, giving
  a clean geometric structure.
- User locations are known a priori, allowing the horizontal placement to be formulated
  as a deterministic circle-placement optimization.
problem_structure:
  objects: A single UAV-mounted base station positioned in 3-D space (altitude h,
    horizontal coordinates x_D, y_D), a set of ground users at known 2-D positions,
    and a probabilistic LoS/NLoS air-to-ground channel model parameterized by environment
    constants.
  unknown: The optimal 3-D placement (h*, x_D*, y_D*) and minimum transmit power P_t
    that maximize the number of covered users subject to a minimum received-power
    QoS threshold.
  constraints: Each covered user must satisfy path loss L(h, r_i) ≤ L_th (equivalently
    received power ≥ P_min). Altitude is bounded below by h_min. Coverage geometry
    is a circular disk of radius R(h) on the ground for any fixed h. Binary user-coverage
    indicators u_i ∈ {0,1}.
  objective: Maximize the count of covered users while minimizing transmit power P_t
    = P_min + L(h*, R₂), subject to QoS for all covered users.
  regime: Finite deterministic user set in a bounded 2-D area (e.g., 3 km × 3 km)
    with mean (non-fading) path loss; single UAV-BS; suburban to high-rise urban environments
    with distinct θ_opt values.
  invariants: The optimal elevation angle θ_opt = arctan(h/r) at maximum coverage
    radius is invariant to user distribution—it depends solely on environment parameters
    a, b, η_LoS, η_NLoS. The coverage region at any fixed altitude is always a circular
    disk, preserving the enclosing-circle structure.
failed_attempts:
- approach: Full-power MINLP formulation assuming UAV-BS transmits at maximum power
    and optimizing only placement
  operator_class: prior_heuristic
  failure_class: expressiveness_bottleneck
  why_it_failed: Prior formulations treated placement as a quadratically-constrained
    MINLP with full-power transmission assumed, which ignored the energy-efficiency
    dimension entirely and wasted excess power when users were clustered in a small
    region.
  span: s:005
- approach: Heuristic methods such as particle swarm optimization for UAV location
    search
  operator_class: prior_heuristic
  failure_class: combinatorial_blowup
  why_it_failed: Heuristic methods like particle swarm optimization suboptimally find
    UAV locations without any guarantee of energy efficiency, and the coupled 3-D
    search space remains high-dimensional and non-convex with no clean geometric interpretation.
  span: s:008
- approach: Joint vertical-horizontal optimization in a single coupled MINLP
  operator_class: prior_heuristic
  failure_class: combinatorial_blowup
  why_it_failed: Jointly optimizing altitude and horizontal position in a single MINLP
    is computationally hard and obscures the structural insight that the optimal elevation
    angle depends only on environment parameters, leaving the problem as a high-dimensional
    non-convex search.
  span: s:016
operator_interface:
  requires:
  - A deterministic mean path-loss function L(h, r) parameterized by environment constants
    only (no user-specific channel parameters)
  - Known discrete point-set of target locations on a 2-D plane
  - A coverage threshold L_th that induces a circular disk of fixed radius R at any
    given altitude h
  - A minimum feasible altitude h_min (or equivalent constraint)
  produces:
  - A decoupled optimal altitude h* and horizontal center (x_D, y_D) with provably
    minimal transmit power P_t for the covered user set
  - A shrunken coverage radius R_2 <= R_1 enclosing the same covered set, enabling
    power reduction
  conflicts_with:
  - Path-loss model depends on user-specific parameters (re-couples vertical and horizontal
    optimization)
  - Fading or stochastic channel realizations invalidate the deterministic mean path-loss
    disk geometry
  - Multiple co-located agents with overlapping coverage regions (single-agent assumption
    violated)
operator_card:
  operator_class: divide_and_conquer_or_multiscale
  abstract_form: 'A coupled multi-dimensional optimization is decoupled into independent
    sub-problems by identifying a parameter that is invariant across one sub-problem''s
    decision variables, then each sub-problem is solved sequentially with a post-hoc
    shrinkage step that tightens the solution of the first sub-problem using the output
    of the second.

    '
  before_state: 'A joint optimization over a multi-dimensional decision vector (altitude
    + horizontal coordinates) coupled through a non-convex objective, where all dimensions
    must be chosen simultaneously and no structural decomposition is apparent.

    '
  obstacle: 'The joint optimization is a high-dimensional non-convex problem (MINLP)
    whose dimensions are coupled through a nonlinear objective, making direct solution
    computationally hard and obscuring any exploitable structure.

    '
  transformation: '(1) Identify that the optimal value of one sub-problem''s key parameter
    (elevation angle) is a function of environment constants only, independent of
    the other sub-problem''s variables (user positions), thereby decoupling the joint
    problem into a vertical and a horizontal sub-problem. (2) Solve the vertical sub-problem
    in closed form via a single-variable stationarity condition. (3) Solve the horizontal
    sub-problem as a circle-placement optimization. (4) Apply a post-hoc shrinkage:
    solve a minimum-enclosing-circle problem on the covered set to reduce the radius,
    then recompute the vertical parameter at the reduced radius to lower cost.

    '
  invariant_exploited: 'The optimal elevation angle θ_opt is a function solely of
    environment constants (path-loss exponents, LoS/NLoS probabilities, carrier frequency)
    and is invariant to user positions. This invariance is the algebraic identity
    that makes the decoupling lossless: ∂R/∂θ = 0 yields θ_opt independent of the
    horizontal decision variables.

    '
  cost_paid: 'The horizontal sub-problem remains a mixed-integer program (NP-hard
    in general), solved here via branch-and-bound (MOSEK). The decoupling is exact
    only under the mean (non-fading) path-loss model; stochastic channel effects would
    break the circular-disk coverage geometry and re-couple the sub-problems. The
    post-hoc shrinkage step adds one SOCP solve but is polynomial-time.

    '
  preconditions:
  - The path-loss function L(h, r) must be deterministic and depend only on altitude
    h and horizontal distance r through environment-level constants, not on user-specific
    channel state.
  - The coverage region at any fixed altitude must be a disk (circular symmetry in
    the horizontal plane), which holds when path loss is a monotone function of radial
    distance.
  - The stationarity condition ∂R/∂θ = 0 must have a unique solution (unimodal R(θ)),
    which holds for the standard two-slope LoS/NLoS path-loss model.
  - User positions must be known deterministically (no uncertainty in the point set).
  failure_modes:
  - If the path-loss model incorporates user-specific parameters (e.g., per-user fading,
    interference), θ_opt becomes user-dependent and the decoupling is no longer lossless.
  - If the coverage region is non-circular (e.g., terrain-shadowed or directionally
    dependent), the disk-geometry and enclosing-circle shrinkage steps break down.
  - If R(θ) is not unimodal (e.g., multi-slope or oscillatory path-loss profiles),
    the stationarity condition may yield multiple or no stationary points, invalidating
    the closed-form vertical solution.
  - With multiple co-located agents, the single-disk coverage assumption fails and
    the problem becomes a multi-center facility-location problem outside this operator's
    scope.
sources:
- id: ARXIV-1705.03415
  title: 3-D Placement of an Unmanned Aerial Vehicle Base Station (UAV-BS) for Energy-Efficient
    Maximal Coverage
  url: https://doi.org/10.1109/lwc.2017.2700840
solves:
- P-3-d-placement-of-an-unmanned-aerial-vehicle-base-station
uses:
- probabilistic-path-loss-averaging
- minimum-enclosing-circle-socp
- coverage-disk-geometry
breaks_obstacle:
- coupled-vertical-horizontal-nonconvex-placement
- full-power-transmit-waste-under-clustered-demand
depends_on: []
combines_with: []
provenance:
  memory_snapshot_sha: 7e33d2573fea
  domain_engineer:
    role: eng-06
    exec_on: eng-02
    box: BoxA
    port: '19002'
    tok_s: 67.68
  clarity_editor:
    role: eng-08
    exec_on: eng-07
    box: BoxB
  operator_normalizer:
    role: eng-10
    exec_on: eng-00
    box: BoxA
  intake_triage:
    role: eng-11
    exec_on: eng-02
    box: BoxA
  faithfulness_auditor:
    role: eng-18
    exec_on: eng-18
    box: BoxE
    score: 5
  blind_critic:
    role: eng-16
    exec_on: eng-01
    box: BoxA
    score: 5
experimental_model: physical_or_computational_experiment
---

## 0. One-Sentence Insight & The Trick

- **One-Sentence Insight:** The 3-D UAV-BS placement problem can be decoupled into a vertical and horizontal sub-problem without any loss of optimality, because the optimal elevation angle depends only on the environment and not on the user distribution, which reduces the horizontal placement to a smallest-enclosing-circle problem solvable as a second-order cone program. [s:002] [s:016]
- **The Trick:** After finding the altitude $h_1$ that maximizes coverage radius $R_1$, the algorithm solves a minimum-radius enclosing circle (SOCP) to find a smaller radius $R_2$ that still covers the same users, then lowers the altitude to $h^{\star} = \max(h_{\min}, R_2 \tan(\theta_{\text{opt}}))$ to further reduce path loss and transmit power. [s:021]
- **Counterfactual:** Without this decoupling and power-shrinking step, a UAV-BS transmitting at full power $P_t = 30$ dBm at random horizontal placement covers only 22 users at $C_V = 6$, whereas the proposed method covers 70 users at just $P_t = 25.5$ dBm. [s:026]

## 1. What Was the Problem?

A UAV-mounted base station (UAV-BS) needs to be deployed to serve as many ground users as possible while consuming minimum transmit power, because the BS power can limit UAV flight time by 16% and battery life directly constrains mission duration. [s:004] The challenge is a fundamental tradeoff: reducing transmit power extends battery life but shrinks the coverage region, potentially leaving users unserved. [s:004] The UAV-BS must be placed in 3-D space—altitude $h$ and horizontal coordinates $(x_D, y_D)$—to maximize covered users subject to a minimum QoS threshold $P_{\min}$ on received power. [s:007] [s:012] Prior formulations treated this as a quadratically-constrained mixed integer non-linear problem (MINLP) with full-power transmission assumed, which ignored the energy-efficiency dimension entirely. [s:005] The paper targets rapid-deployment scenarios such as terrestrial BS failure or temporary traffic congestion at events like festivals or sports events. [s:003] [s:007]

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)

Previous work either assumed the UAV-BS transmits at full power and optimized only placement, or used heuristic methods like particle swarm optimization that suboptimally find UAV locations without guaranteeing energy efficiency. [s:005] [s:008] The full-power assumption is wasteful: if users are clustered, a smaller coverage circle suffices, and the excess transmit power is pure waste that drains the battery. [s:004] [s:020] Another bottleneck was the coupling between vertical and horizontal placement—jointly optimizing altitude and horizontal position in a single MINLP is computationally hard and obscures the structural insight that the optimal elevation angle $\theta_{\text{opt}}$ depends only on the environment parameters, not on where users are located. [s:016] [s:006] Without this decoupling, the problem remains a high-dimensional non-convex search with no clean geometric interpretation. [s:005]

## 3. What Solution Worked

The authors propose a two-phase algorithm that decouples the 3-D placement problem. [s:006] **Phase 1 (Vertical):** Find the altitude $h_1$ that maximizes the coverage radius $R_1$ for a given path loss threshold $L_{\text{th}}$. This is done by solving $\partial R / \partial \theta = 0$ for the optimal elevation angle $\theta_{\text{opt}}$, which depends only on the environment (e.g., $\theta_{\text{opt}} = 20.34°$ for suburban, $75.52°$ for high-rise urban). [s:015] [s:016] Then $h_1 = R_1 / \tan(\theta_{\text{opt}})$. [s:017] **Phase 2 (Horizontal):** Model the placement as a circle placement problem—find the center $(x_D^1, y_D^1)$ of a disk of radius $R_1$ that covers the maximum number of users, formulated as a MINLP solvable by MOSEK. [s:017] [s:020] Then solve a smallest-enclosing-circle SOCP to shrink the radius from $R_1$ to $R_2$ while covering the same user set, and lower the altitude to $h^{\star} = \max(h_{\min}, R_2 \tan(\theta_{\text{opt}}))$ to reduce path loss for all covered users. [s:021] The minimum transmit power is then $P_t = P_{\min} + L(h^{\star}, R_2)$. [s:022]

## 4. How & Why It Worked (Step-by-Step, Zero Noise)

1. **Model the air-to-ground channel** using the probabilistic LoS/NLoS path loss model, which averages over LoS and NLoS conditions to yield a deterministic mean path loss $L(h, r_i)$ as a function of altitude $h$ and horizontal distance $r_i$. [s:008] [s:009] [s:010]
2. **Define coverage** as the set of users whose path loss $L(h, r_i) \leq L_{\text{th}}$, which geometrically forms a circular disk of radius $R$ on the ground plane for any fixed altitude $h$. [s:012] [s:014]
3. **Find optimal altitude** by noting that $R(h)$ has a unique stationary point (maximum), and equivalently, the optimal elevation angle $\theta_{\text{opt}} = \tan^{-1}(h/r)$ depends only on environment constants $a, b, \eta_{\text{LoS}}, \eta_{\text{NLoS}}$, not on user positions. [s:014] [s:015] [s:016]
4. **Solve the horizontal placement** as a circle placement MINLP: maximize $\sum u_i$ subject to $\|(x_i - x_D)^2 + (y_i - y_D)^2\| \leq R_1^2 + M(1 - u_i)$, where $u_i \in \{0,1\}$ indicates whether user $i$ is covered. [s:018] [s:019]
5. **Shrink the coverage circle** by solving a SOCP that finds the minimum radius $R_2 \leq R_1$ enclosing the same set of covered users, then recompute the optimal altitude $h^{\star} = \max(h_{\min}, R_2 \tan(\theta_{\text{opt}}))$ to reduce path loss at the cell border. [s:020] [s:021]
6. **Compute minimum transmit power** as $P_t = P_{\min} + L(h^{\star}, R_2)$, guaranteeing QoS for all covered users with the least energy expenditure. [s:022]

## 5. Concrete Walkthrough / Core Equation

Let us verify the key geometric identity: the optimal altitude $h_1$ that maximizes coverage radius satisfies $h_1 = R_1 / \tan(\theta_{\text{opt}})$, where $\theta_{\text{opt}}$ is the environment-determined optimal elevation angle. [d:toy_check] We pick a suburban environment where $\theta_{\text{opt}} = 20.34°$ [s:016], and suppose we solve for $R_1$ numerically and obtain a specific value. We then check that the altitude computed from $h_1 = R_1 / \tan(\theta_{\text{opt}})$ indeed places the UAV at the correct height so that the elevation angle from the UAV to a ground user at distance $R_1$ equals $\theta_{\text{opt}}$.

```python
# [d:toy_check]
import numpy as np

# Optimal elevation angle for suburban environment (from paper)
theta_opt_deg = 20.34
theta_opt_rad = np.deg2rad(theta_opt_deg)

# Suppose we found R1 = 500 m as the max coverage radius for some L_th
R1 = 500.0  # meters

# Compute optimal altitude from h1 = R1 * tan(theta_opt)
h1 = R1 * np.tan(theta_opt_rad)

# Verify: elevation angle from UAV at (0,0,h1) to user at (R1,0,0)
# should equal theta_opt
theta_check = np.arctan2(h1, R1)  # angle from horizontal
assert np.isclose(np.rad2deg(theta_check), theta_opt_deg, atol=1e-10), \
    "Altitude-angle identity failed"

# Verify slant distance consistency: d = sqrt(h1^2 + R1^2) = R1 / cos(theta_opt)
d_direct = np.sqrt(h1**2 + R1**2)
d_formula = R1 / np.cos(theta_opt_rad)
assert np.isclose(d_direct, d_formula, rtol=1e-12), \
    "Slant distance identity failed"

print(f"h1 = {h1:.2f} m, theta_opt = {theta_opt_deg}°, identity verified.")
```

[d:toy_check]

## 6. Verification & Where It Breaks

The algorithm was validated through simulations over a 3 km × 3 km area with $f_c = 2$ GHz, $P_t = 30$ dBm, $P_{\min} = -70$ dBm, and $h_{\min} = 100$ m, using Thomas point processes at densities $\lambda_1 = 6$ users/km² and $\lambda_2 = 9$ users/km². [s:023] At high user heterogeneity ($C_V = 6$), the proposed method covers 70 users at $P_t = 25.5$ dBm, compared to 22 users at full power $P_t = 30$ dBm for random deployment. [s:026] The power saving increases with user heterogeneity because clustered users allow a much smaller coverage radius $R_2 \ll R_1$. [s:025] However, the method assumes a single UAV-BS, mean (non-fading) path loss, and known user locations—real deployments with fading, multiple UAVs, or uncertain user positions would require extensions. [s:009] [s:005] The decoupling is lossless only because $\theta_{\text{opt}}$ is environment-only; if the path loss model depended on user-specific parameters, the vertical and horizontal optimizations would re-couple. [s:016]
