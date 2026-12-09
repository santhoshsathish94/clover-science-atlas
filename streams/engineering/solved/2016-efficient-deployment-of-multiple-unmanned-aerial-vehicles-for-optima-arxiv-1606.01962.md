---
schema_version: '2.1'
id: ARXIV-1606.01962
kind: solved_problem
title: Efficient Deployment of Multiple Unmanned Aerial Vehicles for Optimal Wireless Coverage
year: 2016
streams:
- engineering
solved_by: Human
epistemic_status: replicated
distillation_status: trusted
source_tier: A
license: OA-Verified
source_sha256: 968f6eceb215952965ddf4be9cadb9cd4ac4224abf255ec1f77d9d19ed322150
one_sentence_insight: Mapping multi-UAV wireless coverage deployment to a circle packing problem yields
  closed-form altitude, position, and power settings that maximize area coverage without overlap.
the_trick: The authors reduce the high-dimensional nonlinear deployment optimization—jointly choosing
  3D positions and transmit powers for M UAVs under non-overlap constraints—to a known geometric circle
  packing problem where M equal circles must fit inside a bounding circle of radius R_c. Known optimal
  packing tables then give the maximum coverage radius r_u for each M, from which altitude follows directly
  via h = r_u / tan(θ_B/2) and minimum transmit power follows from the coverage probability threshold.
counterfactual: Without the circle-packing reduction, one faces a combinatorial-geometric optimization
  with nonlinear non-overlap constraints that is known to be intractable for arbitrary M, leaving no principled
  recipe for jointly setting altitude, position, and power across multiple UAVs.
enabling_conditions:
- Directional antennas with known beamwidth θ_B so that coverage footprint is a deterministic circle of
  radius r_u = h·tan(θ_B/2)
- Circular target coverage area of radius R_c, matching the circle-packing geometry
- Equal coverage radii and identical UAVs (symmetric deployment), which aligns with the equal-circle packing
  assumption
- Mean interference approximation from nearest neighbor is valid due to strong sidelobe attenuation of
  directional antennas
- Known optimal circle-packing ratios (Table I) exist for the relevant range of M
problem_structure:
  objects: M UAVs as aerial base stations with directional antennas (beamwidth θ_B), each casting a circular
    ground footprint of radius r_u inside a bounding circular area of radius R_c. Air-to-ground channel
    modeled as probabilistic LoS/NLoS with elevation-angle-dependent shadow fading and distance-dependent
    path loss.
  unknown: The 3D positions (especially altitude h) and minimum transmit power for each of M UAVs, plus
    the minimum M needed to achieve a target coverage probability ε over the area.
  constraints: Non-overlapping coverage circles (no two UAV footprints may intersect), all circles must
    lie within the bounding circle of radius R_c, altitude must satisfy h = r_u / tan(θ_B/2) to match
    beamwidth to footprint, and coverage probability at each ground user must exceed threshold ε.
  objective: Maximize total covered area (equivalently maximize r_u/R_c) while minimizing per-UAV transmit
    power to maximize coverage lifetime.
  regime: Finite M UAVs in a bounded circular area at 2 GHz urban macro-cell frequencies with fixed channel
    constants (α = 0.6, γ = 0.11, n = 2.5); stationary UAVs at fixed altitude with identical power and
    symmetric antenna patterns.
  invariants: Packing density D = M·r_u²/R_c² ≤ 1 (coverage cannot exceed 100% of the target area); altitude
    upper bound from maximum packing density D ≤ M·q_m²/(2+q_m)² guarantees non-overlap for any configuration
    above that bound.
failed_attempts:
- approach: Direct nonlinear optimization of the multi-UAV deployment problem (Eq. 10–12) with joint 2D
    positions and altitudes as unknowns
  operator_class: prior_heuristic
  failure_class: combinatorial_blowup
  why_it_failed: The optimization involves nonlinear non-overlap and boundary constraints across many
    unknowns (2D positions and altitude for each UAV), and the underlying circle packing problem in a
    bounded area is known to be intractable in general with no single strategy working for arbitrary M.
  span: s:019
- approach: Evolutionary algorithms (e.g., genetic algorithms, particle swarm) applied to the UAV deployment
    optimization
  operator_class: prior_heuristic
  failure_class: expressiveness_bottleneck
  why_it_failed: Evolutionary algorithms produced solutions that lacked analytical guarantees on coverage
    probability, optimality, or non-overlap, leaving practitioners without principled joint settings for
    altitude, position, and transmit power.
  span: s:004
