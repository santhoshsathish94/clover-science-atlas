---
schema_version: '2.1'
id: ARXIV-1805.11867
kind: solved_problem
title: Using Inter-Sentence Diverse Beam Search to Reduce Redundancy in Visual Storytelling
year: 2018
streams:
- ai-solved-science
solved_by: AI+Human
epistemic_status: replicated
distillation_status: trusted
source_tier: A
license: arXiv-OA
source_sha256: 39a07fecaacfe2b263afb7448233f1d2cc17197e0460871ffc4a1dcbf607800e
one_sentence_insight: Penalizing token reuse across previously generated sentences
  during beam search eliminates repetitive stories caused by visually similar image
  inputs.
the_trick: At each decoding step for image i, a Hamming diversity penalty proportional
  to how often each candidate token appeared in the bag-of-words of all prior sentences
  is subtracted from the log-probability score, with strength hyperparameter lambda
  set to 2. This is a purely decoding-time intervention that requires no model retraining
  — the encoder-decoder weights stay frozen while the scoring function is augmented
  to discourage vocabulary reuse.
counterfactual: Without the inter-sentence penalty, similar visual inputs produce
  nearly identical decoder hidden states, causing the model to emit degenerate repetition
  loops like "we had a great time" across multiple consecutive sentences. The baseline
  max METEOR score drops from 31.7 to 29.3 and qualitative story quality collapses
  into mechanical redundancy.
enabling_conditions:
- A pretrained encoder-decoder (ResNet-152 + bidirectional GRU + decoder GRU) that
  already produces fluent individual sentences but lacks inter-sentence awareness.
- A multi-image sequential input where consecutive images are visually similar enough
  to trigger redundant decoding.
- A beam search decoding framework flexible enough to inject a token-level penalty
  term without modifying model weights.
problem_structure:
  objects: A sequence of N images (each represented as a 2048-d feature vector from
    ResNet-152), a vocabulary V, and a set of previously generated sentences Y^1 through
    Y^{i-1} represented as bag-of-words token frequency vectors.
  unknown: The optimal token sequence for each sentence in the story, selected to
    maximize narrative quality while minimizing inter-sentence lexical redundancy.
  constraints: Each sentence must be grounded in its corresponding image's visual
    features; the model cannot retrain weights — only the decoding-time scoring function
    is modified; the diversity penalty must balance novelty against fluency via a
    single hyperparameter lambda.
  objective: Maximize METEOR score against reference stories while reducing token-level
    repetition across sentences in the generated narrative.
  regime: Multi-image sequential generation (2–5 images per story) with a fixed vocabulary
    and moderate sentence length, evaluated on the VIST dataset of ~50,000 sequences.
  invariants: The encoder-decoder model weights remain frozen; the first sentence
    is always generated without penalty; the penalty is computed solely from the bag-of-words
    of previously generated sentences, making it order-independent within the prior
    context.
failed_attempts:
- approach: Retrieval-based methods modeling discourse entities for coherence
  operator_class: prior_heuristic
  failure_class: expressiveness_bottleneck
  why_it_failed: Retrieval-based methods could only produce sentences seen during
    training and could not generalize to novel outputs, limiting their ability to
    generate diverse, contextually appropriate narratives for unseen image sequences.
  span: s:003
- approach: Purely generative seq2seq (encode all images, decode story) without inter-sentence
    conditioning
  operator_class: prior_heuristic
  failure_class: expressiveness_bottleneck
  why_it_failed: The baseline encoder-decoder produced fluent individual sentences
    but had no mechanism to condition sentence generation on previously produced text,
    so similar visual inputs yielded nearly identical decoder hidden states and degenerate
    repetition.
  span: s:009
- approach: Existing diverse beam search (intra-sentence diversity only)
  operator_class: prior_heuristic
  failure_class: expressiveness_bottleneck
  why_it_failed: The existing diverse beam search addressed diversity within a single
    sentence by making different beams diverge, but did not penalize repetition across
    separate sentences in a multi-image story, leaving inter-sentence redundancy unaddressed.
  span: s:010
