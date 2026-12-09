---
schema_version: '2.1'
id: ARXIV-1705.03415
kind: solved_problem
title: 3-D Placement of an Unmanned Aerial Vehicle Base Station (UAV-BS) for Energy-Efficient Maximal
  Coverage
year: 2017
streams:
- engineering
solved_by: Human
epistemic_status: replicated
distillation_status: trusted
source_tier: A
license: OA-Verified
source_sha256: 53c7f42312dffc39a221941e741ebb232a2cdaf6b036f9cf2bd5c8b29e99524a
one_sentence_insight: The 3-D UAV base-station placement problem separates into an independent vertical
  altitude step and a horizontal circle-placement step with zero loss of optimality.
the_trick: After solving a circle-placement MINLP to find the optimal horizontal centre and covered-user
  set at maximum coverage radius, the authors shrink the radius to the smallest enclosing circle (SOCP)
  that still covers those same users, then lower the altitude to the minimum that keeps every covered
  user within the path-loss threshold. This post-hoc power-shrinking step converts a joint 3-D optimisation
  into a sequence of tractable sub-problems while strictly reducing transmit power.
counterfactual: Without the decoupling, one faces a full 3-D mixed-integer non-linear program coupling
  altitude and horizontal position simultaneously, which is computationally expensive and offers no structural
  insight into how the two dimensions interact. No post-hoc shrinking step means the UAV transmits at
  full power even when a smaller circle would suffice.
enabling_conditions:
- Coverage region is a circular disc at any fixed altitude due to radially symmetric path loss
- Optimal elevation angle depends only on environment type, not on user positions
- User locations are known at planning time (static deployment)
- Probabilistic LoS/NLoS path-loss model is a deterministic function of elevation angle and ground distance
problem_structure:
  objects: Fixed ground users as 2-D points in a bounded area; a single UAV-BS with 3-D position (x, y,
    h); probabilistic air-to-ground path-loss function parameterised by environment constants.
  unknown: The optimal 3-D position (x_D, y_D, h) of the UAV-BS and the minimum transmit power P_t that
    maximises covered users subject to a QoS threshold.
  constraints: Minimum received power P_min must be met by every covered user; altitude bounded below
    by h_min; coverage radius determined by path-loss threshold L_th at the optimal elevation angle.
  objective: Maximise the number of covered ground users while minimising transmit power, subject to the
    QoS floor.
  regime: Finite deterministic user set in a bounded 2-D area with a single UAV; mean path loss (no fading
    or shadowing); suburban to high-rise urban environments.
  invariants: The covered-user set is invariant between the MAX-radius circle and the smallest-enclosing-circle
    step; the optimal elevation angle is invariant to user positions and depends only on environment type.
failed_attempts:
- approach: Full-power placement as quadratically-constrained MINLP without power reduction
  operator_class: prior_heuristic
  failure_class: combinatorial_blowup
  why_it_failed: Prior work assumed the UAV-BS transmits at full power and formulated placement as a quadratically-constrained
    mixed-integer non-linear problem, leaving the power-energy tradeoff entirely unaddressed and wasting
    battery life on users near the cell edge who need far less power.
  span: s:005
- approach: Heuristic particle swarm optimisation for UAV location
  operator_class: prior_heuristic
  failure_class: expressiveness_bottleneck
  why_it_failed: Heuristic methods such as particle swarm optimisation only suboptimally find UAV locations,
    offering no guarantee of covering the maximum number of users and no structural decomposition of the
    3-D placement problem.
  span: s:005
- approach: Altitude-only optimisation for maximum coverage without joint power minimisation
  operator_class: prior_heuristic
  failure_class: expressiveness_bottleneck
  why_it_failed: Some prior efforts optimised altitude for maximum coverage but did not jointly minimise
    transmit power for a fixed set of covered users, missing the opportunity to shrink the coverage circle
    and lower altitude simultaneously.
  span: s:005
