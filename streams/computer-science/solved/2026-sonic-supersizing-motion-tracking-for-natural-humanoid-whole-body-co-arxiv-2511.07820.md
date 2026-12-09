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
one_sentence_insight: Scaling motion tracking with dense frame-by-frame supervision
  from massive motion-capture data yields a generalist humanoid controller without
  per-task reward engineering.
the_trick: Position physics-based motion tracking as the foundational scalable task,
  where every training frame provides an explicit target pose that keeps the learning
  signal informative regardless of dataset diversity. Scale three axes simultaneously—network
  parameters (1.2M to 42M), data volume (100M+ frames from 700 hours of mocap), and
  compute (21k GPU hours)—while introducing a universal quantized token space that
  unifies robot, human, and hybrid motion inputs for downstream tasks like teleoperation
  and VLA integration.
counterfactual: Without dense per-frame supervisory signals, adversarial imitation
  methods (AMP, ASE) suffer mode collapse as motion dataset diversity grows because
  the discriminator's feedback becomes less informative across a wider distribution.
  Task-specific reward engineering requires redesigning objectives for each new behavior,
  making scaling to a generalist controller infeasible.
enabling_conditions:
- Large-scale diverse motion-capture datasets (100M+ frames, 700 hours) providing
  dense frame-by-frame supervision without reward engineering
- Universal quantized token space with specialized encoders mapping robot, human,
  and hybrid motion inputs into a shared representation
- Real-time kinematic motion generator (inference under 5 ms on laptop, ~12 ms on
  Jetson Orin) enabling interactive replanning every 100 ms
- Multi-GPU distributed training infrastructure (128 GPUs over 7 days) enabling compute
  scaling with improved optimization stability at larger batch sizes
problem_structure:
  objects: Human motion-capture trajectories (joint angle sequences over time), humanoid
    robot kinematic state (joint positions, velocities, torques), motion clip segments
    (0.8–2.4 s), and quantized motion tokens in a shared universal representation
    space.
  unknown: A policy mapping observed motion targets and proprioceptive state to robot
    joint commands that reproduce diverse whole-body human motions in simulation and
    on real hardware.
  constraints: Physics-based simulation with contact dynamics; real-time inference
    latency bounds (under 5 ms); sim-to-real transfer gap especially at foot contact
    points; motion diversity spanning locomotion, manipulation, and non-periodic behaviors.
  objective: Minimize mean per-joint position error (MPJPE-L) between tracked and
    target motions while maximizing success rate (fraction of trials completing without
    failure) across in-distribution and out-of-distribution motion clips.
  regime: Large-data regime with 100M+ training frames; model scaling from 1.2M to
    42M parameters; compute scaling from 2k to 21k GPU hours; evaluation spans test-content
    (OOD), test-repetition, and cross-embodiment (PHUMA) distributions.
  invariants: Each training frame's target pose provides a fixed, unambiguous supervisory
    signal independent of dataset diversity; the kinematic structure of the humanoid
    (joint topology, link lengths) remains constant across all motion types.
failed_attempts:
- approach: Adversarial imitation methods (AMP, ASE, CALM) combining motion distribution
    matching with task-specific rewards via discriminator training
  operator_class: prior_heuristic
  failure_class: asymptotic_or_regime_breakdown
  why_it_failed: The discriminator-based training signal becomes prone to mode collapse
    as motion dataset size and diversity grow, because distinguishing real from generated
    motions across a wider distribution makes the discriminator's feedback progressively
    less informative.
  span: s:038
- approach: Task-specific reward engineering for locomotion controllers (e.g., OpenHomie)
  operator_class: prior_heuristic
  failure_class: expressiveness_bottleneck
  why_it_failed: Each new behavior demands a tailored reward objective that does not
    generalize, making it impossible to scale to a versatile controller covering teleoperation,
    goal-directed tasks, navigation, and vision-language commands.
  span: s:005
- approach: Prior motion tracking works limited to demonstrating whole-body tracking
    on training data
  operator_class: prior_heuristic
  failure_class: asymptotic_or_regime_breakdown
  why_it_failed: Prior approaches had not demonstrated many downstream tasks beyond
    motion tracking or navigation, and remained small neural networks (three-layer
    MLPs) trained on a few GPUs for single tasks without scaling model capacity or
    data volume.
  span: s:006
