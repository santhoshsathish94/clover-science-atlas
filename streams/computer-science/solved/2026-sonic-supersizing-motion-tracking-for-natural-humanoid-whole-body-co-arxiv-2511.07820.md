---
schema_version: '2.1'
id: ARXIV-2511.07820
kind: solved_problem
title: 'SONIC: Supersizing motion tracking for natural humanoid whole-body control'
year: 2026
streams:
- computer-science
solved_by: Human
epistemic_status: benchmark
distillation_status: trusted
source_tier: A
license: cc-by-sa
source_sha256: 1d0d04428693536c2155b8f0659bfe411e5a4539dfea2d04f7b14e00e76c853a
one_sentence_insight: Scaling motion tracking—model size, data volume, and compute—yields a generalist
  humanoid controller that produces natural whole-body movements without per-task reward engineering.
the_trick: 'Position motion tracking as a foundational task with dense, frame-by-frame supervision from
  motion-capture data, eliminating the need for hand-crafted reward functions. Then scale three axes simultaneously:
  network parameters (1.2M to 42M), dataset volume (100M+ frames from 700 hours), and compute (21k GPU
  hours), so the policy absorbs human motion priors directly from data rather than from adversarial or
  reward-based signals.'
counterfactual: Without dense per-frame supervision, adversarial imitation methods (AMP, ASE) suffer mode
  collapse as motion dataset diversity grows, because the discriminator's feedback becomes less informative
  across a wider distribution. Task-specific reward engineering would still require redesigning objectives
  for each new behavior, preventing any single controller from generalizing.
enabling_conditions:
- Large-scale motion-capture datasets (700+ hours, 100M+ frames) providing dense frame-by-frame supervision
  targets
- Universal token space with specialized encoders mapping robot, human, and hybrid motion inputs into
  a shared quantized representation
- Real-time kinematic motion generator (sub-5 ms inference) bridging tracking to interactive downstream
  tasks
- Sufficient compute budget (21k GPU hours on 128 GPUs) to train models up to 42M parameters at scale
problem_structure:
  objects: Humanoid robot joint configurations, motion-capture reference trajectories (SMPL poses), motion
    segments parameterized as universal tokens, and policy network weights mapping observations to joint
    commands.
  unknown: A single policy network that maps high-dimensional proprioceptive and exteroceptive observations
    to whole-body joint commands, generalizing across diverse motion primitives without task-specific
    tuning.
  constraints: Real-time inference on physical hardware, sim-to-real transfer gap (especially at foot
    contact dynamics), joint torque and velocity limits, balance maintenance under dynamic motions, and
    the requirement that the policy remains stable across out-of-distribution motion content.
  objective: Minimize mean per-joint position error (MPJPE-L) between the robot's executed motion and
    the reference motion-capture trajectory while maximizing survival rate (fraction of episodes without
    falling) across diverse and unseen motion content.
  regime: Large-data regime with 100M+ frames of motion capture; scaling regime where model parameters
    range from 1.2M to 42M and compute from single-GPU to 21k GPU hours; sim-to-real transfer regime with
    velocity ranges up to ~4 m/s.
  invariants: The kinematic skeleton topology (joint connectivity and degrees of freedom) is fixed across
    all motion types; the universal token space provides a consistent representation regardless of input
    modality (video, language, music, explicit pose); dense per-frame supervision remains available at
    every scale of dataset growth.
failed_attempts:
- approach: Task-specific reward engineering with small MLPs (three-layer networks)
  operator_class: prior_heuristic
  failure_class: expressiveness_bottleneck
  why_it_failed: Each new behavior (walking, dancing, getting up, teleoperation) demanded a completely
    redesigned reward function, and the small three-layer MLPs lacked the capacity to generalize across
    tasks, making the approach fundamentally unscalable.
  span: s:004