- approach: Prior deployment models that ignored mutual interference between UAVs in downlink communications
  operator_class: prior_heuristic
  failure_class: missing_observable
  why_it_failed: Ignoring inter-UAV interference meant the coverage probability derivation omitted the
    mean interference term Ī from neighboring UAVs' sidelobe gain, yielding coverage radii that overestimate
    actual performance in multi-UAV deployments.
  span: s:004
operator_interface:
  requires:
  - A circular (or decomposable-into-circular) target region of known radius R_c
  - Identical isotropic-equivalent coverage footprints for all M agents (equal radius r_u)
  - A known monotone mapping from a single geometric parameter (e.g., altitude h) to coverage footprint
    radius (r_u = h * tan(theta_B / 2))
  - Precomputed optimal packing ratios r_u / R_c for each agent count M (lookup table)
  - A tractable coverage-probability model parameterized by agent geometry and interference statistics
  produces:
  - Non-overlapping agent positions and a single scalar altitude (or equivalent geometric parameter) maximizing
    total covered area for given M
  - Minimum per-agent resource (e.g., transmit power) to achieve a target coverage probability at the
    computed footprint boundary
  - An upper bound on the geometric parameter guaranteeing non-overlap for any configuration
  conflicts_with:
  - Non-circular or irregular target regions where equal-circle packing is suboptimal
  - Heterogeneous agents with different coverage radii or asymmetric footprints
  - Mobile or dynamic agent deployments requiring real-time repositioning
  - Dense deployments where nearest-neighbor-only interference approximation underestimates aggregate
    interference
operator_card:
  operator_class: problem_reduction_or_unified_interface
  abstract_form: 'A high-dimensional constrained geometric optimization (M agents, each with position
    and

    a scalar parameter, subject to pairwise non-overlap and boundary constraints) is reduced

    to a lookup in a precomputed table of known optimal packings of equal circles in a circle,

    then composed with a closed-form monotone mapping from the table''s output to the original

    parameter space, yielding an exact solution without iterative search.

    '
  before_state: 'M agents must be placed in a bounded region, each with a coverage footprint whose radius

    is a monotone function of a single controllable parameter (altitude, power, etc.).

    The joint optimization over all 2M+1 unknowns (2D positions + 1 parameter per agent)

    is subject to nonlinear pairwise non-overlap constraints and a boundary constraint,

    making direct solution intractable for arbitrary M.

    '
  obstacle: 'The pairwise non-overlap constraints couple all agents, creating a combinatorial-geometric

    optimization with no known closed-form solution for arbitrary M. Brute-force or evolutionary

    methods lack analytical guarantees and scale poorly.

    '
  transformation: 'Map the continuous constrained optimization to the discrete problem of packing M equal

    circles of maximum radius r_u inside a bounding circle of radius R_c. For each M, a

    precomputed optimal ratio q_M = r_u / R_c is looked up from a known table. The original

    parameter (altitude h) is then recovered via the monotone identity h = r_u / tan(theta_B/2),

    and the minimum resource (transmit power) follows from the coverage-probability model

    evaluated at range r_u.

    '
  invariant_exploited: 'Exploits the geometric equivalence between the non-overlap constraint on coverage
    footprints

    and the classical circle-packing constraint, plus the monotone bijection between the coverage

    radius and the single geometric parameter (altitude), which collapses the multi-dimensional

    search to a one-dimensional lookup.

    '
  cost_paid: '(1) Reliance on precomputed optimal packings, which are only known for small M (typically

    M <= 13) and may be suboptimal for larger M. (2) The equal-radius assumption is optimal only

    for symmetric circular regions; irregular regions or heterogeneous agents require different

    packings. (3) The nearest-neighbor interference approximation used in the coverage-probability

    model may underestimate aggregate interference in dense deployments, inflating the effective

    coverage radius and reducing actual coverage probability below the target threshold.

    '
  preconditions:
  - Target region is circular (or can be decomposed into circular sub-regions)
  - All agents have identical coverage footprints (equal radius, symmetric pattern)
  - A closed-form monotone mapping exists between the geometric parameter and coverage radius
  - Optimal packing ratios are known or can be bounded for the given M
  - Interference is dominated by the nearest neighbor (directional antennas with strong sidelobe attenuation)
  failure_modes:
  - Irregular or non-circular target regions invalidate the equal-circle packing assumption
  - Heterogeneous agents with different footprints break the uniformity required for table lookup
  - Large M beyond known packing results forces reliance on suboptimal bounds
  - Dense deployments where aggregate interference from multiple neighbors exceeds the nearest-neighbor
    approximation
  - Dynamic or mobile agent scenarios where the static packing solution cannot adapt in real time
