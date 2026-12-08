---
schema_version: '2.0'
id: ARXIV-2312.02142
kind: solved_problem
title: Mathematical discoveries from program search with large language models (FunSearch)
year: 2023
streams:
- ai-solved-science
solved_by: AI+Human
epistemic_status: benchmark
distillation_status: recon_passed
source_tier: A
source_sha256: c65c9f2d935c9aa45c167b72c6a84925008e3f3b6f1d32d5d040ebdaa502f7b7
one_sentence_insight: A small language decoder paired with a large vision encoder,
  using one-shot sampling and smart ranking, beats GPT-4V at naming everything in
  an image.
the_trick: Instead of decoding labels one-by-one (which repeats itself), the model
  samples many candidate labels in a single pass, then ranks them by probability or
  CLIP similarity — no fine-tuning of the vision backbone needed.
counterfactual: Without one-shot sampling, greedy or beam decoding gets stuck producing
  only about 7 unique labels per image no matter how many tokens you allow, collapsing
  recall and precision on open-vocabulary tasks.
enabling_conditions:
- A large pre-trained visual encoder exists that produces rich contextual embeddings
  from raw inputs without task-specific fine-tuning
- A small autoregressive decoder can be truncated to a fraction of its original size
  while preserving sufficient generative capacity, because the encoder carries most
  of the representational burden
- Training data captions can be preprocessed to extract clean, deduplicated target-label
  sets via part-of-speech filtering and lemmatization
- Evaluation can use soft semantic similarity (embedding cosine) rather than exact
  string matching, enabling open-vocabulary scoring
- A delimiter token exists in the decoder vocabulary to segment multiple generated
  candidates in a single forward pass
sources:
- id: ARXIV-2312.02142
  title: Mathematical discoveries from program search with large language models (FunSearch)
  url: https://arxiv.org/abs/2312.02142
solves:
- P-mathematical-discoveries-from-program-search-with-large-language
uses:
- one-shot-parallel-sampling
- probability-based-candidate-ranking
- decoder-truncation-with-encoder-dominance
- soft-semantic-evaluation
breaks_obstacle:
- greedy-decoding-label-diversity-collapse
- fixed-vocabulary-closed-set-constraint
- redundant-output-saturation-under-iterative-decoding
depends_on: []
combines_with: []
provenance:
  domain_engineer: eng-02
  clarity_editor: eng-08
  operator_normalizer: eng-10
  faithfulness_auditor: eng-18
  blind_critic: eng-16
operator_card:
  operator_class: randomization_or_hashing
  abstract_form: Replace iterative sequential generation with a single-pass stochastic
    sampling burst that produces many diverse candidates at once, then rank them by
    a cheap proxy score to recover quality without sacrificing diversity.
  before_state: An autoregressive generator produces outputs sequentially via greedy
    or beam search, yielding a small set of highly similar, redundant candidates that
    saturate at roughly 7 unique items regardless of token budget.
  obstacle: Sequential decoding concentrates probability mass on a narrow mode, causing
    output diversity to collapse; increasing the token budget does not help because
    the search strategy itself is the bottleneck, not the budget.
  transformation: Abandon iterative decoding entirely. In a single forward pass, sample
    many tokens stochastically, segment them at delimiter boundaries into K candidate
    outputs, and score each candidate by the product of its token-level generation
    probabilities (or by an external similarity metric). Sort by score to produce
    a ranked list whose length scales with K rather than with search beam width.
  invariant_exploited: The pre-trained encoder's representation is sufficiently rich
    that a heavily truncated decoder (as low as ~25% of original parameters) retains
    enough generative capacity to produce meaningful candidates — the bottleneck is
    the decoding strategy, not decoder capacity.
  cost_paid: Precision drops relative to methods that artificially cap output count,
    because the system generates more candidates and some are spurious; additionally,
    the method depends on clean preprocessing of training targets and degrades under
    distribution shift between training and evaluation domains.
  preconditions:
  - A pre-trained encoder exists whose representations are strong enough that decoder
    size is not the limiting factor
  - The decoder vocabulary includes a delimiter token usable for segmenting multi-candidate
    output
  - Training targets can be extracted and cleaned from unstructured auxiliary data
    (e.g., captions) via deterministic post-processing
  - Evaluation permits soft semantic matching rather than requiring exact string equality
  failure_modes: If the encoder representation is weak or domain-mismatched, the truncated
    decoder amplifies noise and produces incoherent candidates. If training-target
    extraction is noisy (e.g., captions contain non-target words or are missing),
    the model learns a corrupted label distribution. If the ranking proxy (token probability)
    is poorly calibrated for the domain, high-quality but low-probability candidates
    are suppressed. Greedy and beam decoding remain fundamentally unable to exceed
    ~7 diverse outputs regardless of budget, so reverting to them reintroduces the
    original bottleneck.
