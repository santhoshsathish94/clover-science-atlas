---
schema_version: '2.1'
id: PMC-13082451
kind: solved_problem
title: 'Merlin: a computed tomography vision–language foundation model and dataset'
year: 2026
streams:
- computer-science
solved_by: Human
epistemic_status: benchmark
distillation_status: trusted
source_tier: A
license: OA-Verified
source_sha256: 3bb9349e66568fc020d35564f51c9f9b2273093345e2eed088bd89fb9370ec44
raw_observation:
  what_was_getting_in_the_way: Existing medical vision-language models were limited to 2D images and short
    reports, while a single abdominal CT scan comprises upwards of 300 individual 2D slices with radiology
    reports exceeding 300 words, making it computationally prohibitive to process the full 3D volume at
    once [s:011].
  what_changed: The authors developed a training strategy that processes the entire 3D voxel data in a
    CT image simultaneously, leveraging a ResNet152 backbone with small convolutional receptive fields
    initialized with I3D weights, and trained via multi-task learning on paired CTs, EHR diagnosis codes,
    and radiology reports — all on a single GPU in approximately 160 hours [s:012][s:017][s:024].
  what_moved: Merlin achieved an average F1 score of 0.741 (95%CI [0.727–0.755]) on zero-shot findings
    classification, outperforming finetuned 2D BioMedCLIP by 54.7% and 2D-to-3D lifted VLMs by 32.1%,
    while also outperforming chest CT foundation models by 12.3% on average AUC despite being trained
    exclusively on abdominal CTs [s:018][s:036][s:037][s:042].
one_sentence_insight: Processing full 3D volumes with a carefully chosen convolutional architecture and
  multi-modal supervision on a single GPU produces a foundation model that dominates both 2D and 2D-to-3D
  lifted approaches across diagnostic, prognostic, and segmentation.
the_trick: Split radiology reports across anatomical regions during training so each text sub-report aligns
  with a localized visual region, and use multi-task learning with both structured EHR diagnosis codes
  and unstructured radiology report text simultaneously rather than in stages. Initialize the 3D ResNet152
  backbone from I3D weights where 2D ImageNet pretrained weights are reused within the 3D model, giving
  a strong starting point without requiring massive compute [s:019][s:027].
counterfactual: Without report splitting, performance drops by an average of 7.9 F1 points (p ≪ 0.01),
  demonstrating that decomposing the long radiology report into anatomically coherent subparts is essential
  for the model to learn localized visual-textual alignments [s:019]. Without I3D initialization, the
  model loses its top-performing configuration in ablation studies, confirming that 2D-to-3D weight inflation
  is critical for convergence [s:019][s:027].
enabling_conditions:
- Full 3D voxel processing with small kernel size 3 in both in-plane and out-of-plane dimensions, outperforming
  larger kernels (ConvNeXt kernel 7, Swin Transformer) for 3D volumetric anatomy [s:024]
- I3D weight initialization reusing 2D ImageNet pretrained weights inflated to 3D [s:019][s:027]
- Multi-task learning with simultaneous EHR diagnosis codes (1,839,559 codes) and radiology reports (6,036,645
  tokens) from 6,387,231 images across 15,331 CTs [s:012][s:017]
- Radiology report splitting across anatomical regions during training [s:019]
- Clinical Longformer text encoder handling full radiology report findings sections where 21% exceed 512
  tokens [s:025]
- Single NVIDIA A6000 GPU with approximately 160 hours training time, making the approach accessible to
  academic institutions [s:012]
