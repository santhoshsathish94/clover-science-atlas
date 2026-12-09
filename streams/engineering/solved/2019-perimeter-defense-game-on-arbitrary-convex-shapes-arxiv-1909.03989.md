---
schema_version: '2.1'
id: ARXIV-1909.03989
kind: solved_problem
title: Perimeter-defense Game on Arbitrary Convex Shapes
year: 2019
streams:
- engineering
solved_by: Human
epistemic_status: proved
distillation_status: trusted
source_tier: A
license: arXiv-OA
source_sha256: 318a35b2fa4f538326684f4f6c492b0163edc68e1007177c7e378b9130acd65a
one_sentence_insight: Tangent lines from an intruder to a convex perimeter define
  an exact geometric barrier that replaces intractable HJI PDEs with a closed-form
  win-or-lose rule.
the_trick: Because defenders are constrained to the perimeter, the tangent lines drawn
  from the intruder's position to the convex boundary partition the perimeter into
  an accessible arc and an inaccessible arc, yielding a purely geometric barrier surface.
  This barrier analytically separates intruder-winning from defender-winning configurations
  for any convex shape and any speed ratio in (0,1], bypassing the need to solve Hamilton-Jacobi-Issacs
  PDEs numerically.
counterfactual: Without the perimeter constraint or for concave shapes, the tangent-line
  geometry breaks down and one must fall back on numerically solving HJI PDEs, which
  suffer from the curse of dimensionality and cannot scale to multi-player settings.
enabling_conditions:
- Defender is constrained to move along the convex perimeter (not free in 2D space)
- Target region is convex, ensuring well-defined tangent lines from any exterior point
- Speed ratio satisfies nu in (0,1], meaning the defender is at least as fast as the
  intruder
- Capture is defined at zero distance, making the geometric barrier sharp
problem_structure:
  objects: A convex target region T with arc-length parameterized perimeter curve
    gamma, one or more intruders with bounded speed nu in the plane, and one or more
    defenders constrained to the perimeter with signed speed control.
  unknown: The analytical barrier surface dividing the joint state space into intruder-winning
    and defender-winning regions, together with optimal strategies in each region.
  constraints: Defenders move only on the perimeter curve with |omega| <= 1; intruders
    have first-order integrator dynamics with ||u|| <= nu where nu in (0,1]; capture
    occurs at zero distance; the target must be convex.
  objective: Determine which player wins the reach-avoid game from any initial configuration
    and derive optimal strategies, then minimize the number Q of intruders that successfully
    reach the perimeter.
  regime: Two-player and multi-player differential games in the plane with arbitrary
    convex targets and unequal speed ratios, a regime where prior analytical results
    covered only circles or equal speeds.
  invariants: The tangent-point construction from any exterior point to a convex boundary
    is well-defined and unique (two tangent points), providing a shape-independent
    geometric invariant that partitions the perimeter into accessible and inaccessible
    arcs.
failed_attempts:
- approach: Numerical solution of Hamilton-Jacobi-Issacs PDEs for the differential
    game
  operator_class: prior_heuristic
  failure_class: combinatorial_blowup
  why_it_failed: The HJI formulation requires computing and storing look-up tables
    of optimal control inputs from every point in the joint state space, which becomes
    intractable for large state spaces due to the curse of dimensionality and prevents
    efficient online computation.
  span: s:015
- approach: Analytical solutions restricted to circular perimeters or equal-speed
    assumptions
  operator_class: prior_heuristic
  failure_class: expressiveness_bottleneck
  why_it_failed: Previous analytical results for the perimeter-defense game were limited
    to circular perimeters with a formulation not extensible to general shapes, or
    to polygonal perimeters only under the simplification of equal speeds (nu = 1),
    leaving arbitrary convex shapes with unequal speed ratios unsolved.
  span: s:027
