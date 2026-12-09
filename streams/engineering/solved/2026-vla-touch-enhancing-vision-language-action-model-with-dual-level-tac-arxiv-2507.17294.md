---
schema_version: '2.1'
id: ARXIV-2507.17294
kind: solved_problem
title: 'VLA-Touch: Enhancing Vision-Language-Action Model With Dual-Level Tactile
  Feedback'
year: 2026
streams:
- engineering
solved_by: Human
epistemic_status: benchmark
distillation_status: trusted
source_tier: A
license: OA-Verified
source_sha256: 0bdc82baed081f5b5e29a035b76e2a744c5cdcdb8a16b9c40a40a76f206399d4
one_sentence_insight: Dual-level tactile feedback—linguistic descriptions for planning
  and continuous force signals for control—enables VLA models to succeed at contact-rich
  manipulation without fine-tuning the base model.
the_trick: A pretrained tactile-language model (Octopi) converts raw GelSight sensor
  frames into semantic text descriptions (e.g., "hard," "rough") that a VLM task planner
  can consume, while a separate interpolant-based diffusion controller (BRIDGeR) refines
  VLA-generated action chunks using aggregated tactile force vectors from a marker
  array. These two independent tactile pathways—one linguistic, one continuous—complement
  each other without requiring any modification to the base VLA model's weights.
counterfactual: Without tactile feedback at either level, GPT-4o produces consistently
  non-committal responses for contact properties, and the base RDT policy generates
  imprecise trajectories causing premature releases and failed grasps, reducing task
  success rates by up to 58%.
enabling_conditions:
- A pretrained tactile-language model (Octopi) exists that can map GelSight sensor
  frames to semantic text descriptions without task-specific fine-tuning.
- The base VLA model (RDT) produces action chunks of sufficient quality that a lightweight
  interpolant controller can refine them, rather than needing to generate actions
  from scratch.
- GelSight Mini sensors with embedded marker arrays provide both surface geometry
  images and per-marker force vectors from a single contact event.
- The VLM planner (GPT-4o) can consume structured linguistic descriptions and produce
  updated manipulation instructions in a cyclical plan-act-reflect loop.
problem_structure:
  objects: A sequence of manipulation tasks defined by language instructions, visual
    observations (RGB frames), proprioceptive states (joint angles/velocities), and
    tactile observations (GelSight sensor frames and per-marker force vectors). Action
    chunks are sequences of end-effector commands of length T_i.
  unknown: The correct sequence of manipulation actions (grasp trajectories, placement
    targets, wiping paths, peeling motions) conditioned on object properties (hardness,
    roughness, fill level) that are only observable through tactile contact.
  constraints: The base VLA model has no native mechanism to process tactile inputs
    and cannot be fine-tuned. Tactile information must be injected through external
    modules. The interpolant controller operates at 8 Hz, limiting high-frequency
    tactile integration. The gripper control setup differs from Octopi's pretraining
    dataset, creating contact measurement discrepancies.
  objective: Maximize task success rate across contact-rich manipulation tasks (cup
    placement, wiping, peeling) by integrating tactile feedback at both planning and
    control levels without modifying the base VLA model.
  regime: Contact-rich manipulation with compliant or ambiguous object properties
    where visual-only perception is insufficient; evaluated within-task across object
    positioning and target location variations, not cross-task generalization.
  invariants: The base VLA model weights remain frozen throughout. The aggregated
    force representation m_t = (X, Y, M) is invariant to individual marker noise due
    to summation. The dual-level architecture ensures that removing either tactile
    pathway degrades performance, confirming both are necessary.
failed_attempts:
- approach: Task-specific tactile-augmented policies (augmented 3D tactile point observations,
    tactile-informed dynamics models, slow-fast architectures)
  operator_class: prior_heuristic
  failure_class: expressiveness_bottleneck
  why_it_failed: These approaches primarily addressed control-level improvements for
    specific tasks rather than providing a general framework, leaving the planning-level
    integration of tactile information unaddressed.
  span: s:012
- approach: Feeding raw tactile images directly to a VLM planner (GPT-4o)
  operator_class: prior_heuristic
  failure_class: missing_observable
  why_it_failed: GPT-4o given raw tactile images achieved only 50% success on force
    prediction and 60% on hardness inference, demonstrating that raw sensor frames
    lack the structured abstraction a VLM needs to reason about contact properties.
  span: s:029
