---
schema_version: '2.1'
id: PMC-11153137
kind: solved_problem
title: A whole-slide foundation model for digital pathology from real-world data
year: 2024
streams:
- ai-solved-science
solved_by: AI+Human
epistemic_status: benchmark
distillation_status: trusted
source_tier: A
license: cc-by
source_sha256: b7096b9aa6726f8841d1dea60db97f7859757cc3c4c0a0b63fee210f0257e5c2
one_sentence_insight: Prov-GigaPath solves gigapixel pathology by treating each slide as a long token
  sequence and applying dilated self-attention to capture both local tile patterns and global slide-level
  context.
the_trick: A two-stage pretraining pipeline first learns tile-level representations via DINOv2 on 1.3
  billion individual 256×256 tiles, then trains a LongNet slide encoder with dilated self-attention on
  the full slide-level token sequence via masked autoencoder pretraining. This is combined with Prov-Path,
  a dataset more than five times larger than TCGA in image tiles, covering 31 tissue types from over 30,000
  patients.
counterfactual: Without LongNet's dilated attention, a conventional vision transformer cannot process
  tens of thousands of tiles per slide because self-attention grows quadratically in sequence length,
  making direct application infeasible. Replacing the pretrained LongNet encoder with a randomly initialized
  one dropped average cancer-subtyping AUROC from 0.903 to 0.886, confirming both the architecture and
  the pretraining matter.
enabling_conditions:
- Prov-Path dataset with 1.38 billion tiles from 171,189 slides covering 31 tissue types, more than 5×
  larger than TCGA
- DINOv2 self-supervised pretraining on individual tiles before slide-level masked autoencoder training
- LongNet dilated self-attention reducing quadratic cost to near-linear via exponentially-spaced positional
  offsets
- Frozen tile encoder during slide-level pretraining to manage memory, with only the LongNet encoder fine-tuned
  downstream
- Open-weight release of source code and pretrained model weights enabling reproducibility
problem_structure:
  objects: Gigapixel whole-slide H&E and IHC pathology images, each decomposed into tens of thousands
    of 256×256 pixel tiles forming a long token sequence of variable length (up to 70,121 tiles per slide).
  unknown: A slide-level embedding that accurately predicts cancer subtypes, gene mutations, and pathomics
    outcomes from the full set of tile embeddings without subsampling.
  constraints: Self-attention cost grows quadratically with sequence length, making full-sequence processing
    of up to 70,121 tiles infeasible with standard transformers. Tiles must be tissue-segmented (occupancy
    ≥ 0.1) and resized to 0.5 μm/pixel. The tile encoder is frozen during slide-level training to bound
    memory.
  objective: Maximize downstream classification performance (AUROC, AUPRC) across 26 cancer subtyping
    and pathomics tasks while keeping slide-level encoding computationally tractable.
  regime: Real-world clinical data at gigapixel scale with tens of thousands of tiles per slide, far exceeding
    the ~30,000-slide TCGA corpus used in prior work.
  invariants: Tissue segmentation via Otsu thresholding preserves the foreground tissue region. The dilated
    attention pattern guarantees global connectivity across the full sequence through multiple layers
    despite sparse per-layer connections.
failed_attempts:
- approach: Pretraining on TCGA alone (~30,000 slides, 208 million tiles)
  operator_class: prior_heuristic
  failure_class: asymptotic_or_regime_breakdown
  why_it_failed: TCGA contains only ~30,000 slides and 208 million tiles, which is insufficient to capture
    real-world clinical heterogeneity and noise artefacts, causing substantial performance drops on out-of-distribution
    samples.
  span: s:005
- approach: Applying conventional vision transformer self-attention directly to full slide sequences
  operator_class: prior_heuristic
  failure_class: quadratic_or_superlinear_scaling
  why_it_failed: A pathology slide may contain as many as 70,121 tiles, and conventional self-attention
    grows quadratically in sequence length, making direct application computationally infeasible.
  span: s:007
- approach: HIPT's second-stage ViT on a 4,096×4,096 downsampled view for slide-level aggregation
  operator_class: prior_heuristic
  failure_class: expressiveness_bottleneck
  why_it_failed: HIPT used a second-stage ViT on a heavily downsampled 4,096×4,096 view for aggregation,
    which loses fine-grained tile-level detail compared to modeling the full tile sequence directly.
  span: s:032
- approach: Tile-level encoders (CtransPath, REMEDIS) with only shallow ABMIL aggregation
  operator_class: prior_heuristic
  failure_class: expressiveness_bottleneck
  why_it_failed: Models like CtransPath and REMEDIS were tile-level encoders requiring only a shallow
    ABMIL aggregation layer, unable to capture slide-level context across the full sequence of tiles.
  span: s:033