operator_interface:
  requires:
  - A set of fixed target points in a metric space with a known distance-to-coverage-threshold function
  - A coverage-radius function R(h) that has a single stationary maximum in the vertical dimension
  - A circular (or radially symmetric) coverage region at any fixed vertical level
  - Known target locations at planning time (offline placement)
  produces:
  - A 3-D placement point maximising covered-target count at minimum transmit power
  - A provably optimal covered-target set (same set as the unconstrained-radius solution)
  - A reduced vertical coordinate and transmit power strictly ≤ the unconstrained solution
  conflicts_with:
  - Dynamic or mobile target locations (precondition of known positions violated)
  - Non-radially-symmetric coverage regions (circular-disc invariant broken)
  - Multi-agent coordination (single-agent decomposition does not compose across agents without additional
    coupling)
  - Coverage regions with shadowing or fading (mean path-loss assumption violated)
operator_card:
  operator_class: divide_and_conquer_or_multiscale
  abstract_form: 'A coupled multi-dimensional optimisation is decomposed into a sequence of independent

    sub-problems (vertical then horizontal then shrink) by exploiting a separability

    property: the optimal vertical coordinate depends only on the environment, not on

    horizontal position, and a post-hoc enclosing-set shrinkage reduces the remaining

    degrees of freedom without changing the solution set.

    '
  before_state: 'A joint 3-D mixed-integer non-linear program coupling all spatial coordinates and a

    power variable, where the objective (maximise covered targets) and constraints

    (path-loss threshold, minimum QoS) are entangled across dimensions.

    '
  obstacle: 'The vertical and horizontal coordinates are coupled through a non-linear path-loss

    function, making the full 3-D MINLP computationally expensive with no structural

    insight into how dimensions interact; no prior method showed separability without

    loss of optimality.

    '
  transformation: '(1) Solve the vertical sub-problem independently: find the altitude maximising the

    coverage radius via a single-variable stationary-point condition on R(h).

    (2) With the radius fixed, solve the horizontal sub-problem as a circle-placement

    MINLP maximising covered-target count.

    (3) Shrink the radius to the smallest enclosing circle of the same covered-target

    set (SOCP), then lower the altitude to the minimum consistent with the path-loss

    threshold, yielding a strictly smaller power.

    '
  invariant_exploited: 'Radial symmetry of the coverage region at any fixed altitude: all targets at the

    same horizontal distance from the projection experience identical path loss, so the

    coverage boundary is a circle. This makes the optimal elevation angle (and hence the

    optimal altitude) independent of horizontal position, enabling exact separability.

    '
  cost_paid: 'The horizontal MINLP step scales with the number of targets (big-M formulation with

    binary inclusion variables); the SOCP shrink step requires a convex solver (CVX).

    The decomposition is exact (zero optimality loss) but assumes mean path loss without

    shadowing or fading, so the solution is optimal only under that channel model.

    '
  preconditions:
  - Coverage region is radially symmetric at every fixed vertical level
  - The coverage-radius function R(h) has a unique stationary maximum (unimodal in the vertical dimension)
  - Target positions are known and static at planning time
  - A single agent (no inter-agent coupling)
  failure_modes:
  - If the coverage region is not radially symmetric (e.g., terrain-obstructed or directional antenna),
    the vertical-horizontal separability breaks
  - If R(h) is not unimodal (e.g., multi-modal channel model), the single stationary-point step misses
    the global optimum
  - For uniformly distributed targets, the enclosing-circle shrinkage yields negligible power savings
    (R₂ ≈ R₁)
  - Very large target sets make the big-M MINLP step computationally intractable without decomposition
sources:
- id: ARXIV-1705.03415
  title: 3-D Placement of an Unmanned Aerial Vehicle Base Station (UAV-BS) for Energy-Efficient Maximal
    Coverage
  url: https://doi.org/10.1109/lwc.2017.2700840
solves:
- P-3-d-placement-of-an-unmanned-aerial-vehicle-base-station
uses:
- separable-vertical-horizontal-decomposition
- smallest-enclosing-circle-shrink
- optimal-elevation-angle-geometry
breaks_obstacle:
- coupled-3d-minlp-intractability
- transmit-power-coverage-tradeoff
depends_on: []
combines_with:
- ARXIV-1805.06146
provenance:
  domain_engineer:
    role: eng-06
    exec_on: eng-14
    box: BoxD
    port: '19014'
    tok_s: 62.2
  clarity_editor:
    role: eng-08
    exec_on: eng-05
    box: BoxB
  operator_normalizer:
    role: eng-10
    exec_on: eng-05
    box: BoxB
  intake_triage:
    role: eng-11
    exec_on: eng-10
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
---

