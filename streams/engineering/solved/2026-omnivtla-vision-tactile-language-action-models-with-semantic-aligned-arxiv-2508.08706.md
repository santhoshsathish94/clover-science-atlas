---
schema_version: '2.1'
id: ARXIV-2508.08706
kind: solved_problem
title: 'OmniVTLA: Vision-Tactile-Language-Action Models With Semantic-Aligned Tactile Sensing'
year: 2026
streams:
- engineering
solved_by: Human
epistemic_status: benchmark
distillation_status: trusted
source_tier: A
license: OA-Verified
source_sha256: 60bd6dc0c1e4c2c184077393f87d530135e9fe8fe7f16c021e7098d50187327d
one_sentence_insight: Vision-language-action models fail at contact-rich manipulation because they ignore
  tactile perception, and existing attempts to add touch treat tactile data as low-level signals without
  semantically aligning it with visual and linguistic contexts.
the_trick: A dual-encoder architecture where one path uses a pretrained SigLIP vision encoder to inherit
  rich semantic representations, and the other uses a semantically-aligned tactile ViT (SA-ViT) trained
  via cross-modal contrastive learning on the ObjTac dataset of 135K tri-modal samples, grounding tactile
  signals like material, roughness, and hardness in visual and linguistic contexts. The total alignment
  loss combines vision-to-language, vision-to-tactile, and tactile-to-language contrastive losses plus
  a cross-sensor matching loss, forcing the tactile encoder to learn representations that live in the
  same semantic space as vision and language rather than remaining isolated low-level signals.
counterfactual: Without semantic alignment, a parameter-matched dual-encoder using two pretrained vision
  encoders (VTLA-Pre-Pre) or an unaligned tactile encoder (VTLA-Pre-Tac) underperforms OmniVTLA in success
  rate, completion time, and smoothness, proving the gains come from the alignment objective rather than
  parameter count. Training from scratch on limited teleoperated data only (VTLA-FS) shows abnormal results
  likely from overfitting, demonstrating that large-scale tactile pre-training data is essential.
enabling_conditions:
- ObjTac dataset providing 135K tri-modal (textual, visual, tactile) samples across 56 objects in 10 categories
  for cross-modal contrastive pre-training of SA-ViT
- Cross-modal contrastive alignment loss combining vision-to-language, vision-to-tactile, and tactile-to-language
  objectives with cross-sensor matching loss
- Tactile sensor normalization pipeline converting Paxini Gen2 int8-range multi-sensor inputs into 224×224
  ViT-compatible images producing 256 tokens
- Dual-encoder architecture separating pretrained visual semantics (SigLIP) from semantically-grounded
  tactile representations (SA-ViT)
problem_structure:
  objects: Tri-modal data streams (visual frames, tactile force maps, language descriptions) paired with
    robot proprioceptive states and action trajectories for contact-rich manipulation tasks.
  unknown: A policy mapping from multimodal observations (vision + tactile + language) to robot action
    sequences that maximizes task success rate and smoothness in contact-rich manipulation.
  constraints: Tactile data is inherently heterogeneous from visual data (different sensor characteristics,
    noise profiles, and feature distributions); vision becomes occluded during contact; tactile pre-training
    data is scarce relative to visual data; tactile signals must be grounded in shared semantic space
    with vision and language.
  objective: Maximize task success rate and completion smoothness while minimizing completion time in
    contact-rich manipulation tasks (pick-and-place, peg-insertion) under both seen and unseen object
    conditions.
  regime: Contact-rich manipulation regime where visual occlusion is guaranteed during interaction, requiring
    tactile feedback for sub-millimeter precision (peg clearances of 0.9–1.8 mm) and material-aware grasping
    of objects with varying hardness and texture.
  invariants: The semantic relationship between tactile properties (material, roughness, hardness) and
    their visual/linguistic counterparts remains consistent across objects and categories; the tri-modal
    alignment structure (vision↔language, vision↔tactile, tactile↔language) is preserved regardless of
    sensor hardware or object identity.
failed_attempts:
- approach: Existing VLA models relying solely on vision and language without tactile perception
  operator_class: prior_heuristic
  failure_class: missing_observable
  why_it_failed: Current VLA models predominantly rely on vision and language, overlooking the rich semantic
    and physical feedback provided by tactile sensing, causing failure in contact-rich tasks where vision
    is occluded and precise physical interaction feedback is essential.
  span: s:004
- approach: Existing attempts to incorporate touch into VLA frameworks treating tactile data as low-level
    signals
  operator_class: prior_heuristic
  failure_class: expressiveness_bottleneck
  why_it_failed: Existing attempts to incorporate touch into VLA frameworks often treat tactile data as
    low-level signals, failing to align them semantically with visual and linguistic contexts, which prevents
    the model from reasoning about tactile properties in a way that complements visual and linguistic
    understanding.
  span: s:004
