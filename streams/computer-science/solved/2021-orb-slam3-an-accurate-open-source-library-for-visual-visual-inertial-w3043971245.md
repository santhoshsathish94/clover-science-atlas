---
schema_version: '2.1'
id: W3043971245
kind: solved_problem
title: 'ORB-SLAM3: An Accurate Open-Source Library for Visual, Visual–Inertial, and
  Multimap SLAM'
year: 2021
streams:
- computer-science
solved_by: Human
epistemic_status: benchmark
distillation_status: trusted
source_tier: A
license: OA-Verified
source_sha256: de448a99afd2c33bcd7ff421b933308b42bd73999baae0b705e4bfea8d6095e5
one_sentence_insight: ORB-SLAM3 unifies visual, visual-inertial, and multimap SLAM
  across all camera models by using fast MAP-based IMU initialization and seamless
  map merging.
the_trick: A tightly integrated visual-inertial MAP estimator initializes IMU parameters
  in a few seconds and uses them from the very beginning, rather than waiting for
  a separate convergence phase. Combined with a novel place-recognition method with
  improved recall, the system starts new maps when lost and seamlessly merges them
  into a single Atlas upon revisiting known areas.
counterfactual: Without the fast MAP-based IMU initialization, the system would need
  20–30 seconds for visual-inertial bundle adjustment to converge within 1% scale
  error, leaving a long window of uncalibrated tracking during which the system could
  become lost and unable to recover.
enabling_conditions:
- Preintegrated IMU measurements formulated on manifolds using Lie group logarithmic
  maps
- Abstract camera representation decoupling SLAM code from specific camera models
  (pin-hole and fisheye)
- Covisibility graph structure enabling local welding windows for map merging
- DBoW2 bag-of-words place recognition with improved recall for loop closure detection
- MAP estimation framework unifying visual reprojection errors and inertial residuals
  in a single optimization
problem_structure:
  objects: Camera frames, 3-D map points, IMU preintegrated measurements (ΔR, Δv,
    Δp with covariance Σ_I), keyframes, covisibility graphs, and multiple map Atlas
    entries.
  unknown: The camera trajectory (poses over time), 3-D structure of the environment,
    IMU biases, and metric scale — all estimated jointly via MAP estimation.
  constraints: Real-time operation required; IMU measurements are noisy and biased;
    visual information can degrade for extended periods; monocular configuration lacks
    absolute scale; fisheye and pin-hole cameras require different projection models.
  objective: Maximize the posterior distribution (MAP estimation) by minimizing the
    sum of squared Mahalanobis distances of inertial residuals plus reprojection errors,
    weighted by their respective covariance matrices.
  regime: Real-time online operation across indoor and outdoor environments with varying
    visual quality; multisession scenarios spanning minutes to hours of sequential
    operation.
  invariants: Gravity vector magnitude and direction; IMU bias random-walk model;
    rigid-body kinematics linking consecutive frames; covisibility graph connectivity
    preserved during map merging.
failed_attempts:
- approach: VI-DSO visual-inertial bundle adjustment initialization
  operator_class: prior_heuristic
  failure_class: asymptotic_or_regime_breakdown
  why_it_failed: VI-DSO relied on visual-inertial bundle adjustment that took 20–30
    seconds to converge within 1% scale error, meaning the system operated without
    accurate inertial calibration during a critical startup period where tracking
    could fail entirely.
  span: s:004
- approach: ORB-SLAM VI with decoupled IMU initialization phase
  operator_class: prior_heuristic
  failure_class: asymptotic_or_regime_breakdown
  why_it_failed: ORB-SLAM VI treated IMU initialization as a separate phase decoupled
    from the main SLAM optimization loop, so it could not use inertial information
    from the very beginning of tracking, degrading accuracy and robustness compared
    to tightly coupled approaches.
  span: s:011
- approach: Prior multisession SLAM with isolated per-session maps
  operator_class: prior_heuristic
  failure_class: expressiveness_bottleneck
  why_it_failed: Prior systems used DBoW2 bag-of-words place recognition but lacked
    a mechanism to seamlessly merge separate maps when revisiting previously mapped
    areas, so each session produced an isolated map preventing a coherent global representation.
  span: s:009
- approach: Visual-only SLAM without complementary inertial sensing
  operator_class: prior_heuristic
  failure_class: missing_observable
  why_it_failed: Visual-only systems fail during long periods of poor visual information
    such as textureless corridors or fast motion blur because they lack any complementary
    sensing modality to maintain pose estimation when visual features are unavailable.
  span: s:013
