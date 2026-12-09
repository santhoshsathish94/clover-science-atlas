---
schema_version: '2.1'
id: ARXIV-2501.02595
kind: solved_problem
title: 'Rotatable Antenna-Enabled Wireless Communication: Modeling and Optimization'
year: 2026
streams:
- engineering
solved_by: Human
epistemic_status: replicated
distillation_status: trusted
source_tier: A
license: OA-Verified
source_sha256: 4891da2bf5f3801ceaad626af98c309b73168c1a9f89b280c6d4bfdf1379e9aa
one_sentence_insight: Rotating each antenna's boresight direction independently unlocks
  a new spatial degree-of-freedom that steers gain toward desired users and suppresses
  leakage toward others.
the_trick: Each directional antenna's 3D boresight is parameterized by a unit pointing
  vector constrained to a zenith-angle cone, turning orientation into a tractable
  optimization variable without requiring physical translation. In the single-user
  free-space case the optimal pointing vector has a closed-form solution — align each
  antenna directly at the user — and in the general multi-user multipath case an alternating
  optimization or a two-stage zero-forcing algorithm jointly tunes beamforming and
  pointing vectors.
counterfactual: Without rotatable boresights, conventional fixed-orientation arrays
  cannot adjust their orientation, so increasing antenna count alone cannot fully
  exploit spatial degrees-of-freedom and larger MIMO arrays come at much higher hardware
  cost and power consumption. Prior flexible-antenna schemes that move positions are
  constrained by mechanical speed and space, leaving orientation degrees-of-freedom
  entirely unused.
enabling_conditions:
- Each antenna has a known directional gain pattern G(epsilon, phi) = G0 [cos(epsilon)]_+^{2p}
  with negligible side lobes, so the pointing vector fully determines the gain toward
  any direction.
- The zenith angle of each antenna is confined to [0, theta_max], bounding the rotational
  range to account for practical mechanical constraints and mitigate antenna coupling.
- Accurate CSI estimation of angles-of-arrival/departure and path gains is available
  via existing MUSIC or compressed-sensing methods, which remain valid because rotation
  does not alter propagation geometry.
- Antenna positions are fixed on a known array geometry (ULA or UPA), so the user
  direction vectors are deterministic functions of position and user location.
problem_structure:
  objects: A base-station array of N rotatable directional antennas, each characterized
    by a 3D unit pointing vector f_n on a zenith-angle cone; K single-antenna users
    with multipath channels; a receive beamforming matrix V; and a geometric multipath
    channel model with LoS and NLoS scatterer clusters.
  unknown: The optimal pointing matrix F (N pointing vectors) and receive beamforming
    matrix V that jointly maximize the minimum SINR across all K users.
  constraints: Each pointing vector is a unit vector whose zenith angle lies in [0,
    theta_max]; the directional gain pattern is a known deterministic function of
    the angle between the boresight and the signal direction; CSI estimation error
    is absorbed into an effective noise floor.
  objective: Maximize the minimum SINR among all users (max-min fairness), equivalently
    maximize the weighted channel power gain in the two-stage zero-forcing formulation.
  regime: Finite-array multi-user uplink with arbitrary directivity factor p; SNR
    grows linearly with antenna count then saturates at a limit governed by the span
    angle and maximum inner-area antenna count.
  invariants: The power-conservation constraint G0 = 2(2p+1) on the gain pattern;
    the total number of antennas N and their fixed positions; the propagation geometry
    (angles and path gains) is invariant to antenna rotation.
failed_attempts:
- approach: Adding more antennas (extremely large-scale MIMO) with fixed orientation
  operator_class: prior_heuristic
  failure_class: quadratic_or_superlinear_scaling
  why_it_failed: Simply increasing antenna count brings much higher hardware costs
    and power consumption, and cannot fully exploit spatial degrees-of-freedom because
    traditional fixed antennas lack the flexibility to adjust their positions or orientations.
  span: s:004
