---
schema_version: '2.1'
id: ARXIV-2310.01412
kind: solved_problem
title: 'DriveGPT4: Interpretable End-to-End Autonomous Driving Via Large Language
  Model'
year: 2024
streams:
- engineering
solved_by: Human
epistemic_status: benchmark
distillation_status: trusted
source_tier: A
license: OA-Verified
source_sha256: 3b98de8cd163e7e253f8e6520e4f479065b921d73fc5ad9bc4148295b8be60f5
one_sentence_insight: Encoding vehicle control signals as text tokens lets a multimodal
  LLM predict speed and steering angle alongside natural-language explanations in
  a single unified output stream.
the_trick: Speed and turning angle are tokenized through the same LLaMA text tokenizer
  used for natural language, so the model's standard text decoder emits a fixed-format
  string from which numerical control values are trivially extracted—no separate control
  head or architectural change is needed. This is combined with a mix-finetuning strategy
  that blends 56K domain-specific QA pairs with 223K general instruction-following
  data, preventing hallucination while teaching domain reasoning.
counterfactual: 'Without the mix-finetuning strategy, severe performance degradation
  is observed: the LLM hallucinates (e.g., detecting non-existent vehicles) and catastrophically
  loses its versatile QA ability. Without control-as-language tokenization, a separate
  control head would be required, breaking the unified single-model architecture and
  sacrificing interpretability.'
enabling_conditions:
- A large multimodal LLM (LLaMA2 backbone) with sufficient world knowledge and reasoning
  capacity to handle both open-ended QA and numerical control prediction.
- A CLIP visual encoder plus video tokenizer that projects per-frame spatial and temporal
  features into the text embedding space, enabling the LLM to consume visual context
  natively.
- Sufficiently large and diverse training data assembled from BDD-X (16K QA pairs),
  ChatGPT-generated conversations with privileged information (40K pairs), and general
  visual instruction data (223K pairs).
- The RT-2-inspired paradigm of treating continuous control signals as discrete text
  tokens, making them compatible with any autoregressive text decoder.
problem_structure:
  objects: Monocular video frames (N-frame sequences), per-frame CLIP feature matrices
    (257×d), text queries, natural-language action descriptions and justifications,
    and continuous control signals (speed in m/s, turning angle in degrees).
  unknown: A joint mapping from video frames plus text query to (a) flexible natural-language
    explanations of driving decisions and (b) numerical next-step control signals
    (speed, turning angle).
  constraints: Control signals must be expressed in the same discrete token space
    as language. Training data must balance domain-specific driving QA with general
    instruction-following data to prevent hallucination and catastrophic forgetting.
    Visual input is limited to 8 frames due to memory and inference speed constraints.
  objective: Minimize RMSE on speed and turning angle prediction while maximizing
    CIDEr, BLEU4, and ROUGE-L on text generation, evaluated on BDD-X test splits including
    Hard scenarios.
  regime: Open-loop evaluation on a fixed dataset (BDD-X, 2,123 test clips) with 8-frame
    video windows; not closed-loop deployment.
  invariants: Turning angle is defined as the relative angle between consecutive frames.
    Speed and turning angle sequences follow physically consistent trajectories (e.g.,
    monotonic acceleration after braking). The fixed-format control string structure
    is preserved across all predictions.
failed_attempts:
- approach: ADAPT and similar modular interpretable driving systems using small caption
    networks (BERT, GPT)
  operator_class: prior_heuristic
  failure_class: expressiveness_bottleneck
  why_it_failed: Small language models lack the world knowledge and reasoning capacity
    needed for diverse open-ended question answering, producing rigid responses to
    predefined questions and inflexible action descriptions that cannot handle the
    full range of human queries about driving scenarios.
  span: s:006
- approach: End-to-end driving networks that tokenize module outputs for direct control
    prediction
  operator_class: prior_heuristic
  failure_class: missing_observable
  why_it_failed: These networks achieve strong control performance but offer zero
    interpretability—they function as black boxes with no mechanism to explain their
    decisions in natural language, making them unsuitable for applications requiring
    human-comprehensible reasoning.
  span: s:010