problem_structure:
  objects: 3D CT voxel volumes (upwards of 300 slices per exam), paired radiology report text (exceeding
    300 words), structured EHR diagnosis codes, and a 3D convolutional neural network backbone (ResNet152
    with kernel size 3 in all dimensions) initialized from I3D weights.
  unknown: A joint image-text embedding space that maps full 3D CT volumes and their corresponding radiology
    reports into aligned representations capable of zero-shot classification, retrieval, and report generation
    across diagnostic, prognostic, and segmentation tasks.
  constraints: Text encoders are limited to 77 tokens (OpenCLIP) or 256 tokens (BioMedCLIP) while 21%
    of radiology findings sections exceed 512 tokens [s:025]. 3D volumes are computationally expensive
    to process at full resolution. Training must be feasible on a single GPU. Anatomical structures change
    rapidly in all three dimensions, unlike video frames with high inter-frame correlation [s:009].
  objective: Maximize zero-shot and few-shot performance across 752 individual tasks spanning diagnostic,
    prognostic, and quality-related categories, measured by F1, AUC, and Dice score, while generalizing
    across anatomies and institutions.
  regime: Large-scale 3D medical imaging with 6,387,231 images across 15,331 CTs, evaluated on 5,137 internal
    and 44,098 external validation CTs from three external sites [s:013][s:014].
  invariants: The 3D volumetric structure of CT anatomy is invariant — structures change in all dimensions
    unlike 2D projections or video frames. The spatial locality of anatomical findings within specific
    regions of the volume is preserved, enabling region-level report splitting to align with localized
    visual features.
failed_attempts:
- approach: 2D medical vision-language models (e.g., BioMedCLIP, OpenCLIP) applied to individual CT slices
  operator_class: prior_heuristic
  failure_class: expressiveness_bottleneck
  why_it_failed: Most existing medical VLMs focus on 2D modalities such as radiographs, notwithstanding
    that most medical imaging studies are 3D in nature, and unlike video analysis where successive frames
    have high correlation, volumetric anatomical structures require features spanning all 3 dimensions
    to generate meaningful insights [s:009].
  span: s:009
- approach: 2D-to-3D lifted approaches that aggregate predictions slice-by-slice or in chunks across 2D
    image stacks
  operator_class: prior_heuristic
  failure_class: expressiveness_bottleneck
  why_it_failed: Approaches that extend 2D models to 3D by aggregating predictions slice-by-slice or in
    chunks across 2D image stacks represent an inefficient technique to parse the full 3D imaging volume,
    losing cross-slice spatial context that is essential for understanding rapidly changing anatomical
    structures [s:009].
  span: s:009
- approach: Standard text encoders (OpenCLIP at 77 tokens, BioMedCLIP at 256 tokens) for radiology report
    processing
  operator_class: prior_heuristic
  failure_class: expressiveness_bottleneck
  why_it_failed: Standard text encoders in existing VLMs cannot handle the full length of radiology report
    findings sections, where 21% of findings sections exceed 512 tokens, far beyond the 77-token (OpenCLIP)
    or 256-token (BioMedCLIP) limits [s:025].
  span: s:025
- approach: Large-kernel 3D backbones (ConvNeXt with kernel size 7, Swin Transformer)
  operator_class: prior_heuristic
  failure_class: expressiveness_bottleneck
  why_it_failed: The ResNet152 backbone with kernel size 3 in both in-plane and out-of-plane dimensions
    outperformed ConvNeXt backbones (kernel size 7) and Swin Transformer backbones, because smaller convolutional
    receptive fields improve performance for 3D volumetric data where anatomical structures change rapidly
    in all dimensions [s:024].
  span: s:024
- approach: Staged training (first on one modality, then another) or radiology-report-only training
  operator_class: prior_heuristic
  failure_class: expressiveness_bottleneck
  why_it_failed: Training simultaneously on EHR diagnosis codes and radiology reports yields the best
    performance with an F1 score of 0.741, compared to 0.735 for staged training and 0.730 for radiology-report-only
    training, showing that multi-modal multi-task supervision is necessary [s:019].
  span: s:019
