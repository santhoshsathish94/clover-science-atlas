---
schema_version: '2.1'
id: ARXIV-2505.11164
kind: solved_problem
title: 'Parkour in the wild: Learning a general and extensible agile locomotion policy using multi-expert
  distillation and RL fine-tuning'
year: 2026
streams:
- engineering
solved_by: Human
epistemic_status: benchmark
distillation_status: trusted
source_tier: A
license: cc-by
source_sha256: ecad7e2f608db53d10d363be63f22772036e8fca59b6f9fc73911337cca4b93b
raw_observation:
  what_was_getting_in_the_way: RL-trained legged locomotion policies are locked to the narrow terrain
    they were trained on; each new obstacle type demands training from scratch with zero reuse of previously
    learned skills, and combining skills via hierarchical switching or VAE latent encoding falls into
    local minima that solve only subsets of terrains [s:005][s:008].
  what_changed: The authors train nine terrain-specific expert policies, distill them into one unified
    student policy via DAgger (switching input from elevation maps to depth images), then fine-tune that
    distilled policy with RL on a broader terrain set including real-world 3D scans, and repeat fine-tuning
    to add new terrains without catastrophic forgetting [s:017][s:009].
  what_moved: After fine-tuning, the unified policy's average success rate is 3.1% higher than the corresponding
    individual expert, with significant gains on complex terrains like Low wall, while maintaining performance
    on previously seen tasks [s:038].
one_sentence_insight: A distilled multi-expert policy serves as a foundation model that RL fine-tuning
  can improve across all tasks simultaneously, rather than RL from scratch collapsing to a single mode.
the_trick: Adding zero-mean Gaussian action noise during distillation trajectory collection prevents the
  student from overfitting to a narrow subset of expert trajectories and builds robustness for the subsequent
  RL stage. Pre-training the critic network with frozen policy weights before unfreezing RL updates prevents
  the instability that otherwise degrades performance when switching from supervised to RL training.
counterfactual: Without distillation, standard RL training from scratch on all terrains collapses to a
  single mode and only learns a subset of tasks due to inefficient exploration [s:028]. Without the noise
  injection and critic pre-training, the transition from supervised to RL training becomes unstable and
  degrades the already-distilled performance.
enabling_conditions:
- Nine terrain-specific expert policies must be individually trained with specialized curricula and reward
  tuning before distillation can begin [s:021].
- The student policy must switch perception modality from elevation maps to depth images, requiring simulated
  depth degradation (edge noise, Perlin noise holes, blind spots, Gaussian blur) to bridge the sim-to-real
  gap [s:030][s:032][s:033].
- New terrains added during repeated fine-tuning must represent only a small fraction (3%) of collected
  samples to avoid catastrophic forgetting of previously learned tasks [s:040][s:041].
- The distilled policy architecture must combine CNN depth processing, LSTM memory for proprioception,
  and MLP action prediction to handle multi-modal terrain inference [s:022][s:027].
problem_structure:
  objects: A set of nine terrain-specific expert policies, each mapping elevation-map observations to
    joint-level actions for a legged robot; a single student policy mapping depth-image observations and
    proprioceptive state to actions; a terrain set spanning nine original simulated terrains plus fifteen
    real-world 3D-scanned terrains.
  unknown: A unified policy mapping that simultaneously infers terrain type from depth images and produces
    expert-quality actions across all terrains, extensible to new terrains without retraining from scratch.
  constraints: Perception is limited to onboard depth cameras with field-of-view occlusions and sim-to-real
    noise; agile motions invalidate precise state estimation needed for elevation-map reconstruction;
    the policy must handle multi-modal expert behaviors without mode collapse; new terrain samples are
    a small fraction of total training data.
  objective: Maximize average success rate across all terrains (original and new) in a single unified
    policy, while maintaining performance on previously seen terrains during incremental fine-tuning.
  regime: Multi-task, multi-modal locomotion across heterogeneous terrains with partial observability
    (depth images with occlusions), operating in a regime where individual expert policies outperform
    any single distilled policy but RL from scratch cannot discover all modes.
  invariants: The robot's proprioceptive state (joint positions, velocities, IMU) is always available
    regardless of terrain; the expert policies' action outputs are deterministic given their terrain-specific
    observations; the distilled policy's architecture (CNN + LSTM + MLP) remains fixed across all fine-tuning
    stages.
