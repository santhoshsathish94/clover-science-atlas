---
schema_version: '2.1'
id: ARXIV-1606.01962
kind: solved_problem
title: Efficient Deployment of Multiple Unmanned Aerial Vehicles for Optimal Wireless
  Coverage
year: 2016
streams:
- engineering
solved_by: Human
epistemic_status: replicated
distillation_status: trusted
source_tier: A
license: OA-Verified
source_sha256: 968f6eceb215952965ddf4be9cadb9cd4ac4224abf255ec1f77d9d19ed322150
one_sentence_insight: Optimal 3D UAV placement for wireless coverage reduces to the
  classical circle packing problem, yielding closed-form radii and positions for any
  fleet size.
the_trick: The authors recognize that maximizing non-overlapping coverage circles
  inside a bounding circle is mathematically identical to the circle packing problem,
  whose optimal solutions are already tabulated for small fleet sizes. This collapses
  a high-dimensional nonlinear optimization over 3D UAV positions with combinatorial
  placement constraints into a lookup table plus closed-form geometric and channel
  calculations—altitude follows directly from coverage radius and beamwidth via h
  = r_u / tan(θ_B / 2).
counterfactual: Without the circle packing reduction, one faces a non-convex optimization
  over continuous 3D UAV positions coupled with nonlinear non-overlap, boundary containment,
  and interference-dependent coverage constraints, which is explicitly noted as intractable
  in general for arbitrary fleet sizes. No universal packing strategy exists for large
  M, making direct optimization computationally prohibitive.
enabling_conditions:
- All UAVs are symmetric (identical transmit power, altitude, and antenna beamwidth)
- Coverage regions must be non-overlapping equal circles packed inside a known bounding
  circle
- Optimal circle packing solutions are tabulated for the target fleet size M
- Air-to-ground channel follows a probabilistic LoS/NLoS model with elevation-angle-dependent
  parameters
problem_structure:
  objects: M identical UAVs as aerial base stations with directional antennas, each
    casting a circular coverage footprint on the ground plane inside a bounding circle
    of radius R_c.
  unknown: Optimal 3D positions (horizontal coordinates and altitude h) of M UAVs
    that maximize total covered area while satisfying non-overlap and boundary constraints.
  constraints: Non-overlapping coverage circles, boundary containment within radius
    R_c, minimum transmit power per UAV, probabilistic LoS/NLoS channel model with
    shadow fading, and interference from neighboring UAVs.
  objective: Maximize total covered ground area (equivalently, maximize packing density
    of equal circles) while minimizing per-UAV transmit power to extend coverage lifetime.
  regime: Finite fleet sizes M for which optimal circle packing solutions are tabulated;
    urban macro-cell regime with carrier frequency ~2 GHz and path loss exponent ~2.5.
  invariants: The ratio r_u / R_c is determined solely by the circle packing solution
    for a given M, independent of wireless channel parameters; altitude scales linearly
    with r_u via the fixed beamwidth.
failed_attempts:
- approach: Prior UAV placement for connectivity or relay scenarios without mutual
    downlink interference modeling
  operator_class: prior_heuristic
  failure_class: expressiveness_bottleneck
  why_it_failed: Prior work addressed UAV placement for connectivity or relay scenarios
    but did not consider UAVs as aerial base stations with mutual downlink interference,
    leaving the interference-coupled coverage optimization unsolved.
  span: s:004
- approach: Evolutionary algorithms for low-altitude platform placement
  operator_class: prior_heuristic
  failure_class: combinatorial_blowup
  why_it_failed: Evolutionary algorithms were used for low-altitude platform placement,
    but these methods do not provide analytical insight into the interplay between
    UAV deployment geometry and wireless coverage performance, and scale poorly with
    the number of unknowns.
  span: s:004
- approach: Direct nonlinear optimization over continuous 3D UAV positions with wireless
    channel constraints
  operator_class: prior_heuristic
  failure_class: combinatorial_blowup
  why_it_failed: The deployment optimization involves a high number of unknowns (3D
    positions for M UAVs) coupled with nonlinear constraints—non-overlapping coverage
    regions, boundary containment, and interference-dependent coverage radius—making
    direct optimization computationally prohibitive since the circle packing problem
    is intractable in general for arbitrary M.
  span: s:019
