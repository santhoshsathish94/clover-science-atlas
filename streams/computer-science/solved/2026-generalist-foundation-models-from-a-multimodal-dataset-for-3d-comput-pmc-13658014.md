---
schema_version: '2.1'
id: PMC-13658014
kind: solved_problem
title: Generalist foundation models from a multimodal dataset for 3D computed tomography
year: 2026
streams:
- computer-science
solved_by: Human
epistemic_status: benchmark
distillation_status: trusted
source_tier: A
license: cc-by
source_sha256: eac0cc42b30c6d8227ed5f5f11191dece8680593962186d87bb11e71fcb45595
one_sentence_insight: Contrastive pretraining on 50,000 paired 3D CT volumes and radiology reports enables
  zero-shot detection of 18 abnormalities, outperforming fully supervised baselines across three independent
  test sets.
the_trick: CT-CLIP trains a 3D vision transformer and a text transformer jointly so that embeddings of
  matched volume–report pairs are pulled close together in a shared latent space while mismatched pairs
  are pushed apart, using cosine similarity and a temperature-scaled softmax. At inference time, any abnormality
  can be queried by comparing the volume embedding against positive and negative text prompts (e.g., "Emphysema
  is present" vs. "Emphysema is not present") without any task-specific training or fixed label set.
counterfactual: Without the CT-RATE dataset pairing 3D volumes with free-text radiology reports, contrastive
  pretraining on 3D medical imaging is impossible, leaving the field dependent on expensive manual annotation
  for each predefined abnormality class. Supervised classifiers locked to fixed label sets cannot generalize
  to new or evolving clinical targets post-training.
enabling_conditions:
- CT-RATE dataset providing 50,188 paired 3D chest CT volumes with radiology reports from 21,304 patients
- RadBERT-based text classifier extracting 18 abnormality labels from reports using only 1,000 manually
  annotated examples
- 3D vision transformer (CT-ViT) with two-stage spatial and causal attention adapted for volumetric encoding
- Shared latent embedding space between vision and text transformers enabling cosine-similarity-based
  open-vocabulary inference
- Heterogeneous acquisition parameters (multiple scanners, slice thicknesses, pixel spacings) ensuring
  robustness to distribution shift
problem_structure:
  objects: 3D CT volumes (tensor grids of Hounsfield-unit voxels), free-text radiology reports (impression
    and findings sections), text prompts encoding abnormality presence or absence, and learned embeddings
    in a shared vision–text latent space.
  unknown: A mapping from each 3D volume to a probability distribution over arbitrary abnormality classes,
    determined without task-specific annotation, plus a shared embedding space where cosine similarity
    between volume and text embeddings reflects clinical co-occurrence.
  constraints: No manual abnormality labels available at training time; labels must be extracted from
    unstructured text reports. The label set is open-vocabulary at inference, not fixed at training. Volume
    dimensions vary across scanners and protocols (slice thickness 0.035–6 mm, pixel spacing 0.227–1.416
    mm). Single-institution origin introduces potential geographic and clinical bias.
  objective: Maximize cosine similarity between matched volume–report embeddings and minimize similarity
    for mismatched pairs (contrastive loss), then at test time maximize the softmax probability of the
    positive prompt over the negative prompt for each abnormality query.
  regime: Large-sample regime with 50,188 volumes; scaling experiments from 9.8% to 100% of data show
    monotonic improvement in zero-shot classification, indicating the method benefits from data volume
    without saturating at current scale.
  invariants: The shared latent space geometry is invariant to which specific abnormality is queried—any
    abnormality can be expressed as a text prompt pair. The cosine-similarity-plus-softmax decision rule
    remains fixed regardless of the number or identity of target abnormalities.
failed_attempts:
- approach: Supervised 3D classification (e.g., CT-Net) requiring manual annotation for each predefined
    abnormality
  operator_class: prior_heuristic
  failure_class: missing_observable
  why_it_failed: Supervised classifiers demand manual annotation of large 3D datasets for every abnormality
    class, a process requiring significant radiologist time, and they cannot generalize beyond their predefined
    label sets—a critical limitation when clinical needs evolve after training.
  span: s:016
- approach: 2D contrastive image–text pretraining (e.g., on chest radiographs) extended naively to 3D
    volumes
  operator_class: prior_heuristic
  failure_class: missing_observable
  why_it_failed: No publicly available dataset paired 3D medical imaging volumes with textual reports
    existed, making contrastive pretraining on 3D data impossible regardless of model architecture, so
    zero-shot open-vocabulary inference in 3D remained out of reach.
  span: s:004
- approach: Fixed-label supervised multi-abnormality classifiers trained on annotated CT volumes
  operator_class: prior_heuristic
  failure_class: expressiveness_bottleneck
  why_it_failed: Even when labels existed, supervised classifiers were restricted to their predefined
    classes and could not adapt to new abnormalities post-training, creating a hard ceiling on clinical
    utility as diagnostic knowledge evolves.
  span: s:018
operator_interface:
  requires:
  - A large corpus of naturally co-occurring paired samples (structured signal + free-text description)
    sufficient for contrastive alignment
  - A shared latent embedding space of sufficient dimensionality to encode both modalities without collapse
  - A text encoder capable of composing open-vocabulary prompts into meaningful semantic embeddings
  - A temperature parameter τ controlling softmax sharpness over cosine similarities
  produces:
  - A shared embedding space enabling zero-shot open-vocabulary classification of arbitrary novel categories
    via text-prompt cosine comparison
  - Per-category likelihood logits without task-specific training or fixed label sets
  - A frozen vision encoder that can be connected to a generative language model via a lightweight projector
    for downstream interactive tasks
  conflicts_with:
  - Task-specific fine-tuning that degrades the general-purpose multimodal retrieval capability (catastrophic
    forgetting of cross-modal alignment)
  - Domains where the free-text descriptions use heterogeneous or inconsistent terminology across sources,
    degrading prompt sensitivity
  - Scenarios requiring hallucination-free generation when no input signal is provided (model may fabricate
    content absent from input)
operator_card:
  operator_class: problem_reduction_or_unified_interface
  formal_reduction_or_ir: true
  target_problem_or_ir: Reduces multi-task supervised classification (each task requiring manual annotation
    and a fixed label set) to a single contrastive alignment problem over naturally co-occurring paired
    data, then further reduces each downstream classification task to a zero-shot cosine-similarity comparison
    against free-form text prompts in a shared embedding space
  abstract_form: 'Train two encoders (one per modality) jointly by maximizing cosine similarity of aligned
    pairs and minimizing it for misaligned pairs in a shared latent space, then perform arbitrary downstream
    classification by comparing a new input''s embedding against text-embedded category descriptions via
    softmax-normalized cosine distance—eliminating the need for task-specific supervised labels.

    '
  before_state: 'A classification problem with N predefined categories, each requiring manually annotated
    training examples; the model architecture is locked to a fixed label set at training time and cannot
    generalize to novel categories without retraining.

    '
  obstacle: 'No large-scale paired dataset exists that links structured multi-dimensional inputs to free-text
    descriptions, making contrastive pretraining impossible; without such pairing, the rich semantic knowledge
    in unstructured text descriptions cannot be transferred to the input modality, and supervised approaches
    remain bottlenecked by annotation cost and fixed label sets.

    '
  transformation: '(1) Curate a large paired dataset of structured inputs and free-text descriptions.
    (2) Jointly train a pair of modality-specific encoders with a contrastive loss (maximize cosine similarity
    for matched pairs, minimize for mismatched pairs) to project both modalities into a shared latent
    space. (3) At inference, encode a new input and encode positive/negative text prompts for each target
    category; compute softmax over cosine similarities to produce per-category likelihoods without any
    task-specific training.

    '
  invariant_exploited: 'The semantic co-occurrence structure in naturally paired data: when two modalities
    describe the same underlying phenomenon, their embeddings should align regardless of modality-specific
    surface features. The cosine similarity in a shared space is invariant to modality-specific transformations,
    enabling cross-modal transfer of category semantics.

    '
  cost_paid: 'Requires a large paired dataset (tens of thousands of samples) to learn a robust shared
    embedding space; zero-shot performance is sensitive to prompt wording and terminology variability;
    fine-tuning for specific tasks degrades the general-purpose cross-modal retrieval capability (alignment-forgetting
    trade-off); the temperature parameter τ requires tuning to control softmax sharpness.

    '
  preconditions:
  - A sufficiently large corpus of naturally co-occurring paired samples (structured input + free-text
    description) exists or can be curated
  - The free-text descriptions contain enough semantic signal about the target categories to enable meaningful
    text embeddings
  - Both modalities can be encoded into a shared latent space of adequate dimensionality
  - A text encoder capable of composing arbitrary open-vocabulary prompts is available
  failure_modes:
  - When the paired dataset is too small or too homogeneous, the shared embedding space collapses and
    zero-shot classification degrades below supervised baselines
  - When downstream categories use terminology absent from or inconsistent with the training text corpus,
    prompt embeddings fail to align with the correct region of the latent space
  - Task-specific fine-tuning on a narrow set of categories catastrophically degrades the model's open-vocabulary
    retrieval and zero-shot generalization capability
  - When connected to a generative model for interactive use, the system may hallucinate content not present
    in the input signal, requiring external guardrails
sources:
- id: PMC-13658014
  title: Generalist foundation models from a multimodal dataset for 3D computed tomography
  url: https://doi.org/10.1038/s41551-025-01599-y
solves:
- P-generalist-foundation-models-from-a-multimodal-dataset-f
uses:
- contrastive-language-image-pretraining
- zero-shot-open-vocabulary-classification
- vision-language-multimodal-projector
breaks_obstacle:
- missing-paired-multimodal-training-data
- fixed-label-set-supervised-classification
depends_on: []
combines_with: []
provenance:
  memory_snapshot_sha: b71bdd8d6d5d
  domain_engineer:
    role: eng-01
    exec_on: eng-02
    box: BoxA
    port: '19002'
    tok_s: 56.07
  clarity_editor:
    role: eng-08
    exec_on: eng-06
    box: BoxB
  operator_normalizer:
    role: eng-10
    exec_on: eng-00
    box: BoxA
  intake_triage:
    role: eng-11
    exec_on: eng-16
    box: BoxE
  faithfulness_auditor:
    role: eng-18
    exec_on: eng-18
    box: BoxE
    score: 5
  blind_critic:
    role: eng-16
    exec_on: eng-16
    box: BoxE
    score: 5
---

## 0. One-Sentence Insight & The Trick

- **One-Sentence Insight:** A contrastive language–image pretraining framework (CT-CLIP) trained on 50,188 paired 3D chest CT volumes and radiology reports can outperform fully supervised baselines in zero-shot multi-abnormality detection across three independent test sets, without any task-specific annotation [s:005][s:017].
- **The Trick:** Instead of requiring expensive manual abnormality labels, CT-CLIP leverages the rich semantic knowledge already embedded in radiology reports by maximizing cosine similarity between vision-transformer and text-transformer embeddings for paired volume–text samples while minimizing similarity for unpaired samples, enabling open-vocabulary inference at test time [s:010][s:011].
- **Counterfactual:** Without the CT-RATE dataset pairing 3D volumes with text reports, no contrastive pretraining on 3D medical imaging was possible, and the field would have remained restricted to supervised classification with fixed label sets requiring manual annotation [s:004][s:035].

## 1. What Was the Problem?

Three-dimensional medical imaging (CT, MRI) provides far more diagnostic detail than 2D imaging, yet AI development for 3D volumes lagged severely behind 2D because no open-source dataset paired 3D medical images with textual reports [s:003][s:004]. Manual report generation from complex 3D scans is time-consuming and error-prone, creating urgent demand for automation [s:003]. Existing supervised approaches for multi-abnormality classification of CT volumes required manual annotation of large datasets—a process demanding significant time and radiologist expertise [s:008][s:016]. The lack of paired 3D image–text data meant that foundation-model techniques successful in 2D (contrastive language–image pretraining) could not be applied to the far more information-rich 3D domain [s:004][s:035]. The problem was therefore both a data bottleneck (no open 3D volume–report pairs) and a methodological bottleneck (no way to leverage free-text radiology reports for zero-shot 3D understanding) [s:004][s:036].

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)