- approach: Tactile feedback for language-conditioned policy excluding visual perception
  operator_class: prior_heuristic
  failure_class: missing_observable
  why_it_failed: One prior work incorporated tactile feedback for language-conditioned
    policy but excluded visual perception entirely, making it unable to handle the
    full manipulation pipeline requiring both visual scene understanding and tactile
    contact reasoning.
  span: s:011
- approach: Base VLA model (RDT) without any tactile augmentation
  operator_class: prior_heuristic
  failure_class: missing_observable
  why_it_failed: The base RDT policy relies solely on visual and proprioceptive feedback,
    generating imprecise trajectories that cause premature releases and failed grasps
    in contact-rich tasks, with tactile ablation showing up to 58% success rate reduction.
  span: s:035
operator_interface:
  requires:
  - A base action-generation policy producing coarse action chunks (no tactile conditioning
    required)
  - A secondary sensor stream yielding raw per-element contact measurements (e.g.,
    per-marker force vectors)
  - A pretrained cross-modal translator (sensor-to-language or sensor-to-compact-vector)
    available at inference time
  - Paired demonstrations (coarse policy outputs + expert trajectories) for supervised
    refinement-controller training
  produces:
  - Refined action trajectories conditioned on both visual state and aggregated tactile
    signal
  - Updated high-level task instructions incorporating semantic descriptions of contact
    properties
  - Compact force representation (summed vector + magnitude) suitable for low-frequency
    conditioning
  conflicts_with:
  - Systems where the base policy cannot be frozen or bypassed (dual-level architecture
    assumes base policy is opaque)
  - Tasks requiring high-frequency (>25 Hz) tactile-reactive control when the refinement
    controller operates at lower frequency
  - Domains where the sensor-to-language translator's pretraining distribution diverges
    from the deployment contact regime
operator_card:
  operator_class: divide_and_conquer_or_multiscale
  abstract_form: 'A single sensor modality is decomposed into two independent processing
    pathways operating at different abstraction levels—a discrete semantic channel
    for high-level planning and a continuous low-dimensional signal channel for low-level
    control refinement—each tailored to the representational strengths of its target
    consumer, without modifying the base policy.

    '
  before_state: 'A base policy generates action trajectories from visual and proprioceptive
    inputs only; a secondary sensor stream exists but has no integration pathway into
    either the planning or control hierarchy.

    '
  obstacle: 'The base policy''s representation space does not natively accommodate
    the secondary sensor modality, and directly injecting raw sensor data into either
    the planner or the controller degrades performance (raw sensor images to a language
    planner yield ~50% accuracy; unaggregated per-element signals are too noisy for
    the controller).

    '
  transformation: '(1) Route the secondary sensor stream through a pretrained cross-modal
    translator to produce discrete semantic labels consumed by the high-level planner,
    replacing raw signals with a compressed linguistic abstraction. (2) Independently
    aggregate per-element sensor readings into a single compact vector (summed force
    + magnitude) and feed it as conditioning input to a refinement controller that
    interpolates from the base policy''s action distribution toward expert-like actions,
    trained via supervised learning on paired coarse/expert trajectories.

    '
  invariant_exploited: 'The two abstraction levels exploit complementary information
    channels: the semantic channel captures categorical properties (hardness, roughness)
    invariant to exact force magnitudes, while the continuous channel captures graded
    force information invariant to semantic labels. Aggregation of per-element signals
    exploits the additive decomposition of contact forces, reducing a high-dimensional
    noisy signal to a low-dimensional robust summary without losing task-relevant
    information.

    '
  cost_paid: 'Requires two auxiliary models (cross-modal translator + refinement controller)
    trained on separate data; the refinement controller operates at reduced frequency
    (8 Hz) and cannot exploit high-frequency sensor dynamics (≥25 Hz); the semantic
    translator''s accuracy degrades when the deployment contact regime diverges from
    its pretraining distribution; generalization is limited to within-task variation
    rather than cross-task transfer.

    '
  preconditions:
  - A secondary sensor stream with per-element spatial resolution (enabling aggregation)
  - A pretrained cross-modal translator mapping sensor observations to a representation
    the high-level planner can consume
  - A frozen or opaque base policy whose outputs can be treated as a source distribution
    for refinement
  - Paired expert demonstrations for supervised training of the refinement controller
  failure_modes:
  - If the cross-modal translator's pretraining distribution diverges significantly
    from the deployment sensor regime, semantic labels become unreliable and planning-level
    feedback degrades
  - If the base policy's action chunks are too coarse or too long, the refinement
    controller cannot correct mid-chunk errors, limiting improvement
  - If the task requires high-frequency reactive control (≥25 Hz), the refinement
    controller's lower operating frequency becomes a bottleneck
  - If per-element sensor aggregation loses spatial structure critical to the task
    (e.g., torque-sensitive manipulation requiring moment arms), the compact force
    summary is insufficient