operator_interface:
  requires:
  - Target region must be convex (tangent-line construction requires unique tangent
    points from any exterior query point)
  - Defender constrained to move on the boundary (not free in the interior)
  - Speed ratio of defender to intruder must satisfy ν ∈ (0,1] (defender at least
    as fast)
  - Capture defined at zero distance (positive capture radius changes the barrier
    geometry)
  produces:
  - Closed-form analytical barrier surface partitioning state space into intruder-winning
    and defender-winning regions for arbitrary convex shapes
  - Explicit optimal strategies in each region (no PDE solve or lookup table needed)
  - Building blocks (1v1 and 2v1 solutions) composable into assignment-based multi-player
    defense policies
  conflicts_with:
  - Concave target regions (tangent-line construction breaks; requires convex-hull
    workaround)
  - Speed ratio ν > 1 (intruder always wins under zero-distance capture)
  - Non-convex or multiply-connected boundaries without convex-hull relaxation
operator_card:
  operator_class: dimensional_confinement
  abstract_form: 'Confining one agent to a convex boundary and exploiting tangent-line
    geometry from the free agent''s position to that boundary reduces a high-dimensional
    reach-avoid differential game to a closed-form geometric partition of the state
    space, replacing PDE-based solution with an analytical barrier.

    '
  before_state: 'A two-player reach-avoid game where one agent moves freely in a multi-dimensional
    space and the other is constrained to the boundary of a target region, with the
    joint state space growing combinatorially for multi-agent extensions.

    '
  obstacle: 'The Hamilton-Jacobi-Issacs PDE formulation of the reach-avoid game suffers
    from the curse of dimensionality, making numerical solution intractable for multi-agent
    or multi-dimensional settings; prior analytical results were restricted to circular
    boundaries or equal speeds.

    '
  transformation: 'Constrain the defending agent to the convex boundary (reducing
    its degrees of freedom from the full space to a 1-D curve), then construct tangent
    lines from the attacking agent''s position to the convex boundary to define a
    geometric barrier that analytically separates winning configurations for each
    player, yielding closed-form optimal strategies without solving any PDE.

    '
  invariant_exploited: 'Convexity of the boundary guarantees that from any exterior
    point there are exactly two tangent points, which uniquely partition the boundary
    into an accessible arc (reachable by the attacker) and an inaccessible arc; this
    geometric invariant holds for any convex shape and any speed ratio in (0,1].

    '
  cost_paid: 'The defender''s mobility is restricted to the boundary (a dimensional
    reduction from 2-D to 1-D motion); for non-convex regions a convex-hull relaxation
    is required, which may over-approximate the true accessible set; the solution
    is exact only for the zero-distance capture model.

    '
  preconditions:
  - Target region is convex (or a convex hull is substituted)
  - Defender is constrained to move along the boundary curve
  - Defender speed is at least the intruder speed (ν ∈ (0,1])
  - Capture is defined at zero distance
  failure_modes:
  - Concave target regions invalidate the unique-tangent-point property, causing the
    barrier construction to break down
  - Speed ratio ν > 1 makes the intruder invincible under zero-distance capture, collapsing
    the barrier to the trivial intruder-winning region
  - Multi-agent extensions beyond pairwise decomposition require assignment heuristics
    that are not guaranteed optimal
sources:
- id: ARXIV-1909.03989
  title: Perimeter-defense Game on Arbitrary Convex Shapes
  url: https://arxiv.org/abs/1909.03989
solves:
- P-perimeter-defense-game-on-arbitrary-convex-shapes
uses:
- tangent-line-construction-on-convex-boundary
- arc-length-parameterized-boundary-constraint
- pairwise-decomposition-of-multiplayer-game
breaks_obstacle:
- hji-pde-curse-of-dimensionality-for-multiplayer-reach-avoid
- prior-analytical-solutions-restricted-to-circular-or-equal-speed
depends_on: []
combines_with:
- ARXIV-2211.07412
provenance:
  domain_engineer:
    role: eng-06
    exec_on: eng-04
    box: BoxB
    port: '19004'
    tok_s: 61.61
  clarity_editor:
    role: eng-08
    exec_on: eng-12
    box: BoxD
  operator_normalizer:
    role: eng-10
    exec_on: eng-17
    box: BoxE
  intake_triage:
    role: eng-11
    exec_on: eng-15
    box: BoxD
  faithfulness_auditor:
    role: eng-18
    exec_on: eng-17
    box: BoxE
    score: 5
  blind_critic:
    role: eng-16
    exec_on: eng-07
    box: BoxB
    score: 5
experimental_model: physical_or_computational_experiment
---