operator_interface:
  requires:
  - A sequential generation pipeline where multiple outputs are produced from similar
    inputs using a shared autoregressive decoder
  - A previously generated output history (bag-of-words or token-frequency profile)
    available at each decoding step
  - A scoring function (e.g., log-probability) that admits additive penalty terms
    without retraining
  produces:
  - A set of sequentially generated outputs with reduced lexical overlap across outputs,
    while each output remains grounded in its own input
  conflicts_with:
  - Tasks where high lexical repetition across outputs is semantically required (e.g.,
    boilerplate, formulaic text)
  - Cases where the diversity penalty strength is too large, causing selection of
    low-relevance tokens that sacrifice output quality for novelty
operator_card:
  operator_class: amortized_neural_inference
  proposed_operator_class: history_aware_diversity_penalty_decoding
  abstract_form: 'At each step of a greedy or beam-search decoding process, add a
    penalty to the candidate score proportional to the frequency of that candidate
    in the accumulated output history of all previously generated outputs, thereby
    steering selection away from overused elements without modifying model weights.

    '
  before_state: 'A sequential decoder generates multiple outputs from similar inputs
    using a shared scoring function, with no mechanism to track or penalize reuse
    of elements across outputs, resulting in degenerate repetition.

    '
  obstacle: 'Similar inputs produce nearly identical decoder hidden states, causing
    the decoder to select the same high-probability tokens for every output; the scoring
    function is stateless with respect to previously generated outputs, so there is
    no backward-looking signal to discourage redundancy.

    '
  transformation: 'Augment the per-step log-probability score by subtracting λ × (count
    of candidate token in the bag-of-words of all previously generated outputs), where
    λ is a manually tuned diversity strength hyperparameter; this is applied purely
    at decoding time without retraining the model.

    '
  invariant_exploited: 'The additive separability of the scoring function: a per-token
    penalty computed from a global frequency histogram can be composed with any per-token
    likelihood score without requiring joint re-optimization, exploiting the linearity
    of the log-probability scoring surface.

    '
  cost_paid: 'A manually tuned hyperparameter λ that trades off diversity against
    output quality; the penalty is lexical (bag-of-words) and does not capture semantic
    redundancy, so semantically equivalent but lexically distinct outputs are not
    penalized.

    '
  preconditions:
  - Multiple outputs are generated sequentially from a shared decoder with similar
    inputs
  - A token-level vocabulary and frequency histogram of previously generated outputs
    is available at each decoding step
  - The scoring function supports additive modification (e.g., log-probability scores
    in beam search)
  failure_modes:
  - If λ is too large, the penalty overwhelms the likelihood signal and selects irrelevant
    or incoherent tokens purely for novelty
  - If λ is too small, redundancy persists because the penalty is insufficient to
    overcome strong likelihood peaks
  - Lexical-level diversity does not prevent semantic redundancy (different words,
    same meaning)
  - The method assumes a flat vocabulary; it does not generalize to structured or
    hierarchical output spaces without redefining the diversity function
sources:
- id: ARXIV-1805.11867
  title: Using Inter-Sentence Diverse Beam Search to Reduce Redundancy in Visual Storytelling
  url: https://arxiv.org/abs/1805.11867
solves:
- P-using-inter-sentence-diverse-beam-search-to-reduce-redun
uses:
- beam-search-decoding
- encoder-decoder-sequence-generation
- diversity-penalty-scoring
breaks_obstacle:
- inter-sentence-redundancy-in-sequential-generation
depends_on: []
combines_with: []
provenance:
  domain_engineer:
    role: eng-02
    exec_on: eng-03
    box: BoxA
    port: '19003'
    tok_s: 67.73
  clarity_editor:
    role: eng-08
    exec_on: eng-08
    box: BoxC
  operator_normalizer:
    role: eng-10
    exec_on: eng-10
    box: BoxC
  intake_triage:
    role: eng-11
    exec_on: eng-17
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
experimental_model: physical_or_computational_experiment
---

## 0. One-Sentence Insight & The Trick

- **One-Sentence Insight:** When a sequence of similar images causes a visual storytelling model to repeat nearly identical sentences, applying a diversity penalty across previously generated sentences during beam search — rather than within a single sentence — eliminates redundancy and raises the max METEOR score from 29.3 to 31.7 [s:001][s:019].
- **The Trick:** At each decoding step for image $i$, add a penalty term $\lambda\,\Delta(Y_{[T]}^1,\dots,Y_{[T]}^{i-1})[y_{b,t}^i]$ to the log-probability score, where $\Delta$ is a Hamming diversity function computed over the bag-of-words of all previously generated sentences, so tokens already used are discouraged from repeating [s:010][s:016].
- **Counterfactual:** Without the inter-sentence penalty, the baseline model produces repetitive stories like "we had a great time" repeated across multiple images because similar visual inputs yield nearly identical decoder hidden states [s:006][s:009].

