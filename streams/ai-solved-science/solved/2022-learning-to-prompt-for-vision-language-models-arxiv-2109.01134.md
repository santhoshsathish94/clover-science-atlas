---
schema_version: '2.1'
id: ARXIV-2109.01134
kind: solved_problem
title: Learning to Prompt for Vision-Language Models
year: 2022
streams:
- ai-solved-science
solved_by: AI+Human
epistemic_status: replicated
distillation_status: trusted
source_tier: A
license: OA-Verified
source_sha256: 9a628b929b4fd44c5e672eb2b38f2f534a4096c9fa1f9efd1965eee3385f08db
one_sentence_insight: Replacing hand-crafted discrete prompt words with a small set
  of end-to-end learnable continuous vectors—while freezing the entire pre-trained
  vision-language model—yields a stronger, more robust few-shot classifier.
the_trick: Model the context tokens in a prompt template (e.g., "a photo of a [CLASS]")
  as trainable 512-dimensional continuous vectors instead of fixed vocabulary words,
  and back-propagate classification cross-entropy gradients through the frozen text
  encoder to update only those vectors. Because the vectors live in continuous embedding
  space, gradient descent can explore the full space of possible contexts rather than
  being restricted to discrete token choices, automatically discovering task-relevant
  prompt wording from as few as one labeled example per class.
counterfactual: Without learnable context vectors, practitioners must manually engineer
  prompt templates, a brittle process where even adding a single word like "a" before
  the class name can shift accuracy by over 5% on Caltech101, and even extensive manual
  tuning yields suboptimal results inaccessible to non-experts.
enabling_conditions:
- CLIP's text encoder is pre-trained on 400 million image-text pairs, providing a
  rich frozen embedding space whose representations are already semantically meaningful
  and suitable for gradient-based optimization.
- The cosine-similarity prediction head with a learned temperature parameter produces
  smooth, differentiable gradients that flow cleanly through the frozen encoder to
  the context vectors.
- A warmup learning-rate schedule (fixed low LR for the first epoch) prevents explosive
  early gradients that would destabilize training in the extreme low-data regime of
  1–2 shots.
problem_structure:
  objects: A frozen pre-trained vision-language model (CLIP) with an image encoder
    and text encoder, a prompt template consisting of M learnable 512-dimensional
    context vectors followed by a fixed class-token word embedding, and a cosine-similarity
    classification head with a learned temperature parameter.
  unknown: The optimal set of M continuous context vectors (each 512-D) that, when
    prepended to class-name embeddings, produce text-derived classification weights
    maximizing few-shot downstream accuracy across all target classes.
  constraints: The entire pre-trained model (both image and text encoders) is frozen;
    only the context vectors are updated. The class token must remain a fixed word
    embedding. Context vectors are shared across classes (unified) or learned per
    class (class-specific). Training uses only 1–16 labeled examples per class.
  objective: Minimize standard cross-entropy loss between predicted class probabilities
    (via cosine similarity between image features and text-derived weights) and ground-truth
    labels, over a small set of few-shot training images.
  regime: Extreme few-shot regime (1–16 labeled examples per class) across 11 diverse
    datasets spanning generic objects, fine-grained categories, textures, and satellite
    imagery, with the pre-trained model operating far from its original training distribution.
  invariants: The pre-trained CLIP model parameters remain unchanged throughout training.
    Cosine similarity between image features and class weights is bounded in [-1,
    1]. The softmax of temperature-scaled cosine similarities always produces a valid
    probability distribution summing to 1.
failed_attempts:
- approach: Traditional discrete-label visual recognition training
  operator_class: prior_heuristic
  failure_class: expressiveness_bottleneck
  why_it_failed: Converting class names into fixed discrete indices for cross-entropy
    loss leaves the rich semantics in text largely unexploited and limits systems
    to closed-set concepts, making it impossible to leverage the language knowledge
    already encoded in vision-language models.
  span: s:004
- approach: CLIP zero-shot prompting with hand-crafted prompt templates
  operator_class: prior_heuristic
  failure_class: discontinuity_or_nondifferentiability
  why_it_failed: The quality of classification weights depends entirely on manually
    designed prompt templates, and the discrete nature of word choice means that small
    wording changes (e.g., adding "a") cause large, unpredictable accuracy swings,
    making the search space non-smooth and inaccessible to gradient-based optimization.
  span: s:005
