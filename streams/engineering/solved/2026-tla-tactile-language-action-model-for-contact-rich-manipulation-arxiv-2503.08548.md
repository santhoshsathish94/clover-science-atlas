---
schema_version: '2.1'
id: ARXIV-2503.08548
kind: solved_problem
title: 'TLA: tactile-language-action model for contact-rich manipulation'
year: 2026
streams:
- engineering
solved_by: Human
epistemic_status: benchmark
distillation_status: trusted
source_tier: A
license: cc-by-nc-sa
source_sha256: 85fd5204aa684455658323af46aa4ffa4f0443275b12effbf1d24df553ae67cb
one_sentence_insight: TLA packs sequential tactile frames into a single spatial grid
  image so a frozen vision encoder and a fine-tuned language model can generate contact-rich
  robot actions from touch and language.
the_trick: Eight left and right fingertip tactile frames captured at four timestamps
  are arranged into a 3×3 grid with a white filler image, resized to 616×616, and
  fed through a frozen ViT whose 1936 output tokens are compressed by an MLP into
  a single token. This temporal-to-spatial compression lets the vision encoder extract
  tactile features without any temporal modeling, while a separate integer-scaling
  trick converts continuous robot actions into whole numbers that Qwen2's tokenizer
  can represent without overwriting rare tokens.
counterfactual: Without the composite tactile representation, the frozen ViT cannot
  extract meaningful tactile features from a sequence of frames, and the policy degrades
  toward task-specific imitation learning that fails on unseen clearances and peg
  geometries. Without the integer action-target scaling, Qwen2's numeric tokenizer
  would encode each decimal digit individually, making direct numeric token prediction
  unreliable.
enabling_conditions:
- A curated tactile-action instruction dataset of 24k pairs linking tactile image
  sequences to robot adjustment actions for peg-in-hole assembly
- A frozen Qwen2-VL vision encoder whose pretrained patch-level features transfer
  to tactile images without temporal fine-tuning
- LoRA fine-tuning of Qwen2 7B with next-token prediction loss on ground-truth integer-scaled
  action tokens
- Action clipping and a fixed scale ratio (δ = 1 mm) to stabilize the mapping from
  continuous pose errors to discrete integer targets
problem_structure:
  objects: Sequential tactile image pairs (left and right fingertip) captured at four
    timestamps during contact-rich peg-in-hole assembly, paired with language instruction
    tokens and continuous 3-dimensional robot adjustment actions (Δx, Δy, Δrz).
  unknown: A mapping from tactile observation sequences plus a language task description
    to a 3-dimensional robot action vector that reduces peg-hole pose misalignment.
  constraints: Tactile images are 2D and represent information parallel to the gripper
    well but poorly represent information perpendicular to it. Actions are clipped
    to improve stability. The tactile encoder is frozen, so all adaptation must flow
    through the language model. Qwen2's tokenizer encodes numbers digit-by-digit,
    constraining the action-target representation to integers.
  objective: Minimize L1 distance between predicted and ground-truth robot actions
    while maximizing goal convergence rate (correct Δx, Δy, Δrz) and assembly success
    rate across seen and unseen peg-hole clearances and geometries.
  regime: Contact-rich fine assembly with sub-millimeter clearances (down to 1.0 mm),
    random initial misalignment in x, y, and z-rotation, and generalization to out-of-distribution
    peg shapes and clearances not seen during training.
  invariants: Each tactile observation consists of exactly eight images (left and
    right fingertips at four timestamps). The composite grid layout (3×3 with one
    white filler) is fixed. The scale ratio and clipping bounds are constant across
    training and inference, preserving the deterministic algebraic identity between
    raw and integer-scaled actions.
failed_attempts:
- approach: Vision-language-action models (RT-2, RoboFlamingo, OpenVLA, GR-1, GR-2,
    RDT-1B, PI)
  operator_class: prior_heuristic
  failure_class: missing_observable
  why_it_failed: These models rely exclusively on visual input and lack tactile sensing,
    limiting them to simple push, pull, and grasp-and-place tasks where visual perception
    suffices and contact-rich feedback is unnecessary.
  span: s:010
