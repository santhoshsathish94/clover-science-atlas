---
schema_version: '2.1'
id: W1922715780
kind: solved_problem
title: Adaptive representation of dynamics during learning of a motor task
year: 1994
streams:
- neuroscience
solved_by: Human
epistemic_status: replicated
distillation_status: trusted
source_tier: A
license: cc-by-nc-sa
source_sha256: 55b9aa4d3c8593133cd62412dd8d230643e37d830079fedd6a2f562795be6eb4
one_sentence_insight: The CNS learns novel force fields by composing an internal model
  represented in joint-torque coordinates, not end-point force coordinates.
the_trick: Train subjects in a velocity-dependent force field via a robot manipulandum,
  then remove the field and observe aftereffect trajectories that reveal the internal
  model's structure. Test generalization across different workspace positions to determine
  whether the model is encoded in end-point or joint coordinates.
counterfactual: Without the field-removal and workspace-transfer tests, the curved
  hook trajectories and aftereffects would remain unexplained, with no way to predict
  trajectory shape upon field removal or distinguish joint-torque from end-point-force
  encoding.
enabling_conditions:
- Robot manipulandum capable of imposing precise velocity-dependent force fields at
  100 Hz sampling
- Ability to remove the force field abruptly and observe aftereffect trajectories
- Multiple workspace positions available to test spatial generalization of the learned
  model
- Sufficient practice trials (1000+) to allow internal-model composition to stabilize
problem_structure:
  objects: Velocity-dependent force field f = B·ẋ imposed on a hand-held end-effector;
    hand trajectories in 2D workspace; joint-torque commands; 2×2 coupling matrix
    B mapping hand velocity to force.
  unknown: The coordinate system (joint-torque vs. end-point force) in which the CNS
    encodes its internal model of the force-field dynamics, and the temporal profile
    of internal-model composition during practice.
  constraints: Force field is strictly linear in velocity (f = B·ẋ); movements are
    planar reaching; the visuomotor transformation chain from retinocentric to shoulder-centered
    coordinates must be traversed; feedback corrections are confounded with feedforward
    compensation unless separated by field-removal tests.
  objective: Identify the neural representation of the learned dynamics by decomposing
    aftereffect trajectories into feedforward internal-model predictions versus feedback
    corrections, and determine the coordinate frame of encoding via spatial generalization
    tests.
  regime: Single-trial reaching movements in a 2D horizontal plane with moderate-to-high
    force-field gains; practice spans hundreds to thousands of trials; workspace positions
    are discrete (left vs. right) rather than continuous.
  invariants: The kinematic plan for straight-line reaching is preserved across force-field
    conditions; the force field is time-invariant during each training block; the
    minimum-jerk velocity profile emerges as practice converges regardless of field
    parameters.
failed_attempts:
- approach: Explicit reprogramming based on proprioceptive error detection to explain
    the corrective hook in early trajectories
  operator_class: prior_heuristic
  failure_class: non_identifiability_or_confounding
  why_it_failed: Without a method to separate feedforward internal-model compensation
    from feedback corrections, it was impossible to determine whether the hook arose
    from explicit reprogramming or was a byproduct of a robust single-program controller,
    leaving both hypotheses equally viable.
  span: s:007
- approach: Inferring the coordinate system of the internal model from trajectory
    data alone
  operator_class: prior_heuristic
  failure_class: missing_observable
  why_it_failed: Trajectory data during field exposure conflates the kinematic plan
    with the dynamic compensation, making it impossible to determine whether the model
    is encoded in end-point or joint coordinates without a carefully designed generalization
    test across different workspace positions.
  span: s:011
operator_interface:
  requires:
  - A controllable external perturbation whose functional form is known and parametrically
    defined (e.g., linear in a state variable)
  - A measurable output trajectory or signal that reflects the system's internal compensation
    state
  - At least two distinct operating contexts (e.g., spatial positions) at which the
    same perturbation can be applied to disambiguate representation coordinates
  produces:
  - A verified internal model whose coordinate basis (joint-torque vs. end-point)
    is identified via differential generalization patterns
  - Quantitative evidence that feedforward compensation (not feedback correction)
    accounts for learned adaptation, via aftereffect magnitude and trajectory shape
  conflicts_with:
  - Perturbation is position-dependent or time-varying rather than state-dependent
    and stationary
  - Task requires online feedback corrections rather than feedforward compensation
    (aftereffect probe becomes uninformative)
  - Only a single operating context is available, making coordinate-basis disambiguation
    impossible