- approach: Tactile pre-training studies focused on tactile understanding tasks without manipulation evaluation
  operator_class: prior_heuristic
  failure_class: non_identifiability_or_confounding
  why_it_failed: Tactile pre-training studies focus on tactile understanding tasks and do not necessarily
    investigate how tactile data changes during interactions or evaluate robotic manipulation tasks, leaving
    a gap between tactile perception capability and actionable manipulation policy.
  span: s:003
- approach: Vision-tactile policy learning methods achieving task-specific performance
  operator_class: prior_heuristic
  failure_class: expressiveness_bottleneck
  why_it_failed: Vision-tactile policy learning methods achieve task-specific performance but remain limited
    in semantic reasoning and generalization capabilities compared to VLA models, unable to leverage language-grounded
    semantic understanding for novel tasks or unseen objects.
  span: s:010
- approach: Applying pretrained vision encoders (CLIP, SigLIP) directly to tactile data
  operator_class: prior_heuristic
  failure_class: expressiveness_bottleneck
  why_it_failed: When pretrained vision encoders like CLIP and SigLIP are applied directly to tactile
    data, they exhibit comparatively weaker performance, particularly on material and hardness classification
    tasks, suggesting inherent differences between visual data characteristics and visuo-tactile data
    characteristics that prevent direct transfer.
  span: s:024
operator_interface:
  requires:
  - At least two heterogeneous sensing modalities whose raw feature distributions are non-isomorphic (e.g.,
    visual pixel tensors vs. tactile force-map tensors)
  - A paired multi-modal training corpus with tri-modal (or bi-modal) annotations sufficient for contrastive
    alignment
  - A pretrained semantic anchor encoder (e.g., vision-language model) to bootstrap alignment targets
  produces:
  - A shared embedding space where each modality's representation is semantically grounded in the others,
    enabling cross-modal retrieval and downstream policy conditioning
  - Generalizable tactile features that transfer to unseen objects and tasks without task-specific fine-tuning
  conflicts_with:
  - Single-modality-only pipelines where no secondary modality exists to anchor alignment
  - Tasks where the secondary modality carries no complementary information (alignment loss becomes noise)
  - Regimes with extremely limited paired training data where contrastive alignment overfits (cf. VTLA-FS
    failure)
operator_card:
  operator_class: problem_reduction_or_unified_interface
  abstract_form: 'Reduce a multi-modal perception problem to a single shared semantic embedding space
    by training a dedicated encoder for the under-represented modality via cross-modal contrastive losses
    against a pretrained anchor modality, then fuse both encoder outputs into a unified downstream interface.

    '
  before_state: 'A multi-modal sensing system where one modality (the anchor) has a rich pretrained representation
    but the secondary modality (e.g., tactile) is encoded by a generic or unaligned encoder, leaving its
    features semantically disconnected from the anchor''s representation space. Downstream tasks conditioned
    on the anchor modality cannot exploit the secondary modality''s complementary information.

    '
  obstacle: 'The secondary modality''s raw feature distribution is inherently heterogeneous with respect
    to the anchor modality (different sensor physics, different statistical structure), so directly feeding
    it through the anchor''s pretrained encoder or a generic encoder produces representations that are
    semantically misaligned—preventing the downstream system from reasoning jointly across modalities.

    '
  transformation: '(1) Construct a paired multi-modal dataset spanning both modalities plus a language
    anchor. (2) Train a dedicated encoder for the secondary modality using a composite contrastive loss
    that simultaneously aligns it with the anchor modality''s embedding and with the language anchor''s
    embedding (tri-modal alignment). (3) Deploy the aligned secondary encoder in a dual-encoder architecture
    alongside the pretrained anchor encoder, feeding both into a shared downstream interface.

    '
  invariant_exploited: 'Cross-modal semantic invariance: distinct physical sensing modalities that observe
    the same underlying object or event share a latent semantic structure (material identity, surface
    property, object category) that can be recovered by contrastive alignment, even though their raw signal
    distributions are non-isomorphic.

    '
  cost_paid: 'Requires construction and collection of a large paired multi-modal training corpus (135K
    tri-modal samples in this work); adds a second encoder to the architecture (parameter and compute
    overhead); alignment hyperparameters (α_VL, α_VT, α_TL) require tuning; the contrastive training pipeline
    itself is a non-trivial engineering dependency.

    '
  preconditions:
  - A pretrained anchor-modality encoder with rich semantic representations already exists
  - A paired multi-modal dataset (anchor modality + secondary modality, optionally + language) is available
    or can be collected at sufficient scale
  - The secondary modality carries complementary information not recoverable from the anchor modality
    alone
  - A contrastive learning framework (e.g., InfoNCE) is applicable to the modality pair
  failure_modes:
  - Insufficient paired training data causes the secondary encoder to overfit, yielding worse generalization
    than training from scratch on task data alone (cf. VTLA-FS abnormal results)
  - If the secondary modality is redundant with the anchor modality (no complementary information), alignment
    adds noise without improving downstream performance
  - If the anchor encoder's semantic space is itself poor for the target domain, alignment propagates
    that deficiency to the secondary modality
  - Hyperparameter sensitivity of the multi-term contrastive loss can destabilize training if the loss
    weights are poorly calibrated
