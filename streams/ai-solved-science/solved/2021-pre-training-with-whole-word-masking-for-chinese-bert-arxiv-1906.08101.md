---
schema_version: '2.1'
id: ARXIV-1906.08101
kind: solved_problem
title: Pre-Training With Whole Word Masking for Chinese BERT
year: 2021
streams:
- ai-solved-science
solved_by: AI+Human
epistemic_status: benchmark
distillation_status: trusted
source_tier: A
license: OA-Verified
source_sha256: b64889771aa6207fb74b761511bbf88e7c8d436eb569b63ce788e1cbea61c3da
one_sentence_insight: Replacing artificial [MASK] tokens with semantically similar words turns masked
  language model pre-training into a natural text-correction task that matches real downstream usage.
the_trick: MacBERT replaces 80% of selected tokens with word2vec-synonym substitutes, 10% with random
  words, and keeps 10% unchanged, so the model learns to correct corrupted text rather than fill in a
  special placeholder token. This reframes the pre-training objective from an artificial fill-in-the-blank
  task into a distribution much closer to the clean text the model encounters at fine-tuning time.
counterfactual: Without correction-style masking, the model still sees [MASK] tokens it never encounters
  downstream, leaving a persistent distribution gap that degrades fine-tuning performance, especially
  on demanding tasks like machine reading comprehension.
enabling_conditions:
- A word2vec-based Synonyms toolkit capable of finding semantically similar substitute words for Chinese
  tokens
- Chinese word segmentation via LTP to enable whole-word masking adapted to Chinese boundaries
- N-gram masking selection strategy (40% unigram, 30% bigram, 20% trigram, 10% 4-gram) covering 15% of
  input tokens
- Sentence Order Prediction (SOP) replacing Next Sentence Prediction for harder negative samples
- Extended training data (5.4B words beyond Wikipedia) and two-phase sequence-length schedule (128 → 512
  tokens)
problem_structure:
  objects: A Transformer encoder mapping a sequence of token embeddings through multiple self-attention
    layers to produce contextual hidden-state representations, plus a shared word-embedding projection
    matrix W_e ∈ R^{|V| × d} for vocabulary prediction.
  unknown: The optimal contextual representation of each masked or corrupted token position, learned so
    that the pre-training objective distribution aligns with the clean-text distribution encountered at
    fine-tuning.
  constraints: Only 15% of input tokens are selected for corruption; replacement words must come from
    a synonym toolkit with random fallback capped at 10%; whole-word masking must respect Chinese word
    segmentation boundaries; cross-entropy loss is computed only at replaced positions.
  objective: Minimize the combined cross-entropy loss of the Mac correction task (predicting original
    tokens at corrupted positions) and the Sentence Order Prediction task, jointly optimized.
  regime: Large-scale pre-training on billions of Chinese words with 12-layer base or 24-layer large Transformer
    architectures, evaluated across ten Chinese NLP datasets spanning reading comprehension, sentence
    classification, and sentence-pair tasks.
  invariants: The Transformer architecture, self-attention mechanism, and shared word-embedding matrix
    remain unchanged from BERT; the total pre-training loss is the sum of correction-task and SOP-task
    cross-entropy losses; the projection-and-softmax identity (logits = H_m @ W_e^T, rows summing to 1)
    holds deterministically.
failed_attempts:
- approach: XLNet's Permutation Language Model with two-stream self-attention
  operator_class: prior_heuristic
  failure_class: expressiveness_bottleneck
  why_it_failed: XLNet identified the [MASK] discrepancy and addressed it by switching to an auto-regressive
    Permutation Language Model with a two-stream self-attention mechanism, but this fundamentally changed
    the architecture and training procedure, adding significant complexity without a simple drop-in fix.
  span: s:011
- approach: RoBERTa's improved training recipe (longer training, bigger batches, dynamic masking, NSP
    removal)
  operator_class: prior_heuristic
  failure_class: missing_observable
  why_it_failed: RoBERTa kept BERT's architecture but improved training recipes—longer training, bigger
    batches, dynamic masking, and removal of Next Sentence Prediction—yet it still used [MASK] tokens
    during pre-training, leaving the fine-tuning distribution mismatch intact.
  span: s:012