## 0. One-Sentence Insight & The Trick
- **One-Sentence Insight:** The 3-D UAV base-station placement problem can be split into a vertical step (find the altitude that maximises coverage radius) and a horizontal step (find the smallest enclosing circle that still covers the same users), with zero loss of optimality [s:002].
- **The Trick:** After solving the circle-placement MINLP to find the optimal centre and covered-user set, the authors shrink the coverage radius to the smallest circle that still encloses those users, then lower the altitude to the minimum that keeps every covered user within the path-loss threshold—turning a joint 3-D optimisation into a sequence of tractable sub-problems [s:020][s:021].
- **Counterfactual:** Without the decoupling, one would face a full 3-D mixed-integer non-linear program coupling altitude and horizontal position simultaneously; the paper shows the vertical and horizontal dimensions are separable without loss of optimality, making the problem far cheaper to solve [s:006].

## 1. What Was the Problem?
A UAV-mounted base station (UAV-BS) must be placed in 3-D space to cover as many ground users as possible while consuming the minimum transmit power [s:002]. The UAV runs on batteries, and the BS electronics alone can drain up to 16 % of the flight energy, so transmit power directly limits mission time [s:004]. There is an inherent tradeoff: higher transmit power extends the coverage radius but shortens battery life, while lower power saves energy but may leave users uncovered [s:004]. The challenge is to find the single 3-D position $(x_D, y_D, h)$ that maximises the number of covered users subject to a minimum QoS threshold $P_{\min}$, using as little power as possible [s:006]. Users are modelled as fixed ground points in a 3 km × 3 km area, and the air-to-ground channel follows a probabilistic LoS/NLoS path-loss model parameterised by environment type (suburban, urban, dense-urban, high-rise urban) [s:008][s:009].

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)
Earlier work either assumed the UAV-BS transmits at full power and formulated the placement as a quadratically-constrained mixed-integer non-linear problem without addressing power reduction [s:005], or used heuristic methods such as particle swarm optimisation that only suboptimally find UAV locations [s:005]. Some prior efforts optimised altitude for maximum coverage but did not jointly minimise transmit power for a fixed set of covered users [s:005]. The core bottleneck was the coupling of altitude and horizontal position in a single 3-D optimisation, which made the problem computationally expensive and offered no structural insight into how the two dimensions interact [s:006]. No prior method demonstrated that the vertical and horizontal sub-problems could be solved independently without sacrificing optimality, nor that a post-hoc power-shrinking step could further reduce transmit power while preserving the same covered-user set [s:020].

## 3. What Solution Worked
The authors propose a three-step algorithm [s:006]. **Step 1 (vertical):** Find the altitude $h_1$ that maximises the coverage radius $R_1$ for a given path-loss threshold $L_{\text{th}}$; this depends only on the environment through the optimal elevation angle $\theta_{\text{opt}}$ [s:016]. **Step 2 (horizontal):** With $R_1$ fixed, solve a circle-placement MINLP to find the horizontal centre $(x_D^1, y_D^1)$ that maximises the number of covered users inside the disc of radius $R_1$ [s:017][s:019]. **Step 3 (power shrink):** Reformulate the placement as a smallest-enclosing-circle problem (SOCP) to find a smaller radius $R_2 \le R_1$ that still covers the same user set, then set the final altitude to $h^\star = \max(h_{\min}, R_2 \tan\theta_{\text{opt}})$ and compute the minimum transmit power from the path loss at the cell-border users [s:020][s:021][s:022]. The SOCP is solved efficiently with CVX [s:021].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)
1. **Path-loss model:** The probabilistic mean path loss $L(h, r_i)$ averages LoS and NLoS losses weighted by their probabilities, which depend on the elevation angle $\theta_i = \tan^{-1}(h/r_i)$ and environment constants $a, b$ [s:008][s:010].
2. **Circular coverage region:** For any fixed altitude $h$, all ground points at distance $R$ from the UAV's ground projection experience the same path loss $L_{\text{th}}$, so the coverage region is a circular disc of radius $R(h)$ [s:014].
3. **Optimal altitude:** $R(h)$ has a single stationary point (maximum), found by solving $\partial R / \partial \theta = 0$, which yields $\theta_{\text{opt}}$ depending only on the environment—e.g., $\theta_{\text{opt}} = 20.34°$ for suburban, $75.52°$ for high-rise urban [s:014][s:016].
4. **Altitude from angle:** Given $\theta_{\text{opt}}$ and $L_{\text{th}}$, the maximum coverage radius $R_1$ and altitude $h_1 = R_1 / \tan\theta_{\text{opt}}$ are computed [s:016][s:017].
5. **Horizontal placement (MINLP):** A binary variable $u_i$ indicates whether user $i$ is inside the disc; the objective maximises $\sum u_i$ subject to distance constraints relaxed by a big-$M$ formulation, solved as a MINLP [s:018][s:019].
6. **Power shrink (SOCP):** The same covered-user set is re-enclosed by a smaller circle $C_2$ of radius $R_2$, found by solving a second-order cone program [s:020][s:021].
7. **Final altitude and power:** The altitude is adjusted to $h^\star = \max(h_{\min}, R_2 \tan\theta_{\text{opt}})$, and the minimum transmit power is $P_t = P_{\min} + L(h^\star, R_2)$ [s:021][s:022].

