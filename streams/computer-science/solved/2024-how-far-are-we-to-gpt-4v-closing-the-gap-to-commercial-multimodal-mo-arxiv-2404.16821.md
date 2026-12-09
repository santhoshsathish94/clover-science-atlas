---
schema_version: '2.1'
id: ARXIV-2404.16821
kind: solved_problem
title: How far are we to GPT-4V? Closing the gap to commercial multimodal models with open-source suites
year: 2024
streams:
- computer-science
solved_by: Human
epistemic_status: benchmark
distillation_status: trusted
source_tier: A
license: OA-Verified
source_sha256: 1ef0a07035b1d8018ecf5cec12741ff1336cf818b3def3dfac6df8a645188733
raw_observation:
  what_was_getting_in_the_way: Open-source multimodal models were stuck with small fixed-resolution vision
    encoders (e.g., 336×336 or 448×448), which caused severe performance degradation on high-resolution
    images, unusual aspect ratios, and document-heavy data [s:005][s:011].
  what_changed: The authors implemented a dynamic high-resolution tiling strategy that segments images
    into 1–40 tiles of 448×448 pixels based on aspect ratio, combined with a pixel shuffle operation that
    compresses visual tokens to one-quarter of their original count [s:002][s:015].
  what_moved: InternVL 1.5 achieved state-of-the-art results in 8 of 18 benchmarks, surpassing proprietary
    models like GPT-4V on OCR-related datasets such as TextVQA, ChartQA, and DocVQA [s:008].
one_sentence_insight: Scaling visual token count via dynamic tiling and compressing them via pixel shuffle
  lets open-source models match proprietary models on high-resolution tasks without increasing LLM context
  length.
the_trick: Decouple the vision encoder's training resolution from its inference resolution by training
  on 1–12 tiles but testing on up to 40 tiles (4K resolution) in a zero-shot manner [s:015][s:038]. Each
  image is split into 448×448 tiles matched to its aspect ratio, a thumbnail is added for global context,
  and a pixel shuffle operation compresses the resulting visual tokens by a factor of four so the total
  fits within the LLM's context window [s:015][s:022].
counterfactual: Without dynamic tiling, the model would be restricted to fixed low-resolution inputs,
  failing to capture fine details in documents or charts and resulting in significantly lower OCR performance
  [s:011][s:037]. Without pixel shuffle compression, even moderate tiling would blow past the LLM's context
  window, making high-resolution processing computationally infeasible.
enabling_conditions:
- A large vision encoder (InternViT-6B) refined via continuous learning at 448×448 resolution to produce
  robust high-resolution features [s:017]
- A pixel shuffle compression step that reduces visual tokens by a factor of four, keeping tiled token
  counts within the LLM context window [s:015]
- A thumbnail of the full image included alongside tiles to preserve global context that individual tiles
  lose [s:022]
- A diverse bilingual (English-Chinese) training dataset with a data translation pipeline to expand coverage
  without manual annotation [s:006][s:031]
problem_structure:
  objects: High-resolution images of arbitrary aspect ratio, a fixed-resolution vision encoder (ViT),
    a large language model with a finite context window, and a tiling-and-compression pipeline that maps
    pixel grids to variable-length visual token sequences.
  unknown: The optimal mapping from variable-resolution input images to a fixed-length visual token sequence
    that preserves fine detail (OCR, charts, documents) while fitting within the LLM's context budget.
  constraints: The LLM context window imposes a hard cap on total visual tokens; the vision encoder was
    pre-trained at a fixed low resolution (224×224 or 448×448); aspect ratios of real-world images vary
    widely and cannot be assumed square; computational cost scales with token count.
  objective: Maximize multimodal understanding accuracy (especially on OCR-heavy benchmarks) across diverse
    resolutions and aspect ratios without exceeding the LLM's context window or requiring retraining at
    higher resolutions.
  regime: High-resolution, variable-aspect-ratio image understanding with a fixed-size vision encoder
    and a bounded LLM context window; the model must generalize zero-shot beyond its training tile count
    (1–12 tiles) to up to 40 tiles at inference.
  invariants: Each 448×448 tile always produces exactly 256 post-shuffle visual tokens (1024 pre-shuffle);
    the thumbnail always contributes 256 tokens; total token count scales linearly with tile count; the
    pixel shuffle compression factor of 4 is constant regardless of resolution.
failed_attempts:
- approach: Fixed low-resolution vision encoders (CLIP-ViT, SigLIP at 224×224 or 336×336)
  operator_class: prior_heuristic
  failure_class: expressiveness_bottleneck
  why_it_failed: These encoders were contrastively pre-trained on image-text pairs at fixed low resolutions
    and were never adapted to process high-resolution images or non-internet sources like documents, causing
    severe degradation when detail fidelity was required [s:016].
  span: s:016