- approach: Manual prompt engineering requiring domain expertise
  operator_class: prior_heuristic
  failure_class: combinatorial_blowup
  why_it_failed: Identifying the right prompt template requires significant domain
    expertise and extensive iterative manual tuning across task-relevant context words
    and sentence structures, a combinatorial search over wording choices that is extremely
    time-consuming and yields suboptimal results even after exhaustive effort.
  span: s:006
- approach: Discrete prompt searching methods (text mining, paraphrasing, gradient-based
    token selection)
  operator_class: prior_heuristic
  failure_class: discontinuity_or_nondifferentiability
  why_it_failed: Existing NLP prompt methods operate over discrete vocabulary tokens,
    restricting optimization to the finite set of existing words and preventing exploration
    of the full continuous embedding space where task-relevant context representations
    may not correspond to any single vocabulary token.
  span: s:015
operator_interface:
  requires:
  - A pre-trained dual-encoder (image + text) whose shared embedding space is already
    aligned and frozen
  - A prompt template structure with a fixed class-token slot and M free context-vector
    slots in the embedding dimension
  - A small labeled training set (≥1 shot per class) to supply classification gradients
  - Stable gradient flow through the frozen encoder (warmup or equivalent LR schedule
    to prevent early divergence)
  produces:
  - A set of M×D learnable context vectors (D = embedding dimension) that replace
    discrete prompt words, yielding optimized classification weight vectors
  - Few-shot classification weights that outperform hand-crafted discrete prompts,
    with improved robust to distribution shift
  conflicts_with:
  - Tasks where training labels are noisy or incorrect (degrades optimization of context
    vectors)
  - Extremely low-data regimes when class-specific context is used (too many parameters
    per class relative to available samples)
  - Scenarios requiring maximum domain generalization at the cost of source-domain
    accuracy (longer context sequences trade off)
operator_card:
  operator_class: unclassified_novel
  proposed_operator_class: discrete_to_continuous_parameter_relaxation
  abstract_form: 'Replace fixed discrete tokens in a structured input sequence with
    a small set of trainable continuous vectors in the same embedding space, then
    optimize those vectors end-to-end via task-loss gradients while keeping the downstream
    encoder frozen—converting a brittle discrete search problem into a smooth continuous
    optimization problem.

    '
  before_state: 'A frozen encoder accepts a sequence of discrete tokens drawn from
    a fixed vocabulary; classification weights are derived from the encoder output
    of a hand-crafted template whose wording must be manually selected.

    '
  obstacle: 'The discrete vocabulary constrains the search space to a finite set of
    token combinations; performance is highly sensitive to exact wording, and no gradient
    signal can flow through discrete token choices, making automated optimization
    of the input representation impossible without modifying the encoder.

    '
  transformation: 'Substitute M discrete context tokens with M learnable D-dimensional
    vectors (D = encoder embedding dimension), initialized from a zero-mean Gaussian;
    pass the mixed sequence (continuous vectors + frozen class-token embeddings) through
    the frozen encoder; back-propagate task-loss gradients to update only the M×D
    context parameters, exploring the full continuous embedding space rather than
    the discrete vocabulary.

    '
  invariant_exploited: 'The frozen encoder''s embedding space is already semantically
    structured (trained on large-scale paired data); any point in this continuous
    space is a valid input, so gradient-based optimization in the ambient space is
    meaningful without re-training the encoder—the encoder acts as a fixed differentiable
    readout from embedding space to task-relevant features.

    '
  cost_paid: 'M×D additional trainable parameters (typically small relative to the
    frozen encoder); a warmup learning-rate schedule to stabilize early gradients;
    a small labeled dataset (1–16 shots per class) to avoid overfitting the context
    vectors; reduced domain generalization when M is large.

    '
  preconditions:
  - A pre-trained dual-encoder with a shared, aligned embedding space of known dimension
    D
  - A prompt template with a designated class-token slot and M free context slots
  - At least a few labeled examples per class to provide gradient signal
  - A learning-rate schedule (e.g., warmup + cosine annealing) to prevent early gradient
    explosion
  failure_modes:
  - Noisy or incorrect training labels corrupt the gradient signal, degrading context
    vectors below hand-crafted baselines
  - Class-specific context vectors (independent per class) overfit in extremely low-data
    regimes (<8 shots) due to parameter explosion
  - Very long context sequences (large M) improve source-domain accuracy but hurt
    out-of-distribution generalization, creating an irreducible trade-off
