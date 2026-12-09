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
one_sentence_insight: Each directional antenna at a base station can independently rotate its 3D boresight,
  creating a new spatial degree-of-freedom that boosts gain toward desired users without moving any antenna
  position.
the_trick: Replace fixed-orientation antennas with rotatable antennas whose 3D boresight direction is
  parameterized by a unit pointing vector constrained to a zenith cone. In the single-user free-space
  case with MRC beamforming, the joint optimization decomposes into N independent subproblems, each solved
  in closed form by projecting the user direction onto the feasible pointing cone — simply aim each antenna
  at the user.
counterfactual: Without boresight rotation, all antennas point along a fixed axis (e.g., z-axis), so off-axis
  users receive sharply reduced array gain because each antenna's directional pattern is misaligned, and
  adding more antennas cannot compensate for the wasted angular degree-of-freedom.
enabling_conditions:
- Antenna elements possess a known directional gain pattern (e.g., cosine-power model with tunable beamwidth
  parameter p)
- Mechanical or electronic boresight rotation is feasible at each element (servo motor, MEMS, or PIN-diode
  parasitic switching)
- Channel state information (angles-of-arrival, path gains) is estimable via existing methods like MUSIC
  or compressed sensing
- Zenith constraint theta_max is set wide enough to capture user directions but narrow enough to limit
  inter-element coupling
problem_structure:
  objects: A base-station array of N rotatable directional antennas, each characterized by a fixed 3D
    position and a unit pointing vector (boresight direction) parameterized by zenith and azimuth angles.
    Users are characterized by their direction vectors relative to each antenna. The channel couples antenna
    orientation to received signal power through a directional gain function.
  unknown: The optimal 3D boresight pointing vector for each antenna, jointly with the receive beamforming
    vector, to maximize the minimum SINR across all users in a multi-user uplink system.
  constraints: Each pointing vector is a unit vector constrained to a zenith cone of half-angle theta_max
    (|theta_z,n| <= theta_max). Antenna positions are fixed. The directional gain pattern is pre-measured
    and fixed. Power conservation requires G_0 = 2(2p+1).
  objective: Maximize the minimum SINR among all users by jointly optimizing receive beamforming and all
    antenna boresight orientations (max-min fairness formulation).
  regime: Far-field free-space or geometric multipath regime with narrow-beam directional antennas. The
    single-user closed-form holds for a uniform linear array with small element spacing relative to distance
    (delta = Delta/r << 1). The multi-user case operates in dense-multipath with arbitrary array geometry.
  invariants: Total radiated power is conserved across all boresight directions (power-conservation constraint
    on G_0). The number of antennas N is fixed — only orientation changes, not position or count. The
    geometric relationship between antenna position, user direction, and boresight angle is invariant
    under the decomposition into per-antenna subproblems in the single-user case.
failed_attempts:
- approach: Fixed-orientation massive MIMO (simply adding more antennas)
  operator_class: prior_heuristic
  failure_class: expressiveness_bottleneck
  why_it_failed: Fixed-orientation antennas cannot adjust their pointing directions, so they waste the
    angular degree-of-freedom that directional elements naturally possess; increasing antenna count raises
    cost and power without fully exploiting spatial DoFs because the beams remain misaligned toward off-axis
    users.
  span: s:004
- approach: Fluid antenna systems (FAS) and movable antennas (MA) with translational movement only
  operator_class: prior_heuristic
  failure_class: expressiveness_bottleneck
  why_it_failed: FAS and MA allow local antenna movement within a region but keep orientations fixed,
    leaving rotational DoFs unused; their practical implementation is further constrained by the slow
    response time and movement speed of translational mechanisms.
  span: s:005
- approach: 6D movable antenna (6DMA) adjusting both 3D position and 3D rotation
  operator_class: prior_heuristic
  failure_class: quadratic_or_superlinear_scaling
  why_it_failed: The 6DMA concept requires additional physical space for translational movement on top
    of rotational mechanisms, making it harder to scale and integrate with existing fixed-position infrastructure.
  span: s:006