operator_card:
  operator_class: change_of_representation
  dimension_preserving: true
  bijective: true
  abstract_form: 'A system adapting to a known external perturbation is probed by
    removing the perturbation and testing generalization across distinct operating
    contexts, revealing the coordinate basis in which the learned internal compensation
    model is encoded.

    '
  before_state: 'A control system operates under an external perturbation whose functional
    form is known; the system''s internal representation of the compensation is unknown
    and could reside in any of several candidate coordinate bases.

    '
  obstacle: 'The internal compensatory model is latent—observable only through its
    behavioral consequences (trajectory deviations)—and cannot be directly read out;
    moreover, multiple candidate coordinate representations are observationally equivalent
    under a single operating context, creating an identifiability ambiguity.

    '
  transformation: '(1) Expose the system to a parametrically known perturbation long
    enough for adaptation to converge. (2) Remove the perturbation and measure aftereffect
    trajectories to confirm an internal model exists. (3) Re-expose the system to
    the same perturbation at a different operating context and compare aftereffect
    patterns; the coordinate basis in which aftereffects generalize (or fail to generalize)
    identifies the representation in which the internal model is encoded.

    '
  invariant_exploited: 'The linear superposition structure of the perturbation (force
    is a linear function of a state variable) ensures that the compensatory model
    is also linear in that variable, so aftereffect direction and magnitude are predictable
    from the perturbation matrix; the coordinate transform between candidate bases
    is bijective and dimension-preserving, so generalization failure in one basis
    is diagnostic of encoding in the other.

    '
  cost_paid: 'Requires extensive practice trials (1000+) for the internal model to
    converge; requires at least two distinct operating contexts to disambiguate coordinate
    bases; assumes the perturbation is stationary and state-dependent (not position-
    or time-varying).

    '
  preconditions:
  - External perturbation is a known, stationary, linear function of a measurable
    state variable
  - System output trajectories are measurable with sufficient resolution to detect
    aftereffect deviations
  - At least two distinct operating contexts exist where the same perturbation can
    be applied
  failure_modes:
  - Perturbation is nonlinear, position-dependent, or time-varying, violating the
    linear-superposition assumption needed to predict aftereffects
  - Only one operating context is available, leaving the coordinate-basis ambiguity
    unresolved
  - The system relies on online feedback corrections rather than feedforward compensation,
    so aftereffects do not reveal an internal model
  - The task requires non-smooth trajectories (e.g., obstacle avoidance), invalidating
    the smoothness criterion used to interpret trajectory convergence
sources:
- id: W1922715780
  title: Adaptive representation of dynamics during learning of a motor task
  url: https://doi.org/10.1523/jneurosci.14-05-03208.1994
solves:
- P-adaptive-representation-of-dynamics-during-learning-of-a
uses:
- velocity-dependent-force-field-perturbation
- field-removal-aftereffect-probe
- cross-workspace-generalization-test
breaks_obstacle:
- internal-representation-coordinate-ambiguity
- feedforward-model-vs-feedback-correction-confound
depends_on: []
combines_with:
- ARXIV-1901.03035
provenance:
  domain_engineer:
    role: eng-15
    exec_on: eng-15
    box: BoxD
    port: '19015'
    tok_s: 64.25
  clarity_editor:
    role: eng-08
    exec_on: eng-09
    box: BoxC
  operator_normalizer:
    role: eng-10
    exec_on: eng-09
    box: BoxC
  intake_triage:
    role: eng-11
    exec_on: eng-04
    box: BoxB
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
experimental_model: observational_or_computational
---

## 0. One-Sentence Insight & The Trick
- **One-Sentence Insight:** The CNS learns to compensate for novel force fields by composing an internal model that approximates the environment's dynamics, and this internal model is represented in joint-torque coordinates rather than end-point force coordinates [s:012][s:015].
- **The Trick:** Train subjects in a velocity-dependent force field via a robot manipulandum, then remove the field and observe aftereffect trajectories that reveal the internal model's structure; test generalization across workspace positions to determine whether the model is end-point or joint-based [s:004][s:009][s:012].
- **Counterfactual:** Without the internal-model hypothesis, the curved "hook" trajectories and aftereffects would remain unexplained—there would be no prediction of trajectory shape upon field removal, and no framework to explain why generalization patterns differ between workspaces [s:014][s:015].

## 1. What Was the Problem?
Subjects made reaching movements while holding the end-effector of a robot manipulandum that could impose velocity-dependent force fields on the hand [s:001]. The force field significantly changed the dynamics of the task, so initial movements were grossly distorted compared to free-space movements [s:001]. The core problem was to determine how the CNS learns to control movements under these altered dynamics and, critically, how the learned compensation is represented internally [s:001]. The control problem involves transforming a visual target position into a torque command on the skeletal system, requiring sequential coordinate transformations from retinocentric to head-centered to shoulder-centered frames [s:002]. With practice, hand trajectories converged to paths very similar to free-space straight lines, indicating a kinematic plan existed, but the mechanism of adaptation and its neural representation remained unknown [s:001][s:002].

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)
Prior work described the visuomotor map and the existence of a smooth straight-line kinematic plan for reaching [s:002], but did not address how the CNS adapts when external dynamics change. The bottleneck was distinguishing between two competing explanations for the observed corrective "hook" in early trajectories: explicit reprogramming based on proprioceptive error detection versus a robust single-program controller producing the hook as a byproduct [s:007]. Without a way to probe the internal representation of the learned dynamics—separating the feedforward internal model from feedback corrections—neither hypothesis could be tested. Furthermore, the coordinate system in which the internal model is encoded (end-point forces vs. joint torques) could not be inferred from trajectory data alone without a carefully designed generalization test across different workspace positions [s:011][s:015].