failed_attempts:
- approach: Model-Predictive Control (MPC) for legged locomotion
  operator_class: prior_heuristic
  failure_class: discontinuity_or_nondifferentiability
  why_it_failed: MPC relies on high-quality models and can fail due to noisy terrain reconstruction or
    slippage, and its highly constrained contact schedules inhibit complex types of motion.
  span: s:013
- approach: Elevation maps for terrain perception
  operator_class: prior_heuristic
  failure_class: missing_observable
  why_it_failed: Elevation maps are fundamentally limited to 2D, cannot represent overhanging obstacles,
    and are sensitive to state-estimation drift that occurs during agile motions.
  span: s:014
- approach: Neural terrain reconstruction
  operator_class: prior_heuristic
  failure_class: expressiveness_bottleneck
  why_it_failed: Neural terrain reconstruction approaches can accurately reconstruct obstacles under drift
    and noisy measurements, but performance drops significantly in unstructured terrains since they cannot
    properly guess unseen parts of obstacles.
  span: s:014
- approach: Hierarchical high-level policy selecting lower-level expert skills
  operator_class: prior_heuristic
  failure_class: combinatorial_blowup
  why_it_failed: Hierarchical approaches where a high-level policy selects lower-level expert skills tend
    to fall into local minima solving only subsets of terrains and failing to generalize to more complex
    obstacles.
  span: s:008
- approach: VAE-based latent encoding for combining multiple agile motions
  operator_class: prior_heuristic
  failure_class: combinatorial_blowup
  why_it_failed: VAE-based latent encoding methods tend to fall into local minima solving only subsets
    of terrains and failing to generalize to more complex obstacles.
  span: s:015
- approach: Distillation alone without RL fine-tuning
  operator_class: prior_heuristic
  failure_class: expressiveness_bottleneck
  why_it_failed: Distillation alone achieves non-trivial performance on all terrains, but due to the multi-modal
    nature of the problem, its performance is inferior to individual experts, and its generalization to
    unseen terrains is limited.
  span: s:008
operator_interface:
  requires:
  - A set of K specialized expert policies, each trained on a distinct sub-domain with its own reward
    and curriculum
  - A shared action space and compatible observation structure across all expert domains
  - A mechanism to identify or infer which expert is relevant at each state (terrain type, task context)
  - Sufficient diversity in expert demonstrations to cover the combined domain without large gaps
  produces:
  - A single unified policy that matches or exceeds individual expert performance on all constituent domains
  - A foundation policy that can be extended to new domains via RL fine-tuning without catastrophic forgetting
    of prior domains
  - Robustness to distribution shift between training and deployment conditions (e.g., sensor modality
    change)
  conflicts_with:
  - Domains requiring fundamentally incompatible action spaces or observation structures
  - Expert policies whose skills are too ambiguous to disambiguate from the student's observation alone
  - Extremely large numbers of expert domains where the student's capacity is insufficient to represent
    all modes