Prior 2D foundation models (e.g., on chest radiographs) demonstrated that contrastive image–text pretraining enables zero-shot classification without task-specific labels [s:004][s:015]. However, extending this to 3D was blocked by the absence of any publicly available 3D medical imaging dataset paired with textual reports [s:004][s:035]. Supervised 3D models like CT-Net required manual annotation for each predefined abnormality, restricting them to fixed label sets and demanding significant expert time [s:016][s:008]. Even when labels existed, supervised classifiers could not generalize beyond their predefined classes—a critical limitation when clinical needs evolve post-training [s:018][s:036]. The bottleneck was not model architecture but data: without paired 3D volumes and free-text reports at scale, contrastive pretraining was impossible, and without contrastive pretraining, zero-shot open-vocabulary inference was impossible [s:004][s:035].

## 3. What Solution Worked

The authors introduced CT-RATE, an open-source dataset of 50,188 reconstructed 3D chest CT volumes (over 14.3 million 2D slices) from 25,692 scans of 21,304 patients, each paired with radiology reports containing impression and findings sections [s:005][s:006]. On this dataset they trained CT-CLIP, a contrastive language–image pretraining model using a 3D vision transformer (adapted from CT-ViT with two-stage spatial and causal attention) and a text transformer, maximizing embedding similarity for paired samples [s:011]. For zero-shot multi-abnormality detection, they generated positive and negative text prompts per abnormality, projected image and prompt embeddings into a shared latent space, and computed contrastive loss based on distance—outputting logits interpreted as abnormality likelihoods [s:014]. They further developed VocabFine, an open-vocabulary fine-tuning method that preserves both vision and text encoders, and CT-CHAT, a vision–language chat model built by connecting CT-CLIP's frozen vision encoder to Llama 3.1 70B via a multimodal projector with LoRA fine-tuning [s:020][s:022][s:027].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)