operator_interface:
  requires:
  - A large corpus of diverse reference trajectories with dense per-frame target supervision
    (no sparse or reward-only signal)
  - A shared quantized latent representation that maps heterogeneous input modalities
    (e.g., video, language, audio, explicit pose) into a unified token space
  - A real-time kinematic planner capable of generating short-horizon reference segments
    (sub-second to few-second windows) at inference speed compatible with the control
    loop
  produces:
  - A single generalist policy that tracks arbitrary reference trajectories across
    the full training distribution and generalizes to out-of-distribution targets,
    without per-task objective redesign
  - A universal token interface enabling downstream high-level planners (e.g., vision-language-action
    models) to command the policy through a shared discrete representation
  conflicts_with:
  - Tasks requiring formal safety guarantees or energy-optimality certificates not
    encoded in the reference trajectory distribution
  - Regimes where reference trajectories demand contact dynamics outside the training
    distribution's coverage (e.g., extreme dynamic motions causing loss of balance)
operator_card:
  operator_class: problem_reduction_or_unified_interface
  abstract_form: 'Reformulate a family of heterogeneous control tasks into a single
    dense-supervision tracking problem over a shared quantized token space, enabling
    simultaneous scaling of model capacity, data volume, and compute without per-task
    objective redesign.

    '
  before_state: 'A set of distinct control tasks, each requiring a bespoke objective
    function (reward) tailored to its specific behavior; no shared supervisory signal
    exists across tasks; policies are small, task-specific, and do not generalize.

    '
  obstacle: 'Adversarial (discriminator-based) imitation methods suffer mode collapse
    as task diversity grows because the discriminator''s feedback becomes uninformative
    over a widening distribution; task-specific reward engineering does not scale
    because each new behavior demands a new objective.

    '
  transformation: '(1) Identify a single foundational task—frame-by-frame trajectory
    tracking—that admits dense, per-frame supervision from a large diverse corpus,
    eliminating the need for adversarial discrimination or hand-crafted rewards. (2)
    Map heterogeneous input modalities (video, language, audio, explicit pose) into
    a shared quantized token space via specialized encoders, creating a universal
    interface. (3) Scale network parameters, training data volume, and compute jointly
    under this unified objective, exploiting the fact that the per-frame supervisory
    signal remains informative regardless of dataset diversity.

    '
  invariant_exploited: 'The per-frame target pose provides a dense, non-adversarial
    supervisory signal whose informativeness is invariant to dataset diversity—unlike
    a discriminator whose gradient signal degrades as the real-vs-generated boundary
    becomes harder to learn over a wider distribution.

    '
  cost_paid: 'Large-scale compute (21k GPU-hours on 128 GPUs over 7 days); large motion-capture
    dataset (700+ hours, 100M+ frames); quantization of the universal token space
    introduces a discretization floor on tracking precision; the approach requires
    a rich reference trajectory corpus and cannot generate behaviors absent from the
    training distribution.

    '
  preconditions:
  - A diverse corpus of reference trajectories with dense per-frame ground-truth targets
    is available
  - A shared quantized latent space can be constructed to unify heterogeneous input
    modalities
  - A real-time kinematic planner can produce short-horizon reference segments fast
    enough for closed-loop control
  failure_modes:
  - Under extreme or highly dynamic motions outside the training distribution's coverage,
    the tracker may lose stability (e.g., balance failure)
  - No formal safety or energy-efficiency guarantees are provided; the policy inherits
    only the behavioral coverage of its training corpus
  - Downstream high-level planners (e.g., VLA models) may achieve variable success
    rates on tasks requiring precise fine-motor coordination, as demonstrated by task-level
    success rates ranging from 60% to 95%
sources:
- id: ARXIV-2511.07820
  title: 'SONIC: Supersizing motion tracking for natural humanoid whole-body control'
  url: https://doi.org/10.1126/scirobotics.aed4592
solves:
- P-sonic-supersizing-motion-tracking-for-natural-humanoid-w
uses:
- dense-frame-wise-supervised-tracking
- universal-quantized-token-space
- real-time-kinematic-planner
breaks_obstacle:
- adversarial-discriminator-mode-collapse-under-diversity
- per-task-reward-engineering-scaling-wall
depends_on:
- id: ARXIV-2508.08241
  span: s:001