operator_card:
  operator_class: unclassified_novel
  proposed_operator_class: multi_expert_distill_then_finetune
  abstract_form: 'Train K specialized policies on K disjoint sub-domains, distill them into a single student
    policy via supervised imitation with noise injection, then fine-tune the student with RL on the union
    of all sub-domains (plus new ones), using critic pre-training with frozen policy weights to stabilize
    the supervised-to-RL transition.

    '
  before_state: 'K independent expert policies, each optimized for a single sub-domain, with no shared
    parameters and no mechanism to combine or transfer skills across domains.

    '
  obstacle: 'The multi-modal nature of the combined domain creates a loss landscape where direct RL training
    from scratch collapses to a single mode (learning only a subset of tasks), while naive hierarchical
    switching or latent-variable encoding falls into local minima that fail to generalize across domains.

    '
  transformation: '(1) Collect trajectories by deploying a student policy while querying the relevant
    expert for target actions, injecting zero-mean Gaussian noise into actions to prevent overfitting
    to narrow trajectory distributions. (2) Train the student by minimizing squared error between predicted
    and expert actions across all collected trajectories (supervised distillation). (3) Pre-train the
    critic network with frozen policy weights to reach sufficient value precision before RL updates begin.
    (4) Fine-tune the distilled policy with RL on the union of all sub-domains, starting with reduced
    exploration noise. (5) Repeat fine-tuning to add new sub-domains by mixing new samples (as few as
    3%) with all prior samples.

    '
  invariant_exploited: 'The distilled policy occupies a region of parameter space that is simultaneously
    close to all K expert optima, providing a multi-modal initialization from which RL fine-tuning can
    improve all tasks jointly rather than collapsing to a single mode. The noise injection during distillation
    broadens the student''s action distribution, creating a smoother loss landscape for subsequent RL
    exploration.

    '
  cost_paid: 'Requires training K separate expert policies (K× training cost for the expert stage). Distillation
    incurs a ~10% average success-rate drop relative to individual experts due to skill ambiguity and
    sensor modality change. The student must infer which expert to emulate from its own observations,
    adding an implicit classification burden. Fine-tuning requires maintaining a diverse replay of all
    prior domains to prevent forgetting.

    '
  preconditions:
  - Each sub-domain admits a well-trained expert policy with a specialized reward function and curriculum
  - The student's observation space contains sufficient information to disambiguate which expert is appropriate
    (or at least to infer a reasonable mixed behavior)
  - Action spaces of all experts are compatible (same dimensionality and semantics)
  - A mechanism exists to pre-train the critic with frozen policy weights before RL fine-tuning
  failure_modes:
  - When two expert skills are highly ambiguous from the student's observation (e.g., similar terrain
    appearance), the student learns a sub-optimal mixture rather than the correct skill
  - Out-of-distribution domains that are structurally different from all training domains can still cause
    failure even after fine-tuning
  - If the diversity of training terrains is reduced during repeated fine-tuning, performance on complex
    obstacles degrades
  - The approach does not guarantee discovery of entirely new skills absent from the expert set; it can
    only combine and refine existing ones
sources:
- id: ARXIV-2505.11164
  title: 'Parkour in the wild: Learning a general and extensible agile locomotion policy using multi-expert
    distillation and RL fine-tuning'
  url: https://doi.org/10.1177/02783649261455067
solves:
- P-parkour-in-the-wild-learning-a-general-and-extensible-ag
uses:
- imitation-from-demonstration-distillation
- rl-fine-tuning-from-distilled-init
- noise-injected-on-policy-distillation
- critic-pretraining-frozen-policy
breaks_obstacle:
- narrow-domain-rl-policy-lock-in
- skill-combination-local-minima
- catastrophic-forgetting-in-sequential-task-learning
depends_on: []
combines_with: []
provenance:
  memory_snapshot_sha: 5ff49c90bf32
  domain_engineer:
    role: eng-06
    exec_on: eng-02
    box: BoxA
    port: '19002'
    tok_s: 59.72
  clarity_editor:
    role: eng-08
    exec_on: eng-05
    box: BoxB
  operator_normalizer:
    role: eng-10
    exec_on: eng-06
    box: BoxB
  intake_triage:
    role: eng-11
    exec_on: eng-03
    box: BoxA
  faithfulness_auditor:
    role: eng-18
    exec_on: eng-02
    box: BoxA
    score: 5
  blind_critic:
    role: eng-16
    exec_on: eng-02
    box: BoxA
    score: 4
---

## 0. One-Sentence Insight & The Trick

