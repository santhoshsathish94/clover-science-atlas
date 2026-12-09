---
schema_version: '2.1'
id: PMC-12375113
kind: solved_problem
title: Towards generalist foundation model for radiology by leveraging web-scale 2D&3D medical data
year: 2025
streams:
- computer-science
solved_by: Human
epistemic_status: benchmark
distillation_status: trusted
source_tier: A
license: cc-by-nc-nd
source_sha256: a0a24da0986b42f790756abfc0edb9a8732b84cb018f3a9e86067ca8f3c8becc
raw_observation:
  what_was_getting_in_the_way: 'Medical AI was built task-by-task — separate architectures for diagnosis,
    report generation, VQA — with no single model that could ingest both 2D images and 3D volumes alongside
    text [s:004]. Training data was also fragmented: no large-scale, diverse, multimodal dataset existed
    to support a generalist medical model [s:003].'
  what_changed: The authors built four new multimodal datasets totaling 13M 2D images and 615K 3D scans,
    merged them into MedMD (16M scans), and trained RadFM — a visually conditioned auto-regressive text
    generation model that accepts interleaved text and 2D/3D medical scans as input [s:009][s:010].
  what_moved: On disease diagnosis, existing foundation models scored near-random ~50% accuracy; RadFM
    achieved 59.96%, 68.82%, 56.32%, 83.62%, and 72.95% ACC across five diagnosis datasets [s:018].
one_sentence_insight: A single auto-regressive model pretrained on 16M web-scraped multimodal radiology
  scans and fine-tuned with domain-specific instruction tuning outperforms both GPT-4V and task-specific
  medical models across diagnosis, VQA, and report generation [s:002][s:018].
the_trick: 'Two-stage training: broad pretraining on 16M scans across all medical domains (MedMD), then
  domain-specific visual instruction tuning on a curated 3M radiology-only subset (RadMD). The ablation
  shows both stages are critical — without instruction tuning the model "can hardly respond correctly
  to diverse task instructions," and without the newly collected internet-sourced datasets, performance
  degrades across all task types [s:010][s:019].'
counterfactual: Without the newly collected internet-sourced datasets, the ablation ("w/o Our Data") shows
  degraded performance across all task types, confirming that web-scale data curation was essential to
  the gains [s:019]. Without instruction tuning, the model cannot follow diverse clinical task instructions
  at all [s:019].
enabling_conditions:
- Web-scale multimodal dataset (MedMD, 16M scans across 17 medical systems and 5,000+ diseases) assembled
  from clinician-reviewed internet-sourced radiological images
- Unified 3D ViT image encoder (patch size 32) that processes both 2D and 3D medical scans into a shared
  token space
- Two-stage training pipeline separating broad-domain pretraining from domain-specific visual instruction
  tuning
- Auto-regressive text decoder that accepts interleaved visual and text tokens in a single sequence
- Curated instruction-tuning subset (RadMD, 3M radiology-only samples) covering diagnosis, VQA, report
  generation, and rationale diagnosis tasks
problem_structure:
  objects: Interleaved sequences of visual tokens (from 2D images and 3D volumes encoded by a 3D ViT with
    patch size 32) and text tokens, fed into a single auto-regressive decoder.
  unknown: A mapping from interleaved visual-text input sequences to clinically correct text outputs (diagnosis
    labels, VQA answers, radiology reports, rationale diagnoses) across diverse medical tasks.
  constraints: Visual token count scales as ceil(D/p) × ceil(H/p) × ceil(W/p) with patch size p=32; halving
    p to 16 increases token count 8× for a 3D volume, making attention computation prohibitively expensive
    [s:020][s:022]. Input modalities span 2D (X-ray, ultrasound) and 3D (CT, MRI) with no unified prior
    architecture.
  objective: Maximize zero-shot and fine-tuned accuracy across diagnosis, VQA, and report generation tasks
    simultaneously, using a single model rather than task-specific architectures.
  regime: Web-scale pretraining regime (16M scans) with domain-specific fine-tuning on 3M curated radiology
    samples; evaluation spans 9 public benchmarks plus a new 3-task generative benchmark (RadBench).
  invariants: The 3D ViT patch size of 32 is the practical sweet spot — larger patches degrade performance,
    smaller patches cause unacceptable computational cost [s:022]. Prompt engineering (role-play, GPT-4-synonymous
    prompts) has negligible effect, confirming capability comes from data and architecture, not prompt
    design [s:022].