operator_interface:
  requires:
  - Input data is a multi-dimensional volumetric array (>=3D) with spatial structure that changes along
    all axes
  - Paired supervision exists in both structured (discrete code) and unstructured (long free-text) modalities
  - A pretrained 2D backbone exists whose weights can be inflated to 3D via I3D-style weight reuse
  - Long-form text associated with each volume can be decomposed into semantically coherent sub-regions
  produces:
  - A single embedding space aligning full 3D volumes with decomposed text sub-regions and structured
    diagnostic codes
  - Zero-shot classification capability across tasks not seen during training, with cross-domain generalization
  - A foundation model trainable on a single GPU (~160 hours) without distributed compute
  conflicts_with:
  - Input data is inherently 2D with no meaningful third spatial dimension (inflation adds parameters
    without signal)
  - Supervision is limited to a single modality (structured OR unstructured, not both) — multi-task synergy
    is lost
  - Text associated with each volume is short (<77 tokens) — Longformer overhead is unjustified
  - Downstream task requires dedicated per-task architecture with task-specific inductive biases (e.g.,
    full-resolution segmentation where specialized architectures outperform)
operator_card:
  operator_class: divide_and_conquer_or_multiscale
  scale_hierarchy_or_partition: 'Long unstructured text supervision is partitioned into anatomically coherent
    sub-regions, each aligned to the corresponding spatial sub-volume, creating a multi-scale text-volume
    alignment hierarchy.

    '
  abstract_form: 'A high-dimensional input is processed holistically by a deep network with small-kernel
    convolutions (preserving spatial specificity across all dimensions), initialized from lower-dimensional
    pretrained weights, and trained via simultaneous multi-task supervision on both structured discrete
    labels and partitioned unstructured text, where the partitioning of text into semantically coherent
    sub-units is the single most impactful design choice.

    '
  before_state: 'A 2D vision-language model architecture applied to a multi-dimensional volumetric input
    by aggregating slice-by-slice predictions, with a text encoder capped at short token lengths, unable
    to capture cross-dimensional spatial dependencies or align with long-form unstructured descriptions.

    '
  obstacle: 'Dimensional mismatch between 2D processing architectures and 3D+ volumetric data where spatial
    structure changes along all axes, compounded by text encoder token-length ceilings that cannot accommodate
    the full length of associated descriptions, and by the absence of a mechanism to localize which parts
    of a long description correspond to which parts of the volume.

    '
  transformation: '(1) Inflate a 2D-pretrained convolutional backbone to 3D using I3D weight reuse, retaining
    small (k=3) kernels in all dimensions to maximize spatial specificity per parameter. (2) Partition
    long-form text supervision into semantically coherent sub-regions aligned to spatial sub-volumes.
    (3) Train simultaneously on structured discrete labels and partitioned text via multi-task learning,
    forcing the shared embedding to encode both global diagnostic codes and localized textual-visual alignments.

    '
  invariant_exploited: 'Spatial locality invariance: anatomical structures change rapidly in all dimensions,
    so small-kernel convolutions with depth preserve spatial specificity better than large-kernel alternatives
    (k=3 outperforms k=7 by a factor of (7/3)^3 ≈ 12.7× fewer parameters per layer). Additionally, the
    multi-task supervision invariant: structured and unstructured labels provide complementary, non-redundant
    gradient signals that jointly constrain the embedding space more tightly than either alone.

    '
  cost_paid: '3D convolution parameter inflation (k^3 scaling per layer vs k^2 for 2D), requiring careful
    kernel size selection to remain trainable on a single GPU. Report partitioning requires domain-specific
    knowledge of anatomical region boundaries. Multi-task training requires access to both structured
    and unstructured supervision, which may not co-exist in all domains.

    '
  preconditions:
  - Input is a multi-dimensional volumetric array with meaningful spatial structure along all dimensions
  - A pretrained 2D backbone exists whose learned features are reusable in higher dimensions via weight
    inflation
  - Paired supervision in at least two complementary modalities (structured discrete + unstructured long-form)
    is available
  - Long-form text can be partitioned into semantically coherent sub-units aligned to spatial regions
    of the input
  failure_modes:
  - When input is inherently 2D with no meaningful third dimension, 3D inflation adds parameters without
    capturing additional signal
  - When only a single supervision modality is available, the multi-task synergy (0.741 F1 dual vs 0.730
    single) is lost
  - When text cannot be meaningfully partitioned into sub-regions (e.g., holistic descriptions without
    spatial correspondence), the report-splitting advantage (7.9 F1 points) vanishes
  - When downstream tasks require task-specific architectural inductive biases (e.g., full-resolution
    dedicated segmentation), the foundation model underperforms specialized architectures by small margins
  - Cross-domain generalization degrades when report structure and language vary significantly from training
    distribution