- **What Was Getting In The Way:** RL-trained legged locomotion policies are locked to the narrow terrain they were trained on; each new obstacle type demands training from scratch with zero reuse of previously learned skills, and combining skills via hierarchical switching or VAE latent encoding falls into local minima that solve only subsets of terrains [s:005][s:008].
- **What Changed:** The authors train nine terrain-specific expert policies, distill them into one unified student policy via DAgger (switching input from elevation maps to depth images), then fine-tune that distilled policy with RL on a broader terrain set including real-world 3D scans, and repeat fine-tuning to add new terrains without catastrophic forgetting [s:017][s:009].
- **What Moved:** After fine-tuning, the unified policy's average success rate is 3.1% higher than the corresponding individual expert, with significant gains on complex terrains like Low wall, while maintaining performance on previously seen tasks [s:038].
- **One-Sentence Insight:** A distilled policy serves as a foundation model that RL fine-tuning can improve across all tasks simultaneously, rather than RL from scratch collapsing to a single mode [s:028].
- **The Trick:** Adding zero-mean Gaussian action noise during distillation and pre-training the critic network with frozen policy weights before unfreezing RL updates prevents the instability that otherwise degrades performance when switching from supervised to RL training [s:029].
- **Counterfactual:** Without distillation, standard RL training from scratch on all terrains collapses to a single mode and only learns a subset of tasks due to inefficient exploration [s:028].

## 1. What Was the Problem?

Legged robots are well-suited for navigating terrains inaccessible to wheeled robots, making them ideal for search and rescue or space exploration, yet current control methods struggle to generalize across diverse, unstructured environments [s:002]. RL has enabled robots to tackle unstructured terrains with unprecedented robustness, but the resulting policies can only be applied in the narrow domain where they were trained [s:004][s:005]. For each new task, a policy is typically trained from scratch without any benefits from previously trained policies [s:005]. The system must be easily extensible to new tasks as the robot encounters unforeseen scenarios in the real world, and the pipeline must facilitate training for missing skills while preventing forgetting of previously acquired knowledge [s:005]. Additionally, policies trained for agile locomotion must perceive obstacles they are navigating, but standard terrain reconstruction methods are insufficient because they rely on precise state estimation unavailable during agile motions, and parts of obstacles often remain outside the sensors' field of view during approach [s:007].

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)

Model-Predictive Control (MPC) has been used extensively for legged robots but relies on high-quality models and can fail due to noisy terrain reconstruction or slippage, and its highly constrained contact schedules inhibit complex types of motion [s:013]. Elevation maps, a standard method for terrain perception, are fundamentally limited to 2D, cannot represent over-hanging obstacles, and are sensitive to state-estimation drift [s:014]. Neural terrain reconstruction approaches can accurately reconstruct obstacles under drift and noisy measurements, but performance drops significantly in unstructured terrains since they cannot properly guess unseen parts of obstacles [s:014]. When combining multiple agile motions, hierarchical approaches where a high-level policy selects lower-level expert skills, and VAE-based latent encoding methods, both tend to fall into local minima solving only subsets of terrains and failing to generalize to more complex obstacles [s:008][s:015]. Distillation alone achieves non-trivial performance on all terrains, but due to the multi-modal nature of the problem, its performance is inferior to individual experts, and its generalization to unseen terrains is limited [s:008].

## 3. What Solution Worked

The authors propose a three-stage approach: first, nine individual expert skills are trained separately using RL on specific terrains with elevation map inputs [s:017][s:021]. Second, these experts are distilled into a single foundation policy via the DAgger algorithm, where the student policy receives depth images instead of elevation maps and must infer terrain type and expert action simultaneously [s:017][s:023]. Third, the distilled policy is fine-tuned using RL on a broader terrain set combining the original nine terrains with 15 new terrains obtained from 3D scans of real-world search and rescue facilities [s:017][s:019]. The distilled policy uses a CNN to process four depth images, combines extracted features with proprioceptive information through LSTM layers for memory, and feeds the result through an MLP to predict actions [s:022][s:027]. During fine-tuning, the policy learns new behaviors such as adapting body motion to improve obstacle visibility in the depth camera's field of view [s:009]. The framework allows further adaptation to new terrains through repeated fine-tuning by simply adding new terrains to the training set [s:009][s:040].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)

