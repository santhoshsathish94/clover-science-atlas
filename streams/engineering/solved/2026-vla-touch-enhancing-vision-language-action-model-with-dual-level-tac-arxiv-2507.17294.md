---
schema_version: '2.1'
id: ARXIV-2507.17294
kind: solved_problem
title: 'VLA-Touch: Enhancing Vision-Language-Action Model With Dual-Level Tactile Feedback'
year: 2026
streams:
- engineering
solved_by: Human
epistemic_status: replicated
distillation_status: trusted
source_tier: A
license: OA-Verified
source_sha256: 0bdc82baed081f5b5e29a035b76e2a744c5cdcdb8a16b9c40a40a76f206399d4
one_sentence_insight: VLA models fail at contact-rich manipulation because they lack tactile perception,
  and the fix is a dual-level framework feeding tactile information into both high-level planning and
  low-level control without fine-tuning the base VLA.
the_trick: A pretrained tactile-language model (Octopi) converts raw GelSight sensor frames into text
  descriptions that a VLM planner can consume, while a BRIDGeR interpolant controller takes VLA-generated
  action chunks as its source distribution and refines them conditioned on aggregated tactile force signals,
  leaving the base VLA weights untouched. This dual-level injection—linguistic at planning, force-vector
  at control—sidesteps the need for large multi-modal tactile-language-action datasets entirely.
counterfactual: Without any tactile feedback, GPT-4o cannot infer object properties like hardness or water
  content from vision alone, performing at random-guessing levels on forced-choice queries. Removing tactile
  from planning alone drops task success by up to 58%, and removing it from control alone drops success
  by up to 58%.
enabling_conditions:
- A pretrained tactile-language model (Octopi) capable of converting GelSight tactile frames into linguistic
  descriptions of object properties without task-specific training.
- A pretrained VLM (GPT-4o) that can consume free-text tactile descriptions in-context alongside scene
  images for planning.
- A diffusion-based interpolant controller (BRIDGeR) that can use VLA-generated action chunks as its source
  distribution rather than Gaussian noise, enabling refinement without retraining the VLA.
- A compact tactile force representation aggregating a 7×9 marker array into a single 3D force vector
  (X, Y, M) to reduce noise while preserving contact information.
- Supervised training data pairing VLA-generated action sequences with expert action sequences for controller
  calibration.
problem_structure:
  objects: A Vision-Language-Action (VLA) policy mapping scene images and language instructions to action
    chunks; a tactile sensor stream (GelSight RGB frames with marker array); a tactile-language model
    producing text descriptions; a diffusion-based interpolant controller operating on action distributions.
  unknown: The mapping from visual scene state plus tactile contact signals to refined robot action sequences
    that succeed at contact-rich manipulation tasks requiring knowledge of object compliance, texture,
    or contact events.
  constraints: The base VLA model weights must remain frozen (no fine-tuning). Tactile signals are low-dimensional
    (3D force vector) relative to visual inputs. The controller must operate at 8 Hz while tactile sensors
    sample at ≥25 Hz. No large multi-modal tactile-language-action datasets exist for joint fine-tuning.
  objective: Maximize task success rate on contact-rich manipulation (cup placement, wiping, peeling)
    by integrating tactile feedback at both planning and control levels without modifying the base VLA.
  regime: Real-world contact-rich manipulation with a 7-DOF Franka Emika Panda arm, GelSight Mini tactile
    sensor, and pretrained foundation models (GPT-4o, DINOv2, Octopi) operating in a zero-shot or few-shot
    adaptation regime with 20 trials per condition.
  invariants: The base VLA policy parameters remain fixed throughout. The tactile force aggregation is
    a linear sum over marker vectors, preserving additivity. The interpolant controller's source distribution
    is always the VLA-generated action chunk, maintaining the VLA's coarse intent as a structural anchor.