1. **Dataset curation:** CT-RATE was assembled from a single institution but captures substantial heterogeneity—varying scanners (Philips 61.5%, Siemens 30.1%, PNMS 8.4%), slice thicknesses (0.035–6 mm), pixel spacings (0.227–1.416 mm), and reconstruction kernels—ensuring robustness to real-world distribution shifts [s:009][s:042].
2. **Label extraction without manual annotation:** A fine-tuned RadBERT text classifier extracted 18 abnormality labels from radiology reports, using only 1,000 manually annotated reports for fine-tuning, achieving robust precision and recall across abnormalities [s:008].
3. **Contrastive pretraining:** CT-CLIP trained a 3D vision transformer and text transformer jointly to maximize cosine similarity of paired volume–report embeddings while minimizing similarity for unpaired samples, using both impression and findings sections combined for superior performance [s:010][s:011].
4. **Zero-shot multi-abnormality detection:** Positive and negative prompts (best: "{Abnormality} is {present/not} present.") were embedded and compared against volume embeddings in the shared latent space, producing per-abnormality logits without any task-specific training [s:014][s:015].
5. **Outperformance of supervised baseline:** On internal validation, zero-shot CT-CLIP achieved mean AUROC 0.102 higher and mean F1 score 0.050 higher than the fully supervised CT-Net baseline; on external RAD-ChestCT, AUROC gain was 0.085 and F1 improvement 0.073; on UPMC external set, AUROC increased by 0.087 and F1 by 0.037 [s:017].
6. **Scaling with data:** Training on 9.8%, 20%, 40%, 60%, 80%, and 100% of CT-RATE showed a consistent trend: larger dataset sizes correlate with improved zero-shot classification scores [s:019].
7. **CT-CHAT for interactive diagnostics:** CT-CLIP's frozen vision encoder was connected to Llama 3.1 70B through a multimodal projector, fine-tuned with LoRA on 2.7 million VQA pairs generated from CT-RATE, enabling question-answering, report generation, and dynamic task switching [s:026][s:027][s:029].