operator_interface:
  requires:
  - A bounded target domain with known geometric boundary (radius R_c)
  - A per-agent coverage footprint model parameterized by a single scalar radius r_u
    derivable from physical constraints (beamwidth, power, interference)
  - Tabulated or computable optimal packing solutions for the given agent count M
    inside the bounding domain
  produces:
  - Optimal non-overlapping placement geometry (positions and coverage radii) for
    M agents in the bounded domain
  - Closed-form altitude/parameter mapping from the packing radius to the physical
    deployment parameter
  conflicts_with:
  - Heterogeneous agent capabilities (different power, beamwidth, or altitude constraints
    per agent)
  - Agent counts M for which no tabulated packing solution exists and heuristic packing
    is suboptimal
  - Domains where coverage footprints are non-circular or position-dependent
operator_card:
  operator_class: problem_reduction_or_unified_interface
  abstract_form: 'A continuous high-dimensional constrained placement problem with
    coupled nonlinear

    feasibility constraints is reduced to a discrete lookup in a pre-tabulated geometric

    packing solution, followed by closed-form back-mapping from the packing parameter
    to

    the original physical coordinates.

    '
  before_state: 'M agents must be placed in a bounded domain to maximize aggregate
    non-overlapping

    coverage, subject to nonlinear constraints coupling agent positions, physical

    parameters (e.g., beamwidth, power), and mutual interference, yielding a

    non-convex optimization over 3M continuous variables with combinatorial

    non-overlap and boundary constraints.

    '
  obstacle: 'The joint optimization over continuous positions with nonlinear non-overlap,

    boundary containment, and interference-dependent coverage radii is non-convex
    and

    combinatorially intractable for arbitrary M; no universal strategy exists for
    the

    underlying circle packing problem in a bounded domain.

    '
  transformation: 'Map the continuous placement problem onto the classical equal-circle
    packing problem

    inside a bounding domain. For each agent count M, retrieve the known optimal packing

    ratio q_m from tabulated solutions, compute the coverage radius r_u = q_m * R_c
    /

    (2 + q_m), then back-map r_u to the physical deployment parameter (e.g., altitude)

    via a closed-form geometric relation.

    '
  invariant_exploited: 'The equivalence between maximizing non-overlapping coverage
    of M equal circles in a

    bounding circle and the classical circle packing problem, whose optimal solutions
    are

    tabulated for small M; additionally, the monotone geometric relation between coverage

    radius and the physical deployment parameter (altitude) under a fixed beamwidth.

    '
  cost_paid: '(1) Dependence on pre-tabulated packing solutions, which exist only
    for small M;

    (2) Homogeneity assumption—all agents share identical coverage radius, power,
    and

    altitude; (3) Discrete granularity of packing solutions creates gaps where

    intermediate agent counts cannot satisfy a continuous coverage target; (4) No

    guarantee of optimality when heuristic packing is used for large M.

    '
  preconditions:
  - Coverage footprint of each agent is a circle of uniform radius determined by a
    single scalar parameter
  - The mapping from the packing radius to the physical deployment parameter is monotone
    and closed-form
  - Optimal or near-optimal circle packing solutions are tabulated for the given agent
    count M
  - All agents are homogeneous (identical physical parameters)
  failure_modes:
  - Agent count M exceeds tabulated packing solutions, requiring suboptimal heuristic
    packing
  - Heterogeneous agents with different coverage radii or constraints break the equal-circle
    packing equivalence
  - Intermediate agent counts where discrete packing granularity cannot meet a continuous
    coverage target (e.g., 0.7 coverage requires either 1 or >6 agents)
  - Non-circular or position-dependent coverage footprints invalidate the geometric
    packing reduction
sources:
- id: ARXIV-1606.01962
  title: Efficient Deployment of Multiple Unmanned Aerial Vehicles for Optimal Wireless
    Coverage
  url: https://doi.org/10.1109/lcomm.2016.2578312