failed_attempts:
- approach: Task-specific tactile policies trained for individual manipulation tasks
  operator_class: prior_heuristic
  failure_class: expressiveness_bottleneck
  why_it_failed: Prior work explored tactile sensing only in task-specific policies, not in large-scale
    foundation models, leaving the integration problem unsolved for generalist robot manipulation.
  span: s:003
- approach: Existing VLA models relying on visual and proprioceptive feedback alone
  operator_class: prior_heuristic
  failure_class: missing_observable
  why_it_failed: Existing VLA models rely on visual and proprioceptive feedback alone, which limits their
    effectiveness in contact-rich tasks where object properties and contact dynamics provide critical
    information that is visually ambiguous.
  span: s:011
- approach: Recent tactile-augmented policies using augmented 3D tactile point observations or tactile-informed
    dynamics models
  operator_class: prior_heuristic
  failure_class: expressiveness_bottleneck
  why_it_failed: These approaches primarily address control-level improvements for specific tasks and
    do not tackle the planning side at all, leaving high-level tactile reasoning completely unaddressed.
  span: s:012
- approach: Tactile feedback for language-conditioned policy excluding visual perception
  operator_class: prior_heuristic
  failure_class: missing_observable
  why_it_failed: One prior work incorporated tactile feedback for language-conditioned policy but excluded
    visual perception entirely, making it a partial solution that cannot handle spatial reasoning required
    for manipulation.
  span: s:011
- approach: Fine-tuning the base VLA on multi-modal tactile-language-action data
  operator_class: prior_heuristic
  failure_class: asymptotic_or_regime_breakdown
  why_it_failed: The absence of large multi-modal tactile-language-action datasets makes fine-tuning the
    base VLA impractical, as no such datasets exist at scale to support joint training across vision,
    language, and touch.
  span: s:005
operator_interface:
  requires:
  - A frozen base policy producing action chunks from visual and language inputs only (no tactile channel)
  - A tactile sensor stream yielding per-contact-point force or deformation signals
  - A pretrained tactile-to-language model capable of mapping tactile frames to natural-language property
    descriptions
  - A pretrained visual encoder producing fixed-dimensional state embeddings
  produces:
  - Tactile-aware high-level task plans expressed as updated language instructions
  - Refined low-level action trajectories conditioned on aggregated tactile force and visual state
  - Dual-level tactile grounding without modifying base policy weights
  conflicts_with:
  - Tasks where tactile contact is irrelevant or sensor noise exceeds signal (e.g., free-space reaching)
  - Systems requiring end-to-end fine-tuning of the base policy with tactile gradients (this operator
    explicitly freezes the base)
  - Control loops demanding sub-window latency below the interpolant controller's operating frequency