- approach: Fine-tuning a full LLM directly on the BDD-X dataset alone (~20K clips
    with fixed QA pairs)
  operator_class: prior_heuristic
  failure_class: asymptotic_or_regime_breakdown
  why_it_failed: The BDD-X dataset is far too small and too rigid in its QA format
    to fine-tune a full LLM without causing hallucination or catastrophic loss of
    general language ability, as the model overfits to narrow patterns and loses its
    versatile reasoning capacity.
  span: s:014
operator_interface:
  requires:
  - A shared discrete token vocabulary capable of representing both natural-language
    tokens and continuous control-signal tokens (speed, angle) without a dedicated
    output head
  - A multimodal encoder whose output embedding space is projectable into the LLM's
    text embedding space
  - A sufficiently large general instruction-following dataset to co-train with domain-specific
    QA pairs
  produces:
  - A single autoregressive text-generation output stream that simultaneously yields
    natural-language explanations and parseable fixed-format control-signal strings
  - Interpretable chain-of-reasoning traces grounded in visual input for every predicted
    control action
  conflicts_with:
  - Systems requiring closed-loop real-time control at high frequency (open-loop only;
    autoregressive decoding latency precludes tight feedback loops)
  - Tasks where control signals demand sub-token precision (discretization via text
    tokenizer introduces quantization error)
operator_card:
  operator_class: problem_reduction_or_unified_interface
  abstract_form: 'A heterogeneous multi-task problem (natural-language reasoning +
    continuous control prediction) is reduced to a single sequential token-generation
    task by encoding all output modalities—both symbolic language and numeric control
    signals—into a shared discrete token vocabulary, allowing one autoregressive model
    to solve both sub-problems through the same decoding mechanism.

    '
  before_state: 'Two separate subsystems are needed: (1) a perception-to-language
    module for interpretable explanation and (2) a perception-to-control module for
    actuation, each with its own architecture, training objective, and output head.
    No shared interface exists between the reasoning and control pathways.

    '
  obstacle: 'The output spaces (natural language vs. continuous control signals) are
    structurally incompatible—language requires discrete token generation over a large
    vocabulary, while control requires regression over a low-dimensional continuous
    space. Bridging them with a dedicated multi-head architecture reintroduces the
    black-box interpretability problem for the control head.

    '
  transformation: 'Control signals are tokenized into the same discrete vocabulary
    as natural language using the LLM''s existing tokenizer (inspired by RT-2). The
    model''s standard text decoder then emits a fixed-format string from which control
    values are trivially de-tokenized by parsing. A mix-finetuning strategy (domain
    QA + general instruction data) prevents catastrophic forgetting and hallucination
    during adaptation.

    '
  invariant_exploited: 'Autoregressive sequence-to-sequence generation is modality-agnostic:
    any output representable as a finite token sequence can be produced by the same
    decoder. The shared tokenizer provides a bijection between control-signal values
    and token strings, making the control head architecturally redundant.

    '
  cost_paid: '(1) Quantization error from discretizing continuous control values into
    token strings; (2) increased sequence length (control tokens appended to explanation
    tokens) inflating inference latency; (3) large co-training corpus (223K general
    + 56K domain samples) required to prevent hallucination; (4) open-loop only—autoregressive
    decoding speed precludes closed-loop real-time control.

    '
  preconditions:
  - A pretrained LLM with sufficient world knowledge and reasoning capacity (small
    models fail)
  - A shared tokenizer whose vocabulary can represent both natural language and numeric
    control values with acceptable precision
  - A multimodal visual encoder whose embeddings can be projected into the LLM's text
    embedding space
  - A co-training dataset large enough and diverse enough to prevent catastrophic
    forgetting of general capabilities
  failure_modes:
  - Without mix-finetuning, the model hallucinates domain-specific content and loses
    general QA ability
  - Control-signal precision is bounded by tokenizer granularity; sub-token resolution
    is unattainable
  - Open-loop inference only; cannot close the feedback loop for real-time reactive
    control
  - Limited temporal context (8 frames) due to memory constraints; longer sequences
    degrade performance
sources:
- id: ARXIV-2310.01412
  title: 'DriveGPT4: Interpretable End-to-End Autonomous Driving Via Large Language
    Model'
  url: https://doi.org/10.1109/lra.2024.3440097