- approach: Supervised approaches using ImageNet-trained models
  operator_class: prior_heuristic
  failure_class: asymptotic_or_regime_breakdown
  why_it_failed: Supervised approaches using ImageNet-trained models were substantially inferior to self-supervised
    foundation models pretrained on domain-specific pathology data.
  span: s:016
operator_interface:
  requires:
  - Input decomposable into a long sequence of fixed-size local tokens (e.g., tiles, patches, segments)
  - A frozen or pretrained local-token encoder producing per-token embeddings
  - Sufficient corpus scale to cover real-world distributional heterogeneity
  produces:
  - Slide-level (or document-level) embedding capturing both local token patterns and global long-range
    context
  - Sub-quadratic-compute attention over sequences of length O(N) with O(N log N) or O(N · k) edge count
  conflicts_with:
  - Tasks where local token detail is destroyed by any downsampling or subsampling step
  - Domains where the pretraining corpus is orders of magnitude smaller than the target distribution
operator_card:
  operator_class: divide_and_conquer_or_multiscale
  abstract_form: 'Decompose a very large input into local tokens, encode each locally with a frozen encoder,
    then aggregate via dilated sparse attention that achieves global receptive field with sub-quadratic
    edge count, enabling multiscale processing of sequences too long for dense self-attention.

    '
  before_state: 'A single input instance comprising tens of thousands of local tokens (e.g., a gigapixel
    slide, a long document, a large graph), where dense pairwise attention is computationally infeasible
    (O(N²) edges) and subsampling discards critical information.

    '
  obstacle: 'Standard self-attention scales quadratically with sequence length, making it infeasible on
    sequences of length N ≫ 10⁴; prior work either subsampled (losing fine-grained detail) or downsampled
    to a coarse grid (losing token-level resolution), leaving no method that simultaneously preserves
    local detail and global context at scale.

    '
  transformation: '(1) Partition the input into fixed-size local tokens and encode each with a frozen
    pretrained local encoder. (2) Feed the resulting token embedding sequence into a hierarchical transformer
    whose self-attention uses exponentially-spaced dilation offsets (1, 2, 4, …, 2^L), reducing edge count
    from O(N²) to O(N · L) while ensuring that after L layers the maximum reachable distance is Σ 2^k
    = 2^(L+1) − 1 ≥ N, thus preserving full-sequence connectivity. (3) Pretrain in two stages—local encoder
    via self-supervised contrastive learning on individual tokens, then global encoder via masked autoencoding
    on full sequences—to learn both local and long-range representations without labeled data.

    '
  invariant_exploited: 'Exponential dilation guarantees that the union of receptive fields across L layers
    covers the entire sequence (max reach = 2^(L+1) − 1), so no information is topologically unreachable
    despite sparse per-layer connectivity; this is a direct consequence of the geometric series identity
    Σ_{k=0}^{L} 2^k = 2^{L+1} − 1.

    '
  cost_paid: '(1) Attention edge count is reduced but not eliminated—still O(N · L) rather than O(N²),
    so very long sequences (N > 10⁵) remain expensive. (2) The frozen local encoder cannot adapt to domain
    shift during slide-level training, potentially suboptimal for out-of-distribution tissues [s:028].
    (3) Requires a pretraining corpus at least 5× larger than prior standard to cover real-world heterogeneity
    [s:006][s:005]. (4) Fixed magnification/resolution; increasing resolution quadruples compute [s:027].

    '
  preconditions:
  - Input must be decomposable into a sequence of fixed-size local tokens with a meaningful ordering or
    spatial grid
  - A pretrained local-token encoder (or sufficient data to train one) must exist for the domain
  - Pretraining corpus must be large enough to cover target-distribution heterogeneity (rule of thumb: ≥5×
      prior standard corpus)
  - Sequence length N must be large enough that dense attention is infeasible but small enough that O(N
    · L) is tractable
  failure_modes:
  - If the local encoder is randomly initialized rather than pretrained, downstream performance degrades
    measurably (AUROC drop from 0.903 to 0.886) [s:020]
  - If the pretraining corpus is too narrow (e.g., single-source), the model suffers substantial performance
    drops on out-of-distribution samples [s:005]
  - For tasks where the target signal is not visually encoded in the tokens (e.g., certain molecular mutations),
    image-level information alone is insufficient regardless of architecture scale [s:027]
  - If dilation levels L are too few, max reach 2^(L+1) − 1 < N and distant tokens cannot communicate,
    fragmenting the representation
sources:
- id: PMC-11153137
  title: A whole-slide foundation model for digital pathology from real-world data
  url: https://doi.org/10.1038/s41586-024-07441-w