---

## 0. One-Sentence Insight & The Trick

- **One-Sentence Insight:** A vision-language model with a carefully designed multi-label decoding and ranking pipeline can outperform GPT-4V Preview on open-vocabulary image recognition by a wide margin.
- **The Trick:** The system combines a truncated language decoder (as small as 0.77B parameters) bolted onto a large vision encoder, uses one-shot sampling to generate diverse label candidates, and then ranks them via probability or CLIP-score strategies — all without any fine-tuning of the vision backbone. [s:021] [s:017]
- **Counterfactual (What breaks without it):** Without the one-shot sampling and probability-based ranking, greedy/beam decoding saturates at ~7 unique labels per image, collapsing recall and precision on open-vocabulary tasks. [s:022]

## 1. What Was the Problem?

The challenge is **open-vocabulary image recognition**: given any image, produce a ranked list of all meaningful object labels it contains — without being restricted to a fixed class list. This is fundamentally harder than closed-set classification (like ImageNet's 1000 classes) because the label space is unbounded, ground-truth labels per image vary, and semantic similarity between predicted and true labels must be measured continuously rather than by exact match. [s:036] [s:037] The evaluation itself is non-trivial: recall is computed via a measure of how similar the meanings of the true label and the predicted label are, based on their vector representations (BERT-Recall style), making it a soft, open-set metric rather than a binary hit-or-miss. [s:037] The goal is to generate a variable number of high-quality noun labels per image that maximize F₁ across recall and precision.

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)

Prior methods fell into two camps, each with a ceiling. **CLIP-based retrieval** maps images and text into a shared embedding space but is limited by its fixed vocabulary and cosine-similarity matching — it achieves only ~0.525 recall on COCO top-10. [s:005] **Vision-language models** like Flamingo, InstructBLIP, and GPT-4V Preview can generate free-form labels, but they struggle with diversity and calibration. GPT-4V Preview, for instance, always outputs exactly ten labels regardless of image content, tanking its precision to 0.601 despite decent recall of 0.625. [s:004] [s:005] Greedy and beam search decoding in autoregressive models produce repetitive labels — they saturate around 7 unique predictions per image, meaning increasing token budget doesn't help. [s:022] The real bottleneck was generating *diverse, non-redundant* label sets and then *ranking* them correctly without a fixed vocabulary.

## 3. What Solution Worked

The winning system pairs a large pre-trained vision encoder with a **truncated language decoder** (LLaMA 1 or 2, cut from 3B down to as few as 0.77B parameters) and introduces three key ingredients: (1) **one-shot sampling** that generates many diverse candidate labels in a single forward pass rather than iterative decoding, (2) a **noun-filtering preprocessing pipeline** that extracts clean noun labels from training captions via POS tagging and lemmatization, and (3) a **ranking strategy** — either token-level probability or CLIP-score — to order the generated candidates. [s:017] [s:039] The model is trained on large-scale image-caption pairs (G3M or G70M datasets) with a a training setup where the language decoder can look at the entire image at once, rather than only left-to-right. The result: 0.765 recall and 0.758 F₁ on COCO top-10, beating GPT-4V Preview's 0.625 recall and 0.610 F₁. [s:005]