- approach: Dual-branch image encoders or simple tiling without token compression
  operator_class: prior_heuristic
  failure_class: quadratic_or_superlinear_scaling
  why_it_failed: These approaches attempted to address resolution limits but failed to balance computational
    efficiency with detail preservation, as the unbounded growth in visual tokens from naive tiling overwhelmed
    the LLM's context window [s:011].
  span: s:011
- approach: English-only training data relying on LLM zero-shot multilingual capabilities
  operator_class: prior_heuristic
  failure_class: missing_observable
  why_it_failed: Open-source models depended entirely on the underlying LLM's zero-shot multilingual abilities
    rather than explicit multilingual training data, leaving them unable to perform robustly in non-English
    languages compared to commercial counterparts [s:005].
  span: s:005
operator_interface:
  requires:
  - A fixed-resolution encoder whose native resolution is smaller than the target input resolution
  - A downstream consumer with a finite context or token budget that constrains total token count
  - Input images whose aspect ratios can be approximated by a discrete set of tile configurations
  produces:
  - A variable-length token sequence whose count scales with input resolution while remaining within a
    bounded budget after compression
  - Zero-shot generalization to resolutions beyond the training distribution
  conflicts_with:
  - Tasks requiring pixel-level spatial precision finer than the tile grid resolution
  - Downstream consumers that assume a fixed token count per input
operator_card:
  operator_class: divide_and_conquer_or_multiscale
  scale_hierarchy_or_partition: 'Input is partitioned into a 1–40 tile grid at a fixed tile size (448×448),
    with a global thumbnail tile appended for coarse context; token count scales linearly with tile count
    (256 tokens per tile post-compression, up to 3,328 at training max).

    '
  abstract_form: 'Partition a fixed-size input into a variable number of fixed-size sub-units, compress
    each sub-unit''s representation by a constant factor, and concatenate with a global low-resolution
    summary to produce a bounded-length multi-scale representation that generalizes zero-shot to scales
    beyond the training distribution.

    '
  before_state: 'A fixed-resolution encoder processes all inputs at a single resolution, producing a constant-length
    representation regardless of input detail density; fine-grained structures in high-resolution inputs
    are irrecoverably lost to downsampling.

    '
  obstacle: 'The encoder''s fixed resolution creates a hard ceiling on recoverable detail; increasing
    native resolution naively causes token count to explode beyond the downstream consumer''s context
    budget, making brute-force scaling infeasible.

    '
  transformation: '(1) Dynamically select a tile configuration (1–40 tiles of fixed size) matching the
    input''s aspect ratio. (2) Encode each tile independently through the fixed-resolution encoder. (3)
    Apply a spatial compression (pixel shuffle) that reduces each tile''s token count by a constant factor
    (4×). (4) Append a single global thumbnail tile for coarse context. (5) Concatenate all compressed
    tile tokens into a variable-length sequence fed to the downstream consumer.

    '
  invariant_exploited: 'The encoder''s learned features are local and translation-equivariant at the tile
    level, so processing sub-regions independently preserves per-tile discriminability; the compression
    factor is a fixed spatial-to-channel rearrangement that preserves all patch information losslessly
    while reducing sequence length.

    '
  cost_paid: 'Token count scales linearly with tile count (up to 40× a single tile), consuming a larger
    share of the downstream context window; training is capped at 12 tiles, so zero-shot extrapolation
    to 40 tiles is untested for very fine detail beyond 4K; the thumbnail provides only a single low-resolution
    global view, potentially losing long-range spatial relationships.

    '
  preconditions:
  - The encoder's features are sufficiently local that tile-level processing does not destroy critical
    cross-tile context (mitigated by the thumbnail).
  - A lossless or near-lossless compression operation exists that reduces token count by a known constant
    factor without discarding information.
  - The downstream consumer can handle variable-length token sequences within its context budget.
  failure_modes:
  - Tasks requiring holistic global reasoning across very large spatial extents may fail because the thumbnail
    is a single low-resolution tile.
  - Zero-shot extrapolation beyond the training tile count may degrade if learned positional or attention
    patterns do not generalize to longer sequences.
  - If the compression factor is not truly information-preserving, fine detail within each tile is lost,
    compounding the resolution bottleneck at a sub-tile level.
sources:
- id: ARXIV-2404.16821
  title: How far are we to GPT-4V? Closing the gap to commercial multimodal models with open-source suites
  url: https://doi.org/10.1007/s11432-024-4231-5