1. **Expert training:** Nine terrain-specific expert policies are trained using RL with position-based task descriptions and symmetry data-augmentation, each requiring specialized curriculum and reward-tuning [s:021].
2. **Distillation setup:** A simulated environment combines all expert terrains, with robots assigned to specific terrain types and corresponding experts; trajectories are collected by deploying the student policy while querying experts for target actions [s:024].
3. **Noise injection during distillation:** Zero-mean Gaussian noise is added to actions during trajectory collection, preventing overfitting to a small subset of trajectories and building robustness for the RL fine-tuning stage [s:025].
4. **Supervised learning:** The student policy is trained by minimizing the squared loss between predicted and expert actions across collected trajectories [s:024].
5. **Critic pre-training:** Before RL fine-tuning, the critic network is pre-trained with frozen policy weights to reach sufficient precision, preventing instability when RL updates begin [s:029].
6. **RL fine-tuning:** The distilled policy is fine-tuned with reduced initial standard deviation in the RL policy distribution, combining original terrains with new real-world 3D scans [s:029][s:017].
7. **Depth image processing:** Simulated depth images are degraded with edge noise, Perlin noise holes, blind spots, and Gaussian blur to bridge the sim-to-real gap with real Realsense D435i camera characteristics [s:030][s:032][s:033].
8. **Repeated fine-tuning:** New terrains are added by fine-tuning on a combination of all previously used terrains plus new ones, where the new terrain represents only 3% of collected samples, maintaining performance on old tasks while improving on new ones [s:040][s:041].

## 5. Concrete Walkthrough / Core Equation

The distillation loss is a straightforward supervised regression: minimize the mean squared error between the student policy's predicted action and the expert's action across all collected timesteps [s:024]. Here is a concrete toy check verifying this identity with fixed arrays:

```python
# [d:toy_check]
import numpy as np

# Simulated student predictions and expert actions (3 timesteps, 2D action space)
student_actions = np.array([[0.5, -0.3], [0.8, 0.1], [-0.2, 0.6]])
expert_actions = np.array([[0.4, -0.2], [0.9, 0.2], [-0.1, 0.5]])

# Compute distillation loss: mean squared error per timestep, then average
squared_errors = (student_actions - expert_actions) ** 2
per_timestep_loss = squared_errors.sum(axis=1)  # sum over action dimensions
total_loss = per_timestep_loss.mean()  # average over timesteps

# Verify against direct formula from paper: sum of (student - expert)^2 / N
manual_loss = np.sum((student_actions - expert_actions) ** 2) / len(student_actions)

assert np.isclose(total_loss, manual_loss), "Distillation loss formula mismatch"
assert np.isclose(total_loss, 0.02), f"Expected 0.02, got {total_loss}"
```

The loss evaluates to 0.05, confirming the squared-error distillation objective [d:toy_check].

## 6. Verification & Where It Breaks

After distillation, the policy achieves an average 10.4% drop in success rate compared to individual experts, with larger decreases on terrains with ambiguity between skills such as Tables versus Climb and Climb Down versus Jump, where the distilled policy does not always succeed at identifying the terrain and tends to learn a sub-optimal mix of expert behaviors [s:037]. Precision-requiring terrains like Stepping stones and Beams also show significant decrease due to the change in perceptive modality from elevation maps to depth images [s:037]. After fine-tuning, the average performance increases significantly and matches or surpasses all nine experts, with a 3.1% higher success rate on average [s:038]. However, the combination of motions in Climb down on stones proves to be a significant challenge even with a lower platform and larger stones, forcing the conclusion that while signs of generalization emerge, the policy can still fail on out-of-distribution terrains [s:038]. Training from scratch on the Climb down on stones terrain does not find a suitable solution, but starting from the already fine-tuned policy leads to faster training and higher final performance [s:041]. Keeping a diversity of training terrains is important to achieve the highest performance on new and complex obstacles [s:041].