failed_attempts:
- approach: Task-by-task bespoke architectures (separate classifier for diagnosis, separate seq2seq for
    report generation, separate model for VQA)
  operator_class: prior_heuristic
  failure_class: expressiveness_bottleneck
  why_it_failed: Each task-specific model could only handle its own narrow slice of clinical capability,
    making it impossible for any single system to fuse information across modalities or handle a wide
    spectrum of tasks in a single forward pass [s:004].
  span: s:004
- approach: Existing medical foundation models evaluated on disease diagnosis tasks
  operator_class: prior_heuristic
  failure_class: missing_observable
  why_it_failed: Existing foundation models performed at near-chance levels (~50% accuracy on binary judgment
    prompts), indicating they simply could not extract clinically meaningful signal from medical images
    due to insufficient training data coverage and modality diversity [s:018].
  span: s:018
- approach: Narrow task-specific benchmarks (VinDr-Mammo, VQA-RAD) used as sole evaluation
  operator_class: prior_heuristic
  failure_class: expressiveness_bottleneck
  why_it_failed: Benchmarks tested only narrow slices of clinical capability, making it impossible to
    determine whether a foundation model was genuinely generalizing across the full range of clinical
    tasks [s:005].
  span: s:005
operator_interface:
  requires:
  - A heterogeneous corpus of multimodal inputs (≥2 modality types) with aligned textual annotations,
    aggregated at web-scale (millions of samples)
  - A unified tokenization interface that maps each modality into a shared embedding space consumable
    by a single auto-regressive decoder
  - A two-stage training pipeline (broad pretraining corpus → domain-specific instruction-tuning corpus)
    with the second stage strictly downstream of the first
  produces:
  - A single model that accepts interleaved multimodal tokens and generates task-appropriate text outputs
    across multiple task types without task-specific architectural heads
  - A pretrained encoder whose representations transfer to downstream task-specific fine-tuning, improving
    over task-specific baselines
  conflicts_with:
  - Tasks requiring fine-grained spatial or differential reasoning where broad vocabulary coverage substitutes
    for precise discriminative analysis
  - Domains where instruction-following capability is absent from the instruction-tuning corpus, causing
    the model to default to generic background knowledge
operator_card:
  operator_class: problem_reduction_or_unified_interface
  formal_reduction_or_ir: true
  target_problem_or_ir: Reduces N task-specific multimodal learning problems (each with bespoke architecture
    and narrow data) to a single auto-regressive sequence-to-sequence interface over a unified multimodal
    token space
  abstract_form: 'Aggregate heterogeneous, fragmented data sources into a single large-scale multimodal
    corpus, then train one auto-regressive model on a unified token sequence that interleaves modality-specific
    embeddings with text tokens, followed by domain-specific instruction tuning to activate task-following
    behavior.

    '
  before_state: 'N separate task-specific models, each with its own architecture, trained on small narrow
    datasets; no model can ingest multiple modality types or handle multiple task types in a single forward
    pass; existing models perform near-chance on cross-task evaluation.

    '
  obstacle: 'Architectural fragmentation (one architecture per task) combined with data fragmentation
    (no large-scale diverse multimodal corpus) prevents any single model from generalizing across tasks
    and modalities.

    '
  transformation: '(1) Harvest and merge heterogeneous multimodal sources into a single large-scale corpus
    spanning all target modalities. (2) Map each modality into a shared embedding space via modality-specific
    encoders (e.g., 3D ViT for volumetric scans). (3) Concatenate visual and text tokens into a single
    sequence fed to one auto-regressive decoder. (4) Fine-tune on domain-specific instruction-tuning data
    to teach task-following without changing architecture.

    '
  invariant_exploited: 'Auto-regressive sequence modeling is modality-agnostic at the token level: any
    input that can be embedded into the shared token space can be processed by the same decoder, so the
    task boundary is defined by the instruction prompt rather than by architectural specialization.

    '
  cost_paid: '(1) Web-scale data curation effort (millions of samples harvested and cleaned). (2) Patch-size
    tradeoff: patch size 32 chosen as sweet spot; halving to 16 increases token count 8× for a 3D volume,
    making attention computation prohibitively expensive. (3) Two-stage training pipeline adds complexity
    over single-stage training. (4) Model still fails at fine-grained differential diagnosis and spatial
    reasoning (laterality, tumor subtype discrimination).

    '
  preconditions:
  - A sufficiently large and diverse multimodal corpus (millions of samples) must be available or constructible
    from web-scale sources
  - Each modality must have a viable encoder that produces embeddings in a shared token space
  - Downstream tasks must be expressible as text-generation instructions (not requiring non-generative
    outputs like pixel-level segmentation masks)
  - Instruction-tuning data covering the target task distribution must exist or be synthesizable
  failure_modes:
  - Fine-grained discriminative tasks where closely related categories require precise spatial or structural
    reasoning beyond broad vocabulary coverage
  - Tasks requiring case-specific reasoning where the model defaults to generic textbook knowledge rather
    than patient-specific analysis
  - Spatial reasoning tasks (e.g., laterality determination) where the token-level representation loses
    precise spatial relationships
  - Domains absent from the instruction-tuning corpus, where the model cannot follow task instructions
    and produces unstructured output
