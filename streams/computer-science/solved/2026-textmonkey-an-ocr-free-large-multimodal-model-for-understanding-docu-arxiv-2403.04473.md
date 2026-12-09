---
schema_version: '2.1'
id: ARXIV-2403.04473
kind: solved_problem
title: 'TextMonkey: An OCR-Free Large Multimodal Model for Understanding Document'
year: 2026
streams:
- computer-science
solved_by: Human
epistemic_status: benchmark
distillation_status: trusted
source_tier: A
license: cc-by-nc-nd
source_sha256: 7a3e0dbb0deb9e8c3cfcd23f9fc1bd3d4a8411bc134067b465ce667378b8e578
raw_observation:
  what_was_getting_in_the_way: Standard CLIP visual encoders are locked to 224×224 or 336×336 pixel inputs,
    which is far too low to resolve the tiny text found in dense documents, causing models to only recognize
    large text while failing on small text entirely [s:006]. Simply cropping high-resolution images into
    windows to boost resolution splits connected words (e.g., "Backup" into "Back" and "up"), destroying
    semantic continuity and spatial coherence [s:006].
  what_changed: The authors introduced Shifted Window Attention with zero-initialization into the CLIP
    encoder to maintain cross-window context at higher resolutions, and added a Token Resampler that uses
    cosine similarity to identify and compress redundant visual tokens before they reach the language
    model [s:007] [s:026].
  what_moved: TextMonkey achieved a 5.2% improvement on Scene Text-Centric tasks, 6.9% on Document-Oriented
    tasks, 2.8% on Key Information Extraction tasks, and set a new high score of 561 on OCRBench [s:011].
one_sentence_insight: High-resolution document understanding requires both cross-window attention to preserve
  semantic continuity across image patches and similarity-based token compression to manage the quadratic
  explosion of visual tokens [s:007] [s:024].
the_trick: Use cosine similarity among image tokens already mapped to language space to identify redundant
  tokens at a 0.8 threshold, then use the remaining unique tokens as queries in cross-attention to aggregate
  all features without information loss [s:024] [s:026]. Shifted Window Attention cyclic-shifts non-overlapping
  448×448 windows toward the top-left to create overlapping regions where self-attention with masking
  enables cross-window information flow, while zero-initialization of MLP layers keeps pre-trained CLIP
  features stable during early training [s:020] [s:021].
counterfactual: Without Shifted Window Attention, cropping strategies would continue to split words and
  lose spatial relationships; without Token Resampler, the token count at 1344 resolution would reach
  2304 tokens with 59.5% redundancy, overwhelming the language model's input capacity [s:006] [s:024].
enabling_conditions:
- Pre-trained CLIP visual encoder whose feature distribution can be preserved via zero-initialization
  of new MLP layers
- Cosine similarity threshold of 0.8 empirically validated to separate redundant from significant tokens
  across resolutions
- Cross-attention mechanism with 2D absolute positional encodings integrated into query-key pairs for
  spatially-aware compression
- Shared image resampler with 256 learnable queries providing a fixed-length bottleneck per window
problem_structure:
  objects: High-resolution document images partitioned into non-overlapping 448×448 pixel windows, each
    subdivided into 14×14 pixel visual tokens; a pre-trained CLIP transformer encoder; a large language
    model with fixed input-length capacity.
  unknown: A compact set of visual feature tokens that preserves semantic content of the full high-resolution
    document while fitting within the language model's input length constraint.
  constraints: CLIP encoder operates at fixed low resolution (224 or 336 pixels); cropping splits connected
    words across boundaries; token count grows quadratically with resolution (2304 tokens at 1344 resolution);
    language model has hard input-length limits; pre-trained CLIP features must not be drastically altered
    during fine-tuning.
  objective: Maximize document understanding accuracy across scene text, document-oriented, and key information
    extraction benchmarks while keeping visual token count manageable and preserving cross-window semantic
    coherence.
  regime: High-resolution document images (448–1344 pixels) where token redundancy ranges from 26.6% at
    448 resolution to 59.5% at 1344 resolution, and the language model operates with a 7.7B parameter
    budget.
  invariants: Pre-trained CLIP feature distribution is preserved through zero-initialization; spatial
    positional information is maintained via 2D absolute positional encodings in query-key pairs; text
    information always precedes associated location details in responses to maintain text-location alignment.