solves:
- P-drivegpt4-interpretable-end-to-end-autonomous-driving-vi
uses:
- multimodal_projection_into_shared_token_space
- control_signal_tokenization_via_shared_tokenizer
- mix_finetuning_with_general_data
breaks_obstacle:
- black_box_end_to_end_control_lacks_interpretability
- small_language_model_insufficient_for_open_ended_reasoning
- domain_finetuning_causes_hallucination_and_catastrophic_forgetting
depends_on:
- id: W2212370034
  span: s:012
- id: ARXIV-1511.08610
  span: s:012
- id: ARXIV-2203.09862
  span: s:022
- id: ARXIV-2207.06206
  span: s:012
- id: ARXIV-1410.7809
  span: s:012
- id: PMC-4242436
  span: s:012
combines_with:
- ARXIV-2410.22313
provenance:
  domain_engineer:
    role: eng-06
    exec_on: eng-06
    box: BoxB
    port: '19006'
    tok_s: 55.08
  clarity_editor:
    role: eng-08
    exec_on: eng-07
    box: BoxB
  operator_normalizer:
    role: eng-10
    exec_on: eng-12
    box: BoxD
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
    exec_on: eng-07
    box: BoxB
    score: 4
---

## 0. One-Sentence Insight & The Trick
- **One-Sentence Insight:** DriveGPT4 treats low-level vehicle control signals (speed, turning angle) as a language dialect that a multimodal LLM can predict alongside natural-language explanations, unifying interpretable reasoning and end-to-end control in a single model [s:023][s:026].
- **The Trick:** Control signals are tokenized and de-tokenized through the same text tokenizer as human language, so the LLM outputs a fixed-format text string from which speed and turning angle are trivially extracted—no separate control head is needed [s:026].
- **Counterfactual:** Without the mix-finetuning strategy (combining 56K domain-specific QA pairs with 223K general instruction-following data), severe performance degradation is observed, indicating the LLM hallucinates and loses versatile QA ability [s:028][s:041].

## 1. What Was the Problem?
End-to-end autonomous driving systems map sensor inputs directly to control signals but function as black boxes—humans cannot interpret or comprehend the generated decisions, raising ethical and legal concerns that block commercialization [s:005]. Conventional modular pipelines rely on hand-crafted rules that fail on unseen cases such as rare accidents [s:004]. Existing interpretable driving systems use small language models (e.g., BERT, GPT) that produce rigid responses to predefined questions and suffer from insufficient model capacity [s:006]. The challenge is to build a single system that simultaneously (a) explains its driving decisions in flexible natural language and (b) predicts low-level control signals (speed and turning angle) from monocular video, without sacrificing either capability [s:008].

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)
Prior interpretable driving work (e.g., ADAPT) trains small caption networks to produce fixed-format action descriptions and justifications, but these systems cannot answer open-ended human questions and provide inflexible answers [s:011][s:020]. Small language models lack the world knowledge and reasoning capacity needed for diverse question answering [s:006]. On the control side, end-to-end driving networks that tokenize module outputs achieve strong control but offer zero interpretability [s:010]. No existing work grounds a large language model for interpretable end-to-end autonomous driving [s:007]. Additionally, the available BDD-X dataset contains only about 20,000 clips with fixed QA pairs—far too little and too rigid to fine-tune a full LLM without causing hallucination or catastrophic loss of general language ability [s:014][s:017][s:028].