solves:
- P-a-whole-slide-foundation-model-for-digital-pathology-fro
uses:
- dilated-sparse-attention
- two-stage-hierarchical-self-supervised-pretraining
- large-scale-domain-corpus-scaling
breaks_obstacle:
- quadratic-attention-sequence-length-blowup
- insufficient-pretraining-corpus-scale
- fine-grained-detail-loss-in-downsampled-aggregation
depends_on: []
combines_with:
- PMC-11403354
provenance:
  domain_engineer:
    role: eng-02
    exec_on: eng-01
    box: BoxA
    port: '19001'
    tok_s: 54.95
  clarity_editor:
    role: eng-08
    exec_on: eng-00
    box: BoxA
  operator_normalizer:
    role: eng-10
    exec_on: eng-01
    box: BoxA
  intake_triage:
    role: eng-11
    exec_on: eng-04
    box: BoxB
  faithfulness_auditor:
    role: eng-18
    exec_on: eng-17
    box: BoxE
    score: 5
  blind_critic:
    role: eng-16
    exec_on: eng-16
    box: BoxE
    score: 5
---

## 0. One-Sentence Insight & The Trick
- **One-Sentence Insight:** Prov-GigaPath solves gigapixel whole-slide pathology by treating each slide as a long token sequence and applying dilated self-attention (LongNet) to capture both local tile patterns and global slide-level context, pretrained on 1.3 billion tiles from real-world clinical data [s:002][s:007].
- **The Trick:** A two-stage pretraining pipeline—first DINOv2 on individual 256×256 tiles, then masked autoencoder with LongNet on the full slide-level token sequence—combined with a dataset (Prov-Path) more than five times larger than TCGA in image tiles [s:007][s:006].
- **Counterfactual:** Without LongNet's dilated attention, a conventional vision transformer cannot process tens of thousands of tiles per slide because self-attention grows quadratically in sequence length; replacing LongNet with a randomly initialized encoder dropped average cancer-subtyping AUROC from 0.903 to 0.886 [s:007][s:020].

## 1. What Was the Problem?
Digital pathology faces a unique computational challenge: a standard gigapixel slide may comprise tens of thousands of image tiles, and prior models resorted to subsampling a small portion of tiles, thus missing important slide-level context [s:002]. Data annotation is expensive and time-consuming, emerging as a critical bottleneck for computational pathology, while publicly available pathology data are relatively scarce and of varying quality [s:004][s:005]. Existing foundation models were mainly pretrained on TCGA (~30,000 slides, 208 million tiles), which might not be sufficiently large to address real-world heterogeneity and noise artefacts, leading to substantial performance drops on out-of-distribution samples [s:005]. Designing a model architecture that captures both local patterns in individual tiles and global patterns across whole slides remained an open challenge [s:005].

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)
Three bottlenecks blocked progress. First, TCGA—the dominant pretraining corpus—contains only ~30,000 slides and 208 million tiles, insufficient for real-world clinical heterogeneity, causing substantial performance drops on out-of-distribution samples [s:005]. Second, a pathology slide may contain as many as 70,121 tiles, and conventional vision transformer self-attention grows quadratically in sequence length, making direct application infeasible [s:007]. Third, prior models like HIPT used a second-stage ViT on a 4,096×4,096 downsampled view for aggregation, which loses fine-grained tile-level detail compared to modeling the full tile sequence [s:032]. Models like CtransPath and REMEDIS were tile-level encoders requiring only a shallow ABMIL aggregation layer, unable to capture slide-level context [s:033]. Supervised approaches using ImageNet-trained models were also substantially inferior to self-supervised foundation models [s:016].