- approach: Fluid antenna systems (FAS) and movable antennas (MA) that translate antennas
    within a region
  operator_class: prior_heuristic
  failure_class: expressiveness_bottleneck
  why_it_failed: Their practical implementation is highly constrained by the response
    time and movement speed of the antennas, and only positions are adjusted while
    orientations remain fixed, limiting spatial flexibility and performance enhancement.
  span: s:005
- approach: Six-dimensional movable antenna (6DMA) adjusting both 3D position and
    3D rotation
  operator_class: prior_heuristic
  failure_class: expressiveness_bottleneck
  why_it_failed: The 6DMA concept requires additional physical space for translational
    movement of antennas, making it impractical for dense base-station deployments
    where space is already at a premium.
  span: s:005
operator_interface:
  requires:
  - A set of N fixed-position elements, each with a tunable directional gain pattern
    parameterized by a unit pointing vector on S^2
  - Known or estimable direction-of-arrival vectors for each signal source (user direction
    vectors u_k)
  - A maximum zenith-angle constraint theta_max defining a feasible cone around a
    reference axis
  - A directional gain model G(epsilon) with known directivity factor p
  produces:
  - Per-element optimal pointing vectors maximizing aggregate signal metric (SNR or
    min-SINR)
  - Closed-form solution in single-source free-space case; iterative or two-stage
    solution in multi-source multipath case
  - Asymptotic scaling law showing signal metric grows linearly then saturates with
    element count
  conflicts_with:
  - Actual antenna gain pattern deviating significantly from the assumed parametric
    model
  - Direction-of-arrival estimation error so large that the effective noise floor
    dominates the signal metric
operator_card:
  operator_class: unclassified_novel
  proposed_operator_class: constrained_directional_alignment
  abstract_form: 'Each of N fixed-position elements independently adjusts a single
    directional parameter (its pointing vector on the unit sphere, constrained to
    a feasible cone) to maximize a projection-based gain function between the element''s
    orientation and a target direction, decomposing a coupled multi-element optimization
    into N independent sub-problems in the single-target case and into an alternating
    or two-stage scheme in the multi-target case.

    '
  before_state: 'N elements at fixed positions, each with a fixed boresight orientation;
    the aggregate signal metric is limited because elements cannot adapt their directional
    sensitivity to the target geometry, leaving spatial degrees-of-freedom unused.

    '
  obstacle: 'Fixed-orientation elements cannot steer their gain patterns toward desired
    targets or away from undesired ones, so increasing element count alone yields
    diminishing returns; prior flexible-element approaches require translational motion
    constrained by mechanical speed and available space.

    '
  transformation: 'Parameterize each element''s orientation as a unit pointing vector
    f_n on S^2 subject to a cone constraint (zenith angle <= theta_max). In the single-target
    case, the gain function decomposes into N independent projections cos(epsilon_n)
    = f_n^T u_n, each maximized in closed form by aligning f_n with u_n (or clamping
    to the cone boundary). In the multi-target case, formulate a min-SINR maximization
    over the joint pointing matrix F and beamforming matrix V, solved by alternating
    optimization or by a two-stage zero-forcing decomposition that avoids iteration.

    '
  invariant_exploited: 'The directional gain depends on the pointing vector only through
    the inner product (projection) with the target direction vector, so the single-target
    optimization separates element-by-element; the power-conservation normalization
    G_0 = 2(2p+1) ensures the gain model is physically consistent regardless of directivity
    factor.

    '
  cost_paid: 'Mechanical or electronic rotation hardware per element; in the multi-target
    case, iterative alternating optimization (or approximate zero-forcing) replaces
    the closed-form single-target solution; CSI estimation of direction-of-arrival
    vectors is required and estimation error inflates the effective noise floor by
    sigma^2 + e^2.

    '
  preconditions:
  - Each element has a known, fabrication-fixed directional gain pattern with a single
    dominant lobe
  - Direction-of-arrival (or direction-of-departure) vectors are estimable with bounded
    error via existing array-signal-processing methods
  - The feasible pointing cone (theta_max) is known and physically enforceable
  - Element positions are fixed (no translational degree-of-freedom)
  failure_modes:
  - Actual antenna pattern deviates significantly from the assumed parametric gain
    model, invalidating the projection decomposition
  - Direction-of-arrival estimation error is large enough that the effective noise
    floor dominates, collapsing the SINR advantage
  - Multi-target case with highly conflicting target directions forces a min-SINR
    trade-off that no pointing configuration can resolve, leaving performance below
    a threshold
  - Cone constraint theta_max is so restrictive that the clamped solution provides
    negligible gain over fixed orientation