sources:
- id: PMC-13082451
  title: 'Merlin: a computed tomography vision–language foundation model and dataset'
  url: https://doi.org/10.1038/s41586-026-10181-8
solves:
- P-merlin-a-computed-tomography-vision-language-foundation-
uses:
- i3d_weight_inflation_from_2d_pretrained
- multi_task_supervision_with_structured_and_unstructured_labels
- anatomical_region_report_decomposition
breaks_obstacle:
- dimensional-mismatch-2d-vlm-to-3d-volume
- token-length-ceiling-in-text-encoders
- long-report-localization-failure
depends_on: []
combines_with:
- ARXIV-2409.12514
provenance:
  memory_snapshot_sha: 2d00e790a94e
  domain_engineer:
    role: eng-01
    exec_on: eng-01
    box: BoxA
    port: '19001'
    tok_s: 58.65
  clarity_editor:
    role: eng-08
    exec_on: eng-19
    box: BoxE
  operator_normalizer:
    role: eng-10
    exec_on: eng-01
    box: BoxA
  intake_triage:
    role: eng-11
    exec_on: eng-18
    box: BoxE
  faithfulness_auditor:
    role: eng-18
    exec_on: eng-11
    box: BoxC
    score: 5
  blind_critic:
    role: eng-16
    exec_on: eng-11
    box: BoxC
    score: 4
---

## 0. One-Sentence Insight & The Trick

- **What Was Getting In The Way:** Existing medical vision-language models were limited to 2D images and short reports, while a single abdominal CT scan comprises upwards of 300 individual 2D slices with radiology reports exceeding 300 words, making it computationally prohibitive to process the full 3D volume at once [s:011].
- **What Changed:** The authors developed a training strategy that processes the entire 3D voxel data in a CT image simultaneously, leveraging a ResNet152 backbone with small convolutional receptive fields (kernel size 3 in both in-plane and out-of-plane dimensions), initialized with I3D weights, and trained via multi-task learning on paired CTs, EHR diagnosis codes, and radiology reports — all on a single GPU in approximately 160 hours [s:012][s:017][s:024].
- **What Moved:** Merlin achieved an average F1 score of 0.741 (95%CI [0.727–0.755]) on zero-shot findings classification, outperforming finetuned 2D BioMedCLIP by 54.7% and 2D-to-3D lifted VLMs by 32.1% on the same task, while also outperforming chest CT foundation models by 12.3% on average AUC despite being trained exclusively on abdominal CTs [s:018][s:036][s:037][s:042].
- **One-Sentence Insight:** Processing full 3D volumes with a carefully chosen convolutional architecture and multi-modal supervision (EHR codes + radiology reports) on a single GPU produces a foundation model that dominates both 2D and 2D-to-3D lifted approaches across diagnostic, prognostic, and segmentation tasks [s:012][s:035].
- **The Trick:** Split radiology reports across anatomical regions during training and use multi-task learning with both structured EHR diagnosis codes and unstructured radiology report text, initialized from I3D ImageNet-pretrained weights inflated to 3D [s:019][s:027].
- **Counterfactual:** Without report splitting, performance drops by an average of 7.9 F1 points (p ≪ 0.01), demonstrating that decomposing the long radiology report into anatomically coherent subparts is essential for the model to learn localized visual-textual alignments [s:019].

## 1. What Was the Problem?