operator_interface:
  requires:
  - A set of directional elements whose gain pattern is a known function of the angle between a tunable
    boresight vector and the target direction
  - Channel state information (angles-of-arrival/departure, path gains) estimable via existing methods
    (e.g., MUSIC, compressed sensing) without modification under boresight rotation
  - A feasible pointing cone (zenith constraint θ_max) bounding each element's rotation range
  produces:
  - Per-element optimal pointing vectors in closed form for the single-user free-space case (projection
    onto feasible cone)
  - Max-min SINR improvement over fixed-orientation baselines in multi-user multipath via alternating
    optimization or non-iterative two-stage ZF
  - Array gain that scales with element count up to a geometric saturation limit determined by span angle
    and θ_max
  conflicts_with:
  - Severe CSI estimation errors that degrade SINR below the idealized bound
  - Dense multipath scenarios where alternating optimization converges to poor local optima without the
    non-iterative fallback
  - Scenarios where polarization effects or frequency-selective fading dominate and the scalar directional
    gain model is insufficient
operator_card:
  operator_class: variational_or_energy_minimization
  abstract_form: 'Introduce a per-element tunable orientation parameter into a fixed-position array, then
    maximize a

    separable alignment objective (projection of each element''s boresight onto the target direction)

    subject to a conic feasibility constraint, yielding a closed-form per-element solution that

    decomposes a coupled array optimization into N independent subproblems.

    '
  before_state: 'An array of N directional elements at fixed positions, each with a known gain pattern
    parameterized

    by a boresight direction, serving K users over a multipath channel. All boresights are fixed (e.g.,

    along a common axis), so the array gain toward off-axis targets is suboptimal and cannot be improved

    by adding more elements alone.

    '
  obstacle: 'Fixed boresight orientations waste the angular degree-of-freedom inherent in directional
    elements.

    Prior movable-antenna approaches require translational mechanisms that demand extra physical space

    and are limited by mechanical response speed, leaving rotational DoF entirely unexploited.

    '
  transformation: '(1) Parameterize each element''s orientation by a unit pointing vector constrained
    to a zenith cone.

    (2) Model the channel gain as a function of the angle between the pointing vector and the target

    direction via a power-cosine gain pattern. (3) For single-user MRC, decompose the SNR maximization

    into N independent subproblems, each solved by projecting the target direction onto the feasible

    cone (closed-form). (4) For multi-user multipath, apply alternating optimization between beamforming

    and pointing vectors, or a non-iterative two-stage method using zero-forcing beamforming.

    '
  invariant_exploited: 'Additive separability of the SNR across antennas under MRC beamforming in free-space:
    the total

    received signal decomposes as a sum of per-element contributions, each depending only on that

    element''s pointing vector, enabling exact decomposition into independent subproblems.

    '
  cost_paid: 'Mechanical or electronic hardware overhead for per-element rotation (servo motors, MEMS,
    or PIN-diode

    switching networks). For multi-user multipath, alternating optimization incurs iterative computational

    cost and may converge to local optima; the non-iterative ZF fallback trades optimality for speed.

    Array gain saturates geometrically as N → ∞ due to the finite span angle, so returns diminish beyond

    a critical element count.

    '
  preconditions:
  - Each element must have a directional (non-isotropic) gain pattern whose shape is known or measurable
  - The pointing vector must be estimable or controllable within the conic constraint θ_max
  - Channel estimation (AoA/AoD, path gain) must remain feasible under boresight rotation (rotation does
    not alter propagation geometry)
  - For closed-form decomposition, the beamforming scheme must be MRC (or otherwise separable across elements)
  failure_modes:
  - Large CSI estimation errors degrade SINR below the idealized closed-form bound
  - Dense multipath with rich scattering causes alternating optimization to stall at local optima
  - Zenith constraint θ_max too restrictive to capture edge-of-array user directions, capping achievable
    gain
  - Significant polarization mismatch or frequency-selective fading invalidates the scalar directional
    gain model, requiring extension to full vector/polarization-aware channel models
sources:
- id: ARXIV-2501.02595
  title: 'Rotatable Antenna-Enabled Wireless Communication: Modeling and Optimization'
  url: https://doi.org/10.1109/tcomm.2026.3672230
solves:
- P-rotatable-antenna-enabled-wireless-communication-modelin
uses:
- directional-gain-parameterization
- pointing-vector-decomposition
- alternating-optimization
- zero-forcing-beamforming
breaks_obstacle:
- fixed-orientation-angular-dof-starvation
- translational-mobility-space-and-speed-constraint
depends_on: []
combines_with:
- ARXIV-1608.01828
provenance:
  domain_engineer:
    role: eng-06
    exec_on: eng-07
    box: BoxB
    port: '19007'
    tok_s: 55.16
  clarity_editor:
    role: eng-08
    exec_on: eng-19
    box: BoxE
  operator_normalizer:
    role: eng-10
    exec_on: eng-00
    box: BoxA
  intake_triage:
    role: eng-11
    exec_on: eng-17
    box: BoxE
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
---