sources:
- id: PMC-12375113
  title: Towards generalist foundation model for radiology by leveraging web-scale 2D&3D medical data
  url: https://doi.org/10.1038/s41467-025-62385-7
solves:
- P-towards-generalist-foundation-model-for-radiology-by-lev
uses:
- multi-source-data-fusion
breaks_obstacle:
- task-specific-architecture-fragmentation
- insufficient-multimodal-training-data-scale
depends_on: []
combines_with: []
provenance:
  memory_snapshot_sha: b73710700fd5
  domain_engineer:
    role: eng-01
    exec_on: eng-01
    box: BoxA
    port: '19001'
    tok_s: 58.03
  clarity_editor:
    role: eng-08
    exec_on: eng-01
    box: BoxA
  operator_normalizer:
    role: eng-10
    exec_on: eng-01
    box: BoxA
  intake_triage:
    role: eng-11
    exec_on: eng-05
    box: BoxB
  faithfulness_auditor:
    role: eng-18
    exec_on: eng-11
    box: BoxC
    score: 5
  blind_critic:
    role: eng-16
    exec_on: eng-16
    box: BoxE
    score: 4
---

## 0. One-Sentence Insight & The Trick

- **What Was Getting In The Way:** Medical AI had been built task-by-task — separate architectures for diagnosis, report generation, VQA — with no single model that could ingest both 2D images (X-ray, ultrasound) and 3D volumes (CT, MRI) alongside text and produce answers across all those tasks [s:004]. Training data was also fragmented: no large-scale, diverse, multimodal dataset existed to support a generalist medical model [s:003].
- **What Changed:** The authors built four new multimodal datasets (PMC-Inline, RP3D, PMC-CaseReport, MPx) totaling 13M 2D images and 615K 3D scans, merged them with existing collections into MedMD (16M scans), and trained a visually conditioned auto-regressive text generation model (RadFM) that accepts interleaved text and 2D/3D medical scans as input [s:009][s:010].
- **What Moved:** On disease diagnosis, existing foundation models scored near-random ~50% accuracy; RadFM achieved 59.96%, 68.82%, 56.32%, 83.62%, and 72.95% ACC across five diagnosis datasets [s:018]. On report generation, RadFM improved UMLS_Precision from 9.61 to 22.49% and UMLS_Recall from 3.66 to 12.07% in zero-shot settings [s:028].
- **One-Sentence Insight:** A single auto-regressive model pretrained on a massive, web-scraped multimodal radiology corpus and then fine-tuned with domain-specific instruction tuning can outperform both general-purpose multimodal models (GPT-4V) and task-specific medical models across diagnosis, VQA, and report generation [s:002][s:018].
- **The Trick:** Two-stage training — broad pretraining on 16M scans across all medical domains (MedMD), then domain-specific visual instruction tuning on a curated 3M radiology-only subset (RadMD) — which the ablation shows is critical: without instruction tuning the model "can hardly respond correctly to diverse task instructions" [s:010][s:019].
- **Counterfactual:** Without the newly collected internet-sourced datasets, the ablation ("w/o Our Data") shows degraded performance across all task types, confirming that web-scale data curation was essential to the gains [s:019].