failed_attempts:
- approach: OCR-Model-Driven pipelines (LayoutLM, UDOP, StrucTexT) using external OCR systems
  operator_class: prior_heuristic
  failure_class: combinatorial_blowup
  why_it_failed: These methods depend on external text extraction systems, which increases computational
    resources, extends processing time, and inherits OCR inaccuracies that propagate to downstream tasks
    [s:013] [s:014].
  span: s:013
- approach: OCR-Free methods (Donut, Dessurt, Pix2Struct) without external OCR
  operator_class: prior_heuristic
  failure_class: expressiveness_bottleneck
  why_it_failed: These methods remove the external OCR dependency but still require fine-tuning for specific
    tasks and operate at resolutions insufficient for dense document text [s:015] [s:016].
  span: s:015
- approach: Large multimodal models (LLaVAR, mPLUG-DocOwl, UniDoc) relying on fixed-resolution CLIP encoders
  operator_class: prior_heuristic
  failure_class: expressiveness_bottleneck
  why_it_failed: These models rely on pre-trained CLIP visual encoders with fixed 224 or 336 pixel inputs,
    fundamentally limiting their ability to recognize small text in dense documents [s:006].
  span: s:006
- approach: Cropping/sliding window strategies (UReader, Monkey) to expand input resolution
  operator_class: prior_heuristic
  failure_class: discontinuity_or_nondifferentiability
  why_it_failed: Cropping strategies split related words across window boundaries, destroying semantic
    coherence—for example, "Backup" divided into "Back" and "up" cannot be restored to its original meaning,
    and spatial disjunction breaks text positioning tasks [s:006] [s:019].
  span: s:006
- approach: Simply increasing resolution without token management
  operator_class: prior_heuristic
  failure_class: quadratic_or_superlinear_scaling
  why_it_failed: Increasing resolution without token management causes quadratic growth in token count—at
    1344 resolution, 2304 tokens are generated with 59.5% redundancy—overwhelming language model input
    constraints [s:023] [s:024].
  span: s:024
operator_interface:
  requires:
  - A pre-trained visual encoder with fixed low-resolution input (e.g., 224×224 or 336×336) whose feature
    distribution must be preserved
  - A downstream sequence-consuming model (e.g., language model) with finite input-length capacity
  - Input tokens embeddable into a shared representation space where cosine similarity is meaningful
  produces:
  - A compressed set of semantically unique visual tokens at arbitrarily higher input resolution, with
    cross-window context preserved
  - A token sequence whose length is sub-quadratic in resolution, fitting within downstream model input
    constraints
  conflicts_with:
  - Tasks where every token carries unique fine-grained information and deduplication at the chosen threshold
    would discard essential signal
  - Document structures where redundancy in the embedding space does not correspond to semantic redundancy
    (e.g., highly repetitive but individually meaningful tokens)
operator_card:
  operator_class: divide_and_conquer_or_multiscale
  scale_hierarchy_or_partition: 'Input is partitioned into non-overlapping fixed-size windows at a base
    scale; a cyclic shift creates overlapping windows at a second scale for cross-boundary attention;
    a global downsampled view provides a third coarse scale. Token deduplication then compresses the fine-scale
    token set toward a coarser effective representation.

    '
  abstract_form: 'Partition a high-resolution input into fixed-size blocks processed independently, then
    cyclically shift and re-process to restore cross-block context via masked attention; subsequently
    compress the resulting token set by identifying and removing near-duplicate tokens (via pairwise cosine
    similarity thresholding) and aggregating their information into the remaining unique tokens through
    cross-attention.

    '
  before_state: 'A pre-trained encoder locked to a fixed low-resolution input grid, producing a token
    sequence too coarse to resolve fine-grained local detail, or a cropped high-resolution partitioning
    that fragments semantically connected content across window boundaries.

    '
  obstacle: 'Increasing input resolution to capture fine detail causes (a) semantic fragmentation when
    the input is partitioned into independent windows, and (b) quadratic growth in token count that exceeds
    downstream model input capacity, with a large fraction of tokens being near-duplicates.

    '
  transformation: 'Step 1 — Multiscale partitioning with cross-window attention: slice input into non-overlapping
    blocks, process each independently with the pre-trained encoder, then cyclic-shift blocks to create
    overlapping windows where masked self-attention restores cross-boundary information flow. Zero-initialization
    of added MLP layers (Gaussian for matrix A, zero for matrix B) preserves the pre-trained feature distribution
    during early training. Step 2 — Similarity-based token compression: map tokens into a shared representation
    space, compute pairwise cosine similarity, flag tokens whose maximum similarity to any other token
    exceeds a threshold as redundant, then use the remaining unique tokens as queries in cross-attention
    to aggregate all (including redundant) token features into a compressed output sequence.

    '
  invariant_exploited: 'Near-duplicate tokens in the mapped representation space carry redundant information;
    the unique tokens (those lacking a high-similarity counterpart) form a sufficient query set to recover
    the full information content via cross-attention, exploiting the empirical observation that high-dimensional
    token embeddings of repetitive local patterns cluster tightly under cosine similarity.

    '
  cost_paid: '(1) Additional compute for the cyclic-shift pass and masked cross-window attention (45M
    parameters). (2) A fixed cosine-similarity threshold (0.8) that is empirically tuned and may not be
    optimal across all input types or resolutions. (3) Information loss for any token incorrectly classified
    as redundant when its similarity to a neighbor is high but its individual contribution is non-trivial.
    (4) Cross-attention aggregation is approximate, not lossless in the information-theoretic sense.

    '
  preconditions:
  - The pre-trained encoder's feature distribution can be preserved through zero-initialized additive
    MLP layers during fine-tuning
  - A meaningful similarity metric (e.g., cosine similarity) exists in the mapped representation space
    such that high similarity reliably indicates redundancy
  - The downstream model has a finite input-length budget that motivates token compression
  - The input contains spatially local structure such that non-overlapping block partitioning captures
    most intra-block context
  failure_modes:
  - If the similarity threshold is too low, unique but subtly different tokens are incorrectly merged,
    destroying fine-grained distinctions
  - If the similarity threshold is too high, insufficient compression is achieved and the token count
    still exceeds downstream capacity
  - Cyclic-shift attention assumes that cross-boundary context is local; long-range dependencies spanning
    many windows are not captured by a single shift
  - The approach assumes redundancy in embedding space correlates with semantic redundancy; for inputs
    where semantically distinct tokens happen to cluster (e.g., highly repetitive structured content with
    subtle per-token differences), deduplication may discard essential signal