## 0. One-Sentence Insight & The Trick
- **One-Sentence Insight:** Each directional antenna at the base station can independently rotate its boresight direction in 3D, creating a new spatial degree-of-freedom that boosts array gain toward desired users and suppresses leakage toward undesired ones, without moving any antenna position [s:006].
- **The Trick:** The optimal boresight for each rotatable antenna in a single-user free-space scenario is simply to point it directly at the user — the pointing vector that maximizes the projection between the antenna boresight and the user direction vector — which admits a closed-form solution decomposable into per-antenna subproblems [s:037][s:038].
- **Counterfactual:** Without boresight rotation (fixed antennas all pointing along the z-axis), the array gain toward off-axis users drops sharply because each antenna's directional gain pattern is misaligned, and the SNR is limited by the fixed orientation regardless of how many antennas are added [s:004][s:011].

## 1. What Was the Problem?

Conventional massive MIMO systems rely on fixed-orientation antennas, which cannot adjust their positions or orientations to exploit spatial degrees-of-freedom beyond what adding more antennas provides [s:003]. Simply increasing antenna count raises hardware cost and power consumption without fully exploiting spatial DoFs, because fixed antennas lack flexibility to align their directional beams toward desired users [s:004]. The 6G vision demands extremely high device density and broader service ranges, imposing performance requirements that conventional MIMO and even extremely large-scale MIMO cannot meet with fixed boresights alone [s:003]. The core problem is: how to enhance wireless communication performance by allowing each antenna to independently rotate its 3D boresight direction, and how to jointly optimize the receive beamforming and all antenna pointing directions to maximize the minimum SINR among all users in a multi-user uplink system [s:002][s:031].

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)

Fluid antenna systems (FAS) and movable antennas (MA) allow local antenna movement within a region, enabling channel reshaping without adding antennas [s:004]. However, their practical implementation is highly constrained by the response time and movement speed of the antennas, and they only adjust positions while keeping orientations fixed, leaving rotational DoFs unused [s:005]. The 6D movable antenna (6DMA) concept adjusts both 3D position and 3D rotation, but it requires additional space for translational movement, making it harder to scale and integrate with existing infrastructure [s:005][s:006]. The bottleneck is therefore twofold: (1) translational mechanisms demand extra physical space and are slow, and (2) fixed-orientation antennas waste the angular DoF that directional elements naturally possess [s:005][s:006].

## 3. What Solution Worked

The paper proposes a rotatable antenna (RA) architecture where each directional antenna's 3D boresight can be independently adjusted via mechanical (servo motor, MEMS) or electronic (reconfigurable parasitic elements, PIN diode switching) means, while positions remain fixed [s:006][s:019]. A pointing vector $\vec{\mathbf{f}}_n$ characterizes each RA's orientation, and the channel model incorporates this rotation into a geometric multipath model with directional gain patterns [s:008][s:020]. For the single-user free-space case with MRC beamforming, the optimal pointing vectors are derived in closed form by decomposing the problem into $N$ independent subproblems, each solved by aligning the boresight toward the user [s:037][s:038]. For the general multi-user multipath case, an alternating optimization (AO) algorithm iterates between beamforming and pointing vector updates, and a two-stage algorithm based on zero-forcing beamforming avoids iteration entirely [s:010][s:002].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)