## 1. What Was the Problem?

Visual storytelling requires a model to comprehend a stream of images and produce a coherent, non-redundant narrative [s:002]. The core difficulty is that consecutive images in a photo stream are often visually similar — same people, same location, same objects — which causes a standard encoder-decoder model to generate almost identical sentences for each image [s:001]. For example, a baseline model given five vacation photos produced "we had a lot of fun," "we had a great time," "we had a great time," "we all had a great time" — a degenerate repetition that destroys story quality [s:006]. The problem is not that any single sentence is wrong, but that the model lacks any mechanism to be aware of what it already said when generating the next sentence [s:009]. This redundancy undermines both coherence and the perceived creativity of the generated story, making the output feel mechanical rather than expressive [s:001][s:004].

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)

Prior work fell into two camps, each with a distinct bottleneck. Retrieval-based methods, such as modeling discourse entities for coherence, were limited to sentences seen during training and could not generalize to novel outputs [s:003]. Purely generative seq2seq approaches — encoding all images and then decoding a story — had no mechanism to condition sentence generation on previously produced text [s:003][s:009]. The baseline encoder-decoder (ResNet-152 features → bidirectional GRU → decoder GRU) produced fluent individual sentences but had no awareness of inter-sentence redundancy [s:008][s:009]. The existing diverse beam search method addressed intra-sentence diversity — making different beams within one sentence diverge — but did not penalize repetition across separate sentences in a multi-image story [s:010]. The bottleneck was therefore architectural at the decoding level: the model needed a way to look backward at already-generated sentences and adjust its scoring function to discourage reuse of the same vocabulary [s:009][s:010].

## 3. What Solution Worked

The authors proposed an **inter-sentence diverse beam search** that modifies the standard beam search decoding procedure [s:004][s:011]. The first sentence is generated with a regular beam search (no penalty). For each subsequent sentence, the model computes a diversity penalty based on all previously generated sentences and adds it to the log-probability score at every decoding step [s:011][s:013]. The diversity function $\Delta$ uses a simple **Hamming diversity** penalty: each candidate token's score is reduced proportionally to how many times it already appeared in the bag-of-words of prior sentences [s:010]. The diversity strength hyperparameter $\lambda$ was set to 2, which the authors found yielded the best results [s:016]. This penalty is applied on top of the standard encoder-decoder architecture without changing the model weights — it is purely a decoding-time intervention [s:007][s:016]. The result is that the model produces varied, non-repetitive sentences for each image while still grounding each sentence in its corresponding visual input [s:015][s:019].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)

1. **Encode images:** Five images are scaled to 224×224, passed through a pretrained ResNet-152, and the 2048-dimensional second-to-last FC layer output is extracted as each image's feature vector [s:008][s:018].
2. **Context-aware embeddings:** A bidirectional GRU takes the five image vectors in order and produces five context-aware image embeddings, so each embedding encodes both its own image and the surrounding sequence [s:008].
3. **Decode first sentence normally:** For image 1, standard beam search with beam width $B$ generates the first sentence with no diversity penalty, since there is no prior text to penalize against [s:011][s:013].
4. **Decode subsequent sentences with penalty:** For image $i \geq 2$, at each time step $t$, the cumulative log-probability score $\Theta(y_{b,[t]}^i)$ is augmented by $\lambda\,\Delta(Y_{[T]}^1,\dots,Y_{[T]}^{i-1})[y_{b,t}^i]$, where $\Delta$ counts how often token $y_{b,t}^i$ appeared in the bag-of-words of all previously generated sentences [s:012][s:013][s:016].
5. **Select top-$B$ candidates:** After scoring, the beam is pruned to the top-$B$ candidates by total penalized score, and decoding continues until each sub-story is complete [s:013][s:014].
6. **Concatenate sub-stories:** The five generated sentences are concatenated to form the final story [s:008].
7. **Result:** The max METEOR score improved from 29.3 to 31.7, and qualitative examples showed diverse, non-repetitive narratives replacing the baseline's degenerate loops [s:019][s:015][s:006].