operator_interface:
  requires:
  - A stream of noisy incremental measurements from at least two heterogeneous sensing
    modalities with complementary failure modes
  - A covariance-weighted residual formulation admitting joint MAP optimization over
    all state variables simultaneously
  - A graph-based data-association structure (covisibility or similarity graph) enabling
    localized sub-map assembly
  produces:
  - A real-time joint state estimate initialized within seconds of startup, with metric
    scale recovered from the secondary modality
  - A seamlessly merged global map assembled from multiple disjoint sub-maps via localized
    welding and graph propagation
  conflicts_with:
  - Degenerate motion profiles lacking sufficient excitation in all degrees of freedom
    (e.g., pure planar translation without rotation) prevent initialization of the
    secondary modality
  - Extended periods of complete sensory deprivation exceeding the discard threshold
    cause active map loss without recovery
operator_card:
  operator_class: problem_reduction_or_unified_interface
  abstract_form: 'Unify three distinct sensing configurations (visual-only, visual–inertial,
    and multi-session) into a single real-time MAP estimation pipeline by replacing
    a decoupled two-phase initialization with a tightly coupled joint optimization
    that uses secondary-modality residuals from the first frame, and by replacing
    a single monolithic map with a multi-map Atlas whose sub-maps are merged via localized
    graph welding.

    '
  before_state: 'A state estimator operating over a single sensing modality (or a
    secondary modality bolted on after a slow, separate convergence phase), maintaining
    one monolithic map that cannot recover from tracking loss and cannot merge across
    sessions.

    '
  obstacle: 'The secondary modality''s calibration (scale, bias, gravity) requires
    20–30 seconds of joint optimization to converge within acceptable error, leaving
    a critical startup window where the estimator operates without the secondary modality''s
    information; additionally, a single-map architecture has no mechanism to survive
    or recover from extended tracking loss, and no mechanism to merge disjoint sub-maps
    into a coherent global representation.

    '
  transformation: '(1) Reformulate secondary-modality calibration as a set of covariance-weighted
    residuals appended to the primary-modality MAP objective, enabling joint optimization
    from the first frame and reducing initialization to a few seconds. (2) Introduce
    a multi-map architecture: when tracking is lost, spawn a new active map; when
    place recognition detects a revisit, assemble a welding window from covisibility-graph
    neighbors, perform local rigid alignment, then propagate corrections across the
    full map via pose-graph optimization. (3) Abstract the sensing model behind a
    projection/unprojection interface so that multiple sensor geometries are handled
    by the same optimization kernel.

    '
  invariant_exploited: 'The preintegrated secondary-modality increment (rotation,
    velocity, position change) is a function only of the raw measurements and bias
    parameters, independent of the state trajectory; this allows the increment to
    be treated as a fixed noisy observation whose residual against the predicted state
    change is a valid MAP term from the very first frame, bypassing the need for a
    converged separate initialization phase.

    '
  cost_paid: 'The welding-window merge is approximate: local alignment is exact within
    the window but corrections to distant parts of the map are propagated via pose-graph
    optimization, introducing drift-dependent error proportional to the graph''s longest
    shortest-path. The 15-second discard threshold for post-initialization maps is
    a heuristic cutoff that may discard valid maps in scenarios with brief but genuine
    tracking loss. The abstract camera interface adds a small per-frame dispatch overhead
    for projection/unprojection calls.

    '
  preconditions:
  - At least two sensing modalities with complementary failure modes must be available
    (e.g., visual features and inertial measurements)
  - The secondary modality must provide preintegrated increments with associated covariance
    matrices over consecutive primary-modality frames
  - A covisibility or similarity graph over keyframes must be maintained to define
    welding windows for map merging
  - Sufficient motion excitation (non-degenerate trajectories with rotation) must
    occur within the initialization window
  failure_modes:
  - Degenerate motion (pure rotation, planar translation without roll/pitch change)
    prevents secondary-modality initialization, causing the system to fall back to
    primary-modality-only operation with unknown scale
  - Extended sensory deprivation beyond the discard threshold causes the active map
    to be thrown away; if the environment is never revisited, the information is permanently
    lost
  - In scenes with very large depth range relative to baseline, triangulation precision
    degrades, reducing the accuracy of the primary-modality residuals and weakening
    the joint MAP estimate
sources:
- id: W3043971245
  title: 'ORB-SLAM3: An Accurate Open-Source Library for Visual, Visual–Inertial,
    and Multimap SLAM'
  url: https://doi.org/10.1109/tro.2021.3075644