operator_card:
  operator_class: problem_reduction_or_unified_interface
  abstract_form: 'A frozen base solver is augmented with a dual-level feedback wrapper: a high-level translator
    converts a previously unobserved sensor modality into the base solver''s native input representation
    (language), while a low-level interpolant controller refines the base solver''s output distribution
    conditioned on aggregated low-dimensional summaries of that same sensor modality—both without modifying
    the base solver''s parameters.

    '
  before_state: 'A base solver accepts modality A (visual + language) and produces outputs, but is structurally
    blind to modality B (tactile). No training data pairing modality B with the base solver''s native
    format exists at scale, making direct fine-tuning infeasible.

    '
  obstacle: 'The base solver''s input interface does not admit modality B, and the absence of large paired
    multi-modal datasets rules out end-to-end fine-tuning. Naively injecting raw modality B signals into
    the control loop introduces high-dimensional noise that degrades rather than improves output quality.

    '
  transformation: '(1) A pretrained translator maps raw modality B frames into the base solver''s native
    representation (text), enabling the solver to consume modality B without architectural change. (2)
    A low-dimensional aggregate of modality B (summed force vector) conditions a stochastic-interpolant
    controller that treats the base solver''s output distribution as its source distribution (not Gaussian
    noise) and diffuses toward a refined distribution. (3) A sliding-window strategy segments the base
    solver''s output for sequential refinement, preserving reactivity at window boundaries.

    '
  invariant_exploited: 'Additive aggregation of per-sensor-point force vectors into a single low-dimensional
    summary reduces noise variance by averaging out spatially uncorrelated sensor noise while preserving
    the net force signal—a variance-reduction identity analogous to coherent summation.

    '
  cost_paid: 'Latency from the cyclical replan loop (tactile-to-language translation + VLM inference per
    cycle); the interpolant controller operates at a fixed frequency (8 Hz) that under-utilizes higher-frequency
    sensor signals; the modular loose coupling introduces potential redundancy between the two feedback
    levels; the translator''s domain gap (pretraining distribution vs. deployment distribution) degrades
    certain property inferences.

    '
  preconditions:
  - A pretrained translator exists that maps modality B into the base solver's native input format
  - A pretrained visual encoder provides fixed-dimensional state embeddings for the interpolant controller
  - Expert action trajectories are available to supervise the interpolant controller via paired (base-output,
    expert-output) sequences
  - The tactile sensor produces spatially distributed per-point signals suitable for additive aggregation
  failure_modes:
  - If the translator's pretraining domain diverges from the deployment domain, property descriptions
    become unreliable (e.g., hardness misclassification)
  - If the base solver's action chunks are systematically wrong (not just noisy), the interpolant controller
    cannot correct structural errors—it only refines within the source distribution's support
  - If the task requires sub-window reactive control (e.g., rapid contact transitions), the sliding-window
    granularity introduces harmful latency
  - If modality B signals are absent or saturated (no contact), the aggregated force vector becomes uninformative
    and the controller degenerates to identity
sources:
- id: ARXIV-2507.17294
  title: 'VLA-Touch: Enhancing Vision-Language-Action Model With Dual-Level Tactile Feedback'
  url: https://doi.org/10.1109/lra.2026.3692345
solves:
- P-vla-touch-enhancing-vision-language-action-model-with-du
uses:
- tactile-to-language-translation
- interpolant-based-action-refinement
- aggregated-force-reduction
- sliding-window-segmented-execution
- cyclical-plan-act-replan-loop
breaks_obstacle:
- missing-tactile-channel-in-foundation-model
- no-fine-tuning-data-for-multimodal-vla
- contact-rich-task-blindness-from-vision-only
depends_on: []
combines_with:
- ARXIV-2409.12514
- ARXIV-1901.03035
provenance:
  domain_engineer:
    role: eng-06
    exec_on: eng-02
    box: BoxA
    port: '19002'
    tok_s: 59.27
  clarity_editor:
    role: eng-08
    exec_on: eng-16
    box: BoxE
  operator_normalizer:
    role: eng-10
    exec_on: eng-00
    box: BoxA
  intake_triage:
    role: eng-11
    exec_on: eng-02
    box: BoxA
  faithfulness_auditor:
    role: eng-18
    exec_on: eng-16
    box: BoxE
    score: 5
  blind_critic:
    role: eng-16
    exec_on: eng-19
    box: BoxE
    score: 4
---

## 0. One-Sentence Insight & The Trick
- **One-Sentence Insight:** VLA models fail at contact-rich manipulation because they lack tactile perception, and the fix is a dual-level framework that feeds tactile information into both high-level task planning (via a tactile-language model producing linguistic descriptions) and low-level action refinement (via a diffusion-based interpolant controller), all without fine-tuning the base VLA. [s:002] [s:006]
- **The Trick:** Instead of retraining the VLA on tactile data, the method uses a pretrained tactile-language model (Octopi) to convert raw GelSight sensor frames into text descriptions that a VLM planner can consume, and a BRIDGeR interpolant controller that takes VLA-generated action chunks as its source distribution and refines them conditioned on aggregated tactile force signals $(X, Y, M)$, leaving the base VLA weights untouched. [s:007] [s:018] [s:019]
- **Counterfactual:** Without any tactile feedback, GPT-4o cannot infer object properties like hardness or water content from vision alone—its responses are "consistently non-committal" and forced choices perform at random-guessing levels; removing tactile from planning alone drops task success by up to 58%, and removing it from control alone drops success by up to 58%. [s:029] [s:035]