- id: W2154010459
  span: s:026
- id: ARXIV-1107.3059
  span: s:012
- id: ARXIV-1009.4102
  span: s:026
- id: ARXIV-0912.3599
  span: s:012
- id: W4239510810
  span: s:026
combines_with: []
provenance:
  memory_snapshot_sha: 53cade8a7b10
  domain_engineer:
    role: eng-01
    exec_on: eng-04
    box: BoxB
    port: '19004'
    tok_s: 62.66
  clarity_editor:
    role: eng-08
    exec_on: eng-04
    box: BoxB
  operator_normalizer:
    role: eng-10
    exec_on: eng-00
    box: BoxA
  intake_triage:
    role: eng-11
    exec_on: eng-15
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
    score: 5
---

## 0. One-Sentence Insight & The Trick
- **One-Sentence Insight:** Scaling model capacity, data, and compute for physics-based motion tracking yields a generalist humanoid controller capable of natural, robust whole-body movements without per-task reward engineering [s:002].
- **The Trick:** Position motion tracking as a scalable task leveraging dense supervision from diverse motion-capture data (100M+ frames, 700 hours) to acquire human motion priors, scaling network size from 1.2M to 42M parameters and compute to 21k GPU hours [s:002][s:006].
- **Counterfactual:** Without motion tracking's dense per-frame supervisory signal, adversarial imitation methods (AMP, ASE) suffer mode collapse as dataset diversity increases, and task-specific reward engineering requires redesigning objectives for each new behavior [s:038][s:005].

## 1. What Was the Problem?
Humanoid control had not achieved the scaling gains seen in foundation models like GPT (trained on 25,000+ GPUs) or video/image generation models (thousands of GPUs, billions of images) [s:004]. State-of-the-art humanoid control policies remained small neural networks (three-layer MLPs) trained on a few GPUs for single tasks [s:004]. The fundamental bottleneck was task selection: locomotion tasks require extensive reward engineering for each scenario, and walking forward provides little signal for dancing, getting up from the ground, or teleoperation [s:005]. Each new capability demanded redesigned rewards and objectives, making scaling up difficult [s:005]. A desired humanoid controller should handle teleoperation, goal-directed tasks, navigation, and vision-language commands, but building a system that scales while remaining versatile had not been achieved [s:005].

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)
Generative imitation methods like AMP, ASE, and CALM provide a unified objective by combining motion distribution matching with task-specific rewards, but their discriminator-based training signal is prone to mode collapse as motion dataset size and diversity grow [s:005]. The discriminator must distinguish real from generated motions across the full distribution; as diversity increases, the discriminator's task becomes harder and its feedback less informative, leading to mode collapse [s:038]. Task-specific reward engineering (for example, locomotion controllers like OpenHomie) requires a tailored objective for each behavior that does not generalize [s:038]. Prior motion tracking works were mostly limited to showing whole-body motion tracking results on training data and had not demonstrated many downstream tasks beyond motion tracking or navigation [s:006].

## 3. What Solution Worked
SONIC identifies motion tracking as the scalable foundational task for humanoid control, leveraging human motion capture data that provides dense, frame-by-frame supervision without reward engineering [s:006]. The framework scales along three axes: network size (1.2M to 42M parameters), dataset volume (100M+ frames from 700 hours of motion capture), and compute (21k GPU hours) [s:002]. SONIC introduces a real-time kinematic motion generator for interactive control and a universal token space with specialized encoders for robot, human, and hybrid motion inputs, all mapped into a shared quantized representation [s:008]. The system was trained on 100 million frames of motion over 21k GPU hours (128 GPUs over 7 days) using the Unitree G1 humanoid [s:010].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)
1. **Motion tracking as scalable task:** Each training frame provides an explicit target pose, so the learning signal remains informative as the dataset grows in size and diversity, unlike adversarial methods where discriminator feedback becomes less informative [s:038].
2. **Data scaling:** Training on 4M, 10M, 22M, and 100M frames (corresponding to 20k, 50k, 110k, and 317k motion clips) showed consistent improvements on both test-content (out-of-distribution) and test-repetition, with the largest model achieving 99.6% success with 23.8 mm MPJPE-L on test-content [s:013].
3. **Model scaling:** Scaling from 1.2M to 16M to 42M parameters improved performance, with gains most pronounced on OOD motions, confirming that scale improves generalization [s:013].
4. **Compute scaling:** Training on 2, 4, and 16 nodes (16, 32, and 128 GPUs) to 50k iterations yielded approximately 2k, 9k, and 21k GPU hours; more GPUs yielded better asymptotic performance at the same iteration count as larger batch sizes improved optimization stability [s:013].
5. **Universal token space:** A unified motion generation system based on GEM generates human motions from videos, natural-language commands, and music audio, with the tracking policy imitating these motions through a shared quantized representation [s:025][s:008].
6. **Real-time kinematic planner:** The planner generates motion segments lasting between 0.8 s and 2.4 s, with inference times under 5 ms on a standard laptop and ~12 ms on a Jetson Orin GPU, enabling replanning as frequently as every 100 ms [s:018].
7. **VLA integration:** Connecting a GR00T N1.5 VLA model to the universal token interface enabled autonomous whole-body control on five loco-manipulation tasks, with predicting universal tokens producing smoother and safer behavior than predicting explicit SMPL poses [s:030][s:034].