- approach: ELECTRA's Replaced Token Detection discriminator task
  operator_class: prior_heuristic
  failure_class: expressiveness_bottleneck
  why_it_failed: ELECTRA replaced MLM with a Replaced Token Detection discriminator task, which was more
    efficient, but the generator still used standard masking and the discriminator only predicted binary
    replacement labels rather than learning to recover the original word in a natural context.
  span: s:014
operator_interface:
  requires:
  - Discrete token sequence with a defined similarity metric over the token vocabulary
  - A downstream task whose input distribution contains only natural tokens (no artificial placeholders)
  - A segmentation or tokenization boundary definition for grouping sub-tokens into semantic units
  produces:
  - A pre-trained representation whose pre-training input distribution closely matches clean natural-token
    inputs at inference
  - Token-level contextual embeddings optimized for a correction-style objective aligned with downstream
    usage
  conflicts_with:
  - Downstream tasks that explicitly require or benefit from a dedicated placeholder token in the input
  - Domains where a reliable similarity metric over the token vocabulary is unavailable or degenerate
operator_card:
  operator_class: problem_reduction_or_unified_interface
  abstract_form: 'Reformulate a denoising-style training objective by replacing an artificial

    placeholder token with semantically similar natural tokens, thereby reducing

    the training task to a natural text-correction problem whose input distribution

    matches the clean-text distribution encountered at inference time.

    '
  before_state: 'A sequence model is pre-trained by replacing selected tokens with a special

    placeholder symbol and learning to recover the originals, creating a

    distribution mismatch because the placeholder never appears in real inputs.

    '
  obstacle: 'The placeholder token used during pre-training is absent from all downstream

    inputs, so the model''s learned representations are optimized for a corrupted

    input distribution that differs from the clean distribution at inference,

    degrading transfer—especially on tasks requiring fine-grained token-level

    understanding.

    '
  transformation: 'Replace each selected token with a semantically similar natural token drawn

    from a precomputed similarity table (with a controlled fraction of random

    substitutions and unchanged tokens), and train the model to predict the

    original token at each perturbed position, converting the placeholder-filling

    task into a natural-correction task whose input distribution overlaps with

    clean downstream inputs.

    '
  invariant_exploited: 'The semantic neighborhood structure of the token vocabulary: a synonym

    substitution preserves enough local context that recovering the original

    token requires the same deep contextual understanding as processing clean

    text, so the learned representation is invariant to the pre-training

    corruption scheme.

    '
  cost_paid: 'Requires an external similarity resource (e.g., a precomputed word-similarity

    table) and a fallback strategy when no similar token exists; the random-

    substitution fraction (capped at 10 %) introduces irreducible noise that

    slightly weakens the correction signal compared to a perfect synonym table.

    '
  preconditions:
  - A vocabulary with a meaningful similarity or neighborhood relation (e.g., word2vec cosine similarity)
  - A tokenization or segmentation scheme that defines which sub-tokens belong to the same semantic unit
    for grouped masking
  - Downstream tasks that consume only natural tokens without artificial placeholders
  failure_modes:
  - When the similarity resource is sparse or domain-mismatched, most substitutions degrade to random
    words, collapsing the correction signal toward standard random masking
  - On tasks that require only a holistic sentence-level representation rather than token-level correction
    ability, the advantage over standard masking is marginal
  - If the downstream domain uses a token vocabulary disjoint from the similarity resource, the synonym
    lookup fails systematically
sources:
- id: ARXIV-1906.08101
  title: Pre-Training With Whole Word Masking for Chinese BERT
  url: https://doi.org/10.1109/taslp.2021.3124365