solves:
- P-orb-slam3-an-accurate-open-source-library-for-visual-vis
uses:
- preintegrated-increment-residual-fusion
- map-estimation-maximization
- covisibility-graph-local-merge
- bag-of-words-place-recognition
breaks_obstacle:
- slow-decoupled-initialization-window
- single-map-loss-of-tracking
- sensor-model-coupling
depends_on: []
combines_with: []
provenance:
  memory_snapshot_sha: 4d1a1ec02707
  domain_engineer:
    role: eng-01
    exec_on: eng-01
    box: BoxA
    port: '19001'
    tok_s: 68.11
  clarity_editor:
    role: eng-08
    exec_on: eng-01
    box: BoxA
  operator_normalizer:
    role: eng-10
    exec_on: eng-02
    box: BoxA
  intake_triage:
    role: eng-11
    exec_on: eng-02
    box: BoxA
  faithfulness_auditor:
    role: eng-18
    exec_on: eng-01
    box: BoxA
    score: 5
  blind_critic:
    role: eng-16
    exec_on: eng-16
    box: BoxE
    score: 5
experimental_model: physical_or_computational_experiment
---

## 0. One-Sentence Insight & The Trick
- **One-Sentence Insight:** ORB-SLAM3 is the first system to unify visual, visual–inertial, and multimap SLAM across monocular, stereo, and RGB-D cameras with pin-hole and fisheye lens models, achieving two to ten times more accuracy than previous approaches by fully relying on maximum a posteriori (MAP) estimation even during IMU initialization [s:001].
- **The Trick:** A tightly integrated visual–inertial MAP estimator that initializes IMU parameters in a few seconds and uses them from the very beginning, combined with a novel place-recognition method with improved recall that lets the system survive long periods of poor visual information by starting new maps that are seamlessly merged into a single Atlas [s:001][s:011].
- **Counterfactual:** Without the fast MAP-based IMU initialization, the system would need 20–30 seconds for visual–inertial BA to converge within 1% scale error (as VI-DSO requires), leaving a long window of uncalibrated, inaccurate tracking during which the system could become lost and unable to recover [s:004][s:011].

## 1. What Was the Problem?
Prior visual SLAM systems could not robustly handle all three major modalities—monocular, stereo, and RGB-D cameras—under both visual-only and visual–inertial configurations within a single library [s:001]. Visual-only systems fail during long periods of poor visual information, such as textureless corridors or fast motion blur, because they lack any complementary sensing to maintain pose estimation [s:013]. Visual–inertial systems suffered from slow IMU initialization that took 20–30 seconds to converge within 1% scale error, leaving the system without metric scale and accurate inertial calibration during a critical startup window [s:004]. Furthermore, no existing system could handle multisession SLAM—processing multiple sequential sessions in the same environment—by automatically detecting when revisited areas belong to a different map and seamlessly merging them into a coherent global Atlas [s:001][s:009]. The bottleneck was not any single algorithmic component but the tight integration of MAP estimation, fast IMU initialization, and multimap management into a real-time-capable system that works across all sensor configurations [s:002][s:003].

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)
The core bottleneck was that visual–inertial initialization was treated as a separate phase decoupled from the main SLAM optimization loop [s:002]. Systems like VI-DSO relied on visual–inertial bundle adjustment that took 20–30 seconds to converge within 1% scale error, meaning the system operated without accurate inertial calibration during a critical startup period [s:004]. ORB-SLAM VI's slower IMU initialization meant it could not use inertial information from the very beginning of tracking, degrading accuracy and robustness compared to systems that could immediately leverage IMU data [s:011]. For multisession operation, prior systems used DBoW2 bag-of-words place recognition but lacked a mechanism to seamlessly merge separate maps when the system detected it had revisited a previously mapped area [s:008]. Without map merging, each session produced an isolated map, preventing the system from building a coherent global representation and reusing prior knowledge across sessions [s:009][s:014]. The real bottleneck was architectural: no system tightly coupled fast MAP-based IMU initialization with multimap management and a camera-model-agnostic representation [s:002][s:003].