sources:
- id: ARXIV-2109.01134
  title: Learning to Prompt for Vision-Language Models
  url: https://doi.org/10.1007/s11263-022-01653-1
solves:
- P-learning-to-prompt-for-vision-language-models
uses:
- frozen-pretrained-encoder-as-fixed-feature-map
- cosine-similarity-softmax-classification
- gradient-backprop-through-frozen-network
- continuous-embedding-space-optimization
breaks_obstacle:
- brittle-discrete-prompt-engineering
- domain-expertise-required-for-template-tuning
- suboptimal-handcrafted-context-words
depends_on: []
combines_with: []
provenance:
  domain_engineer:
    role: eng-02
    exec_on: eng-02
    box: BoxA
    port: '19002'
    tok_s: 55.08
  clarity_editor:
    role: eng-08
    exec_on: eng-08
    box: BoxC
  operator_normalizer:
    role: eng-10
    exec_on: eng-12
    box: BoxD
  intake_triage:
    role: eng-11
    exec_on: eng-09
    box: BoxC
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

- **One-Sentence Insight:** Hand-crafted text prompts for CLIP are brittle and require extensive domain expertise, but replacing those discrete context words with a small set of learnable continuous vectors—optimized end-to-end via cross-entropy while freezing the entire pre-trained model—yields a stronger, more robust few-shot classifier [s:002][s:007].
- **The Trick:** Model the context tokens in a prompt (e.g., "a photo of a [CLASS]") as trainable 512-dimensional vectors instead of fixed words, back-propagating classification gradients through the frozen text encoder to learn task-relevant context automatically [s:007][s:023].
- **Counterfactual:** Without learnable context vectors, practitioners must manually tune prompt wording—a process where a slight change like adding "a" before the class token can shift accuracy by over 5% on Caltech101, and even extensive tuning yields suboptimal results [s:006][s:002].

## 1. What Was the Problem?

Vision-language models like CLIP pre-trained on 400 million image-text pairs enable zero-shot transfer to downstream tasks by synthesizing classification weights from natural language descriptions [s:005][s:020]. However, deploying these models in practice faces a critical bottleneck: prompt engineering. Identifying the right prompt template requires significant domain expertise and extensive manual tuning, because even a slight change in wording—such as adding "a" before the class name—can produce a huge impact on performance, e.g., more than 5% accuracy increase on Caltech101 [s:002][s:006]. Task-relevant context words like "flower" for Flowers102, "texture" for DTD, or "satellite" for EuroSAT must be discovered by hand, and sentence structures must be iteratively refined [s:006]. This manual process is extremely time-consuming and the resulting prompts are by no means optimal, making the adaptation of these powerful foundation models to downstream applications inefficient and inaccessible [s:009][s:017].

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)

The traditional approach to visual recognition trains models with discrete labels, converting class names into fixed indices for cross-entropy loss computation, which leaves the semantics in text largely unexploited and limits systems to closed-set concepts [s:004]. CLIP's zero-shot prompting circumvents this by using text encoder outputs as classification weights, but the quality of these weights depends entirely on hand-crafted prompt templates [s:005][s:021]. Prompt engineering requires prior knowledge about both the task and the language model's underlying mechanism, making it inaccessible to non-experts [s:006]. In NLP, discrete prompt searching methods (e.g., text mining and paraphrasing) and gradient-based token selection exist, but continuous prompt learning methods that optimize vectors in embedding space were only recently emerging [s:015][s:016]. No prior work had applied prompt learning to adapt large vision-language models for computer vision tasks, leaving the adaptation problem unsolved [s:017].

## 3. What Solution Worked

Context Optimization (CoOp) replaces the discrete context words in a prompt template with a set of $M$ learnable continuous vectors, each matching the 512-dimensional word embedding space of CLIP [s:007][s:023]. Two implementations are provided: unified context, which shares the same context vectors across all classes, and class-specific context (CSC), which learns independent context vectors per class—useful for fine-grained tasks [s:007][s:024]. The class token (e.g., "cat") is embedded and placed either at the end or middle of the learnable context sequence [s:023][s:024]. Training minimizes standard cross-entropy loss with gradients back-propagated through the frozen text encoder, requiring only a few labeled images [s:025][s:007]. CoOp turns CLIP into a data-efficient few-shot learner: with just 1–2 shots it beats hand-crafted prompts, and at 16 shots the average margin reaches around 15%, with over 45% on EuroSAT [s:008][s:032].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)