- approach: Tactile-language models that exclude robotic actions or treat tactile
    as supplementary
  operator_class: prior_heuristic
  failure_class: expressiveness_bottleneck
  why_it_failed: Existing tactile-language work either omitted robot action generation
    entirely, treated tactile signals as a secondary modality, or focused only on
    perception and pick-and-place grasping, leaving the problem of contact-rich policy
    training unaddressed.
  span: s:005
- approach: Direct numeric token prediction of continuous robot actions via Qwen2's
    native tokenizer
  operator_class: prior_heuristic
  failure_class: ill_conditioning
  why_it_failed: Qwen2's tokenizer encodes each digit of a number individually, so
    robot actions containing many decimal places produce long, fragile token sequences
    that the language model struggles to predict accurately without integer scaling.
  span: s:022
operator_interface:
  requires:
  - Sequential tactile observations available as a fixed-length temporal window of
    2D sensor frames from multiple sensing sites
  - A frozen pretrained vision encoder (ViT) with fixed patch-size tokenization that
    cannot natively process temporal sequences
  - A pretrained autoregressive language model with integer-token numerical encoding
    (not subword-decimal)
  - Ground-truth continuous action targets that can be linearly rescaled and rounded
    to integers without information loss below the quantization threshold
  produces:
  - A single composite token encoding the full temporal tactile history, compatible
    with the frozen vision encoder's token vocabulary
  - Discrete integer action tokens predictable by next-token prediction in the language
    model, de-tokenizable to continuous commands at inference
  - Language-conditioned policy output mapping tactile observations plus instruction
    text to executable action sequences
  conflicts_with:
  - Tasks requiring sub-quantization-resolution action precision where the scaling-and-rounding
    step discards critical information
  - Sensing modalities where information is predominantly perpendicular to the sensor
    array plane (2D tactile images poorly represent out-of-plane geometry)
  - Domains where the frozen vision encoder's inductive biases (natural-image statistics)
    are misaligned with the tactile sensor's noise and feature distribution
operator_card:
  operator_class: dimensional_lifting
  abstract_form: 'A fixed-length temporal sequence of low-dimensional sensor frames
    is lifted into a single spatial composite image, encoded by a frozen vision encoder
    into a compressed token, and paired with a language-conditioned autoregressive
    model that maps continuous actions to discrete integer tokens via linear rescaling
    and rounding.

    '
  before_state: 'A temporal stream of 2D sensor observations from multiple sensing
    sites, a language instruction, and a continuous action space that must be mapped
    to actions; no existing representation bridges the temporal sensor stream to the
    frozen encoder''s spatial input format or the language model''s discrete token
    output format.

    '
  obstacle: 'Two structural incompatibilities block direct solution: (1) the frozen
    vision encoder expects a single spatial image but receives a temporal sequence
    of sensor frames, and (2) the autoregressive language model''s tokenizer encodes
    numbers digit-by-digit, making direct prediction of continuous-valued actions
    with many decimals unreliable.

    '
  transformation: 'Temporal-to-spatial lifting: N_t timestamps × N_sites sensor frames
    are arranged into a fixed-grid composite 2D image (adding a spatial dimension
    to encode time), resized to the encoder''s expected resolution, and passed through
    the frozen ViT; an MLP then compresses the resulting patch-token grid to a single
    token. Simultaneously, continuous action targets are linearly rescaled by a fixed
    ratio and rounded to integers, converting the action prediction problem into integer
    next-token prediction compatible with the language model''s numerical tokenizer.

    '
  invariant_exploited: 'The frozen ViT''s patch-based tokenization is invariant to
    the semantic content of the image grid, so arranging temporal frames spatially
    preserves all per-frame information within the encoder''s receptive field; the
    integer-token encoding exploits the language model''s digit-by-digit numerical
    tokenizer, which represents any integer exactly without subword fragmentation.

    '
  cost_paid: '(1) Temporal resolution is capped at the fixed grid size (N_t timestamps);
    longer histories require larger grids or multiple composite images, increasing
    token count. (2) Action precision is quantized to the inverse of the scaling ratio;
    sub-quantization corrections are lost. (3) The frozen encoder cannot be adapted
    to tactile-specific features, limiting representational capacity for out-of-distribution
    sensor geometries. (4) The composite grid wastes spatial real estate on filler
    images when the number of sensing sites does not fill the grid.

    '
  preconditions:
  - Tactile observations are available as a fixed-length window of 2D frames from
    a small number of sensing sites
  - A pretrained vision encoder with fixed patch-size tokenization exists and its
    features are sufficient (or near-sufficient) for the tactile modality
  - Continuous action targets can be linearly rescaled to integers within the language
    model's numerical vocabulary without unacceptable precision loss
  - A language-conditioned instruction dataset pairing sensor observations with action
    labels exists for fine-tuning
  failure_modes:
  - When critical task information lies in a dimension orthogonal to the 2D sensor
    plane, the composite spatial encoding cannot represent it, causing systematic
    action errors along that axis
  - When the required action precision is finer than the quantization step (1/scale
    ratio), rounding errors accumulate and degrade task success below acceptable thresholds
  - When the frozen vision encoder's pretrained features are poorly aligned with the
    tactile sensor's noise structure or feature distribution, the single compressed
    token loses discriminative information
  - When the temporal window length must vary per task or episode, the fixed-grid
    composite encoding cannot adapt without architectural changes