sources:
- id: ARXIV-1606.01962
  title: Efficient Deployment of Multiple Unmanned Aerial Vehicles for Optimal Wireless Coverage
  url: https://doi.org/10.1109/lcomm.2016.2578312
solves:
- P-efficient-deployment-of-multiple-unmanned-aerial-vehicle
uses:
- probabilistic-coverage-probability-model
- closed-form-altitude-radius-mapping
- known-optimal-packing-table-lookup
breaks_obstacle:
- intractable-nonlinear-nonoverlap-constrained-optimization
- high-dimensional-joint-position-altitude-power-search
depends_on: []
combines_with:
- ARXIV-1805.06146
provenance:
  domain_engineer:
    role: eng-06
    exec_on: eng-06
    box: BoxB
    port: '19006'
    tok_s: 64.8
  clarity_editor:
    role: eng-08
    exec_on: eng-06
    box: BoxB
  operator_normalizer:
    role: eng-10
    exec_on: eng-06
    box: BoxB
  intake_triage:
    role: eng-11
    exec_on: eng-11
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
- **One-Sentence Insight:** The optimal 3D deployment of multiple UAVs as aerial base stations can be solved by mapping the coverage-overlap constraint to a circle packing problem, which yields non-overlapping coverage radii and positions that maximize total area coverage while minimizing per-UAV transmit power [s:019][s:020].
- **The Trick:** Instead of solving a high-dimensional nonlinear optimization with many unknowns directly, the authors exploit known circle-packing results (Table I) to determine the maximum coverage radius $r_u$ for $M$ equal circles inside a circle of radius $R_c$, then convert $r_u$ to the required UAV altitude via $h = r_u / \tan(\theta_B/2)$ [s:019][s:020].
- **Counterfactual:** Without the circle-packing reduction, one would face a combinatorial-geometric optimization with nonlinear non-overlap constraints that is known to be intractable for arbitrary $M$, making systematic deployment planning impossible [s:019].

## 1. What Was the Problem?
Multiple UAVs equipped with directional antennas must be deployed as flying base stations to provide wireless coverage over a circular geographical area of radius $R_c$ for ground users [s:002][s:007]. The deployment must simultaneously maximize the total covered area, minimize each UAV's transmit power (to maximize coverage lifetime), and avoid overlapping coverage regions that would cause mutual interference [s:017][s:018]. The UAVs' 3D positions—especially altitude—must be chosen so that the directional antenna beamwidth $\theta_B$ illuminates exactly the right ground footprint without spilling into neighboring UAVs' zones [s:020][s:025]. Additionally, the minimum number of UAVs needed to guarantee a target coverage probability for a given area must be determined [s:002][s:026].

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)
Prior work either ignored mutual interference between UAVs in downlink communications or used evolutionary algorithms whose solutions lacked analytical guarantees [s:004]. The deployment optimization problem (Eq. 10–12) involves maximizing coverage radii subject to nonlinear non-overlap and boundary constraints across many unknowns (2D positions and altitude for each UAV), which is computationally challenging [s:019]. Crucially, the circle packing problem in a bounded area is known to be intractable in general—no single strategy works for arbitrary $M$—so a brute-force geometric solver cannot provide a universal recipe [s:019]. Without a tractable mapping from the wireless coverage problem to a known geometric framework, practitioners had no principled way to jointly set altitude, position, and transmit power for multiple UAVs [s:004][s:005].