## 1. What Was the Problem?
State-of-the-art Vision-Language-Action (VLA) models are trained predominantly on visual, language, and action data, with no intrinsic mechanism to process or reason over tactile inputs. [s:005] This means they cannot determine object compliance, surface texture, or contact events—information that is visually ambiguous and critical for contact-rich manipulation tasks like picking up a lidded cup with water inside, selecting the right sponge texture, or peeling a mango with controlled pressure. [s:003] [s:027] The bottleneck is twofold: first, most pretrained foundation models have never seen tactile data, so there is no straightforward way to feed touch into their planning loops; second, existing VLA pipelines have no architecture for integrating low-dimensional tactile signals into action generation without full fine-tuning, which would require large multi-modal datasets that do not yet exist at scale. [s:005] [s:002] The challenge is to make generalist robot policies tactilely aware at both the planning and control levels without modifying the base VLA model. [s:006]

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)
Prior work explored tactile sensing only in task-specific policies, not in large-scale foundation models, leaving the integration problem unsolved. [s:003] Existing VLA models rely on visual and proprioceptive feedback alone, which limits their effectiveness in contact-rich tasks where object properties and contact dynamics provide critical information. [s:011] Recent tactile-augmented policies—using augmented 3D tactile point observations, tactile-informed dynamics models, or slow-fast architectures—primarily address control-level improvements for specific tasks and do not tackle the planning side at all. [s:012] One prior work incorporated tactile feedback for language-conditioned policy but excluded visual perception entirely, making it a partial solution. [s:011] The fundamental gap is that no existing system simultaneously addresses tactile-informed high-level planning and tactile-informed low-level control within a single VLA pipeline, and the absence of large multi-modal tactile-language-action datasets makes fine-tuning the base VLA impractical. [s:002] [s:005]

## 3. What Solution Worked
The solution is VLA-Touch, a modular dual-level tactile feedback framework with three components that work together without fine-tuning the base VLA. [s:006] At the planning level, a pretrained tactile-language model called Octopi converts sequences of GelSight tactile frames (6 frames) into linguistic descriptions of object properties like hardness and roughness, which are fed to a GPT-4o VLM planner to generate updated manipulation instructions. [s:017] [s:015] At the control level, a BRIDGeR interpolant-based diffusion controller takes the VLA-generated action chunk as its source distribution (instead of Gaussian noise) and refines it conditioned on visual state $s_t$ and aggregated tactile force $m_t = (X, Y, M)$ computed from a $7 \times 9$ marker array on the GelSight sensor. [s:018] [s:019] The controller is trained via supervised learning on paired VLA-generated and expert action sequences, and at inference uses a sliding-window refinement strategy over non-overlapping segments of the action chunk. [s:021] This architecture is inspired by the human neural system: the VLM planner maps to the prefrontal cortex, the tactile-language model to the secondary somatosensory cortex, and the tactile-augmented controller to the posterior parietal cortex. [s:006] [s:007]