solves:
- P-how-far-are-we-to-gpt-4v-closing-the-gap-to-commercial-m
uses:
- fixed-resolution-vision-encoder-bottleneck
- visual-token-context-window-overflow
breaks_obstacle:
- fixed-resolution-vision-encoder-bottleneck
depends_on: []
combines_with: []
provenance:
  memory_snapshot_sha: 6d2568f28720
  domain_engineer:
    role: eng-01
    exec_on: eng-16
    box: BoxE
    port: '19016'
    tok_s: 60.79
  clarity_editor:
    role: eng-08
    exec_on: eng-16
    box: BoxE
  operator_normalizer:
    role: eng-10
    exec_on: eng-10
    box: BoxC
  intake_triage:
    role: eng-11
    exec_on: eng-08
    box: BoxC
  faithfulness_auditor:
    role: eng-18
    exec_on: eng-21
    box: BoxF
    score: 5
  blind_critic:
    role: eng-16
    exec_on: eng-16
    box: BoxE
    score: 4
---

## 0. One-Sentence Insight & The Trick
- **What Was Getting In The Way:** Open-source MLLMs were bottlenecked by small fixed-resolution vision encoders (e.g., 336×336 or 448×448), which caused sub-optimal performance on images with unusual aspect ratios or document data [s:005][s:011].
- **What Changed:** The authors implemented a dynamic high-resolution tiling strategy that segments images into 1–40 tiles of 448×448 pixels based on aspect ratio, combined with a pixel shuffle operation to reduce visual tokens to one-quarter [s:002][s:015].
- **What Moved:** InternVL 1.5 achieved state-of-the-art results in 8 of 18 benchmarks, surpassing proprietary models like GPT-4V on OCR-related datasets such as TextVQA, ChartQA, and DocVQA [s:008].
- **One-Sentence Insight:** Scaling visual token count via dynamic tiling and compressing them via pixel shuffle allows open-source models to match proprietary models on high-resolution tasks without increasing LLM context length [s:015][s:038].
- **The Trick:** Decouple the vision encoder's training resolution from inference resolution by training on 1–12 tiles but testing on up to 40 tiles (4K resolution) in a zero-shot manner [s:015][s:038].
- **Counterfactual:** Without dynamic tiling, the model would be restricted to fixed low-resolution inputs, failing to capture fine details in documents or charts, resulting in significantly lower OCR performance [s:011][s:037].

## 1. What Was the Problem?
The primary obstacle was the significant capability gap between open-source multimodal large language models (MLLMs) and proprietary commercial models like GPT-4V [s:004]. This gap manifested in three critical areas: parameter scale, image resolution, and multilingual capability [s:005]. Proprietary models typically scale to over 100 billion parameters and employ dynamic resolution approaches that preserve original aspect ratios [s:005]. In contrast, open-source models commonly used vision foundation models with only 300 million parameters and were trained on fixed resolutions like 336×336 or 448×448 [s:005]. This fixed-resolution constraint led to sub-optimal performance on images with unusual aspect ratios or document-heavy data, which require high fidelity to interpret text and details correctly [s:011]. Furthermore, open-source models predominantly relied on English data, lacking the robust multilingual capabilities found in commercial counterparts [s:005].

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)
Prior open-source MLLMs relied on vision foundation models (VFMs) like CLIP-ViT or SigLIP, which are typically contrastively pre-trained on image-text pairs at fixed low resolutions (e.g., 224×224) [s:016]. When these models were tasked with processing high-resolution images or non-internet sources like documents, their performance degraded significantly because the encoders were not adapted to these resolutions [s:016]. While some approaches attempted to address this via dual-branch image encoders or simple tiling, they often failed to balance computational efficiency with detail preservation [s:011]. Additionally, the reliance on English-only datasets limited the models' ability to perform well in other languages, as they depended on the zero-shot capabilities of the underlying LLMs rather than explicit multilingual training data [s:005]. The bottleneck was not just the LLM's reasoning capacity, but the vision encoder's inability to effectively process and represent high-resolution visual information within the constraints of the LLM's context window [s:016].