sources:
- id: ARXIV-2508.08706
  title: 'OmniVTLA: Vision-Tactile-Language-Action Models With Semantic-Aligned Tactile Sensing'
  url: https://doi.org/10.1109/lra.2026.3710060
solves:
- P-omnivtla-vision-tactile-language-action-models-with-sema
uses:
- cross-modal-contrastive-alignment
- dual-encoder-parallel-pathway
- self-supervised-pretraining
breaks_obstacle:
- semantic-heterogeneity-across-sensing-modalities
- tactile-blindness-in-contact-rich-tasks
depends_on: []
combines_with:
- ARXIV-2409.12514
provenance:
  domain_engineer:
    role: eng-06
    exec_on: eng-04
    box: BoxB
    port: '19004'
    tok_s: 56.46
  clarity_editor:
    role: eng-08
    exec_on: eng-06
    box: BoxB
  operator_normalizer:
    role: eng-10
    exec_on: eng-12
    box: BoxD
  intake_triage:
    role: eng-11
    exec_on: eng-14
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
- **One-Sentence Insight:** Vision-language-action models fail at contact-rich manipulation because they ignore tactile perception, and existing attempts to add touch treat tactile data as low-level signals without semantically aligning it with visual and linguistic contexts [s:004].
- **The Trick:** A dual-encoder architecture where one path uses a pretrained vision encoder (SigLIP) and the other uses a semantically-aligned tactile ViT (SA-ViT) trained via cross-modal contrastive learning on the ObjTac dataset, grounding tactile signals like material, roughness, and hardness in visual and linguistic contexts [s:006][s:013].
- **Counterfactual:** Without semantic alignment, a parameter-matched dual-encoder using two pretrained vision encoders (VTLA-Pre-Pre) or an unaligned tactile encoder (VTLA-Pre-Tac) underperforms OmniVTLA in success rate, completion time, and smoothness, proving the gains come from the alignment objective rather than parameter count [s:034].

## 1. What Was the Problem?
Current vision-language-action (VLA) models achieve promising results in robot manipulation but significantly overlook tactile perception, causing failure in contact-rich tasks [s:002]. Vision provides global spatial context, but tactile sensing offers complementary advantages such as object texture and hardness, which are critical for tasks requiring physical interaction [s:003]. Existing VLA models predominantly rely on vision and language, overlooking the rich semantic and physical feedback provided by tactile sensing [s:004]. When vision is occluded during contact-rich tasks like peg insertion, VLA models fall into trial-and-error loops without tactile input, repeatedly failing to adjust position successfully [s:039]. The difficulty of acquiring tactile data has been a key barrier, leaving current VLA models unable to handle tasks where precise physical interaction feedback is essential [s:002].

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)
Existing attempts to incorporate touch into VLA frameworks often treat tactile data as low-level signals, failing to align them semantically with visual and linguistic contexts [s:004]. Tactile pre-training studies focus on tactile understanding tasks and do not necessarily investigate how tactile data changes during interactions or evaluate robotic manipulation tasks [s:003]. Vision-tactile policy learning methods achieve task-specific performance but remain limited in semantic reasoning and generalization capabilities compared to VLA models [s:010]. Emerging tactile-enhanced approaches have not fully explored the design of the tactile encoder itself [s:012]. When pretrained vision encoders like CLIP and SigLIP are applied directly to tactile data, they exhibit comparatively weaker performance, particularly on material and hardness classification tasks, suggesting inherent differences between visual data characteristics and visuo-tactile data characteristics [s:024].