sources:
- id: ARXIV-2501.02595
  title: 'Rotatable Antenna-Enabled Wireless Communication: Modeling and Optimization'
  url: https://doi.org/10.1109/tcomm.2026.3672230
solves:
- P-rotatable-antenna-enabled-wireless-communication-modelin
uses:
- successive-convex-approximation
breaks_obstacle:
- fixed-orientation-elements-block-spatial-dof
- mechanical-translational-constraint-on-flexible-elements
depends_on: []
combines_with: []
provenance:
  memory_snapshot_sha: bab1aa934ec6
  domain_engineer:
    role: eng-06
    exec_on: eng-06
    box: BoxB
    port: '19006'
    tok_s: 60.45
  clarity_editor:
    role: eng-08
    exec_on: eng-01
    box: BoxA
  operator_normalizer:
    role: eng-10
    exec_on: eng-18
    box: BoxE
  intake_triage:
    role: eng-11
    exec_on: eng-17
    box: BoxE
  faithfulness_auditor:
    role: eng-18
    exec_on: eng-15
    box: BoxD
    score: 5
  blind_critic:
    role: eng-16
    exec_on: eng-16
    box: BoxE
    score: 5
experimental_model: physical_or_computational_experiment
---

## 0. One-Sentence Insight & The Trick
- **One-Sentence Insight:** Rotating each antenna's boresight direction independently — without moving its position — unlocks a new spatial degree-of-freedom that lets a base-station array steer directional gain toward desired users and suppress leakage toward others, dramatically improving the minimum SINR across all users [s:002][s:006].
- **The Trick:** In the single-user free-space case, the optimal boresight for each antenna is simply to point it directly at the user (closed-form solution), and in the general multi-user multipath case, an alternating optimization (AO) algorithm jointly tunes receive beamforming and antenna pointing vectors, while a two-stage algorithm using zero-forcing beamforming avoids iteration entirely [s:002][s:010].
- **Counterfactual:** Without rotatable antennas, conventional fixed-orientation arrays cannot adjust their orientation, so increasing antenna count alone cannot fully exploit spatial degrees-of-freedom, and larger MIMO arrays come at much higher hardware cost and power consumption [s:004].

## 1. What Was the Problem?

The forthcoming 6G wireless networks must support extremely high user/device density and a wider range of applications, imposing performance requirements far beyond previous generations [s:003]. Multiple-input multiple-output (MIMO) has been the critical technology for enhancing transmission rate and reliability, but the channel capacity and spectrum efficiency of conventional MIMO are insufficient for 6G's stringent requirements [s:003]. The natural response — adding drastically more antennas to evolve from massive MIMO to extremely large-scale MIMO — brings much higher hardware costs and power consumption, and simply increasing antenna count cannot fully exploit spatial degrees-of-freedom because traditional fixed antennas lack the flexibility to adjust their positions or orientations [s:004]. The core problem is therefore: how to unlock new spatial degrees-of-freedom at the base station without merely stacking more antennas, and how to jointly optimize antenna orientation and receive beamforming to maximize the minimum SINR among all users in a multi-user uplink scenario [s:002][s:031].

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)

Fluid antenna systems (FAS) and movable antennas (MA) were proposed to overcome the fixed-antenna limitation by enabling local movement of antennas within a specified region, which reshapes wireless channels into more favorable conditions [s:004]. However, their practical implementation is highly constrained by the response time and movement speed of the antennas [s:005]. More critically, existing FAS/MA works still face limitations in spatial flexibility and performance enhancement because only the positions of antennas are adjusted while their orientations remain fixed [s:005]. The six-dimensional movable antenna (6DMA) concept was then proposed to adjust both 3D position and 3D rotation of distributed antennas, but it requires additional space for translational movement [s:005][s:006]. The real bottleneck is that prior flexible-antenna architectures either move antennas (constrained by mechanical speed and space) or keep them fixed (leaving orientation degrees-of-freedom unused), and no prior system had modeled the rotatable-antenna architecture with a tractable optimization framework for multi-user multipath channels [s:006][s:010].