sources:
- id: ARXIV-2503.08548
  title: 'TLA: tactile-language-action model for contact-rich manipulation'
  url: https://doi.org/10.55092/rl20260001
solves:
- P-tla-tactile-language-action-model-for-contact-rich-manip
uses:
- tactile-temporal-to-spatial-composite-encoding
- frozen-encoder-mlp-token-compression
- continuous-action-integer-token-quantization
breaks_obstacle:
- temporal-tactile-stream-incompatible-with-frozen-vision-encoder
- continuous-action-space-incompatible-with-discrete-token-prediction
- tactile-language-action-gap-in-contact-rich-manipulation
depends_on: []
combines_with:
- ARXIV-2508.08706
- ARXIV-2507.17294
provenance:
  memory_snapshot_sha: 6f641d0214bd
  domain_engineer:
    role: eng-06
    exec_on: eng-17
    box: BoxE
    port: '19017'
    tok_s: 56.84
  clarity_editor:
    role: eng-08
    exec_on: eng-00
    box: BoxA
  operator_normalizer:
    role: eng-10
    exec_on: eng-00
    box: BoxA
  intake_triage:
    role: eng-11
    exec_on: eng-01
    box: BoxA
  faithfulness_auditor:
    role: eng-18
    exec_on: eng-06
    box: BoxB
    score: 5
  blind_critic:
    role: eng-16
    exec_on: eng-06
    box: BoxB
    score: 4
experimental_model: physical_or_computational_experiment
---

## 0. One-Sentence Insight & The Trick
- **One-Sentence Insight:** TLA converts sequential tactile feedback into a single composite spatial image so a frozen vision encoder and a fine-tuned Qwen2 7B language model can generate contact-rich robot actions from language-conditioned tactile observations [s:008][s:018][s:021].
- **The Trick:** The key engineering move is temporal-to-spatial compression: eight left/right fingertip tactile frames at four timestamps are arranged into a 3×3 grid, resized to 616×616, encoded by ViT, and compressed to one token by an MLP [s:019][s:020].
- **Counterfactual:** Without this composite tactile representation and language grounding, the policy would remain closer to task-specific imitation learning, which the paper reports is outperformed by TLA in action generation, action accuracy, and generalization [s:002][s:009][s:031].

## 1. What Was the Problem?
The problem was language-conditioned robotic manipulation in contact-rich tasks, where a robot must use tactile feedback to adjust contact pose during fine assembly rather than merely perceive objects visually [s:003][s:004]. In fingertip peg-in-hole assembly, the gripper grasps a peg, moves to a hole with random misalignment in x, y, and rotation around z, attempts insertion, and records tactile images when collision occurs [s:015]. The missing resources were a tactile-action instruction dataset for contact-rich manipulation and a tactile-language-action model that could map tactile observations plus language to executable robot actions [s:005][s:007]. The paper therefore built a dataset of 24k tactile action instruction pairs for fingertip peg-in-hole assembly and trained TLA to output 3-dimensional robot actions [s:002][s:013].

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)
Prior vision-language-action models such as RT-2, RoboFlamingo, OpenVLA, GR-1, GR-2, RDT-1B, and PI were described as vision-based and limited to simple push, pull, and grasp-and-place tasks [s:010]. Tactile-language work either excluded robotic actions, treated tactile as supplementary, or focused on perception-only and pick-and-place grasping, leaving contact-rich policy training unaddressed [s:005][s:012]. The sensing bottleneck was not raw tactile data alone, but converting continuously changing tactile images into a representation that a language model could fuse with instructions and turn into actions [s:018][s:019]. The action bottleneck was also practical: Qwen2’s tokenizer encodes numbers individually, while robot actions contain many decimals, making direct numeric token prediction harder [s:022][s:023].