## 1. What Was the Problem?

Developing a generalist medical foundation model for radiology faced three concrete blockers [s:006]. First, medicine inherently requires understanding multimodal data — text (EHR, reports), 1D signals (ECG), 2D images (ultrasound, X-ray), 3D volumes (CT, MRI), and genomics — yet no large-scale, diverse, multimodal training dataset existed [s:003]. Second, the field had followed a divide-and-conquer paradigm where every clinical task (diagnosis, report generation, VQA) got its own bespoke architecture, meaning no single model could fuse information from different modalities and handle a wide spectrum of tasks [s:004]. Third, existing benchmarks relied on small, task-specific test sets that could not comprehensively measure progress across the full range of clinical tasks a foundation model should handle [s:005]. The authors set out to address all three gaps simultaneously: build the data, design the architecture, and create the benchmark [s:002].

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)

The core bottleneck was architectural fragmentation. Prior medical AI systems were built task-by-task: a classifier for diagnosis, a separate seq2seq model for report generation, another for VQA — each with its own architecture and training pipeline [s:004]. This meant no model could take a 3D CT scan and answer a free-text clinical question, generate a radiology report, and provide diagnostic rationale in a single forward pass. On the data side, existing medical datasets were too small and too narrow in modality coverage to train a generalist model [s:003]. On the evaluation side, benchmarks like VinDr-Mammo or VQA-RAD tested only narrow slices of clinical capability, making it impossible to see whether a foundation model was genuinely generalizing [s:005]. When existing foundation models were tested on disease diagnosis tasks, they performed at near-chance levels — accuracy scores of nearly 50% on binary judgment prompts — indicating they simply could not extract clinically meaningful signal from medical images [s:018].

## 3. What Solution Worked

The solution has three pillars. **Data:** The authors constructed four new datasets by harvesting highly specialized, clinician-reviewed radiological images from the internet — PMC-Inline, RP3D, PMC-CaseReport, and MPx — yielding 13M 2D images and 615K 3D scans [s:009]. Combined with existing datasets, this formed MedMD (16M total scans) covering 17 medical systems and over 5,000 diseases [s:009]. **Architecture:** RadFM is a visually conditioned auto-regressive text generation model that accepts interleaved text and 2D or 3D medical scans, using a 3D ViT image encoder with patch size 32 [s:010][s:020]. Training proceeds in two stages: broad pretraining on MedMD, then domain-specific visual instruction tuning on RadMD (3M curated radiology-only samples) [s:010]. **Benchmark:** The authors created RadBench with three generative tasks — medical VQA, report generation, and rationale diagnosis — all manually verified, covering 3D scan inputs closer to real clinical scenarios [s:011][s:023]. The ablation confirmed both stages matter: removing instruction tuning caused the model to fail at following diverse task instructions, and removing the new datasets degraded performance across all task types [s:019].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)

1. **Harvest web-scale multimodal data.** Four new datasets were built from internet-sourced radiological images with clinician-reviewed diagnosis labels, adding 13M 2D and 615K 3D scans to existing collections to form MedMD with 16M total scans across 17 medical systems and 5,000+ diseases [s:009].
2. **Pretrain on broad medical domain.** The 3D ViT encoder (patch size 32) processes 2D and 3D medical scans; the auto-regressive text decoder generates responses conditioned on visual tokens interleaved with text tokens [s:010][s:020]. Pretraining on the full MedMD dataset gives the model broad medical knowledge across modalities [s:010].
3. **Domain-specific instruction tuning on RadMD.** A filtered 3M-sample radiology-only subset (RadMD) is used for visual instruction tuning, teaching the model to follow diverse clinical task instructions — diagnosis, VQA, report generation, rationale diagnosis [s:010]. The ablation shows this step is critical: without it, the model "can hardly respond correctly to diverse task instructions" [s:019].
4. **Patch size 32 confirmed optimal.** Testing larger patch sizes degraded performance; smaller patches would increase token count and computational cost unacceptably, confirming patch size 32 as the practical sweet spot [s:022].
5. **Prompt design is not the bottleneck.** Adding role-play elements or GPT-4-generated synonymous prompts had little to no effect on performance, indicating the model's capability comes from data and architecture, not prompt engineering [s:022].
6. **Task-specific fine-tuning transfers well.** Using RadFM's pretrained image encoder as initialization for downstream diagnosis tasks improved AUC across 10 datasets spanning CT, MRI, X-ray, and PET-CT modalities, e.g., 90.61 AUC on BraTs2019 (vs. 88.06 SOTA) and 83.23 AUC on LDCT (vs. 82.1 SOTA) [s:034][s:036].