Over 85 million CT scans are performed annually in the US, with approximately one quarter focusing on the abdomen, where each exam can consist of upwards of 300 slices requiring approximately 20 minutes of radiologist interpretation time [s:005]. The number of radiology residency positions has remained relatively constant (1011 in 2006, 1113 in 2020) despite 1,800+ open radiologist positions, creating a significant burden on the existing workforce [s:005]. Current medical vision-language models are generally limited to 2D images and short reports, failing to capture the full 3D volumetric nature of CT imaging where anatomical structures rapidly change in all dimensions [s:004][s:009]. Unlike video analysis where successive frames have high correlation, volumetric anatomical structures require features spanning all 3 dimensions to generate meaningful insights [s:009]. Furthermore, existing methods do not leverage supervision from multiple data types including EHR diagnosis codes and radiology reports available in clinical settings [s:009]. Training models on large 3D data samples requires significant computational resources often unavailable in academic institutions or hospital systems where the data resides [s:011].

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)

The fundamental bottleneck was the dimensional mismatch between 2D vision-language architectures and 3D medical imaging data. Most existing medical VLMs focus on 2D modalities such as radiographs, notwithstanding that most medical imaging studies are 3D in nature [s:009]. Approaches that extend 2D models to 3D by aggregating predictions slice-by-slice or in chunks across 2D image stacks represent an inefficient technique to parse the full 3D imaging volume [s:009]. The computational challenge is compounded by the sheer scale of 3D volumes — a single volumetric image can comprise upwards of 300 individual 2D images, and corresponding radiology reports can exceed 300 words [s:011]. Standard text encoders in existing VLMs (OpenCLIP allows maximum token lengths of 77, BioMedCLIP allows 256) cannot handle the full length of radiology report findings sections, where 21% of findings sections exceed 512 tokens [s:025]. Additionally, clinically-relevant evaluations for benchmarking 3D VLMs across a suite of tasks were lacking, with popular benchmarks based on medical licensing exams garnering criticism for not reflecting real-world clinical use cases [s:011].

## 3. What Solution Worked

Merlin processes the entire 3D voxel data in a CT image at once using a ResNet152 backbone with in-plane and out-of-plane kernel size of 3, initialized with I3D weights where 2D ImageNet pretrained weights are reused within the 3D model [s:012][s:024]. The training strategy leverages multi-task learning with both structured EHR diagnosis codes (1,839,559 codes) and unstructured radiology reports (6,036,645 tokens) from 6,387,231 images across 15,331 CTs, trained on a single NVIDIA A6000 GPU in approximately 160 hours [s:012][s:017]. The text encoder uses a clinical Longformer to handle the full length of radiology reports, overcoming the token length limitations of prior models [s:025]. The training strategy includes radiology report splitting across anatomical regions, which drives the largest impact on performance — without report splitting, performance drops by an average of 7.9 F1 points [s:019]. The model was evaluated on 6 task types comprising 752 individual tasks, covering diagnostic, prognostic, and quality-related tasks, with internal validation on 5,137 CTs and external validation on 44,098 CTs from three external sites [s:013][s:014].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)

1. **Full 3D processing with small receptive fields:** The ResNet152 backbone with kernel size 3 in both in-plane and out-of-plane dimensions outperformed ConvNeXt backbones (kernel size 7) and Swin Transformer backbones, because smaller convolutional receptive fields improve performance for 3D volumetric data where anatomical structures change rapidly in all dimensions [s:024].

2. **I3D weight initialization:** Reusing 2D ImageNet pretrained weights within the 3D model via I3D initialization provides a strong starting point, as demonstrated by ablation studies showing I3D initialization as the top-performing configuration [s:019][s:027].

3. **Multi-task learning with dual supervision:** Training simultaneously on EHR diagnosis codes and radiology reports (rather than staged training) yields the best performance, with an F1 score of 0.741 compared to 0.735 for staged training and 0.730 for radiology-report-only training [s:019].

4. **Radiology report splitting:** Decomposing radiology reports across anatomical regions during training is the single most impactful design choice, improving performance by 7.9 F1 points relative to the no-splitting configuration [s:019].

5. **Clinical Longformer text encoder:** Using a clinical Longformer enables processing of full radiology report findings sections, where 21% exceed 512 tokens — far beyond the 77-token (OpenCLIP) or 256-token (BioMedCLIP) limits of prior models [s:025].