## 5. Concrete Walkthrough / Core Equation

The core mechanism of CT-CLIP's zero-shot classification is a cosine-similarity comparison in a shared embedding space. Given a 3D CT volume encoded into embedding **v** and two text prompts (positive: "Abnormality is present", negative: "Abnormality is not present") encoded into embeddings **p⁺** and **p⁻**, the model computes softmax-normalized logits over the two options based on cosine distances. The probability of abnormality presence is: P(present) = exp(cos(**v**, **p⁺**)/τ) / [exp(cos(**v**, **p⁺**)/τ) + exp(cos(**v**, **p⁻**)/τ)]. Below is a deterministic numpy check verifying this softmax-over-cosine-similarity formula on fixed toy vectors [d:toy_check].

```python
# [d:toy_check]
import numpy as np

def cosine_sim(a, b):
    return np.dot(a, b) / (np.linalg.norm(a) * np.linalg.norm(b))

# Fixed toy embeddings (3D vectors)
v = np.array([1.0, 0.5, -0.3])       # volume embedding
p_pos = np.array([0.9, 0.6, -0.2])   # positive prompt embedding
p_neg = np.array([-0.8, -0.4, 0.3])  # negative prompt embedding
tau = 0.07  # temperature

cos_pos = cosine_sim(v, p_pos)
cos_neg = cosine_sim(v, p_neg)

# Softmax over two options
logits = np.array([cos_pos / tau, cos_neg / tau])
probs = np.exp(logits) / np.exp(logits).sum()

# Verify: positive similarity is higher, so P(present) > 0.5
assert probs[0] > 0.5, "Positive prompt should dominate"
# Verify softmax sums to 1
assert np.isclose(probs.sum(), 1.0), "Probabilities must sum to 1"
# Verify manual computation matches
expected_p_pos = np.exp(cos_pos/tau) / (np.exp(cos_pos/tau) + np.exp(cos_neg/tau))
assert np.isclose(probs[0], expected_p_pos), "Softmax formula mismatch"
```