## 3. What Solution Worked
TLA is built on Qwen2-VL, using a Vision Transformer to encode tactile input and Qwen2 to understand multimodal information and generate text [s:018]. The tactile encoder receives left and right fingertip images at timestamps t=0,1,2,3, arranged as eight images in a 3×3 grid with a white filler image and resized to 616×616 [s:019]. After ViT encoding with patch size 14, the input produces 1936 tactile tokens, and an MLP compresses the 2×2 tactile feature range to a single token [s:020]. The language model receives tactile tokens and language tokens, then predicts robot actions as text tokens [s:021][s:025]. During training, the tactile encoder is frozen and Qwen2 7B is fine-tuned with LoRA using next-token prediction loss on ground-truth actions [s:024].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)
1. The task setup creates peg-in-hole assembly episodes with random x-axis, y-axis, and z-axis rotation misalignment; failed downward attempts record tactile image sequences and infer adjustment actions [s:015].
2. The dataset stores tactile image sequences and peg-hole pose errors, then creates action labels from pose errors with clipping to improve policy stability and δ set to 1 mm [s:016].
3. Each training example is converted into an instruction format with dialogue tokens, vision tokens for tactile images, text task description, and ground-truth robot actions [s:017].
4. The tactile encoder converts temporal tactile variation into a spatial composite image, allowing the frozen ViT to extract tactile features without temporal modeling inside the encoder [s:019][s:024].
5. The action target is simplified by scaling raw actions with a ratio and rounding to integers, preserving Qwen2’s numerical encoding scheme instead of overwriting rare tokens [s:022][s:023].
6. At inference, TLA predicts action probability distributions from tactile observations and instruction text, uses beam search until an end token, and de-tokenizes generated text into floating-point robot commands [s:025].
7. Empirically, TLA achieved over 85% success rate on previously unseen assembly clearances and peg shapes, and the paper reports a 78% reduction in x-direction L1 compared with the second-best method [s:002][s:009][s:031].

## 5. Concrete Walkthrough / Core Equation
The core action-target equation is A_gt = A_raw · s, where ground-truth action, raw action, and scale factors are all in R³ [s:023]. The paper also states that actions are scaled by a ratio and rounded to integers so Qwen2’s numeric tokenizer does not encode many decimals [s:023]. For a toy check, use fixed raw actions and a fixed scale vector, then verify that element-wise scaling followed by rounding matches the expected integer action tokens [d:toy_check]. This checks only the deterministic algebraic identity from the paper, not a stochastic policy rollout or optimization loop [d:toy_check].
```python
# [d:toy_check]
import numpy as np

A_raw = np.array([0.012, -0.008, 0.004], dtype=np.float64)
s = np.array([50.0, 50.0, 50.0], dtype=np.float64)

A_gt_float = A_raw * s
A_gt_int = np.round(A_gt_float)

expected_float = np.array([0.6, -0.4, 0.2], dtype=np.float64)
expected_int = np.array([1.0, 0.0, 0.0], dtype=np.float64)

assert np.allclose(A_gt_float, expected_float, atol=1e-6)
assert np.array_equal(A_gt_int, expected_int)
```

## 6. Verification & Where It Breaks
Verification used a single-peg split with 8k square peg insertion data, split into 6k training and 2k test samples, where each sample contains 8 tactile images from left and right fingertips over time length 4 [s:030]. The reported metrics were Goal Convergence Rate for correct x, y, and rz actions and L1 distance for action prediction error [s:029]. TLA showed more correct actions than baselines and reduced x-direction L1 by 78% compared with the second-best method [s:031]. In multi-peg tests, TLA achieved the lowest L1 error on seen pegs and maintained OOD performance closely aligned with ID performance [s:034]. In assembly tests, TLA surpassed the second-best method by 50% in success rate and remained superior even at 1.0 mm clearance [s:038]. The main failure mode is y-axis perception: 2D tactile images represent information parallel to the gripper well but poorly represent information perpendicular to the gripper, and triangular pegs have smaller allowable y-axis deviation [s:032][s:040].