sources:
- id: ARXIV-2507.17294
  title: 'VLA-Touch: Enhancing Vision-Language-Action Model With Dual-Level Tactile
    Feedback'
  url: https://doi.org/10.1109/lra.2026.3692345
solves:
- P-vla-touch-enhancing-vision-language-action-model-with-du
uses: []
breaks_obstacle:
- modality_gap_in_foundation_model
- raw_signal_overload_at_planning_level
depends_on: []
combines_with:
- ARXIV-2503.08548
provenance:
  memory_snapshot_sha: 7fe25dc47677
  domain_engineer:
    role: eng-06
    exec_on: eng-06
    box: BoxB
    port: '19006'
    tok_s: 60.83
  clarity_editor:
    role: eng-08
    exec_on: eng-17
    box: BoxE
  operator_normalizer:
    role: eng-10
    exec_on: eng-06
    box: BoxB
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
    exec_on: eng-17
    box: BoxE
    score: 5
experimental_model: physical_or_computational_experiment
---

## 0. One-Sentence Insight & The Trick

- **One-Sentence Insight:** Dual-level tactile feedback—linguistic descriptions at the planning level and continuous force signals at the control level—enables VLA models to succeed at contact-rich manipulation tasks without any fine-tuning of the base VLA model [s:002].
- **The Trick:** A pretrained tactile-language model (Octopi) converts raw GelSight sensor frames into semantic text (e.g., "hard," "rough") for a VLM task planner, while a separate interpolant-based diffusion controller (BRIDGeR) refines VLA-generated action chunks using aggregated tactile force vectors, creating two independent but complementary tactile pathways [s:007][s:018].
- **Counterfactual:** Without tactile feedback at either level, GPT-4o produces consistently non-committal responses ("I can't determine") for contact properties, and the base RDT policy generates imprecise trajectories causing premature releases and failed grasps, reducing task success rates by up to 58% [s:029][s:035].

## 1. What Was the Problem?

State-of-the-art Vision-Language-Action (VLA) models lack the ability to interpret and use tactile signals, which fundamentally limits their effectiveness in contact-rich manipulation tasks where object compliance, surface texture, and contact events matter [s:002][s:003]. Vision alone cannot reliably determine object hardness, surface roughness, or whether a cup contains water—properties that are visually ambiguous but critical for correct task execution [s:003]. Current VLA models are predominantly trained on visual, language, and action data with no intrinsic mechanisms to process or reason over tactile inputs [s:005]. Incorporating tactile sensing into large-scale foundation models is further complicated by the absence of large multi-modal datasets that pair tactile signals with manipulation demonstrations [s:002]. The challenge is twofold: enabling an agent to acquire and plan with tactile information when pretrained models have no prior exposure to tactile data, and integrating tactile sensing into existing VLA pipelines without retraining the base model [s:005].

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)

Prior research explored integrating tactile sensing into task-specific policies, but incorporating tactile information into large-scale foundation models remained underexplored [s:003]. Existing VLA models rely primarily on visual and proprioceptive feedback, which limits their effectiveness in contact-rich tasks where object properties and contact dynamics provide critical information [s:011]. Recent tactile-augmented policies demonstrated improved manipulation through augmented 3D tactile point observations, tactile-informed dynamics models, and slow-fast architectures, but these approaches primarily addressed control-level improvements for specific tasks rather than providing a general framework [s:012]. One prior work incorporated tactile feedback for language-conditioned policy but excluded visual perception entirely [s:011]. The fundamental bottleneck was architectural: VLA models had no native mechanism to process tactile inputs, and simply feeding raw tactile images to a VLM planner proved insufficient—GPT-4o given raw tactile images achieved only 50% success on force prediction and 60% on hardness inference [s:029].

## 3. What Solution Worked