sources:
- id: ARXIV-2403.04473
  title: 'TextMonkey: An OCR-Free Large Multimodal Model for Understanding Document'
  url: https://doi.org/10.1109/tpami.2026.3653415
solves:
- P-textmonkey-an-ocr-free-large-multimodal-model-for-unders
uses:
- shifted-window-attention-with-zero-init
- cosine-similarity-token-deduplication
- cross-attention-query-aggregation
breaks_obstacle:
- fixed-low-resolution-encoder-blindness
- window-cropping-semantic-fragmentation
- quadratic-token-explosion-at-high-resolution
depends_on: []
combines_with: []
provenance:
  memory_snapshot_sha: b91305fa78ba
  domain_engineer:
    role: eng-01
    exec_on: eng-07
    box: BoxB
    port: '19007'
    tok_s: 63.86
  clarity_editor:
    role: eng-08
    exec_on: eng-07
    box: BoxB
  operator_normalizer:
    role: eng-10
    exec_on: eng-07
    box: BoxB
  intake_triage:
    role: eng-11
    exec_on: eng-07
    box: BoxB
  faithfulness_auditor:
    role: eng-18
    exec_on: eng-09
    box: BoxC
    score: 5
  blind_critic:
    role: eng-16
    exec_on: eng-00
    box: BoxA
    score: 4
---

## 0. One-Sentence Insight & The Trick
- **What Was Getting In The Way:** Standard CLIP visual encoders are locked to 224×224 or 336×336 pixel inputs, which is far too low to resolve the tiny text found in dense documents, causing models to only recognize large text while failing on small text entirely [s:006]. Simply cropping high-resolution images into windows to boost resolution splits connected words (e.g., "Backup" into "Back" and "up"), destroying semantic continuity and spatial coherence [s:006].
- **What Changed:** The authors introduced Shifted Window Attention with zero-initialization into the CLIP encoder to maintain cross-window context at higher resolutions, and added a Token Resampler that uses cosine similarity to identify and compress redundant visual tokens before they reach the language model [s:007] [s:026].
- **What Moved:** TextMonkey achieved a 5.2% improvement on Scene Text-Centric tasks, 6.9% on Document-Oriented tasks, 2.8% on Key Information Extraction tasks, and set a new high score of 561 on OCRBench [s:011].
- **One-Sentence Insight:** High-resolution document understanding requires both cross-window attention to preserve semantic continuity across image patches and similarity-based token compression to manage the quadratic explosion of visual tokens [s:007] [s:024].
- **The Trick:** Use cosine similarity among image tokens already mapped to language space to identify redundant tokens (threshold 0.8), then use the remaining unique tokens as queries in cross-attention to aggregate all features without information loss [s:024] [s:026].
- **Counterfactual:** Without Shifted Window Attention, cropping strategies would continue to split words and lose spatial relationships; without Token Resampler, the token count at 1344 resolution would reach 2304 tokens with 59.5% redundancy, overwhelming the language model's input capacity [s:006] [s:024].

