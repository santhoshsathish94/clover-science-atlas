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
one_sentence_insight: Encoding vehicle control signals as text tokens lets a single
  multimodal LLM output both human-readable driving explanations and numerical commands
  in one forward pass.
the_trick: Speed and turning angle are tokenized using the same LLaMA text tokenizer
  as natural language, so the model predicts them identically to words without a separate
  regression head. A mix-finetuning strategy jointly trains on 56K domain-specific
  driving instruction samples and 223K general visual instruction-following samples,
  preserving the model's broad QA ability while teaching driving-specific knowledge.
counterfactual: Without the 223K general instruction-following data, severe performance
  degradation is observed, indicating that domain-only fine-tuning destroys the model's
  versatile question-answering capabilities. Without control-as-language tokenization,
  a separate prediction head would be needed, breaking the unified single-pass architecture.
enabling_conditions:
- CLIP-based video tokenizer with temporal and spatial feature pooling compresses
  multi-frame visual input into compact representations projectable into text space.
- RT-2 insight that low-level control signals occupy the same representational domain
  as text tokens, validated for driving speed and steering angle.
- ChatGPT-generated privileged-information conversations (40K samples) augment limited
  BDD-X labels to provide diverse multi-round driving scenario dialogues.
- Two-stage training (pretraining on 593K image-text and 703K video-text pairs, then
  mix-finetuning) aligns video-text representations before domain adaptation.
problem_structure:
  objects: Multi-frame video sequences from a forward-facing dashcam, low-level vehicle
    control signals (speed in m/s, turning angle in degrees), and free-form natural
    language queries about the driving scenario.
  unknown: A joint mapping from video frames to (a) numerical next-frame control signals
    (speed, turning angle) and (b) natural language explanations and answers to arbitrary
    user questions about the scene.
  constraints: Control signals must be predicted in a fixed numerical format tokenizable
    by a text tokenizer. The model must handle open-ended queries, not just predefined
    templates. Only 8-frame video windows are available due to memory and inference
    speed constraints.
  objective: Minimize RMSE on predicted control signals while maximizing text generation
    quality (CIDEr, BLEU4, ROUGE-L) and threshold accuracy across Easy, Medium, and
    Hard BDD-X splits.
  regime: Open-loop evaluation on dashcam video at moderate speeds with 8-frame temporal
    windows; the problem lives in a supervised fine-tuning regime with approximately
    279K total instruction samples.
  invariants: Speed and turning angle are continuous physical quantities that must
    remain within realistic vehicle operating ranges. The text tokenizer's vocabulary
    and encoding scheme are fixed and shared between language and control outputs.
failed_attempts:
- approach: Small language models (BERT, GPT) in interpretable driving systems like
    ADAPT
  operator_class: prior_heuristic
  failure_class: expressiveness_bottleneck
  why_it_failed: Small language models had limited capacity, producing rigid responses
    to predefined questions only, and could not handle open-ended human queries about
    the driving scenario.
  span: s:006
- approach: Rule-based modular autonomous driving systems
  operator_class: prior_heuristic
  failure_class: discontinuity_or_nondifferentiability
  why_it_failed: Conventional modular systems relied on hand-crafted rules that fail
    abruptly when encountering unseen cases such as rare accidents, with no graceful
    degradation.
  span: s:004
- approach: Pure black-box end-to-end driving systems
  operator_class: prior_heuristic
  failure_class: missing_observable
  why_it_failed: End-to-end systems that directly predicted paths and controls lacked
    any interpretability layer, functioning as pure black boxes with no way for humans
    to comprehend or verify the generated decisions.
  span: s:005
- approach: Existing multimodal LLMs applied to driving (DriveLikeHuman, NuPrompt)
  operator_class: prior_heuristic
  failure_class: expressiveness_bottleneck
  why_it_failed: DriveLikeHuman was limited to simple simulation scenes, while NuPrompt
    focused only on object tracking without addressing end-to-end control or action
    reasoning, leaving no unified architecture for video, free-form QA, and numerical
    control simultaneously.
  span: s:012