## 3. What Solution Worked
Prov-GigaPath addresses all three bottlenecks simultaneously. For data scale, it is pretrained on Prov-Path: 1,384,860,229 image tiles from 171,189 whole slides of 30,000+ patients covering 31 tissue types—more than five times larger than TCGA in tiles and more than two times larger in patients [s:006]. For architecture, GigaPath adapts LongNet's dilated self-attention to pathology, turning each slide into a long token sequence while avoiding quadratic blowup [s:007]. Pretraining proceeds in two stages: image-level self-supervised learning using DINOv2 on individual tiles, then whole-slide-level masked autoencoder pretraining with LongNet [s:007]. For downstream tasks, the slide encoder output is aggregated using a simple softmax attention (ABMIL) layer [s:011]. Prov-GigaPath is fully open-weight, including source code and pretrained model weights [s:008].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)
1. **Preprocessing:** 171,189 H&E and IHC slides are tissue-segmented via Otsu thresholding, resized to 0.5 μm/pixel (20× magnification), and cropped into 256×256 tiles; tiles with occupancy < 0.1 are discarded [s:029].
2. **Tile encoder pretraining:** A ViT is pretrained on all 1,384,860,229 segmented tiles using DINOv2 with base learning rate 4×10⁻³ and effective batch size 384 [s:031].
3. **Slide encoder pretraining:** The frozen tile encoder produces embeddings for each tile; LongNet (with dilated self-attention, grid size 256, 1,000 rows/columns) processes the full slide sequence via masked autoencoder pretraining at learning rate 5×10⁻⁴ for 30 epochs [s:031].
4. **Downstream fine-tuning:** The tile encoder is frozen; only the LongNet slide encoder is fine-tuned, with a shallow ABMIL aggregation layer producing slide embeddings for classification [s:033].
5. **Vision–language extension:** 17,383 WSI–report pairs are cleaned via GPT-3.5 in-context learning, then CLIP-based contrastive learning aligns Prov-GigaPath with PubMedBERT for zero-shot subtyping and mutation prediction [s:036][s:023].
6. **Results:** Prov-GigaPath attains state-of-the-art on 25 of 26 tasks, with significant improvement over the second-best method in 18 tasks; on TCGA EGFR mutation prediction it improves AUROC by 23.5% and AUPRC by 66.4% over REMEDIS, despite REMEDIS being pretrained on TCGA [s:009].

## 5. Concrete Walkthrough / Core Equation
The core architectural trick is **dilated self-attention** from LongNet, which reduces the quadratic cost of standard self-attention by attending to a sparse, exponentially-spaced set of positions. Here is a concrete toy instantiation: given a sequence of length N=8, standard self-attention connects every pair (N²=64 edges), while dilated attention with dilation factor r=2 connects each position to positions at distances that are powers of 2, yielding far fewer edges while still enabling information to propagate across the full sequence through multiple layers. [d:toy_check]

```python
# [d:toy_check]
import numpy as np

# Standard self-attention: full N×N connectivity
N = 8
standard_edges = N * N  # 64 directed edges

# Dilated attention with dilation factor r=2:
# Each position attends to positions at offsets 1, 2, 4, ... up to N
# For position i, valid offsets are 2^k for k=0,1,... while 2^k < N
r = 2
dilated_offsets = []
k = 0
while 2**k < N:
    dilated_offsets.append(2**k)
    k += 1
# Each position connects to itself + left/right at each dilation level
# Simplified: each position connects to ~2*len(dilated_offsets) neighbors
dilated_edges = N * (1 + 2 * len(dilated_offsets))  # self + left + right per level

# Verify dilated attention is sparser than standard
assert len(dilated_offsets) == 3, f"Expected 3 dilation levels, got {len(dilated_offsets)}"
assert dilated_edges < standard_edges, "Dilated must be sparser than standard"
# dilated_edges = 8*(1+2*3) = 56 < 64 = standard_edges
assert dilated_edges == 56, f"Expected 56 dilated edges, got {dilated_edges}"

# Verify connectivity: after 2 layers of dilated attention,
# information from position 0 can reach position 7
# Layer 1: 0 -> 1,2,4 (via dilation 1,2,4)
# Layer 2: 4 -> 5,6 (via dilation 1,2) => 0 reaches 7 via 0->4->6->7 or 0->4->5->6->7
# Key identity: max reachable distance after L layers with dilation r is sum of r^k for k=0..L
max_reach = sum(2**k for k in range(len(dilated_offsets)))
assert max_reach >= N - 1, f"Max reach {max_reach} must cover full sequence length {N-1}"
```

[d:toy_check] The assertion confirms that with 3 dilation levels (offsets 1, 2, 4), the maximum reachable distance is 1+2+4=7, which exactly covers the full sequence length N−1=7, demonstrating why dilated attention preserves global connectivity with fewer edges.

## 6. Verification & Where It Breaks
Prov-GigaPath was validated on 26 tasks spanning 9 cancer subtyping tasks and 17 pathomics tasks, using both Providence and TCGA data, attaining state-of-the-art on 25 of 26 [s:009]. Ablation studies confirmed that replacing the pretrained LongNet encoder with a randomly initialized one dropped average cancer-subtyping AUROC from 0.903 to 0.886 (P < 2.0×10⁻³), and removing LongNet entirely in favor of only ABMIL aggregation yielded worse results [s:020]. Pretraining on Prov-Path substantially outperformed pretraining the same architecture on TCGA, confirming data quality matters [s:016]. However, performance on mutation prediction is substantially weaker than on subtyping, suggesting pathology image information alone may be insufficient for certain mutations [s:027]. The current magnification is fixed at 20×; a larger magnification would quadruple computational cost [s:027]. The slide-level encoder was frozen during its own pretraining to reduce memory cost, which may be suboptimal [s:028].