## 1. What Was the Problem?
Extracting key information from documents like tables, forms, invoices, and real-world scene text requires reading small text at high resolution while maintaining semantic understanding of the full document context [s:003]. Traditional two-stage pipelines first run external OCR systems to detect and recognize text, then feed results into a document understanding model, but this approach accumulates errors from the OCR step and introduces engineering complexity by requiring separate OCR models or APIs [s:004]. OCR-Free methods eliminate the external OCR dependency but still face fundamental resolution limitations: pre-trained CLIP encoders operate at 224×224 or 336×336 pixels, which cannot resolve the dense, small text found in documents [s:006]. When methods attempt to increase resolution by cropping images into windows, they inadvertently split connected words across window boundaries, making it impossible to restore original meaning even after feature fusion [s:006]. The spatial disjunction also breaks tasks that depend on text positioning, such as text grounding [s:019]. Additionally, increasing resolution dramatically increases token count—at 1344 resolution, 2304 tokens are generated with 59.5% redundancy—exceeding the input length limits of many language models [s:024].

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)
OCR-Model-Driven methods like LayoutLM, UDOP, and StrucTexT depend on external text extraction systems, which increases computational resources, extends processing time, and inherits OCR inaccuracies that propagate to downstream tasks [s:013] [s:014]. OCR-Free methods like Donut, Dessurt, and Pix2Struct remove the external OCR dependency but still require fine-tuning for specific tasks and operate at resolutions insufficient for dense document text [s:015] [s:016]. Large multimodal models like LLaVAR, mPLUG-DocOwl, and UniDoc rely on pre-trained CLIP visual encoders with fixed 224 or 336 pixel inputs, fundamentally limiting their ability to recognize small text [s:006]. Methods like UReader and Monkey that use cropping strategies to expand input resolution split related words across window boundaries, destroying semantic coherence—for example, "Backup" divided into "Back" and "up" cannot be restored to its original meaning [s:006]. The sliding window technique, while effective for natural scenes with localized content, creates spatial disjunction that breaks text positioning tasks and fragments connected text in documents [s:019]. Furthermore, simply increasing resolution without token management causes quadratic growth in token count, overwhelming language model input constraints [s:023].

## 3. What Solution Worked
TextMonkey addresses these bottlenecks through three integrated mechanisms: Shifted Window Attention with zero-initialization, similarity-based Token Resampler, and text grounding with positional information [s:007] [s:009]. The Shifted Window Attention mechanism slices high-resolution images into non-overlapping 448×448 windows, applies CLIP transformer blocks independently within each window, then cyclic-shifts windows toward the top-left to create new overlapping windows where self-attention computation occurs with masking [s:020]. Zero-initialization of the MLP layers (random Gaussian for weight matrix A, zero for weight matrix B) ensures the image encoder's parameters remain stable during early training, avoiding drastic modifications to pre-trained features [s:021]. The Token Resampler uses cosine similarity among image tokens already mapped to language space to identify redundant tokens at a 0.8 threshold, then employs the remaining unique tokens as queries in cross-attention to aggregate all features, reducing token length while improving performance compared to random queries [s:024] [s:026]. The model also incorporates text spotting, text grounding, and positional information into responses to enhance interpretability and reduce hallucination [s:008] [s:029].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)
1. **Input image division:** The input image is divided into non-overlapping 448×448 pixel window patches using a sliding window module, with each patch further subdivided into 14×14 pixel tokens [s:018].
2. **Per-window processing:** Transformer blocks inherited from pre-trained CLIP process tokens within each window patch independently, maintaining the pre-trained feature distribution [s:018].
3. **Cross-window connection via Shifted Window Attention:** At specific intervals, Shifted Window Attention cyclic-shifts windows toward the top-left, creating new windows where self-attention with masking enables cross-window information flow while maintaining computational efficiency [s:020].
4. **Zero-initialization for stable training:** MLP layers in the attention mechanism use random Gaussian initialization for matrix A and zero initialization for matrix B, ensuring smooth early training without drastic transformation of pre-trained features [s:021].
5. **Global feature extraction:** The input image is also resized to 448×448 and processed by CLIP to extract a global feature, which is combined with sub-image features [s:018].
6. **Image resampler compression:** A shared image resampler with 256 learnable queries uses cross-attention to compress visual features from each window, with 2D absolute positional encodings integrated into query-key pairs [s:022] [s:034].
7. **Token redundancy analysis:** At 448 resolution, 68/256 (26.6%) tokens are redundant; at 896, 571/1024 (55.8%); at 1344, 1373/2304 (59.5%), using cosine similarity threshold of 0.8 [s:024].
8. **Token Resampler filtering:** Unique tokens (those lacking closely similar counterparts) are identified as significant tokens and used as queries in cross-attention to aggregate all features, reducing token count while preserving information [s:025] [s:026].
9. **Language model integration:** Processed visual features are combined with the input question and analyzed by a 7.7B parameter large language model to produce responses [s:018] [s:035].
10. **Positional grounding:** Positional information normalized to a (0, 1000) scale is incorporated into responses, with text information always preceding associated location details to strengthen text-location alignment [s:029] [s:030].