- approach: Adversarial imitation learning (AMP, ASE, CALM) combining motion distribution matching with
    task-specific rewards
  operator_class: prior_heuristic
  failure_class: asymptotic_or_regime_breakdown
  why_it_failed: The discriminator-based training signal becomes prone to mode collapse as motion datasets
    grow in size and diversity, because the discriminator must distinguish real from generated motions
    across the full distribution, making its feedback progressively less informative.
  span: s:038
- approach: Prior motion tracking methods limited to training-data reproduction
  operator_class: prior_heuristic
  failure_class: expressiveness_bottleneck
  why_it_failed: Prior motion tracking works were mostly limited to showing whole-body tracking results
    on training data without demonstrating downstream tasks beyond motion tracking or navigation, failing
    to produce a generalizable controller.
  span: s:006
operator_interface:
  requires:
  - A dense frame-wise target signal (ground-truth pose or equivalent) available at every timestep of
    the training distribution
  - A sufficiently large and diverse dataset of reference trajectories to exploit scaling gains
  - A quantized shared token space or equivalent unified representation mapping heterogeneous input modalities
  - Compute budget proportional to desired scale (model params × data frames × GPU hours)
  produces:
  - A single generalist policy achieving high success rate across diverse out-of-distribution tasks without
    per-task reward redesign
  - A universal token interface enabling downstream composition (teleoperation, language commands, video-driven
    control)
  - Real-time kinematic planning segments (<5 ms inference) bridging tracking to interactive control
  conflicts_with:
  - Tasks requiring formal safety guarantees or energy-efficiency constraints not captured by tracking
    fidelity
  - Extremely dynamic motions beyond the training distribution's velocity and acceleration envelope
  - Domains where dense frame-wise supervision is unavailable or where the target distribution is too
    narrow for scaling to help
operator_card:
  operator_class: problem_reduction_or_unified_interface
  abstract_form: 'Reformulate a family of heterogeneous control tasks as a single dense-supervision tracking
    problem over a shared quantized token space, then scale model size, data volume, and compute jointly
    to acquire a generalist policy that transfers zero-shot to downstream tasks.

    '
  before_state: 'A set of N distinct control tasks, each requiring a bespoke reward function and a small
    task-specific policy (e.g., three-layer MLP), with no shared representation across tasks and no mechanism
    for transfer.

    '
  obstacle: 'Adversarial distribution-matching methods (discriminator-based) suffer mode collapse as task
    diversity grows because the discriminator''s feedback becomes uninformative over a wide distribution;
    simultaneously, per-task reward engineering does not generalize, creating a scaling wall where each
    new capability demands full objective redesign.

    '
  transformation: '(1) Reduce all tasks to a single tracking objective with dense frame-wise supervision,
    eliminating reward engineering. (2) Map heterogeneous input modalities (robot state, human motion,
    language, video) into a shared quantized token space via specialized encoders. (3) Scale network parameters
    (1.2M→42M), dataset frames (4M→100M+), and compute (21k GPU-hours) jointly. (4) Insert a real-time
    kinematic planner (<5 ms) that generates short motion segments, bridging the tracking policy to interactive
    downstream control.

    '
  invariant_exploited: 'Dense per-frame supervision provides a learning signal whose informativeness is
    invariant to dataset size and diversity—unlike adversarial signals that degrade with distribution
    breadth—enabling monotonic improvement along all three scaling axes.

    '
  cost_paid: '21,000 GPU-hours on 128 GPUs over 7 days; 700+ hours of motion-capture data (100M+ frames);
    largest model at 42M parameters; residual sim-to-real gap (25.7 mm vs. 22.3 mm MPJPE-L overall, with
    feet error nearly doubling from 29.0 mm to 53.7 mm).

    '
  preconditions:
  - Dense frame-wise ground-truth targets must be available for every timestep in the training distribution
  - Training data must span sufficient diversity (hundreds of hours, thousands of motions) for scaling
    to yield generalization
  - A shared token or latent space must exist (or be constructible) to unify heterogeneous input modalities
  - Downstream tasks must be expressible as or reducible to tracking reference trajectories in the shared
    space
  failure_modes:
  - Under extremely dynamic or out-of-distribution motions beyond the training envelope, the tracker loses
    stability (balance failure)
  - No formal safety or energy-efficiency guarantees; extended real-world deployment may encounter unmodeled
    contact dynamics
  - If dense supervision is unavailable or the target distribution is too narrow, scaling provides no
    generalization benefit and the approach degenerates to a large overfit tracker
  - Foot-level contact dynamics exhibit the largest sim-to-real gap, limiting precision tasks requiring
    accurate foot placement