solves:
- P-pre-training-with-whole-word-masking-for-chinese-bert
uses:
- word-segmentation-boundary-detection
- synonym-similarity-lookup
- n-gram-span-selection
- cross-entropy-projection-loss
breaks_obstacle:
- pretraining-finetuning-distribution-discrepancy
- artificial-token-absent-at-inference
depends_on: []
combines_with:
- ARXIV-2106.07447
provenance:
  domain_engineer:
    role: eng-02
    exec_on: eng-02
    box: BoxA
    port: '19002'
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
    exec_on: eng-19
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
- **One-Sentence Insight:** MacBERT eliminates the pre-training/fine-tuning discrepancy in BERT by replacing the artificial `[MASK]` token with semantically similar words, turning the masked language model into a natural text-correction task that aligns with real downstream usage [s:021][s:023].
- **The Trick:** Instead of masking tokens with `[MASK]` (which never appears at fine-tuning), MacBERT replaces 80 % of selected tokens with word2vec-synonym substitutes, 10 % with random words, and keeps 10 % unchanged, so the model learns to correct corrupted text rather than fill in a special placeholder [s:023].
- **Counterfactual:** Without this correction-style masking, the model still sees `[MASK]` tokens it never encounters downstream, leaving a persistent distribution gap that degrades fine-tuning performance, especially on demanding tasks like machine reading comprehension [s:020][s:037].

## 1. What Was the Problem?
Pre-trained language models like BERT achieved remarkable results across NLP tasks, yet their pre-training objective contained a fundamental mismatch with fine-tuning [s:002][s:020]. During BERT's Masked Language Model (MLM) pre-training, tokens are replaced with a special `[MASK]` symbol, but this symbol never appears in any real downstream task such as classification or reading comprehension [s:020]. This creates a distribution discrepancy: the model learns to predict masked words in an artificial context that does not reflect the clean, unmasked text it will encounter during fine-tuning [s:011][s:020]. Additionally, for languages like Chinese, the existing pre-trained model ecosystem was almost entirely English-centric, with very few powerful pre-trained models available for other languages [s:004]. The authors set out to build a comprehensive Chinese pre-trained model series and to close the pre-training/fine-tuning gap with a novel masking strategy [s:005][s:006].

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)
XLNet identified the `[MASK]` discrepancy and addressed it by switching to an auto-regressive Permutation Language Model with a two-stream self-attention mechanism, but this fundamentally changed the architecture and training procedure, adding significant complexity [s:011]. RoBERTa kept BERT's architecture but improved training recipes—longer training, bigger batches, dynamic masking, and removal of the Next Sentence Prediction task—yet it still used `[MASK]` tokens during pre-training, leaving the fine-tuning mismatch intact [s:012]. ELECTRA replaced MLM with a Replaced Token Detection (RTD) discriminator task, which was more efficient, but the generator still used standard masking and the discriminator only predicted binary replacement labels rather than learning to recover the original word in a natural context [s:014]. For Chinese specifically, the WordPiece tokenizer does not split characters into sub-word fragments the way it does for English, so the original whole-word masking strategy needed adaptation to Chinese word segmentation boundaries [s:016]. None of these approaches directly reframed the masking task itself as a natural correction problem that mirrors real downstream text [s:020][s:021].

## 3. What Solution Worked
The authors proposed MacBERT (MLM as Correction BERT), which keeps BERT's Transformer architecture but replaces the standard MLM pre-training task with a text-correction task [s:019][s:021]. Instead of using `[MASK]`, the model replaces selected tokens with similar words obtained via a word2vec-based Synonyms toolkit, with 80 % replaced by synonyms, 10 % by random words, and 10 % left unchanged [s:023]. The masking selection uses whole-word masking and N-gram masking with a distribution of 40 %, 30 %, 20 %, 10 % for unigram through 4-gram [s:022]. The Next Sentence Prediction (NSP) task is replaced by Sentence Order Prediction (SOP) from ALBERT, which creates harder and more informative negative samples by swapping sentence order [s:024]. The model also adopts whole-word masking adapted for Chinese via LTP word segmentation, uses extended training data (5.4 B words beyond Wikipedia), and trains with a two-phase sequence-length schedule (128 → 512 tokens) [s:016][s:028][s:030].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)
1. **Whole-word masking for Chinese:** Use LTP to segment Chinese text into words, then mask all sub-token pieces of a selected word together, forcing the model to recover complete words rather than individual characters [s:016].
2. **N-gram masking selection:** Select tokens for masking using a graded N-gram strategy (40 % unigram, 30 % bigram, 20 % trigram, 10 % 4-gram), covering 15 % of total input tokens [s:022][s:023].
3. **Similar-word replacement:** For each selected N-gram, find a synonym via word2vec similarity; if no synonym exists, fall back to a random word (capped at 10 % of masked tokens) [s:023].
4. **Correction objective:** The model must predict the original word at each replaced position, effectively learning to correct corrupted text—a task distribution much closer to real downstream inputs than `[MASK]`-based prediction [s:021][s:020].
5. **SOP instead of NSP:** Replace the easy Next Sentence Prediction with Sentence Order Prediction, where negatives are formed by swapping the order of two consecutive sentences, providing a harder and more discriminative signal [s:024].
6. **Combined loss:** The total pre-training loss is the sum of cross-entropy losses from the Mac correction task and the SOP task, both optimized jointly [s:027].
7. **Extended data and architecture:** Train on 5.4 B words of extended Chinese data (encyclopedia, news, QA web) plus Wikipedia, using a 12-layer base or 24-layer large Transformer, with LAMB optimizer for large-batch scalability [s:028][s:030].