## 3. What Solution Worked
InternVL 1.5 addresses these bottlenecks through three integrated improvements: a strong vision encoder, dynamic high-resolution processing, and a high-quality bilingual dataset [s:002]. First, the authors employed a continuous learning strategy on InternViT-6B, refining it with high-quality image-text data to enhance visual understanding and adaptability across different LLMs [s:006]. Second, they adopted a dynamic high-resolution strategy that divides images into tiles of 448×448 pixels, ranging from 1 to 40 tiles (supporting up to 4K resolution) based on the image's aspect ratio [s:006]. To manage the computational load, a pixel shuffle operation reduces the number of visual tokens to one-quarter [s:015]. Third, they constructed a diverse bilingual dataset covering natural scenes, charts, and documents in both English and Chinese, utilizing a data translation pipeline to expand coverage [s:006][s:031]. This combination allows the model to handle flexible resolutions and bilingual tasks effectively [s:007].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)
1. **Vision Encoder Continuous Learning:** The authors started with InternViT-6B and discarded the last three layers (reducing from 48 to 45 layers) to optimize features for multimodal tasks [s:017]. They then increased the training resolution from 224×224 to 448×448 and integrated it with an LLM (Nous-Hermes-2-Yi-34B initially, then InternLM2-20B) [s:017][s:019]. This process enhanced the encoder's robustness to high-resolution inputs and OCR tasks [s:017].
2. **Dynamic Aspect Ratio Matching:** To process images without distortion, the system dynamically matches the input image to one of 35 pre-defined aspect ratios formed by 1 to 12 tiles (e.g., 1:1, 1:2, 2:1) [s:021]. It prioritizes aspect ratios that do not exceed twice the input image's area to prevent excessive enlargement of low-resolution images [s:021].
3. **Tiling and Thumbnailing:** The resized image is divided into 448×448 tiles [s:022]. Crucially, a thumbnail of the entire image is scaled down to 448×448 and included alongside the tiles to provide global context [s:022]. This results in a variable number of visual tokens, ranging from 256 to 3,328 during training [s:022].
4. **Token Compression via Pixel Shuffle:** To accommodate the high number of visual tokens from tiling within the LLM's context window, a pixel shuffle operation is applied [s:015]. This reduces the visual tokens to one-quarter of the original count, meaning a 448×448 image is represented by 256 visual tokens [s:015].
5. **Zero-Shot Resolution Scaling:** While training was limited to a maximum of 12 tiles to manage computational resources, the model was able to zero-shot scale up to 40 tiles (4K resolution) during testing [s:015][s:038]. This demonstrates that the learned visual features are robust to resolution changes beyond the training distribution [s:038].
6. **Bilingual Data Translation:** The authors implemented a pipeline using open-source LLMs to translate English datasets into Chinese, ensuring natural and fluent results while keeping technical terms in English [s:025][s:031]. This significantly enhanced the model's performance on Chinese-related tasks without manual annotation [s:032].

## 5. Concrete Walkthrough / Core Equation
The core mechanism for handling high-resolution images involves dynamic tiling and token compression. We can verify the token count calculation for a specific image resolution using the parameters defined in the paper [d:toy_check].

From `[s:015]`, a 448×448 image is represented by 256 visual tokens after pixel shuffle, and the pixel shuffle reduces the number of visual tokens to one-quarter of the original [d:toy_check]. From `[s:022]`, during training the number of visual tokens ranges from 256 to 3,328, and the thumbnail is scaled down to 448×448 to capture global context [d:toy_check]. The following deterministic check verifies that the stated training token range is consistent with the stated per-tile token count, the one-quarter compression, and the inclusion of one thumbnail [d:toy_check].

```python
# [d:toy_check]
import numpy as np

# Exact quantities stated in the cited spans.
tokens_per_448_tile_after_shuffle = np.int64(256)  # [s:015]
compression_factor = np.int64(4)                   # [s:015]
max_training_tiles = np.int64(12)                  # [s:022]
thumbnail_tokens = np.int64(256)                   # [s:022]
stated_training_token_range = np.array([256, 3328], dtype=np.int64)  # [s:022]

# Deterministic identity: one thumbnail plus tiled visual tokens.
tokens_before_shuffle = tokens_per_448_tile_after_shuffle * compression_factor
training_tokens = max_training_tiles * tokens_per_448_tile_after_shuffle + thumbnail_tokens

assert tokens_before_shuffle == np.int64(1024)
assert training_tokens == np.int64(3328)
assert np.array_equal(stated_training_token_range, np.array([tokens_per_448_tile_after_shuffle, training_tokens], dtype=np.int64))
```

## 6. Verification & Where It Breaks
The authors verified their approach through extensive evaluation on 18 representative multimodal benchmarks, categorized into OCR-related, general multimodal, mathematical, and multi-turn conversation tasks [s:008]. InternVL 1.5 demonstrated state-of-the-art performance in 8 of these benchmarks, particularly excelling in OCR-related datasets like TextVQA, ChartQA, and DocVQA, where it surpassed proprietary models such as GPT-4V and Claude-3 Opus [s:008]. The model also showed robust performance in mathematical reasoning on MathVista, where the paper reports that it outperforms others, including GPT-4V, by a clear margin [s:041].

However, the model exhibits specific limitations. In multi-turn conversation benchmarks such as ConvBench, while InternVL exhibits leading performance among open-source models, it still trails behind GPT-4V by a considerable margin [s:042]. Additionally, on the MMMU benchmark, the paper reports a slight decline from InternVL 1.2 and attributes this modest decrement to the smaller size of the language model [s:040]. The paper also notes that MMMU includes multiple images per sample and may run out of memory when the number of tiles is large, so MMMU was not included when calculating the average score in the resolution-scaling analysis [s:038].