operator_interface:
  requires:
  - A pretrained large autoregressive sequence model with a fixed text de-tokenizer
    (vocabulary covering both natural language and discretized continuous control
    values)
  - A visual encoder producing fixed-dimensionality patch embeddings that can be projected
    into the text embedding space via a learned linear or MLP projector
  - A mixed training corpus containing both domain-specific task samples and general
    instruction-following samples to prevent catastrophic forgetting of general QA
    ability
  produces:
  - A single forward pass yielding both natural-language explanations and discretized
    numerical control signals from the same autoregressive decoder, with no separate
    regression or classification head
  - Open-ended question-answering capability over the visual scene beyond predefined
    templates, leveraging the LLM's world knowledge
  conflicts_with:
  - Tasks requiring closed-loop real-time control feedback (open-loop prediction only;
    no causal feedback loop from predicted action to subsequent observation)
  - Domains where control signals cannot be meaningfully discretized into the text
    tokenizer's vocabulary granularity (continuous high-precision control with fine
    resolution)
operator_card:
  operator_class: problem_reduction_or_unified_interface
  abstract_form: 'A heterogeneous output space (natural language tokens + discretized
    continuous control signals) is reduced to a single token sequence in a shared
    vocabulary, allowing one autoregressive sequence model to produce both interpretive
    explanations and numerical actions in one forward pass without task-specific output
    heads.

    '
  before_state: 'A multimodal perception-to-action system where interpretability (natural
    language explanation) and control (numerical signal prediction) are handled by
    separate, architecturally distinct modules—a black-box regressor for control and
    a constrained template-based generator for explanation—each with its own training
    objective and inference path.

    '
  obstacle: 'The output spaces of explanation (discrete symbolic tokens from a natural
    language vocabulary) and control (continuous numerical values) are structurally
    disjoint, preventing a single model from producing both without either a separate
    prediction head (breaking unification) or a small-capacity model that cannot handle
    open-ended queries (breaking interpretability breadth).

    '
  transformation: 'Discretize continuous control values into string representations
    that are valid tokens under the existing text de-tokenizer, then concatenate these
    control tokens with natural language tokens into a single target sequence. Train
    a single autoregressive model (with a learned visual projector) on a mixed corpus
    of domain-specific and general instruction-following data so that the model learns
    to generate both explanation tokens and control tokens from the same visual conditioning
    context.

    '
  invariant_exploited: 'The autoregressive sequence model''s token-prediction objective
    is agnostic to the semantic type of each token; any value representable as a finite
    string in the tokenizer''s vocabulary is equally learnable. This exploits the
    closure of the text vocabulary under numeric string encoding, making control prediction
    formally identical to next-token prediction.

    '
  cost_paid: '(1) Quantization error from discretizing continuous control values into
    text tokens—resolution is bounded by the tokenizer''s numeric string granularity.
    (2) Inference latency of autoregressive generation for numerical outputs that
    could otherwise be produced in a single forward pass by a regression head. (3)
    Training cost of maintaining a mixed corpus (56K domain + 223K general samples)
    to prevent catastrophic forgetting. (4) Frame-count limitation (8 frames) due
    to memory and speed constraints of the autoregressive multimodal pipeline.

    '
  preconditions:
  - A pretrained large autoregressive language model with sufficient world knowledge
    and instruction-following capacity (small models fail to produce open-ended explanations)
  - Continuous control signals that can be meaningfully discretized into the text
    tokenizer's vocabulary without unacceptable precision loss
  - A visual encoder whose output dimensionality can be projected into the LLM's embedding
    space via a learned mapping
  - Availability of both domain-specific and general instruction-following training
    data to prevent catastrophic forgetting during fine-tuning
  failure_modes:
  - Open-loop only—no causal feedback from predicted action to subsequent observation,
    so compounding errors in sequential decision-making are unmeasured and potentially
    unbounded
  - Discretization granularity of control values may be insufficient for tasks requiring
    fine continuous precision (e.g., sub-degree steering or sub-cm/s speed control)
  - Removing the general instruction-following data from the mixed corpus causes severe
    degradation of open-ended QA ability (catastrophic forgetting), making the mix-finetuning
    ratio a critical hyperparameter
  - The autoregressive generation of numerical tokens is slower than a direct regression
    head, creating an inference latency bottleneck for real-time applications