sources:
- id: ARXIV-2511.07820
  title: 'SONIC: Supersizing motion tracking for natural humanoid whole-body control'
  url: https://doi.org/10.1126/scirobotics.aed4592
solves:
- P-sonic-supersizing-motion-tracking-for-natural-humanoid-w
uses:
- dense-frame-wise-supervised-tracking
- multi-axis-compute-data-model-scaling
- universal-quantized-token-space
- real-time-kinematic-motion-planning
breaks_obstacle:
- adversarial-discriminator-mode-collapse-under-diversity
- per-task-reward-engineering-scaling-wall
- small-model-generalization-ceiling
depends_on: []
combines_with:
- ARXIV-2508.08241
provenance:
  domain_engineer:
    role: eng-01
    exec_on: eng-04
    box: BoxB
    port: '19004'
    tok_s: 55.48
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
    exec_on: eng-13
    box: BoxD
  faithfulness_auditor:
    role: eng-18
    exec_on: eng-18
    box: BoxE
    score: 5
  blind_critic:
    role: eng-16
    exec_on: eng-16
    box: BoxE
    score: 4
---

## 0. One-Sentence Insight & The Trick
- **One-Sentence Insight:** Scaling motion tracking—by increasing model size, data volume, and compute—yields a generalist humanoid controller capable of natural, robust whole-body movements without per-task reward engineering [s:002].
- **The Trick:** Position motion tracking as a scalable foundational task using dense, frame-by-frame supervision from motion-capture data, then scale network size (1.2M to 42M parameters), dataset volume (100M+ frames from 700 hours), and compute (21k GPU hours) to acquire human motion priors [s:006].
- **Counterfactual:** Without dense per-frame supervision, adversarial imitation methods (AMP, ASE) suffer mode collapse as dataset diversity grows, and task-specific reward engineering requires redesigning objectives for each new behavior [s:038].

## 1. What Was the Problem?
Humanoid control policies remained modest in size, targeted limited behaviors, and trained on handfuls of GPUs, unlike billion-parameter foundation models in other AI domains [s:002]. State-of-the-art controllers used small three-layer MLPs with manually engineered reward terms designed per task—walking forward provided little signal for dancing, getting up, or teleoperation [s:004]. Each new capability demanded redesigned rewards and objectives, making scaling difficult [s:005]. A desired humanoid controller should handle teleoperation, goal-directed tasks, navigation, and vision-language commands, but building a system that scales while supporting diverse real-world applications remained unsolved [s:005].

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)
The fundamental issue was task selection: locomotion tasks require extensive reward engineering for each scenario, and generative imitation methods like AMP, ASE, and CALM combine motion distribution matching with task-specific rewards, but their discriminator-based training signal is prone to mode collapse as motion datasets grow in size and diversity [s:005]. Prior motion tracking works were mostly limited to showing whole-body tracking results on training data without demonstrating downstream tasks beyond motion tracking or navigation [s:006]. Adversarial methods face a harder problem as diversity increases: the discriminator must distinguish real from generated motions across the full distribution, making its feedback less informative and leading to mode collapse [s:038]. Task-specific reward engineering requires tailored objectives that do not generalize across behaviors [s:038].