## 5. Concrete Walkthrough / Core Equation
Let's verify the scaling relationship between model size and success rate on test-content data. The paper reports that the smallest model (1.2M parameters) achieved 98.0% success with 27.7 mm MPJPE-L, while the largest model (42M parameters) achieved 99.6% success with 23.8 mm MPJPE-L [s:013]. We can verify the improvement ratio in MPJPE-L:

```python
# [d:toy_check]
import numpy as np

# Model sizes and corresponding metrics from paper
model_sizes = np.array([1.2, 42.0])  # in millions
success_rates = np.array([98.0, 99.6])  # percentages
mpjpe_values = np.array([27.7, 23.8])  # in mm

# Calculate improvement ratio for MPJPE-L
mpjpe_improvement_ratio = mpjpe_values[0] / mpjpe_values[1]
success_improvement = success_rates[1] - success_rates[0]

# Verify the MPJPE-L reduction is approximately 14% (27.7 -> 23.8)
assert abs(mpjpe_improvement_ratio - 1.164) < 0.01, f"MPJPE ratio should be ~1.164, got {mpjpe_improvement_ratio}"

# Verify success rate improvement is 1.6 percentage points
assert abs(success_improvement - 1.6) < 0.01, f"Success improvement should be 1.6%, got {success_improvement}"

# Verify model size scaling factor
model_scaling_factor = model_sizes[1] / model_sizes[0]
assert abs(model_scaling_factor - 35.0) < 0.1, f"Model scaling should be 35x, got {model_scaling_factor}"

print(f"MPJPE-L improvement: {mpjpe_values[0]}mm -> {mpjpe_values[1]}mm ({(1 - mpjpe_values[1]/mpjpe_values[0])*100:.1f}% reduction)")
print(f"Success rate improvement: {success_rates[0]}% -> {success_rates[1]}% (+{success_improvement}%)")
print(f"Model size scaling: {model_sizes[0]}M -> {model_sizes[1]}M ({model_scaling_factor:.1f}x)")
```

[d:toy_check]

## 6. Verification & Where It Breaks
SONIC achieved 98.5%/99.2%/97.2% success on test-content/test-repetition/PHUMA, compared to 82.0%/85.4%/73.8% for BeyondMimic and 61.6%/69.4%/78.5% for Any2Track [s:014]. On tracking accuracy, SONIC achieved 23.7 mm MPJPE-L, a 42% reduction over BeyondMimic (40.9 mm) [s:014]. Real-world deployment on 124 diverse motion sequences achieved 99.2% success rate compared to 100% in simulation, with an overall MPJPE-L of 25.7 mm (vs. 22.3 mm in sim) [s:016]. The sim-to-real gap was smallest for the upper body (22.2 mm real vs. 21.8 mm sim) and largest for the feet (53.7 mm vs. 29.0 mm), reflecting the difficulty of precise foot placement under real-world contact dynamics [s:016]. Limitations include the lack of formal treatment of safety and energy efficiency for extended deployments; under more extreme conditions or very dynamic motions, the tracker may lose balance [s:039]. The VLA experiments demonstrated tasks requiring coordinated hand grasping and precise foot placement, but success rates varied from 60% (soda can to trash can) to 95% (scrub pickup) across five tasks [s:032][s:033][s:034].