## 5. Concrete Walkthrough / Core Equation

Let's build a tiny toy example to verify the inter-sentence diversity penalty. Suppose we have a vocabulary $\mathcal{V} = \{0, 1, 2, 3\}$ and two sentences already generated. Sentence 1 used tokens `[0, 1, 2]` and sentence 2 used tokens `[1, 2, 3]`. Now we are decoding sentence 3 and considering candidate tokens. The Hamming diversity penalty for a candidate token $w$ is proportional to how many times $w$ appeared in the bag-of-words of sentences 1 and 2 combined. Token 1 appeared twice, token 2 appeared twice, token 0 appeared once, token 3 appeared once. With $\lambda = 2$, the penalty subtracts $\lambda \times \text{count}$ from the log-probability score. [d:toy_check]

```python
# [d:toy_check]
import numpy as np

# Vocabulary: tokens 0, 1, 2, 3
# Previously generated sentences (bag-of-words counts)
prev_sentences = [[0, 1, 2], [1, 2, 3]]  # sentences 1 and 2

# Compute bag-of-words frequency for each token
vocab_size = 4
bow = np.zeros(vocab_size)
for sent in prev_sentences:
    for token in sent:
        bow[token] += 1

# bow should be [1, 2, 2, 1]
assert np.array_equal(bow, np.array([1.0, 2.0, 2.0, 1.0])), f"BoW mismatch: {bow}"

# Hamming diversity penalty: lambda * count
lam = 2.0
penalty = lam * bow  # [2.0, 4.0, 4.0, 2.0]
assert np.array_equal(penalty, np.array([2.0, 4.0, 4.0, 2.0])), f"Penalty mismatch: {penalty}"

# Simulate log-probabilities for candidate tokens in sentence 3
log_probs = np.array([-1.0, -0.5, -0.6, -2.0])  # token 1 has highest raw prob

# Penalized scores: log_prob - penalty (diversity discourages repeated tokens)
penalized_scores = log_probs - penalty
# Without penalty, token 1 wins (-0.5). With penalty, token 0 wins (-1.0 - 2.0 = -3.0)
# vs token 1 (-0.5 - 4.0 = -4.5), token 2 (-0.6 - 4.0 = -4.6), token 3 (-2.0 - 2.0 = -4.0)
# Actually token 0: -3.0, token 3: -4.0, token 1: -4.5, token 2: -4.6
# So token 0 wins after penalty — a previously less-likely token is selected!
best_token = np.argmax(penalized_scores)
assert best_token == 0, f"Expected token 0 to win after penalty, got {best_token}"

# Verify that without penalty, token 1 would have won
best_no_penalty = np.argmax(log_probs)
assert best_no_penalty == 1, f"Expected token 1 to win without penalty, got {best_no_penalty}"

print("All assertions passed. Diversity penalty correctly redirects selection away from overused tokens.")
```

The key insight verified here: without the penalty, the highest-probability token (token 1) is selected, but it has already been used twice. The Hamming diversity penalty with $\lambda = 2$ adds enough cost to push token 1 down and promote token 0, which appeared only once, to the top — exactly the mechanism described in the paper [s:010][s:016]. [d:toy_check]

## 6. Verification & Where It Breaks

The method was evaluated on the Visual Storytelling (VIST) dataset, which contains over 20,000 unique photos in 50,000 sequences, each with 2–5 reference stories [s:017]. The primary metric was max METEOR score against reference stories, and the inter-sentence diverse beam search improved it from 29.3 to 31.7 [s:019][s:020]. Qualitative examples showed the method producing varied sentences like "i went on a hike last week" and "they took pictures of the lake and scenery" instead of the baseline's repetitive "we had a great time" loops [s:015][s:006]. However, the diversity weight $\lambda$ is set by human heuristics — the authors found $\lambda = 2$ works best but acknowledge this requires manual tuning to balance diversity against output probability [s:021]. If $\lambda$ is too large, the model may sacrifice fluency and relevance for the sake of novelty; if too small, redundancy persists [s:021]. The authors explicitly note that a data-driven method for learning $\lambda$ is needed as future work [s:021]. Additionally, the Hamming diversity function is a simple bag-of-words penalty — it does not account for semantic similarity, so two different sentences about the same concept (e.g., "beautiful mountains" vs. "scenic peaks") would not be penalized despite being semantically redundant [s:010].