sources:
- id: ARXIV-2310.01412
  title: 'DriveGPT4: Interpretable End-to-End Autonomous Driving Via Large Language
    Model'
  url: https://doi.org/10.1109/lra.2024.3440097
solves:
- P-drivegpt4-interpretable-end-to-end-autonomous-driving-vi
uses:
- control-as-token-via-shared-decoder
- mix-finetuning-catastrophic-forgetting-mitigation
breaks_obstacle:
- black-box-control-opaque-to-human-interpretation
- small-lm-rigid-predefined-question-ceiling
depends_on: []
combines_with:
- ARXIV-2409.12514
provenance:
  memory_snapshot_sha: 6b03bf00a24a
  domain_engineer:
    role: eng-06
    exec_on: eng-02
    box: BoxA
    port: '19002'
    tok_s: 56.95
  clarity_editor:
    role: eng-08
    exec_on: eng-15
    box: BoxD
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
    exec_on: eng-05
    box: BoxB
    score: 5
  blind_critic:
    role: eng-16
    exec_on: eng-16
    box: BoxE
    score: 5
experimental_model: physical_or_computational_experiment
---

## 0. One-Sentence Insight & The Trick

- **One-Sentence Insight:** DriveGPT4 treats low-level vehicle control signals (speed, turning angle) as a language dialect that shares the same text de-tokenizer as natural language, enabling a single multimodal LLM to simultaneously produce human-readable driving explanations and numerical control commands in one forward pass [s:023].
- **The Trick:** A mix-finetuning strategy combines 56K domain-specific autonomous-driving instruction samples with 223K general visual instruction-following samples, preventing hallucination while teaching domain knowledge [s:028].
- **Counterfactual:** Without the 223K general instruction-following data, severe performance degradation is observed, indicating that domain-only fine-tuning destroys the model's versatile QA capabilities [s:041].

## 1. What Was the Problem?

End-to-end autonomous driving systems map camera inputs directly to control signals but function as black boxes—humans cannot interpret or comprehend the generated decisions, creating significant ethical and legal concerns that restrict commercialization [s:005]. Conventional modular systems rely on rule-based methods that fail when encountering unseen cases such as rare accidents [s:004]. Prior interpretable approaches used small language models (BERT, GPT) that could only address predefined questions with rigid responses, suffering from insufficient model capacity and unsatisfactory question-answering performance [s:006]. The challenge was to build a system that simultaneously predicts low-level vehicle controls and provides natural language explanations for its actions, handling diverse user queries with the broad world knowledge of a large language model [s:007].

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)

Small language models used in earlier interpretable driving systems (e.g., ADAPT) were constrained by limited capacity, producing rigid responses to predefined questions only [s:006]. These systems could describe vehicle actions and justifications but could not handle open-ended human queries about the driving scenario [s:011]. End-to-end learning-based systems that directly predicted paths and controls lacked any interpretability layer, functioning as pure black boxes [s:005]. Existing multimodal LLMs applied to driving (e.g., DriveLikeHuman) were limited to simple simulation scenes, while others like NuPrompt focused only on object tracking without addressing end-to-end control or action reasoning [s:012]. The core bottleneck was the absence of a unified architecture that could process video, answer free-form questions, and output numerical control signals simultaneously [s:007].

## 3. What Solution Worked

DriveGPT4 uses a video tokenizer based on CLIP visual encoding with temporal and spatial feature pooling, projects visual features into the text domain via a learned projector, and feeds everything into LLaMA2 [s:023][s:024]. Control signals are tokenized using the same LLaMA text tokenizer as natural language, following RT-2's insight that control signals belong to the same domain space as text [s:026]. Training proceeds in two stages: pretraining on 593K image-text pairs (CC3M) and 703K video-text pairs (WebVid-2M) to align video-text representations, then mix-finetuning with 56K autonomous-driving instruction samples plus 223K general instruction-following data [s:027][s:028]. The 56K dataset combines 16K BDD-X QA pairs with 40K ChatGPT-generated conversations about driving scenarios [s:022].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)