## 3. What Solution Worked

The paper proposes a rotatable antenna (RA) architecture as a simplified realization of 6DMA: each directional antenna's 3D boresight can be independently adjusted via mechanical or electronic means while its position remains fixed, offering great scalability and compatibility with existing wireless systems [s:006]. The solution proceeds in two regimes. In the single-user free-space case with maximum-ratio combining (MRC), the optimal pointing vectors are derived in closed form — each RA simply aligns its boresight toward the user — and closed-form SNR expressions with lower/upper bounds are obtained for uniform linear and planar arrays, showing SNR first increases linearly with antenna count and then converges to a limit [s:009][s:037][s:038]. In the general multi-user multipath case, a min-SINR maximization problem is formulated, and two algorithms solve it: an alternating optimization (AO) algorithm that iterates between beamforming and pointing-vector updates, and a two-stage algorithm using zero-forcing beamforming that solves a weighted channel power gain maximization problem without iteration [s:010][s:031].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)

1. **Pointing vector parameterization:** Each RA's 3D boresight direction is characterized by a unit pointing vector $\vec{\mathbf{f}}_n$ defined by zenith angle $\theta_{z,n}$ and azimuth angle $\theta_{a,n}$, with the zenith angle confined to $[0, \theta_{\max}]$ to account for practical rotational constraints and mitigate antenna coupling [s:020][s:021][s:022].

2. **Directional gain model:** Each RA uses a directional gain pattern $G(\epsilon,\varphi) = G_0 [\cos(\epsilon)]_+^{2p}$ where $p$ is the directivity factor and $G_0 = 2(2p+1)$ satisfies power conservation, capturing one narrow main lobe with negligible side lobes [s:022][s:023].

3. **Geometric multipath channel model:** The channel power gain between user $k$ and RA $n$ incorporates both path gain and directional gain via the projection $\cos(\epsilon_{k,n}) = \vec{\mathbf{f}}_n^T \vec{\mathbf{u}}_{k,n}$, and the full multipath channel superimposes LoS and NLoS components through $Q$ scatterer clusters [s:024][s:025][s:027][s:028].

4. **Single-user closed-form solution:** With MRC beamforming, the SNR decomposes into $N$ independent subproblems, each maximizing the projection between the unit pointing vector and the user direction vector, yielding the closed-form optimal solution $\vec{\mathbf{f}}_n = \vec{\mathbf{u}}_n$ (point directly at the user) when within the rotational constraint [s:036][s:037][s:038].

5. **Asymptotic SNR analysis:** For ULA with cosine pattern ($p = 1/2$), Theorem 1 gives a closed-form SNR expression involving the span angle $\Delta_{\text{span}}(N_x) = \arctan(N_x \delta / 2)$ and the maximum number of inner-area antennas $\bar{N}_x = 2\lfloor \tan\theta_{\max}/\delta \rfloor + 1$, showing SNR grows linearly then saturates [s:041][s:042].

6. **Multi-user AO algorithm:** The min-SINR maximization problem jointly optimizes the receive beamforming matrix $\mathbf{V}$ and pointing matrix $\mathbf{F}$; the AO algorithm alternates between these two blocks until convergence [s:010][s:031].

7. **Two-stage non-iterative algorithm:** To reduce computational complexity, a two-stage algorithm solves a weighted channel power gain maximization problem based on zero-forcing beamforming without iteration [s:010].

8. **CSI estimation compatibility:** Since rotating antennas does not alter propagation geometry, existing MUSIC and compressed sensing AoA/AoD estimation methods remain applicable, and estimation error can be absorbed into the effective noise floor $\sigma^2 + e^2$ without changing the optimization structure [s:032][s:034][s:035].

## 5. Concrete Walkthrough / Core Equation