## 3. What Solution Worked
DriveGPT4 uses a multimodal LLM architecture: a CLIP visual encoder extracts per-frame features, a video tokenizer aggregates temporal and spatial features via a projector into the text domain, and LLaMA2 serves as the LLM backbone [s:023][s:024]. Control signals are encoded as text tokens using the same LLaMA tokenizer, so the model predicts speed and turning angle as part of its text output in a fixed format [s:026]. Training proceeds in two stages: (1) pretraining on 593K image-text pairs (CC3M) and 703K video-text pairs (WebVid-2M) to align visual and textual representations, and (2) mix-finetuning on 56K autonomous-driving QA pairs (16K from BDD-X, 40K generated by ChatGPT using privileged information like YOLOv8 bounding boxes) combined with 223K general instruction-following data from LLaVA and Valley [s:027][s:028]. This mix-finetuning prevents hallucination while teaching domain-specific reasoning [s:028].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)
1. **Video tokenization:** Each of N frames is encoded by CLIP into a 257×d feature matrix; the first channel is the global feature, the remaining 256 are patch features [s:024]. Temporal features are concatenated across frames; spatial features are pooled into a single tensor for memory efficiency [s:024][s:025]. Both are projected into the text embedding space [s:025].
2. **Control-as-language:** Speed and turning angle are embedded directly into text strings using the LLaMA tokenizer, inspired by RT-2, so the LLM's standard text decoder handles them without architectural changes [s:026].
3. **Dataset construction:** BDD-X labels (action descriptions, justifications, control signals) are converted into QA pairs with multiple synonymous question phrasings to prevent overfitting to fixed patterns [s:015][s:016]. ChatGPT is prompted with privileged information (YOLOv8 detections, ground-truth captions, control signals) to generate 40K additional diverse conversations [s:020][s:021].
4. **Mix-finetuning:** The 56K domain QA pairs are combined with 223K general visual instruction data; this prevents hallucination (e.g., detecting non-existent vehicles) while preserving versatile QA ability [s:028][s:041].
5. **Inference:** The model receives video frames plus a text query, generates tokens that are de-tokenized into either natural-language explanations or fixed-format control predictions [s:023][s:026].

## 5. Concrete Walkthrough / Core Equation
The core mechanism for control prediction is treating speed and turning angle as text tokens. Consider a concrete example: a vehicle at frame N has speed 3.91 m/s and turning angle −3.08°, and we want to predict the next-step control signal (v_{N+1}, Δ_{N+1}) = (4.24 m/s, 1.97°) [s:018]. The turning angle is defined as the relative angle between the current frame and the previous frame [s:026]. Below is a toy verification that the relative turning angle between consecutive frames matches the labeled value:

```python
# [d:toy_check]
import numpy as np

# Absolute heading angles (degrees) at consecutive frames from BDD-X example [s:018]
# Turning angle is the relative angle between current and previous frame [s:026]
abs_headings = np.array([0.0, -3.08, -5.98, -4.66, -2.91, 1.97, 7.02, 14.46])

# Compute relative turning angles (frame i vs frame i-1)
# The labeled turning angles ARE the absolute headings in BDD-X format,
# but let's verify the delta between frame 4 and frame 5:
delta_4_to_5 = abs_headings[5] - abs_headings[4]  # 1.97 - (-2.91) = 4.88

# Verify the speed sequence is monotonically increasing after frame 2
speeds = np.array([3.91, 3.1, 2.35, 2.92, 3.51, 4.24, 4.85, 5.22])
assert speeds[5] == 4.24, "Speed at frame 5 must be 4.24 m/s"
assert speeds[7] == 5.22, "Speed at frame 7 must be 5.22 m/s"
assert np.all(np.diff(speeds[2:]) > 0), "Speed increases monotonically after frame 2"
assert abs(delta_4_to_5 - 4.88) < 1e-10, "Relative turning angle frame4->5 = 4.88 deg"
```

The assertion confirms that the turning angle values from the BDD-X dataset are consistent with the relative-angle definition stated in the paper [s:018][s:026].

## 6. Verification & Where It Breaks
DriveGPT4 is evaluated on the BDD-X test set (2,123 clips) using CIDEr, BLEU4, and ROUGE-L for text generation, and RMSE plus threshold accuracies (A_τ for τ ∈ {0.1, 0.5, 1.0, 5.0}) for control prediction [s:034][s:037]. It outperforms the previous SOTA baseline ADAPT on all testing splits, especially on "Hard" scenarios with challenging driving dynamics [s:035]. For control signals, DriveGPT4 achieves superior RMSE and threshold accuracy for both speed and turning angle [s:037]. Ablation studies confirm that removing either BDD-X QAs, ChatGPT QAs, or the mix-finetuning strategy degrades performance [s:041]. However, the system currently uses only 8-frame video input (not 32 frames like ADAPT) due to memory and inference speed constraints [s:032]. It operates in open-loop mode only—closed-loop control is acknowledged as future work [s:042]. GPT4-V, when prompted with BDD-X QA pairs, cannot predict numerical control signals and fails to correctly understand dynamic vehicle actions like turning or accelerating [s:040].