1. **Video tokenization:** Each frame is encoded by CLIP into a 257×d feature matrix; the first channel captures global features while 256 channels capture patch features, then temporal and spatial pooling compresses N frames into compact representations projected into text space [s:024][s:025].
2. **Control-as-language:** Speed and turning angle are embedded directly into text using the LLaMA tokenizer in a fixed format, so the LLM predicts them identically to words—no separate regression head is needed [s:026].
3. **Instruction dataset creation:** BDD-X labels (action descriptions, justifications, control signals) are reformulated into three question sets (Q_a, Q_j, Q_c) with multiple synonymous expressions to prevent overfitting to fixed patterns [s:015][s:016].
4. **ChatGPT augmentation:** YOLOv8 detects objects per frame; bounding boxes, control signals, and captions are fed to ChatGPT as privileged information to generate 40K diverse multi-round conversations about driving scenarios [s:021][s:022].
5. **Mix-finetuning:** The projector and LLM are jointly trained on 56K domain + 223K general instruction data, preventing hallucination while preserving general QA ability [s:028].
6. **Evaluation:** DriveGPT4 outperforms ADAPT on all BDD-X testing splits for both text generation and control signal prediction (RMSE and threshold accuracy) [s:035][s:037].

## 5. Concrete Walkthrough / Core Equation

The core control prediction treats speed and turning angle as text tokens. Consider a fixed example from the BDD-X dataset where the ground-truth speed sequence over 8 frames is [3.91, 3.1, 2.35, 2.92, 3.51, 4.24, 4.85, 5.22] m/s and the turning angle sequence is [0.0, −3.08, −5.98, −4.66, −2.91, 1.97, 7.02, 14.46] degrees [s:018]. The model must predict the next-frame control (v₉, Δ₉). We verify the RMSE formula used for evaluation: RMSE = √(mean((v_pred − v_true)²)). Below is a deterministic check using fixed arrays [d:toy_check].

```python
# [d:toy_check]
import numpy as np

# Ground-truth speed sequence from BDD-X example [s:018]
v_true = np.array([3.91, 3.1, 2.35, 2.92, 3.51, 4.24, 4.85, 5.22])

# Hypothetical perfect prediction of next frame (oracle)
v_pred_next = np.array([5.22])  # assume model predicts last value exactly

# Verify RMSE formula: RMSE = sqrt(mean((pred - true)^2))
rmse = np.sqrt(np.mean((v_pred_next - v_true[-1])**2))
assert rmse == 0.0, "Oracle prediction should yield zero RMSE"

# Verify threshold accuracy A_tau: proportion with |error| < tau
errors = np.abs(v_pred_next - v_true[-1:])
tau = 0.1
A_tau = np.mean(errors < tau)
assert A_tau == 1.0, "Perfect prediction must satisfy all thresholds"

# Verify turning angle relative definition: delta = angle[t] - angle[t-1]
angles = np.array([0.0, -3.08, -5.98, -4.66, -2.91, 1.97, 7.02, 14.46])
relative_delta = angles[1:] - angles[:-1]
assert np.allclose(relative_delta[0], -3.08), "First relative delta check"
```

## 6. Verification & Where It Breaks

DriveGPT4 achieves superior results over ADAPT on both text generation (CIDEr, BLEU4, ROUGE-L) and control signal prediction (RMSE, threshold accuracies at τ ∈ {0.1, 0.5, 1.0, 5.0}) across Easy, Medium, and Hard splits of BDD-X [s:034][s:037]. Ablation studies confirm that removing either BDD-X QAs, ChatGPT QAs, or the mix-finetuning strategy causes measurable performance drops [s:041]. Zero-shot generalization is demonstrated on NuScenes and video game environments [s:038]. However, the system currently operates in open-loop mode only—closed-loop vehicle control remains future work [s:042]. The model uses only 8-frame videos due to memory and inference speed constraints, whereas ADAPT uses 32 frames [s:032]. GPT4-V, despite strong general reasoning, cannot predict numerical control signals and fails on dynamic driving actions [s:040]. The ChatGPT-based evaluation score is noted as unstable, requiring averaging over three runs [s:034].