Consider a toy example with $N = 3$ RAs on a ULA ($N_x = 3$, $N_y = 1$), a single user at distance $r$ along the $z$-axis, and directivity factor $p = 1/2$ (cosine pattern). The key identity from the paper is that the optimal pointing vector for each RA in the single-user free-space case is to align with the user direction vector, i.e., $\vec{\mathbf{f}}_n = \vec{\mathbf{u}}_n$ when $\arccos(\vec{\mathbf{u}}_n^T \mathbf{e}_3) \leq \theta_{\max}$, and otherwise the RA points at the maximum allowed zenith angle toward the user [s:037][s:038][s:039]. The following code verifies the closed-form optimal pointing vector formula from equation (20): for a user direction $\vec{\mathbf{u}}_n$, the optimal $\vec{\mathbf{f}}_n$ is the projection of $\vec{\mathbf{u}}_n$ onto the cone of half-angle $\theta_{\max}$ around $\mathbf{e}_3$, which equals $\vec{\mathbf{u}}_n$ itself when the angle is within the cone [d:toy_check].

```python
# [d:toy_check]
import numpy as np

def optimal_pointing(u, theta_max):
    """Eq. (20): project user direction u onto cone of half-angle theta_max around e3."""
    e3 = np.array([0, 0, 1.0])
    cos_angle = np.dot(u, e3) / np.linalg.norm(u)
    angle = np.arccos(np.clip(cos_angle, -1, 1))
    if angle <= theta_max:
        return u / np.linalg.norm(u)  # full alignment
    else:
        # project onto cone boundary
        u_perp = u - np.dot(u, e3) * e3
        u_perp_norm = u_perp / np.linalg.norm(u_perp)
        return np.cos(theta_max) * e3 + np.sin(theta_max) * u_perp_norm

# User directly above (angle=0): should get full alignment
u_above = np.array([0.0, 0.0, 1.0])
f_opt = optimal_pointing(u_above, theta_max=np.pi/4)
assert np.allclose(f_opt, u_above), "Aligned user should give f=u"

# User at 30 degrees from z-axis, theta_max=45 deg: within cone
theta_user = np.deg2rad(30)
u_30 = np.array([np.sin(theta_user), 0, np.cos(theta_user)])
f_opt2 = optimal_pointing(u_30, theta_max=np.pi/4)
assert np.allclose(f_opt2, u_30 / np.linalg.norm(u_30)), "Within cone: f=u"

# User at 60 degrees, theta_max=45 deg: outside cone, clamped
u_60 = np.array([np.sin(np.deg2rad(60)), 0, np.cos(np.deg2rad(60))])
f_opt3 = optimal_pointing(u_60, theta_max=np.deg2rad(45))
assert np.isclose(np.arccos(np.dot(f_opt3, np.array([0,0,1.0]))), np.deg2rad(45), atol=1e-10), "Outside cone: clamped to theta_max"
```

## 6. Verification & Where It Breaks

Simulation results validate the theoretical analysis and demonstrate that the RA system significantly improves communication performance over various benchmark schemes [s:011]. Even with a small rotational range for antenna boresight adjustment, the RA system achieves considerable performance gains over the fixed-antenna system [s:011]. The performance advantages of RA in flexibly balancing directional gain over multipath channels become more pronounced with stronger antenna directivity (higher $p$) [s:011]. The SNR in the single-user ULA case increases linearly with the number of antennas and eventually converges to a certain limit, governed by the interplay between the span angle $\Delta_{\text{span}}(N_x)$ and the maximum inner-area antenna count $\bar{N}_x$ [s:009][s:042]. The approach relies on accurate CSI estimation of AoA/AoD and path gain; while existing MUSIC and compressed sensing methods remain applicable under antenna rotations, the SINR with estimation error $\bar{\gamma}_k$ serves as a performance lower bound relative to the perfect-CSI SINR [s:032][s:035]. The AO algorithm's convergence is guaranteed by the alternating structure, but its computational complexity motivates the two-stage zero-forcing alternative for practical deployment [s:010]. The model assumes the directional gain pattern is known after antenna fabrication and treated as a given scaling factor, so the framework breaks if the actual antenna pattern deviates significantly from the assumed model [s:032].