## 3. What Solution Worked
Shadmehr and Mussa-Ivaldi designed a two-phase experiment: (1) train subjects in a specific velocity-dependent force field at one workspace position, then (2) test by removing the field (revealing aftereffects) and by moving to a different workspace position (revealing generalization patterns) [s:004][s:009][s:012]. The force field was defined as **f = B·ẋ**, a linear function of hand velocity [s:003]. They compared end-point translation-invariant fields against joint translation-invariant fields [s:004]. Aftereffects upon field removal confirmed an internal model was composed, and the spatial pattern of aftereffects across workspaces revealed that the model generalized in joint-torque coordinates, not end-point force coordinates [s:012][s:015].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)
1. Subjects practiced 1000+ reaching movements in a velocity-dependent force field **f = B·ẋ** imposed by a robot manipulandum at 100 Hz sampling [s:003][s:005].
2. Initial trajectories showed curved "hook" deviations; with practice, trajectories converged to straight lines similar to null-field movements, demonstrating adaptation [s:007][s:008].
3. Velocity profiles changed from asymmetric (initial exposure) to symmetric bell-shaped (after practice), matching minimum-jerk planning [s:008][s:009].
4. When the field was removed, aftereffect trajectories appeared in the opposite direction of the original perturbation, confirming the CNS had built an internal model approximating the field dynamics [s:009][s:010].
5. Aftereffect magnitude grew gradually over the practice period, consistent with progressive internal-model refinement [s:010][s:014].
6. Testing at a different workspace position (left vs. right) showed aftereffects differed significantly, proving the internal model was encoded in joint-torque coordinates rather than end-point force coordinates [s:012][s:015].
7. The correlation coefficient between actual and predicted trajectories increased most rapidly early in training, indicating fast initial model composition [s:010].

## 5. Concrete Walkthrough / Core Equation
The core force field equation is **f = B·ẋ**, where **f** is the force vector, **B** is a 2×2 matrix, and **ẋ** is the hand velocity vector [s:003]. Consider a simple viscous field where B = [[0, -30],[30, 0]], producing a force perpendicular to velocity (curl field). For a hand moving at velocity ẋ = [0.5, 0.0] m/s, the imposed force is f = B·ẋ = [0·0.5 + (-30)·0, 30·0.5 + 0·0] = [0, 15] N. The internal model, once learned, should produce a compensatory torque equal and opposite to this force. [d:toy_check]

```python
# [d:toy_check]
import numpy as np

# Force field matrix from paper: f = B * x_dot (Eq. 1, [s:003])
B = np.array([[0.0, -30.0],
              [30.0,  0.0]])

# Example hand velocity (moving right at 0.5 m/s)
x_dot = np.array([0.5, 0.0])

# Compute imposed force
f_imposed = B @ x_dot

# Verify: force is perpendicular to velocity (curl field property)
dot_product = np.dot(f_imposed, x_dot)

# The internal model should produce compensatory force = -f_imposed
f_compensation = -f_imposed

# Assert perpendicularity (dot product of force and velocity is zero for curl field)
assert np.isclose(dot_product, 0.0, atol=1e-10), "Force should be perpendicular to velocity"

# Assert compensation is exact negation
assert np.allclose(f_compensation, np.array([0.0, -15.0])), "Compensation should negate imposed force"

# Verify magnitude: |f| = 30 * |x_dot| for this B
assert np.isclose(np.linalg.norm(f_imposed), 30.0 * np.linalg.norm(x_dot)), "Magnitude check"
```
[d:toy_check]

## 6. Verification & Where It Breaks
The aftereffect data (Fig. 13) confirmed the internal-model hypothesis: trajectories curved opposite to the original field direction upon removal, and magnitude grew with practice [s:010][s:014]. The workspace-transfer test (Fig. 14) confirmed joint-coordinate encoding: aftereffects at the left workspace differed from those at the right, matching predictions from a joint-torque-based model rather than an end-point-force model [s:012]. However, this framework assumes the force field is strictly velocity-dependent and linear in velocity [s:003]. It would break down for position-dependent fields, time-varying dynamics, or tasks requiring online feedback corrections rather than feedforward compensation. The smoothness optimization criterion (minimum jerk) may also not hold for complex tasks like obstacle avoidance, where trajectories become progressively smoother but are not straight [s:013].