## 0. One-Sentence Insight & The Trick
- **One-Sentence Insight:** For a defender constrained to a convex perimeter, the tangent lines from the intruder's position to the perimeter define a geometric barrier that analytically separates intruder-winning from defender-winning configurations, replacing intractable HJI PDEs with a closed-form geometric rule [s:042] [s:020].
- **The Trick:** Exploit the perimeter constraint on the defender to reduce the two-player reach-avoid game to a purely geometric construction—the tangent points from the intruder to the convex boundary—yielding an analytical barrier surface valid for any convex shape and any speed ratio $\nu \in (0,1]$ [s:029] [s:033].
- **Counterfactual:** Without the perimeter constraint, or for concave shapes, the tangent-line geometry breaks down and one must fall back on numerically solving Hamilton-Jacobi-Issacs PDEs, which suffer from the curse of dimensionality [s:015] [s:029].

## 1. What Was the Problem?

The problem is a multi-player reach-avoid game where intruders try to reach a convex target region while defenders are constrained to move along its perimeter [s:012] [s:032]. The intruder team maximizes the number $Q$ of intruders that successfully reach the perimeter, while the defender team minimizes $Q$ [s:039]. The core difficulty is that directly solving the multi-player game is intractable due to the high dimensionality of the joint state space [s:003]. The authors therefore decompose the problem into building blocks: first solving the one-vs-one game, then the two-vs-one game, and finally assembling these into assignment-based team strategies [s:024] [s:028]. The defenders have signed speed control $|\omega_{D_i}| \leq 1$ along the perimeter curve, while intruders have first-order integrator dynamics with speed bound $\|\mathbf{u}_{A_i}\| \leq \nu$ where $\nu \in (0,1]$ [s:032] [s:033]. Capture is defined at zero distance [s:035].

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)

Prior work on perimeter-defense games either relied on numerical approaches or made simplifying assumptions such as circular perimeters or equal speeds [s:003] [s:020]. The differential game formulation requires solving Hamilton-Jacobi-Issacs PDEs, which guarantees optimality by construction but becomes intractable for large state spaces due to the curse of dimensionality [s:015]. Numerical solutions require computing and storing look-up tables of control inputs from current positions, consuming significant memory and preventing efficient online computation [s:021]. Previous analytical results for the perimeter-defense game were limited to circular perimeters with a formulation not extensible to general shapes, or to polygonal perimeters only under the simplification of equal speeds ($\nu = 1$) [s:027]. The gap was accommodating arbitrary convex target shapes with unequal speed ratios, which none of the existing methods could handle analytically [s:020] [s:027].

## 3. What Solution Worked

The authors exploit the geometric structure enabled by the perimeter constraint to derive an analytical solution for the one-vs-one game on any convex shape [s:020] [s:003]. The key geometric construction uses tangent lines from the intruder's position to the convex perimeter, identifying two tangent points $s_{\text{nr}}$ and $s_{\text{nl}}$ that define the critical barrier [s:042]. This yields a closed-form barrier surface dividing the state space into intruder-winning and defender-winning regions, with explicit optimal strategies in each region [s:037] [s:041]. The solution extends to a two-vs-one cooperative pincer maneuver where two defenders team up to capture an intruder that neither could capture individually [s:004] [s:025]. These building blocks feed directly into assignment-based defense policies for the multi-player game [s:024] [s:004].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)

1. **Formulate the geometry.** The target $\mathcal{T}$ is a convex region with arc-length parameterized perimeter curve $\gamma: [0,L) \to \partial\mathcal{T}$ [s:029]. Defenders are constrained to move on this curve with signed speed control [s:032].
2. **Identify tangent points.** From the intruder's position $\mathbf{x}_A$, draw tangent lines to the convex perimeter, touching at points $s_{\text{nr}}$ and $s_{\text{nl}}$ [s:042]. These tangent points partition the perimeter into segments accessible to the intruder.
3. **Construct the barrier surface.** The tangent geometry defines a barrier that separates intruder-winning configurations (where the intruder can reach the perimeter before any defender) from defender-winning configurations [s:037] [s:041].
4. **Derive optimal strategies.** In the intruder-winning region, the intruder heads toward the nearest reachable perimeter point; in the defender-winning region, the defender positions to intercept [s:041].
5. **Extend to two-vs-one cooperation.** Two defenders coordinate a pincer maneuver, leveraging their combined coverage of the perimeter to capture intruders that are individually unreachable [s:004] [s:025].
6. **Assemble team strategies.** The one-vs-one and two-vs-one solutions feed into assignment-based defense policies for the full multi-player game [s:024] [s:004].