## 5. Concrete Walkthrough / Core Equation

The core architectural idea is that a visually conditioned auto-regressive model maps interleaved visual and text tokens into a single sequence, where the image encoder produces patch-level embeddings that are concatenated with text token embeddings before feeding into the decoder [s:010]. A key design choice is the 3D ViT patch size: for a 3D volume of shape $(D, H, W)$, the number of visual tokens is $\lceil D/p \rceil \times \lceil H/p \rceil \times \lceil W/p \rceil$ where $p = 32$ [s:020]. Below we verify that halving the patch size quadruples the token count per spatial dimension, which explains the computational cost explosion the authors cite [d:toy_check].

```python
# [d:toy_check]
import numpy as np

# Toy 3D volume: 64 x 96 x 96 voxels
D, H, W = 64, 96, 96

# Patch size 32 (RadFM default)
p_default = 32
tokens_default = (D // p_default) * (H // p_default) * (W // p_default)

# Patch size 16 (hypothetical smaller patch)
p_small = 16
tokens_small = (D // p_small) * (H // p_small) * (W // p_small)

# Verify: halving patch size quadruples token count per dimension,
# so total tokens scale by 2^3 = 8x
assert tokens_default == 2 * 3 * 3, f"Expected 18, got {tokens_default}"
assert tokens_small == 4 * 6 * 6, f"Expected 144, got {tokens_small}"
assert tokens_small / tokens_default == 8, "Token count should scale 8x"

# Verify: larger patch (64) reduces tokens
p_large = 64
tokens_large = (D // p_large) * (H // p_large) * (W // p_large)
assert tokens_large == 1 * 1 * 1, f"Expected 1, got {tokens_large}"
assert tokens_large < tokens_default, "Larger patch = fewer tokens (but worse performance per [s:022])"
```

This confirms the tradeoff: patch size 32 yields 18 tokens for a modest 3D volume, while patch size 16 would yield 144 tokens (8× more), making attention computation prohibitively expensive — exactly the "unacceptable computational cost" the authors describe [s:022][d:toy_check].

## 6. Verification & Where It Breaks

**Verification.** RadFM was evaluated on 9 public benchmarks (zero-shot) and the new RadBench (3 generative tasks), compared against OpenFlamingo, MedVInT, LLaVA-Med, MedFlamingo, and GPT-4V [s:017]. On disease diagnosis, RadFM achieved 59.96–83.62% ACC across five datasets where baselines scored near 50% [s:018]. On RadBench report generation, RadFM improved UMLS_Precision from 9.61 to 22.49% and UMLS_Recall from 3.66 to 12.07% over the next-best model [s:028]. Human clinician ratings showed RadFM preferred over open-source models on all three generative tasks, falling behind GPT-4V only on rationale diagnosis [s:032]. Task-specific fine-tuning improved AUC on 10 downstream datasets across CT, MRI, X-ray, and PET-CT [s:034].

**Where it breaks.** Qualitative analysis reveals two failure modes. First, fine-grained tumor discrimination fails: the model confused "ectopic ACTH-producing tumor" with "primary lung neoplasm," indicating it cannot reliably distinguish closely related pathology subtypes [s:040]. Second, generated reports and rationale diagnoses tend to produce general background medical knowledge rather than case-specific reasoning — the rationale for a pulmonary embolism case, for example, reads more like textbook description than patient-specific analysis [s:042]. Generated reports also frequently miss laterality information (left vs. right anatomical regions) [s:041]. These failures suggest the model has learned broad radiological vocabulary but has not yet achieved the fine-grained spatial and differential-diagnostic reasoning that clinical practice demands [s:040][s:041][s:042].