1. **Prompt structure design:** A prompt is formed as `[V]₁ [V]₂ … [V]ₘ [CLASS] .` where each `[V]ₘ` is a 512-D learnable vector initialized from a zero-mean Gaussian with standard deviation 0.02, and `[CLASS]` is replaced by the word embedding of the class name [s:023][s:029].
2. **Forward pass through frozen CLIP:** The full prompt sequence (including learnable vectors and class token embeddings) is passed through CLIP's frozen text encoder; the [EOS] token position features are extracted and linearly projected to produce classification weight vectors $\bm{w}_i$ [s:019][s:023].
3. **Prediction via cosine similarity:** Image features $\bm{f}$ from the frozen image encoder are compared to each class weight $\bm{w}_i$ using cosine similarity scaled by a learned temperature $\tau$, producing prediction probabilities [s:021][s:022].
4. **Gradient flow through text encoder:** Cross-entropy loss gradients are back-propagated all the way through the text encoder to update only the context vectors, exploiting the rich knowledge in frozen parameters to optimize context without modifying the pre-trained model [s:025].
5. **Continuous embedding space exploration:** Because context vectors live in continuous space, optimization can explore the full word embedding space rather than being restricted to discrete vocabulary tokens, facilitating the discovery of task-relevant context [s:025].
6. **Few-shot training with warmup:** SGD with cosine annealing (initial LR 0.002) and a warmup trick (LR fixed at 1e-5 for the first epoch) mitigates explosive early gradients, enabling stable training from as few as 1 shot [s:029].

## 5. Concrete Walkthrough / Core Equation

The core prediction formula from the paper computes class probabilities via cosine similarity between image features and text-derived classification weights, scaled by a temperature parameter [s:021][s:022]. We construct a minimal toy example with a 3-class problem, a 4-dimensional image feature, and 4-dimensional class weight vectors, verifying that the softmax-of-cosine-similarities formula produces valid probabilities summing to 1 and correctly identifies the highest-similarity class [d:toy_check].

```python
# [d:toy_check]
import numpy as np

def cosine_similarity(a, b):
    return np.dot(a, b) / (np.linalg.norm(a) * np.linalg.norm(b))

# Toy setup: 3 classes, 4-D feature space
f = np.array([1.0, 0.5, -0.3, 0.2])  # image feature
W = np.array([
    [0.9, 0.4, -0.2, 0.1],   # class 0 weight
    [0.1, 0.8,  0.5, 0.0],   # class 1 weight
    [0.3, 0.1, -0.7, 0.6],   # class 2 weight
])
tau = 0.01  # temperature parameter

# Compute cosine similarities and softmax probabilities
cos_sims = np.array([cosine_similarity(f, W[i]) for i in range(3)])
logits = cos_sims / tau
probs = np.exp(logits) / np.sum(np.exp(logits))

# Verify: probabilities sum to 1
assert np.isclose(np.sum(probs), 1.0), "Probabilities must sum to 1"
# Verify: class with highest cosine similarity gets highest probability
assert np.argmax(probs) == np.argmax(cos_sims), "Highest sim → highest prob"
# Verify: cosine similarity is bounded in [-1, 1]
assert all(-1.0 <= s <= 1.0 for s in cos_sims), "Cosine sim must be in [-1,1]"
```

## 6. Verification & Where It Breaks

CoOp was benchmarked on 11 datasets covering generic objects, scenes, actions, fine-grained categories, textures, and satellite imagery [s:028]. It consistently outperforms zero-shot CLIP with hand-crafted prompts, requiring only 2 shots on average to achieve a decent margin, and reaching approximately 15% average improvement at 16 shots [s:031]. Improvements exceed 45% on EuroSAT and 20% on DTD, with significant gains on Flowers102, StanfordCars, and FGVCAircraft [s:032]. CoOp also surpasses the linear probe baseline, especially in extreme low-data regimes (1–2 shots) [s:034]. Crucially, CoOp enhances CLIP's robustness to distribution shifts on ImageNetV2, ImageNet-Sketch, ImageNet-A, and ImageNet-R, despite training on the source distribution [s:038]. However, CoOp underperforms on Food101 due to noisy training data with wrong labels [s:032], and class-specific context (CSC) underperforms unified context in low-data scenarios (fewer than 8 shots) because it has more parameters needing more data [s:035]. Using fewer context tokens improves domain generalization but may reduce source-domain performance, requiring a trade-off [s:039].