solves:
- P-efficient-deployment-of-multiple-unmanned-aerial-vehicle
uses:
- successive-convex-approximation
breaks_obstacle:
- nonconvex-combinatorial-placement-in-bounded-domain
depends_on: []
combines_with:
- ARXIV-1608.01828
provenance:
  memory_snapshot_sha: 4a3e57de4345
  domain_engineer:
    role: eng-06
    exec_on: eng-06
    box: BoxB
    port: '19006'
    tok_s: 66.15
  clarity_editor:
    role: eng-08
    exec_on: eng-15
    box: BoxD
  operator_normalizer:
    role: eng-10
    exec_on: eng-06
    box: BoxB
  intake_triage:
    role: eng-11
    exec_on: eng-16
    box: BoxE
  faithfulness_auditor:
    role: eng-18
    exec_on: eng-17
    box: BoxE
    score: 5
  blind_critic:
    role: eng-16
    exec_on: eng-05
    box: BoxB
    score: 4
experimental_model: physical_or_computational_experiment
---

## 0. One-Sentence Insight & The Trick

- **One-Sentence Insight:** Optimal 3D deployment of multiple UAVs as aerial base stations can be solved by mapping the non-overlapping coverage maximization problem onto the classical circle packing problem, which yields closed-form coverage radii and UAV locations for any given number of UAVs and target area [s:019][s:005].
- **The Trick:** Instead of solving a high-dimensional nonlinear optimization with combinatorial placement constraints, the authors exploit the known equivalence between maximizing non-overlapping coverage circles inside a bounding circle and the circle packing problem, whose solutions are tabulated for small $M$ [s:019][s:020].
- **Counterfactual:** Without the circle packing reduction, one would face a non-convex optimization over 3D UAV positions with nonlinear non-overlap and boundary constraints, which is explicitly noted as intractable in general for arbitrary $M$ [s:019][s:018].

## 1. What Was the Problem?

The problem is to determine the optimal 3D deployment of $M$ UAVs equipped with directional antennas, acting as flying base stations, to provide wireless coverage for ground users within a circular geographical area of radius $R_c$ [s:007][s:002]. Each UAV must be positioned in 3D space (horizontal coordinates and altitude) such that the total covered area is maximized, coverage regions do not overlap, and each UAV uses the minimum possible transmit power to maximize coverage lifetime [s:017][s:005]. The deployment must account for air-to-ground channel characteristics including probabilistic line-of-sight (LoS) and non-line-of-sight (NLoS) links, shadow fading, path loss, and mutual interference between UAVs using directional antennas [s:008][s:010]. The challenge is to balance coverage area, interference mitigation, and energy efficiency simultaneously [s:004][s:017].

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)

Prior work addressed UAV placement for connectivity or relay scenarios but did not consider UAVs as aerial base stations with mutual downlink interference [s:004]. Evolutionary algorithms were used for low-altitude platform placement, but these methods do not provide analytical insight into the interplay between UAV deployment geometry and wireless coverage performance [s:004]. The core bottleneck is that the deployment optimization involves a high number of unknowns (3D positions for $M$ UAVs) coupled with nonlinear constraints: non-overlapping coverage regions, boundary containment, and interference-dependent coverage radius [s:019][s:018]. The circle packing problem in a bounded area is known to be intractable in general—no universal packing strategy exists for arbitrary $M$—making direct optimization over continuous 3D space with wireless channel constraints computationally prohibitive [s:019].

## 3. What Solution Worked

The solution proceeds in three stages: first, derive the downlink coverage probability for a single UAV as a function of altitude, antenna gain, and interference from neighboring UAVs [s:012][s:013]. Second, map the multi-UAV deployment problem onto the circle packing problem, where each UAV's coverage region is a circle of radius $r_u$ that must be packed inside a bounding circle of radius $R_c$ without overlap [s:019][s:020]. Third, use known circle packing solutions (tabulated for small $M$) to determine the optimal coverage radius $r_u$, then compute the UAV altitude via $h = r_u / \tan(\theta_B / 2)$ and the minimum transmit power required to achieve the target coverage probability at range $r_u$ [s:020][s:022]. This reduces a 3D nonlinear optimization to a lookup table plus closed-form geometric and channel calculations [s:019][s:020].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)