## 4. How & Why It Worked (Step-by-Step, Zero Noise)
1. **Tactile-to-language pipeline for planning:** The GelSight Mini sensor captures RGB images of gel deformation from a $7 \times 9$ marker array during contact. [s:013] Octopi processes 6 consecutive tactile frames and outputs a linguistic description of object properties (roughness, hardness). [s:017] This text is injected into the GPT-4o planner's context alongside the scene image, enabling it to make contact-property-dependent decisions—such as distinguishing a filled cup from an empty one—that are impossible from vision alone. [s:015] [s:029]
2. **Interpolant controller for action refinement:** Rather than starting from Gaussian noise, BRIDGeR uses stochastic interpolants that diffuse from the VLA-generated action distribution toward a refined distribution. [s:018] The controller conditions on visual embeddings from a pretrained DINOv2 model and low-dimensional tactile force $(X, Y, M)$ aggregated from per-marker force vectors, reducing noise compared to using individual marker forces. [s:019] [s:004]
3. **Sliding-window execution:** At inference, the full VLA action chunk of length $T_a$ is divided into non-overlapping segments of length $T_i \leq T_a$, each refined sequentially by the interpolant controller before execution. [s:021] This allows the controller to process the entire chunk while remaining reactive to tactile feedback at each window boundary. [s:021]
4. **Cyclical planning loop:** After each manipulation instruction completes or exceeds maximum steps, Octopi is re-triggered on recent tactile signals, producing updated linguistic feedback for the VLM planner to generate the next instruction. [s:015] This interleaved planning-control loop continues until the task goal is achieved. [s:015]
5. **Empirical validation:** The interpolant controller improved base RDT task success rates by 42% (Cup), 140% (Wipe), and 67% (Peel), and outperformed an LSTM-based residual controller by 67%, 100%, and 42% respectively. [s:031] Dual-level tactile feedback yielded up to 35% higher task success than using tactile feedback at only one level. [s:008]

## 5. Concrete Walkthrough / Core Equation
The core tactile force aggregation computes per-marker force vectors from a $7 \times 9$ marker array, then sums them into a single 3D force vector $(X, Y, M)$ where $M$ is the magnitude. [s:019] This compact representation is fed to the interpolant controller instead of individual marker forces, reducing noise. [s:019] Below is a toy verification of this aggregation identity: given $N$ per-marker force vectors, the summed force vector equals the element-wise sum, and its magnitude equals the Euclidean norm of that sum. [d:toy_check]

```python
# [d:toy_check]
import numpy as np

# Simulate 3 marker force vectors (3D: X, Y, magnitude)
markers = np.array([
    [1.0, 2.0, 3.0],
    [-0.5, 1.5, 0.8],
    [0.3, -0.7, 1.2],
])

# Aggregate: summed force vector
summed_force = markers.sum(axis=0)  # [s:019]

# Magnitude of summed force
magnitude = np.linalg.norm(summed_force)

# Verify: magnitude equals Euclidean norm of summed components
assert np.isclose(magnitude, np.sqrt(summed_force[0]**2 + summed_force[1]**2 + summed_force[2]**2)), \
    "Magnitude mismatch"

# Verify: summed force equals element-wise sum
assert np.allclose(summed_force, [1.0 + (-0.5) + 0.3, 2.0 + 1.5 + (-0.7), 3.0 + 0.8 + 1.2]), \
    "Sum mismatch"

print(f"Summed force: {summed_force}, Magnitude: {magnitude:.4f}")
```

## 6. Verification & Where It Breaks
The system was validated on three real-world contact-rich tasks (Cup, Wipe, Peel) using a Franka Emika Panda with a Robotiq 2F-140 gripper and GelSight Mini sensor, with 20 trials per condition. [s:023] [s:027] Ablation studies confirmed that both tactile and visual feedback are essential: removing tactile feedback reduced cup placement success by 50%, wiping by 42%, and peeling by 50%; removing visual feedback also degraded performance, particularly for spatial positioning tasks like cup placement (30% reduction). [s:037] [s:038] [s:039] Key limitations include: (1) the gripper control setup differs from Octopi's pretraining dataset, creating discrepancies in contact measurements that particularly compromise hardness interpretation; (2) generalization was tested only across object positioning and target locations, not across fundamentally different tasks; and (3) the interpolant controller operates at 8 Hz and does not fully leverage high-frequency tactile signals (≥25 Hz) that could enhance dynamic interactions. [s:041] The framework is modular and loosely coupled, which enables isolation of tactile effects but may introduce redundancy and latency between the planner, tactile model, and controller. [s:010] [s:041]