## 6. Verification & Where It Breaks

**Verification:** CT-CLIP's zero-shot performance was validated on three independent test sets: the CT-RATE internal validation set, the external RAD-ChestCT dataset from a different country, and a private UPMC dataset where an independent clinical team applied the open-source code without any adaptation [s:007][s:017]. All 18 abnormalities showed higher mean AUROC with zero-shot CT-CLIP versus the supervised baseline on internal validation [s:018]. A two-sided unpaired permutation test with 10,000 permutations confirmed statistical significance (P < 0.05) [s:017]. CT-CHAT's report generation was evaluated by three board-certified radiologists scoring 150 reports on a 0–10 scale, with CT-CHAT demonstrating clear superiority over RadFM and CT2Rep [s:032].

**Where it breaks:** The dataset originates from a single institution, introducing potential geographic and clinical biases that may limit generalizability to other populations [s:039]. CT-CLIP's zero-shot detection depends heavily on the specific terminology used in reports and the choice of prompts—variability in how diseases are described across radiology practices can affect accuracy [s:039]. The VocabFine fine-tuning approach, while improving detection accuracy, substantially degrades text-to-image retrieval Recall@K compared to the pretrained CT-CLIP, indicating that task-specific fine-tuning trades off general-purpose multimodal capabilities [s:025]. Additionally, CT-CHAT can hallucinate pathologies when no input volume is provided, necessitating a guardrail system prompt [s:028].