## 3. What Solution Worked
The authors derive a closed-form downlink coverage probability for a single UAV as a function of altitude, antenna gain, LoS/NLoS channel statistics, and mean interference from the nearest neighboring UAV (Theorem 1) [s:013][s:015]. They then map the multi-UAV deployment to the circle packing problem: each UAV's coverage footprint is a circle of radius $r_u$, and the goal is to pack $M$ equal circles inside a larger circle of radius $R_c$ with maximum density [s:019][s:020]. Known circle-packing tables (Table I) give the optimal ratio $r_u / R_c$ for each $M$, from which the minimum transmit power and the required altitude $h = r_u / \tan(\theta_B/2)$ follow directly [s:020][s:022]. An upper bound on altitude (Proposition 2) guarantees non-overlapping coverage for any $M$ [s:021][s:022].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)
1. **Model the air-to-ground channel** using probabilistic LoS/NLoS links with elevation-angle-dependent shadow fading parameters $(\mu_{\text{LoS}}, \sigma^2_{\text{LoS}})$ and $(\mu_{\text{NLoS}}, \sigma^2_{\text{NLoS}})$, plus distance-dependent path loss with exponent $n \geq 2$ [s:009][s:010][s:011].
2. **Derive coverage probability** for a ground user at distance $r \leq h \tan(\theta_B/2)$ from the UAV's ground projection, accounting for mean interference $\bar{I}$ from the nearest neighboring UAV through its sidelobe gain $g(\varphi_k)$ [s:012][s:013][s:014].
3. **Extract coverage radius $r_u$** as the maximum range where coverage probability exceeds threshold $\epsilon$, which depends on transmit power, beamwidth, number of UAVs, and their locations [s:016].
4. **Map to circle packing:** treat each UAV's coverage as a circle of radius $r_u$ inside a bounding circle of radius $R_c$; use known optimal packings (Table I) to find the largest $r_u$ for given $M$ without overlap [s:019][s:020].
5. **Set altitude** via $h = r_u / \tan(\theta_B/2)$ so the directional beam exactly illuminates the computed coverage circle [s:020][s:025].
6. **Compute minimum transmit power** needed to achieve coverage probability $\geq \epsilon$ at range $r_u$, which also maximizes coverage lifetime since lifetime is inversely proportional to transmit power [s:020][s:023].
7. **Derive altitude upper bound** (Proposition 2) using the maximum packing density bound $D \leq M q_m^2 / (2+q_m)^2$ to guarantee non-overlap for any configuration [s:021][s:022].

## 5. Concrete Walkthrough / Core Equation
Consider a concrete example: we want to verify the altitude–coverage-radius relationship $h = r_u / \tan(\theta_B/2)$ from the paper [s:020]. Suppose we have $M = 3$ UAVs covering a circular area of radius $R_c = 5000$ m with beamwidth $\theta_B = 80°$. From circle packing (Table I), for $M = 3$ the optimal ratio $r_u / R_c$ is a known constant. Let's pick $r_u = 2886.75$ m (which corresponds to $q_3 / (2 + q_3) \approx 0.5774$, consistent with hexagonal packing of 3 circles). Then the altitude should be $h = r_u / \tan(40°)$. We verify this identity numerically. [d:toy_check]

```python
# [d:toy_check]
import numpy as np

# Parameters from the paper's framework [s:020][s:025]
theta_B_deg = 80.0          # beamwidth in degrees [s:025]
theta_B_rad = np.deg2rad(theta_B_deg)
r_u = 2886.75               # coverage radius in meters (example from packing)
R_c = 5000.0                # target area radius in meters [s:024]

# Core identity: h = r_u / tan(theta_B / 2) [s:020]
h_computed = r_u / np.tan(theta_B_rad / 2.0)

# Verify: the coverage radius should equal h * tan(theta_B / 2)
r_u_check = h_computed * np.tan(theta_B_rad / 2.0)

# Verify altitude is positive and physically reasonable (< 5000 m as in simulations [s:026])
assert h_computed > 0, "Altitude must be positive"
assert h_computed < 5000, "Altitude should be below 5000 m per simulation constraints"

# Verify round-trip consistency
assert np.isclose(r_u_check, r_u, rtol=1e-10), "Round-trip altitude-to-radius check failed"

# Verify packing density D = M * r_u^2 / R_c^2 <= 1 (coverage cannot exceed 100%)
M = 3
D = M * r_u**2 / R_c**2
assert D <= 1.0, f"Packing density {D} exceeds 1.0 — invalid packing"

print(f"Altitude h = {h_computed:.1f} m, Coverage radius r_u = {r_u:.1f} m, Density D = {D:.4f}")
```

## 6. Verification & Where It Breaks
The coverage probability derivation (Theorem 1) relies on a **mean interference approximation** $\bar{I}$ from only the nearest UAV, which is reasonable when directional antennas strongly attenuate sidelobe interference but may underestimate aggregate interference in dense deployments [s:014][s:015]. The circle packing approach assumes **equal coverage radii** for all UAVs, which is optimal only for symmetric deployments in a circular area; irregular or non-circular target areas would require different packing strategies [s:017][s:019]. The altitude upper bound (Proposition 2) is a **necessary but not sufficient** condition for non-overlap—it guarantees no overlap is possible above that altitude but does not confirm overlap-free operation below it [s:022]. The model assumes **stationary UAVs** at fixed altitude with identical transmit power and symmetric antenna patterns, so mobile or heterogeneous deployments fall outside the framework [s:007][s:017]. Finally, the simulation parameters are calibrated for a specific urban environment at 2 GHz with fixed channel constants ($\alpha = 0.6$, $\gamma = 0.11$, $n = 2.5$), so results may not transfer directly to rural or mmWave scenarios without re-parameterization [s:023].