6. **Zero-shot advantage over supervised learning:** Zero-shot Merlin outperformed supervised Merlin baselines in both data-scarce (10% training data, 45.0% increase in F1) and fully-labeled (100% training data, 29.0% increase in F1) settings, demonstrating the data efficiency of vision-language pretraining [s:020].

7. **Cross-anatomy generalization:** Despite being trained exclusively on abdominal CT scans, Merlin outperforms chest CT foundation models by 12.3% on average AUC, surpassing CT-CLIP by 24.7% and M3FM by 14.0%, attributed to the combination of full-volume 3D processing and diverse multi-modal pretraining [s:042].

## 5. Concrete Walkthrough / Core Equation

The core architectural insight involves inflating a 2D convolutional kernel to 3D while preserving the spatial resolution benefits of small kernels. Consider a 3D convolution operation on a CT volume where the kernel size is (3, 3, 3) in the (depth, height, width) dimensions. The key identity is that the number of parameters in a 3D convolutional layer scales linearly with the kernel volume, and for kernel size k, the parameter count per output channel is proportional to k³ [d:toy_check].

```python
# [d:toy_check]
import numpy as np

# Verify that a 3D convolution with kernel_size=3 has the expected
# parameter scaling relative to kernel_size=7 (ConvNeXt)
# For a single input channel, single output channel:
# params = C_in * C_out * k_d * k_h * k_w

C_in, C_out = 64, 64  # typical ResNet channel count

# Merlin uses kernel_size=3 (in-plane and out-of-plane) [s:024]
k_merlin = 3
params_merlin = C_in * C_out * k_merlin**3  # 64*64*27 = 110,592

# ConvNeXt uses kernel_size=7 in-plane [s:024]
k_convnext = 7
params_convnext = C_in * C_out * k_convnext**3  # 64*64*343 = 1,404,928

# The ratio of parameters confirms Merlin's kernel is (7/3)^3 ≈ 12.7x smaller per layer
ratio = params_convnext / params_merlin
assert np.isclose(ratio, (7/3)**3), f"Expected {(7/3)**3:.4f}, got {ratio:.4f}"

# Verify the receptive field advantage: smaller kernels with more layers
# can achieve equivalent receptive field with better spatial resolution
# Two consecutive 3x3x3 conv layers have receptive field 5x5x5
# One 7x7x7 conv layer has receptive field 7x7x7 but with fewer weight-sharing constraints
rf_two_3d = 2 * (3 - 1) + 1  # = 5
rf_one_7d = 7
assert rf_two_3d == 5
assert rf_one_7d == 7
# The paper shows kernel_size=3 outperforms kernel_size=7 [s:024]
# because smaller kernels provide better spatial specificity for 3D anatomy
```

## 6. Verification & Where It Breaks

Merlin was validated internally on 5,137 CTs and externally on 44,098 CTs from three external sites spanning both abdomen and chest anatomies, plus two publicly available datasets (VerSe and TotalSegmentator) [s:014]. External validation demonstrated consistent performance across sites, with Merlin outperforming the second-best alternative architecture baseline by 19.7% on average F1 across all external sites [s:041]. The model showed robustness to distributional shifts in patient age, slice thickness, scanner manufacturer, and radiologist reporting patterns [s:041]. However, Merlin tends to under-report positive findings in generated radiology reports — for example, failing to report cholelithiasis that is present in both the human-generated report and the CT image [s:031]. In the 3D segmentation task with 100% training data, nnUNet slightly outperforms Merlin-initialized models by approximately 0.006 Dice score, attributed to nnUNet's shallower architecture being optimized specifically for segmentation and its hyperparameters being tuned for 3D full-resolution segmentation [s:032][s:034]. The model was trained exclusively on abdominal CT scans, yet generalizes to chest CTs, though retrieval performance decreases on external test sets where report structure and language varies significantly across institutions [s:026][s:042].