## 5. Concrete Walkthrough / Core Equation
Consider a tiny Chinese sentence with three words, each tokenized into one character token: `我 爱 吃` ("I love eat"). Suppose the N-gram masking selects the bigram `爱 吃` (positions 1–2) for masking at 15 % of input [s:022]. Under standard MLM, both tokens would be replaced with `[MASK]`. Under MacBERT, position 1 (`爱`) is replaced with its synonym `喜欢` (similar word), and position 2 (`吃`) is kept unchanged (the 10 % keep-original branch) [s:023]. The model's input becomes `我 喜欢 吃`, and it must predict the original tokens `爱` and `吃` at positions 1 and 2 [s:021]. The cross-entropy loss is computed only at the replaced positions, projected through the shared word-embedding matrix $\bm{W}^{\text{e}} \in \mathbb{R}^{|\mathbb{V}| \times d}$ [s:026]. Below is a deterministic verification of the projection-and-loss identity:

```python
# [d:toy_check]
import numpy as np

# Toy setup: vocab size 5, hidden dim 3, 2 replaced positions
np.random.seed(42)
V, d, k = 5, 3, 2
H_m = np.random.randn(k, d)          # replaced-position representations
W_e = np.random.randn(V, d)          # shared word-embedding matrix

# Projection: logits = H_m @ W_e^T  (Eq. from [s:026])
logits = H_m @ W_e.T                 # shape (k, V)

# Softmax to get probability distributions p over vocabulary
exp_logits = np.exp(logits - logits.max(axis=1, keepdims=True))
p = exp_logits / exp_logits.sum(axis=1, keepdims=True)

# Verify: each row of p sums to 1 (valid probability distribution)
assert np.allclose(p.sum(axis=1), 1.0), "Each row must sum to 1"

# Verify: cross-entropy loss for target = token index 2 at position 0
target = 2
ce_loss = -np.log(p[0, target])
assert ce_loss > 0, "Cross-entropy loss must be positive"

# Verify: projection shape matches (k, V)
assert logits.shape == (k, V), "Logits shape must be (k, V)"
```

## 6. Verification & Where It Breaks
MacBERT was evaluated on ten Chinese NLP datasets spanning machine reading comprehension, single-sentence classification, and sentence-pair classification [s:031][s:032]. On CMRC 2018, MacBERT-large achieved a state-of-the-art F1 of 60 % on the challenge set, which requires deeper text understanding [s:037]. Consistent and significant improvements over baselines were observed on XNLI and OCNLI sentence-pair tasks [s:042]. However, on LCQMC and BQ Corpus, MacBERT showed only moderate improvements, with peak performance not surpassing RoBERTa-wwm-ext-large, because sentence-pair classification only needs a unified representation of the whole input and is less sensitive to the subtle token-level differences that MacBERT's correction task targets [s:042]. On CJRC, a specialized legal-domain dataset, BERT-wwm showed only moderate improvement over BERT, indicating that further domain adaptation is needed for non-general domains [s:039]. The similar-word replacement relies on a word2vec-based Synonyms toolkit, and when no synonym is found, the method falls back to random replacement, which is capped at 10 % of masked tokens to avoid excessive noise [s:023].