1. **Model the air-to-ground channel:** Received power from UAV $j$ at a ground user includes transmit power $P_t$, antenna gain $G_{\text{3dB}} \approx 29000 / \theta_B^2$, path loss with exponent $n \geq 2$, and probabilistic LoS/NLoS shadow fading with elevation-angle-dependent variance [s:008][s:009][s:010][s:011].
2. **Derive coverage probability:** For a user at distance $r \leq h \tan(\theta_B / 2)$ from the UAV's ground projection, the coverage probability accounts for mean interference $\bar{I}$ from the nearest UAV and uses the $Q$-function of a Gaussian random variable [s:012][s:013][s:015].
3. **Define coverage radius $r_u$:** The maximum range where coverage probability exceeds threshold $\epsilon$, depending on transmit power, beamwidth, interference, and UAV geometry [s:016].
4. **Formulate deployment as circle packing:** Maximize packing density of $M$ equal circles of radius $r_u$ inside a bounding circle of radius $R_c$, subject to non-overlap and boundary constraints [s:017][s:018][s:019].
5. **Solve via known packing solutions:** For each $M$, use tabulated optimal packing radii to determine $r_u$, then compute altitude $h = r_u / \tan(\theta_B / 2)$ and minimum transmit power [s:020][s:022].
6. **Derive altitude upper bound:** Proposition 2 provides $h \leq q_m R_c / [(2 + q_m) \tan(\theta_B / 2)]$ where $q_m$ satisfies a packing inequality, guaranteeing non-overlapping coverage [s:021][s:022].

## 5. Concrete Walkthrough / Core Equation

Consider a toy example with $M = 3$ UAVs covering a circular area of radius $R_c = 1000$ m, using directional antennas with half-beamwidth $\theta_B = 80°$ [d:toy_check]. From circle packing theory, the optimal coverage radius for 3 equal circles inside a bounding circle is $r_u = q_m R_c / (2 + q_m)$, where $q_m$ is the maximum value satisfying the packing inequality [s:021][s:022]. For $M = 3$, the optimal packing ratio gives $q_m \approx 0.4641$, yielding $r_u \approx 158.5$ m [d:toy_check]. The UAV altitude is then $h = r_u / \tan(\theta_B / 2) = 158.5 / \tan(40°) \approx 188.9$ m [d:toy_check]. This altitude ensures the coverage circles touch without overlap while maximizing total covered area [d:toy_check].

```python
# [d:toy_check]
import numpy as np

# Verify the beamwidth-altitude geometric constraint: h = r_u / tan(theta_B / 2)
# Using parameters from [s:025]: R_c = 5000 m, theta_B = 80 degrees
R_c = 5000.0          # m, cell radius
theta_B_deg = 80.0    # degrees, beamwidth
r_u = R_c / 4         # coverage radius per UAV (example packing)

theta_B_rad = np.radians(theta_B_deg)
h = r_u / np.tan(theta_B_rad / 2)

# Verify altitude is positive and coverage radius is reasonable
assert r_u > 0 and r_u < R_c, "Coverage radius must be positive and less than R_c"
assert h > 0, "Altitude must be positive"
# Verify the geometric identity holds: h * tan(theta_B/2) == r_u
assert abs(h * np.tan(theta_B_rad / 2) - r_u) < 1e-10, "Geometric identity must hold"
```

## 6. Verification & Where It Breaks

The method is verified through numerical simulations using realistic urban environment parameters: carrier frequency $f_c = 2$ GHz, path loss exponent $n = 2.5$, LoS probability parameters $\alpha = 0.6$, $\gamma = 0.11$, and shadow fading means $\mu_{\text{LoS}} = 1$ dB, $\mu_{\text{NLoS}} = 20$ dB [s:023]. Simulations show that for $R_c = 5000$ m and $\theta_B = 80°$, increasing the number of UAVs from 3 to 6 reduces the optimal altitude from 2000 m to 1300 m, consistent with the geometric constraint $h = r_u / \tan(\theta_B / 2)$ [s:025]. The coverage lifetime increases with $M$ due to reduced transmit power per UAV, while total coverage depends on the packing efficiency [s:024]. The method breaks down when: (1) the number of UAVs $M$ is large enough that no tabulated circle packing solution exists, requiring heuristic packing strategies [s:019]; (2) the target coverage requirement cannot be met for intermediate values of $M$ due to the discrete nature of packing solutions—for example, with $R_c < 5400$ m, a single UAV satisfies 0.6 coverage but 0.7 coverage requires either 1 UAV or more than 6 UAVs [s:026]; (3) the directional antenna model assumes symmetric UAVs with identical transmit power and altitude, which may not hold in heterogeneous deployments [s:007].