## 3. What Solution Worked
OmniVTLA introduces a dual-encoder architecture for tactile perception: one path uses a pretrained SigLIP vision encoder to inherit rich semantic representations, and the second path uses SA-ViT, explicitly trained via cross-modal contrastive learning to achieve semantic alignment among tactile, visual, and textual modalities [s:013]. The ObjTac dataset provides 135K tri-modal samples (textual, visual, tactile) for 56 objects across 10 categories to train the SA-ViT encoder [s:006]. The total alignment loss combines vision-to-language, vision-to-tactile, and tactile-to-language losses with hyperparameters α_VL, α_VT, α_TL, plus a cross-sensor matching loss with binary cross entropy [s:023]. OmniVTLA achieves 96.9% average success rate on pick-and-place with a two-finger gripper, a 33.3% higher success rate on peg-insertion tasks, and reduces completion time by 24.2% compared to the VLA baseline [s:034][s:036].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)
1. Tactile data from the Paxini Gen2 sensor is normalized to int8 range, multi-sensor inputs are stitched into single images, and resized to 224×224 inputs processed through a ViT-like encoder to generate 256 tokens [s:018].
2. The ObjTac dataset collects 2–5 interaction trials per object (10–60 seconds each at 60 Hz), yielding 270,000 force data recordings and 252 video sequences at 720P/30 FPS, totaling 135K paired tactile-vision samples [s:021].
3. The SA-ViT encoder is trained using the second-stage pipeline of AnyTouch with tri-modal alignment loss combining vision-to-language, vision-to-tactile, and tactile-to-language objectives plus cross-sensor matching loss [s:022][s:023].
4. The dual-encoder design addresses the inherent heterogeneity between visual and tactile data: the SigLIP path inherits pretrained visual semantics while the SA-ViT path grounds tactile signals in visual and linguistic contexts [s:013].
5. The semantic-aligned encoder generalizes better to new tactile data due to its self-supervised learning, whereas Tac-ViT trained via supervised perception tasks generalizes less effectively to manipulation [s:036].
6. On soft objects (Sponge, Towel), VTLA-SA and OmniVTLA achieve the top two performances in maximum gripper width, demonstrating the encoder can recognize soft materials and avoid excessive deformation [s:040].

## 5. Concrete Walkthrough / Core Equation
The total alignment loss for training the SA-ViT encoder combines three cross-modal contrastive losses plus a cross-sensor matching loss [s:022][s:023]. We construct a toy example with three modalities (vision, tactile, language) and three samples, computing the pairwise alignment loss structure. Each modality pair contributes a contrastive loss term weighted by its hyperparameter, and the total loss is their weighted sum [d:toy_check].

```python
# [d:toy_check]
import numpy as np

# Toy alignment loss: L_total = a_VL * L_VL + a_VT * L_VT + a_TL * L_TL
# Simulate per-pair contrastive losses (e.g., InfoNCE-style values)
L_VL = np.array([0.5, 0.3, 0.7])  # vision-to-language per sample
L_VT = np.array([0.4, 0.6, 0.2])  # vision-to-tactile per sample
L_TL = np.array([0.8, 0.1, 0.5])  # tactile-to-language per sample

# Hyperparameters from the paper's loss formulation [s:023]
alpha_VL, alpha_VT, alpha_TL = 1.0, 0.5, 0.5

# Compute total loss per sample
L_total = alpha_VL * L_VL + alpha_VT * L_VT + alpha_TL * L_TL

# Verify: sample 0 => 1.0*0.5 + 0.5*0.4 + 0.5*0.8 = 0.5 + 0.2 + 0.4 = 1.1
assert np.isclose(L_total[0], 1.1), f"Expected 1.1, got {L_total[0]}"
# Verify: sample 1 => 1.0*0.3 + 0.5*0.6 + 0.5*0.1 = 0.3 + 0.3 + 0.05 = 0.65
assert np.isclose(L_total[1], 0.65), f"Expected 0.65, got {L_total[1]}"
# Verify: sample 2 => 1.0*0.7 + 0.5*0.2 + 0.5*0.5 = 0.7 + 0.1 + 0.25 = 1.05
assert np.isclose(L_total[2], 1.05), f"Expected 1.05, got {L_total[2]}"
```

## 6. Verification & Where It Breaks
OmniVTLA is validated through both offline MSE on teleoperation data and real-world experiments across two robotic platforms (UR5 arm with jaw gripper and 11-tactile-sensor dexterous hand) [s:025]. On pick-and-place tasks, OmniVTLA achieves 96.9% average SR with the gripper and 100% SR with the dexterous hand, including 100% on unseen objects where VLA achieves only 87.5% [s:034][s:035]. On peg-insertion with clearances of 0.9 mm, 1.2 mm, and 1.8 mm, OmniVTLA achieves 83.3% average SR, 33.3% higher than VLA [s:027][s:036]. The paper notes that experiments used repeated-attempt training data for both tasks, but single-attempt data sufficed for pick-and-place; only contact-rich tasks required multiple attempts [s:041]. The approach depends on the ObjTac dataset for SA-ViT training, and VTLA-FS (trained from scratch on limited teleoperated data only) shows abnormal results likely from overfitting, demonstrating the importance of large-scale tactile pre-training data [s:033].