## 5. Concrete Walkthrough / Core Equation
We verify the geometric identity $h = R / \tan\theta$ that links the optimal altitude, coverage radius, and elevation angle [d:toy_check]. Suppose $\theta_{\text{opt}} = 45°$ and $R_1 = 1000$ m; then $h_1 = 1000 / \tan(45°) = 1000$ m. If we shrink the radius to $R_2 = 800$ m, the new altitude is $h^\star = 800 / \tan(45°) = 800$ m. The slant distance from the UAV to a border user is $d = \sqrt{h^2 + R^2} = R / \cos\theta$, which must equal $R_1 / \cos\theta_{\text{opt}}$ only when the user sits at the optimal angle; for the shrunk circle the slant distance is shorter, confirming lower path loss at the border [d:toy_check].

```python
# [d:toy_check]
import numpy as np

theta_opt = np.radians(45.0)   # optimal elevation angle in radians
R1 = 1000.0                     # max coverage radius (m)
R2 = 800.0                      # shrunk coverage radius (m)

# Altitude from geometry: h = R / tan(theta)
h1 = R1 / np.tan(theta_opt)
h2 = R2 / np.tan(theta_opt)

# Slant distance identity: d = R / cos(theta)
d1 = R1 / np.cos(theta_opt)
d2 = R2 / np.cos(theta_opt)

# Verify h = R / tan(theta) is consistent with d = sqrt(h^2 + R^2)
assert np.isclose(d1, np.sqrt(h1**2 + R1**2)), "Slant distance mismatch at R1"
assert np.isclose(d2, np.sqrt(h2**2 + R2**2)), "Slant distance mismatch at R2"

# Shrunk circle must have strictly smaller slant distance (lower path loss)
assert d2 < d1, "Shrunk radius should reduce slant distance"

# Verify h1 > h2 (lower altitude for smaller radius)
assert h1 > h2, "Altitude should decrease with smaller radius"

print(f"h1={h1:.1f} m, h2={h2:.1f} m, d1={d1:.1f} m, d2={d2:.1f} m")
```
[d:toy_check]

## 6. Verification & Where It Breaks
Simulations in a 3 km × 3 km area at $f_c = 2$ GHz with $P_t = 30$ dBm and $P_{\min} = -70$ dBm show that at $C_V = 6$ (highly clustered users) in the suburban environment, the proposed algorithm covers 70 users at $P_t = 25.5$ dBm, while a random-deployment baseline covers only 22 users at full $P_t = 30$ dBm [s:026]. Power savings grow with user heterogeneity because clustered users allow a much smaller enclosing circle ($R_2 \ll R_1$), whereas for uniform distributions ($C_V = 1$) the savings are minimal since $R_2 \approx R_1$ [s:025]. The method assumes a single UAV-BS, non-vehicular users, mean path loss (no shadowing or small-scale fading), and known user locations at planning time [s:007][s:009]. It does not address multi-UAV coordination, dynamic user mobility, or terrain-obstructed LoS/NLoS classification, which the authors note would require terrain knowledge unavailable at the planning phase [s:009]. The SOCP step relies on CVX and scales with the number of users, so very large user sets may require decomposition [s:021].