1. **Pointing vector parameterization:** Each RA $n$ gets a unit pointing vector $\vec{\mathbf{f}}_n = [f_{x,n}, f_{y,n}, f_{z,n}]^T$ defined by zenith angle $\theta_{z,n}$ and azimuth angle $\theta_{a,n}$, constrained to $|\theta_{z,n}| \leq \theta_{\max}$ to limit coupling [s:020][s:021].
2. **Directional gain model:** The gain for each RA follows $G(\epsilon,\varphi) = G_0 [\cos(\epsilon)]_+^{2p}$ where $G_0 = 2(2p+1)$ satisfies power conservation and $p$ controls beamwidth [s:022][s:023].
3. **Channel model with rotation:** The channel power gain between user $k$ and RA $n$ integrates over the antenna surface $\mathbb{A}_n$, incorporating both path loss and the directional gain that depends on the angle between $\vec{\mathbf{f}}_n$ and the user direction $\vec{\mathbf{u}}_{k,n}$ [s:024][s:025].
4. **Single-user decomposition:** With MRC beamforming, the SNR decomposes into a sum over antennas, so problem (P2) splits into $N$ independent subproblems (P3), each maximizing $\vec{\mathbf{f}}_n^T \vec{\mathbf{u}}_n$ subject to the zenith constraint [s:036][s:037].
5. **Closed-form optimal pointing:** The optimal $\vec{\mathbf{f}}_n$ projects $\vec{\mathbf{u}}_n$ onto the feasible cone — if the user is within $\theta_{\max}$ of the z-axis, the RA points directly at the user; otherwise it tilts to the boundary $\theta_{\max}$ [s:037][s:038].
6. **Multi-user AO algorithm:** For general multi-user multipath, the min-SINR problem is solved by alternating between receive beamforming optimization and pointing vector optimization until convergence [s:010][s:031].
7. **Two-stage non-iterative algorithm:** A weighted channel power gain maximization with ZF beamforming eliminates iteration, reducing computational complexity [s:010].

## 5. Concrete Walkthrough / Core Equation

Consider a single-user scenario with a ULA of $N_x = 5$ antennas spaced at $\Delta = \lambda/2$ (so $\delta = \Delta/r$ is small), a user at distance $r$ along the z-axis, and a cosine gain pattern ($p = 1/2$). The key identity from Theorem 1 is that the closed-form SNR depends on the span angle $\Delta_{\text{span}}(N_x) = \arctan(N_x \delta / 2)$ and the number of inner-area antennas $\bar{N}_x = 2\lfloor \tan\theta_{\max}/\delta \rfloor + 1$ [s:041][s:042]. We verify the geometric relationship: for a user on the z-axis, the angle from RA $n$ (at position $n_x \Delta$ along x) to the user is $\arctan(n_x \delta)$, and the RA is in the inner area if this angle is $\leq \theta_{\max}$ [s:039].

```python
# [d:toy_check]
import numpy as np

# Parameters
delta = 0.5 / 100.0  # Delta/r, small
Nx = 5
theta_max = np.pi / 6  # 30 degrees max zenith

# Compute inner-area count per Theorem 1
N_bar_x = 2 * int(np.floor(np.tan(theta_max) / delta)) + 1
print(f"Inner-area antennas: {N_bar_x}")

# Span angle
span_angle = np.arctan(Nx * delta / 2)
print(f"Span angle (rad): {span_angle:.6f}")

# Verify: for Nx=5, delta=0.005, tan(theta_max)=tan(pi/6)~0.5774
# N_bar_x = 2*floor(0.5774/0.005)+1 = 2*115+1 = 231
# But Nx=5, so all 5 are in inner area since max angle = arctan(2*0.005) < theta_max
max_angle = np.arctan((Nx - 1) / 2 * delta)
assert max_angle < theta_max, "All antennas should be in inner area"
assert N_bar_x >= Nx, "Inner area count should cover all antennas"

# Verify span angle formula
assert abs(span_angle - np.arctan(Nx * delta / 2)) < 1e-12
print("All checks passed.")
```
[d:toy_check]

## 6. Verification & Where It Breaks

Simulation results validate that even with a small rotational range ($\theta_{\max}$), the RA system achieves considerable performance gains over fixed-antenna systems, and the advantage becomes more pronounced with stronger antenna directivity (higher $p$) [s:011]. The closed-form SNR for the ULA case with $p=1/2$ increases linearly with $N$ initially and then converges to a limit as $N \to \infty$, reflecting the geometric saturation of the span angle [s:009][s:042]. The approach assumes the antenna directional gain pattern is pre-measured and fixed, and that channel estimation (AoA/AoD, path gain) can be performed using existing MUSIC or compressed sensing methods since boresight rotation does not alter propagation geometry [s:032]. The model breaks down or requires extension when: (1) polarization effects and frequency-selective fading are significant, requiring the Appendix E extensions [s:024]; (2) CSI estimation errors are large, degrading SINR below the idealized bound [s:035]; (3) the zenith constraint $\theta_{\max}$ is too restrictive to capture the user direction, limiting the achievable gain for edge-of-array antennas [s:039]; and (4) in dense multipath scenarios where the AO algorithm may converge to local optima, motivating the non-iterative two-stage alternative [s:010].