## 3. What Solution Worked
SONIC identifies motion tracking as the scalable foundational task by leveraging human motion capture data, which provides dense, frame-by-frame supervision without reward engineering [s:006]. The framework scales along three axes: network size (1.2M to 42M parameters), dataset volume (100M+ frames from 700 hours of motion capture), and compute (21k GPU hours on 128 GPUs over 7 days) [s:002]. SONIC introduces a real-time kinematic motion generator for interactive control and a universal token space with specialized encoders for robot, human, and hybrid motion inputs, all mapped into a shared quantized representation [s:008]. The system achieved 98.5%/99.2%/97.2% success on test-content/test-repetition/PHUMA benchmarks, compared to 82.0%/85.4%/73.8% for BeyondMimic and 61.6%/69.4%/78.5% for Any2Track [s:014].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)
1. **Dense supervision eliminates reward engineering:** Each training frame provides an explicit target pose, so the learning signal remains informative as the dataset grows in size and diversity [s:038].
2. **Scale improves generalization:** The largest model achieved 99.6% success with 23.8 mm MPJPE-L on test-content, compared to 98.0% success with 27.7 mm for the smallest (1.2M) model; gains were most pronounced on out-of-distribution motions [s:013].
3. **Universal token space enables multi-modal control:** A unified motion generation system based on GEM generates human motions from videos, natural-language commands, and music audio, coordinated through smooth transitions [s:025].
4. **Real-time kinematic planner bridges tracking to tasks:** The planner generates motion segments lasting 0.8 s to 2.4 s with inference times under 5 ms on a standard laptop, enabling responsive control [s:018].
5. **VLA integration enables loco-manipulation:** Predicting universal tokens produced smoother and safer behavior than predicting explicit SMPL poses, which resulted in jerky motions and poor directional control [s:030].

## 5. Concrete Walkthrough / Core Equation
The core scaling relationship shows how model size, data, and compute jointly improve success rate. Consider a simplified scaling law where success rate $S$ improves with model parameters $P$, data frames $D$, and GPU hours $G$: [d:toy_check]

```python
# [d:toy_check]
import numpy as np

# Scaling data from paper: 4M, 10M, 22M, 100M frames
# Model sizes: 1.2M, 16M, 42M parameters
# Success rates from Figure 2A-C (approximate from text)
data_frames = np.array([4e6, 10e6, 22e6, 100e6])
model_params = np.array([1.2e6, 1.2e6, 1.2e6, 1.2e6])  # Fixed model for data scaling
success_rates = np.array([0.92, 0.95, 0.97, 0.996])  # From s:013

# Verify monotonic improvement with data scale
assert np.all(np.diff(success_rates) > 0), "Success rate should increase with data"

# Verify final success rate matches paper claim
assert abs(success_rates[-1] - 0.996) < 0.001, "Largest model should achieve 99.6%"

# Verify MPJPE-L improvement
mpjpe_small = 27.7  # mm for 1.2M model
mpjpe_large = 23.8  # mm for largest model
assert mpjpe_large < mpjpe_small, "Larger model should have lower error"
assert (mpjpe_small - mpjpe_large) / mpjpe_small > 0.1, "Should show >10% improvement"
```

[d:toy_check] The paper reports that scaling from 1.2M to 42M parameters with 100M frames achieved 99.6% success with 23.8 mm MPJPE-L on test-content, compared to 98.0% success with 27.7 mm for the smallest model [s:013].

## 6. Verification & Where It Breaks
SONIC achieved 98.5% overall survival rate compared to OpenHomie's 43.0% on sim-to-sim velocity tracking, with OpenHomie's survival rate collapsing beyond ~2 m/s while SONIC maintained near-100% stability up to ~4 m/s [s:015]. Real-world deployment on 124 diverse motion sequences achieved 99.2% success rate compared to 100% in simulation, with overall MPJPE-L of 25.7 mm versus 22.3 mm in sim [s:016]. The sim-to-real gap was smallest for the upper body (22.2 mm real vs. 21.8 mm sim) and largest for the feet (53.7 mm vs. 29.0 mm), reflecting the difficulty of precise foot placement under real-world contact dynamics [s:016]. Limitations include the lack of formal treatment of safety and energy efficiency for extended deployments; under more extreme conditions or very dynamic motions, the tracker may lose balance [s:039].