## 5. Concrete Walkthrough / Core Equation
Consider a concrete example of the Token Resampler's similarity-based filtering at 896 resolution, where 1024 tokens are generated and 571 are identified as redundant at a 0.8 cosine similarity threshold [s:024]. The key insight is that tokens with high maximum cosine similarity to other tokens are redundant, while unique tokens (low maximum similarity) carry distinctive information [s:025]. We can verify the cosine similarity computation and threshold-based filtering logic with a small deterministic example [d:toy_check].

```python
# [d:toy_check]
import numpy as np

# Simulate 5 tokens with 4 dimensions each (fixed, deterministic)
tokens = np.array([
    [1.0, 0.0, 0.0, 0.0],  # Token 0: unique direction
    [0.9, 0.1, 0.0, 0.0],  # Token 1: highly similar to Token 0
    [0.0, 1.0, 0.0, 0.0],  # Token 2: unique direction
    [0.85, 0.15, 0.0, 0.0],# Token 3: highly similar to Token 0
    [0.1, 0.0, 0.95, 0.1]  # Token 4: mostly unique
], dtype=np.float64)

# Compute pairwise cosine similarity matrix
norms = np.linalg.norm(tokens, axis=1, keepdims=True)
normalized = tokens / norms
sim_matrix = normalized @ normalized.T

# For each token, find maximum similarity to OTHER tokens
max_sim = []
for i in range(len(tokens)):
    others = np.delete(sim_matrix[i], i)
    max_sim.append(np.max(others))

# Apply threshold 0.8 to identify redundant tokens
threshold = 0.8
redundant = [i for i, sim in enumerate(max_sim) if sim >= threshold]
significant = [i for i, sim in enumerate(max_sim) if sim < threshold]

# Verify: Tokens 0, 1, 3 should be redundant (high mutual similarity)
# Tokens 2, 4 should be significant (unique directions)
assert 0 in redundant and 1 in redundant and 3 in redundant, "Redundant tokens not identified"
assert 2 in significant and 4 in significant, "Significant tokens not identified"
assert len(significant) < len(tokens), "Token reduction failed"
```
[d:toy_check]

## 6. Verification & Where It Breaks
TextMonkey was evaluated across 12 recognized benchmarks, demonstrating a 5.2% improvement in Scene Text-Centric tasks (STVQA, TextVQA, OCRVQA), 6.9% in Document-Oriented tasks (DocVQA, InfoVQA, ChartVQA, DeepForm, Kleister Charity, WikiTableQuestions), and 2.8% in Key Information Extraction tasks (FUNSD, SROIE, POIE) [s:011]. The model achieved 64.3% on DocVQA, 58.2% on ChartQA, and set a new high score of 561 on OCRBench, which spans 29 OCR-related evaluations [s:040]. On text spotting tasks (Total-Text, CTW1500, ICDAR 2015), it improved by 10.9% [s:011]. The model consists of 9.7B total parameters: 7.7B for the language model, 1.9B for the encoder, 90M for the image resampler, 45M for Shifted Window Attention, and 13M for the token resampler [s:035]. Training used AdamW optimizer with learning rate 1e-5 (initial stage) and 5e-6 (subsequent stage), batch size 128, weight decay 0.1, and completed one epoch across 12 A800 days [s:036]. However, the authors note that the model tends to provide numerical answers without units, resulting in performance decrease on POIE [s:040]. The token redundancy threshold of 0.8 was empirically selected, and the optimal threshold may vary across different document types and resolutions [s:024]. The approach relies on the assumption that redundant visual tokens in language space correspond to redundant information, which is validated empirically but may not hold for all document structures [s:024].