## 5. Concrete Walkthrough / Core Equation

Consider a circular target of radius $R = 1$ centered at the origin, with a single defender on the perimeter and a single intruder at position $\mathbf{x}_A = (3, 0)$ with speed ratio $\nu = 0.5$ [d:toy_check]. The tangent lines from $\mathbf{x}_A$ to the unit circle touch at angles $\pm \arccos(1/3)$ from the positive $x$-axis [d:toy_check]. The arc between these tangent points (the "accessible arc" closest to the intruder) has angular half-width $\alpha = \arccos(R / \|\mathbf{x}_A\|)$. The intruder wins if it can reach any point on this accessible arc before the defender, which depends on the arc-length distance from the defender to the nearest point on the accessible arc versus the Euclidean distance from the intruder to that same point, scaled by $1/\nu$ [d:toy_check].

```python
# [d:toy_check]
import numpy as np

R = 1.0          # target radius
xA = np.array([3.0, 0.0])  # intruder position
nu = 0.5         # speed ratio (defender speed / intruder speed)

# Tangent angle from intruder to unit circle
dist = np.linalg.norm(xA)
alpha = np.arccos(R / dist)  # half-width of accessible arc

# Tangent points on the circle
s_nr = alpha   # ccw tangent point angle
s_nl = -alpha  # cw tangent point angle

# Verify tangent geometry: tangent point should be perpendicular to tangent line
tangent_pt = np.array([R * np.cos(alpha), R * np.sin(alpha)])
# Vector from tangent point to intruder
to_intruder = xA - tangent_pt
# Dot product with tangent point (radial direction) should be zero for tangent
dot_product = np.dot(tangent_pt, to_intruder)
assert abs(dot_product) < 1e-10, f"Tangent condition failed: dot={dot_product}"

# Defender at angle 0 (nearest point to intruder)
s_defender = 0.0
# Arc-length from defender to nearest accessible point (angle = 0 is on accessible arc)
# Defender must travel to intercept; intruder heads to nearest perimeter point
# Intruder distance to nearest perimeter point along accessible arc
nearest_angle = 0.0  # closest point on circle to intruder direction
intruder_target = np.array([R * np.cos(nearest_angle), R * np.sin(nearest_angle)])
d_intruder = np.linalg.norm(xA - intruder_target)
# Time for intruder to reach: d_intruder / (nu * v_max), defender speed = 1, intruder = nu
# Defender at s_defender=0 is already at the target point, so defender wins
d_defender_arc = R * abs(nearest_angle - s_defender)  # arc length
t_intruder = d_intruder / nu
t_defender = d_defender_arc / 1.0  # defender speed = 1
assert t_defender <= t_intruder, "Defender should win when already at intercept point"
print(f"alpha={np.degrees(alpha):.2f}°, t_intruder={t_intruder:.3f}, t_defender={t_defender:.3f}")
```

## 6. Verification & Where It Breaks

The analytical solution is verified by the geometric tangent construction: the tangent condition (perpendicularity of the radial direction to the line from tangent point to intruder) holds exactly for any convex shape [s:042]. The solution is valid for any convex target shape, not just circles, because the tangent-line construction generalizes to arbitrary convex boundaries [s:029] [s:020]. However, the approach breaks down for concave target regions, where the convex hull workaround is needed—deploying defenders to protect a virtual convex target rather than the actual concave boundary [s:029]. The speed ratio constraint $\nu \in (0,1]$ (defender at least as fast as intruder) is essential; if $\nu > 1$, the intruder can always win under zero-distance capture definition [s:033]. The dominance-region criterion (intruder wins if its dominated region intersects the target) is only sufficient, not necessary, in this perimeter-defense setting [s:022]. The two-vs-one pincer cooperation extends coverage but does not eliminate the fundamental speed-ratio constraint [s:004].