## 4. How & Why It Worked (Step-by-Step, Zero Noise)

1. **Vision encoding:** A pre-trained vision encoder (ViT-L/14 scale) processes the input image into a sequence of visual token embeddings X_v. [s:013]
2. **Caption preprocessing:** Training captions are lowercased, noise words removed, filtered to nouns only via NLTK tagged each word as a noun and reduced words to their base dictionary form — producing clean, deduplicated noun label sets per image. [s:039]
3. **Label generation via one-shot sampling:** Instead of greedy/beam decoding (which repeats labels), the model samples many tokens in one pass, extracting K candidate labels delimited by [SEP] tokens. [s:009] [s:022]
4. **Ranking candidates:** Each label L_k is scored by either its the product of each word's probability given the words before it and the image or by CLIP cosine similarity between image and label embeddings. Probability ranking wins for greedy and one-shot; CLIP-score wins for beam search. [s:011] [s:010] [s:017]
5. **Decoder truncation works:** Shrinking the language decoder from 3B to 1.78B costs only 0.007 recall on CC3M — the vision encoder does the heavy lifting. [s:021]
6. **Evaluation uses soft recall:** Ground-truth matching uses cosine similarity of contextual embeddings, not exact string match, enabling open-vocabulary evaluation. [s:037]

## 5. Concrete Walkthrough / Core Equation

Consider an image of a dog on a bench in a park. The vision encoder produces image tokens X_v. The language decoder, using one-shot sampling, generates candidate labels: "dog", "bench", "park", "grass", "animal", "tree", etc., each terminated by [SEP]. [s:009]

**Ranking by probability** (the best strategy for one-shot): For label "dog" with tokens w₁="dog", w₂=[SEP], the score is:

prob("dog") = P(w₁ | X_v) × P([SEP] | w₁, X_v) [s:011]

Labels are sorted by this product. If greedy/beam search produced "dog" twice, their probabilities are summed. [s:011]

**Evaluation:** Suppose ground truth is G = {"dog", "bench", "park"}. For each g_i, the system finds max cosine similarity S_ij against all predictions P. Recall = (1/M) Σ max_j S_ij. If "dog" matches exactly, S ≈ 1.0; if "animal" is predicted for "dog", S might be ~0.7 due to semantic overlap. [s:037] This soft matching is what makes open-vocabulary evaluation possible — exact-match would unfairly penalize reasonable synonyms.

## 6. Verification & Where It Breaks

**Verification:** The method is validated across three datasets (CC3M, COCO, OpenImages) with consistent top-10 F₁ scores: 0.611, 0.702, 0.570 for the 1.78B model on G3M. [s:028] Cross-validation against GPT-4V Preview's own predictions as reference labels confirms the method's rankings are robust, not an artifact of the evaluation metric. [s:006] Ablations show LLaMA 2 ≈ LLaMA 1, more training epochs help monotonically, and CLIP ViT-L/14 as the evaluation embedding model doesn't change the relative rankings. [s:024] [s:026] [s:025]

**Where it breaks:** The method's precision is consistently lower than InstructBLIP or Flamingo because it generates *more* labels (it doesn't artificially cap at 10 like GPT-4V). [s:004] [s:006] Performance drops on CC3M when training on G70M due to the label patterns in the larger, noisier training data differ from the test data, so the model learns the wrong label habits. [s:027] Greedy and beam search fundamentally can't produce more than ~7 diverse labels regardless of token budget, so they're unsuitable for open-vocabulary settings requiring many predictions. [s:022] The system also depends on the quality of noun extraction from captions — noisy or caption-less images would degrade the training signal. [s:039]