VLA-Touch introduces a modular, dual-level tactile feedback framework that enhances VLA models without fine-tuning the base model [s:002][s:006]. At the planning level, a pretrained tactile-language model (Octopi) processes sequences of 6 tactile frames from a GelSight Mini sensor and converts them into linguistic descriptions of object properties such as hardness and roughness, which are fed to a GPT-4o task planner for updated manipulation instructions [s:017]. At the control level, an interpolant-based diffusion controller (BRIDGeR) refines VLA-generated action chunks by conditioning on aggregated tactile force signals—computed from a 7×9 marker array on the GelSight sensor—producing a summed force vector and magnitude m_t = (X, Y, M) [s:019]. The controller uses stochastic interpolants that diffuse from the informative VLA-generated action distribution rather than from Gaussian noise, and is trained via supervised learning on paired VLA-generated and expert action sequences [s:018][s:021]. This architecture achieves up to 40% improvement in planning efficiency and up to 35% higher manipulation success rates compared to vision-only VLA baselines [s:008].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)

1. **Tactile sensing hardware:** A GelSight Mini sensor with an elastomeric gel membrane and embedded 7×9 marker arrays captures contact deformation as RGB images, from which surface geometry and force information are extracted [s:013].
2. **Planning-level tactile loop:** After each manipulation instruction completes, Octopi converts the recent 6 tactile frames into a linguistic description (e.g., hardness, roughness), which GPT-4o uses to generate updated instructions—creating a cyclical plan-act-reflect loop [s:015][s:017].
3. **Linguistic abstraction beats raw images:** Providing structured language descriptions to GPT-4o achieved 90% success for force prediction and 75% for hardness, versus 50% and 60% respectively with raw tactile images [s:029].
4. **Control-level refinement:** The BRIDGeR interpolant controller takes VLA-generated action chunks of length T_i, conditions on current state s_t (RGB + proprioception) and tactile force m_t = (X, Y, M), and outputs refined actions â_t via sliding-window processing [s:019][s:021].
5. **Aggregated force representation:** Per-marker force vectors from the 7×9 array are aggregated into a single summed force vector and magnitude, reducing noise and providing a compact representation compared to individual marker forces [s:019].
6. **Supervised training of the controller:** The interpolant controller is trained on paired VLA-generated and expert action sequences, with states sampled from expert demonstrations and corresponding source actions generated by the VLA model [s:021].
7. **Dual-level synergy:** Removing tactile feedback from planning reduces success rates by 44% (Cup), 58% (Wipe), and 14% (Peel); removing it from control decreases performance by 33% (Cup), 58% (Wipe), and 43% (Peel)—confirming both levels are critical [s:035].

## 5. Concrete Walkthrough / Core Equation

Consider the tactile force aggregation step: per-marker force vectors from the 7×9 GelSight array are summed to produce a single force vector m_t = (X, Y, M) [s:019]. Below is a deterministic numpy check verifying that summing per-marker force components yields the correct aggregated force vector and magnitude [d:toy_check].

```python
# [d:toy_check]
import numpy as np

# Simulated per-marker force vectors (3 markers for brevity)
fx = np.array([1.2, -0.5, 0.8], dtype=np.float64)
fy = np.array([0.3, 0.7, -0.2], dtype=np.float64)

# Aggregated force components
X = np.sum(fx)
Y = np.sum(fy)
M = np.sqrt(X**2 + Y**2)

# Expected values
assert np.isclose(X, 1.5, atol=1e-10)
assert np.isclose(Y, 0.8, atol=1e-10)
assert np.isclose(M, np.sqrt(1.5**2 + 0.8**2), atol=1e-10)
```

The aggregated force m_t = (X, Y, M) feeds directly into the interpolant controller as the tactile conditioning signal, replacing individual marker-level forces to reduce noise [s:019]. This compact representation allows the BRIDGeR controller to process tactile information at 8 Hz alongside visual embeddings from a pretrained DINOv2 model [s:004][s:041].

## 6. Verification & Where It Breaks

The interpolant controller consistently achieves the highest success rates across all three tasks: it improves base RDT task success rates by 42% (Cup), 140% (Wipe), and 67% (Peel), and outperforms the residual controller by 67% (Cup), 100% (Wipe), and 42% (Peel) [s:031]. Ablation confirms both modalities are essential: removing tactile feedback reduces cup placement success by 50%, wiping by 42%, and peeling by 50%; removing visual feedback reduces complete wiping from 12/20 to 8/20 and complete peeling from 10/20 to 5/20 [s:037][s:038][s:039]. The system has several acknowledged limitations: the gripper control setup differs from Octopi's pretraining dataset, creating discrepancies in contact measurements that particularly compromise hardness interpretation [s:041]. The interpolant controller operates at 8 Hz and does not yet fully leverage high-frequency tactile signals (≥25 Hz) that could enhance performance during dynamic interactions [s:041]. Generalization was tested only across object positioning and target locations within each task, not across tasks, which would require significantly more training [s:041].