## 3. What Solution Worked
ORB-SLAM3's solution is a tightly integrated visual–inertial SLAM system that fully relies on MAP estimation, even during IMU initialization, resulting in real-time robust operation in small and large, indoor and outdoor environments [s:001]. The system initializes IMU parameters in a few seconds using a novel MAP-estimation technique and uses them from the very beginning, rather than waiting for a separate convergence phase [s:011]. The second major component is a multiple map system relying on a new place recognition method with improved recall that lets ORB-SLAM3 survive long periods of poor visual information: when it gets lost, it starts a new map that will be seamlessly merged with previous maps when the system revisits a known area [s:001]. The map merging process brings the active map into the reference frame of the stored map through a welding window defined by covisibility graph neighbors, then propagates corrections via pose graph optimization [s:009]. An abstract camera representation makes the SLAM code agnostic of the camera model, allowing pin-hole and fisheye models to be added by providing their projection, unprojection, and Jacobian functions [s:003].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)
1. **Preintegrated IMU measurements** between consecutive visual frames yield rotation, velocity, and position increments (ΔR, Δv, Δp) plus a covariance matrix Σ_I, formulated on manifolds using Lie group logarithmic maps [s:006].
2. **Inertial residuals** are computed as the difference between preintegrated measurements and predicted values from current state estimates, covering rotation, velocity, and position errors [s:006].
3. **Reprojection errors** between frame i and 3-D point j are computed using the camera projection function Π applied to the transformed point, combining visual and inertial residuals in the MAP optimization [s:006].
4. **MAP estimation** maximizes the posterior distribution by minimizing the sum of squared Mahalanobis distances of inertial residuals plus a prior residual forcing IMU biases close to zero, weighted by their respective covariance matrices [s:007].
5. **Fast IMU initialization** uses this MAP formulation to calibrate the inertial sensor in a few seconds and use it from the very beginning, enabling completion of all EuRoC sequences with better accuracy than ORB-SLAM VI [s:011].
6. **Multimap management** detects when the system is lost and starts a new active map; if the system gets lost within 15 seconds after IMU initialization, the map is discarded to prevent accumulating inaccurate maps [s:008].
7. **Map merging** assembles a welding window from covisibility graph neighbors of matching keyframes, performs local merging, then propagates corrections to the rest of the merged map via pose graph optimization [s:009].
8. **Loop closing** uses DBoW2 bag-of-words place recognition for long-term data association, detecting common regions between the active map and the whole Atlas at keyframe rate [s:005][s:008].

## 5. Concrete Walkthrough / Core Equation
Consider the inertial residual for velocity from equation (2) in the paper: r_Δv = R_i^T (v_{i+1} − v_i − gΔt) − Δv_{i,i+1} [s:006]. This residual measures the discrepancy between the predicted velocity change (from current velocity state and gravity) and the preintegrated IMU measurement. Let us verify this identity with concrete numbers. Suppose frame i has velocity v_i = [1, 0, 0], frame i+1 has velocity v_{i+1} = [3, 1, 0], gravity g = [0, 0, −9.81], time interval Δt = 0.1 s, and the preintegrated velocity increment Δv_{i,i+1} = [0.2, 0.1, 0.981]. If R_i is the identity rotation, the residual should equal R_i^T(v_{i+1} − v_i − gΔt) − Δv_{i,i+1} = [3−1−0, 1−0−0, 0−0−(−9.81)(0.1)] − [0.2, 0.1, 0.981] = [2, 1, 0.981] − [0.2, 0.1, 0.981] = [1.8, 0.9, 0] [d:toy_check].

```python
# [d:toy_check]
import numpy as np

# State velocities
v_i = np.array([1.0, 0.0, 0.0])
v_i1 = np.array([3.0, 1.0, 0.0])

# Gravity and time interval
g = np.array([0.0, 0.0, -9.81])
dt = 0.1

# Preintegrated velocity increment (from IMU)
delta_v = np.array([0.2, 0.1, 0.981])

# Identity rotation R_i
R_i = np.eye(3)

# Compute inertial velocity residual per equation (2)
# r_dv = R_i^T (v_{i+1} - v_i - g*dt) - delta_v
predicted_dv = v_i1 - v_i - g * dt  # = [2, 1, 0.981]
r_dv = R_i.T @ predicted_dv - delta_v

# Expected: [1.8, 0.9, 0.0]
expected = np.array([1.8, 0.9, 0.0])
assert np.allclose(r_dv, expected, atol=1e-10), f"Residual mismatch: {r_dv}"
```
[d:toy_check]

## 6. Verification & Where It Breaks
In stereo-inertial configuration on the EuRoC dataset, ORB-SLAM3 is three to four times more accurate than Kimera and VINS-Fusion, with its accuracy only approached by BASALT, which could not complete sequence V203 where some frames from one of the cameras are missing [s:011]. On the TUM-VI benchmark, ORB-SLAM3's stereo-inertial SLAM brings error below 1 cm, making it an excellent choice for AR/VR applications [s:014]. The system completes all EuRoC sequences, whereas prior systems like ORB-SLAM VI could not, due to the fast IMU initialization that calibrates the inertial sensor in a few seconds and uses it from the very beginning [s:011]. The system breaks down in specific scenarios: for applications with slow motions or without roll and pitch rotations, such as a car in a flat area, IMU sensors can be difficult to initialize, and in those cases stereo SLAM without IMU is recommended [s:015]. Pure rotations during exploration with monocular-inertial configuration would not allow depth estimation [s:015]. Additionally, for Machine Hall sequences with greater depth scenes, stereo triangulation becomes less precise, leading to slightly lower accuracy in those specific cases [s:011].
