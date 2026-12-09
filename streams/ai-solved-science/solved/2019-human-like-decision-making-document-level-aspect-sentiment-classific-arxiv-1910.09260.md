---
schema_version: '2.1'
id: ARXIV-1910.09260
kind: solved_problem
title: 'Human-Like Decision Making: Document-level Aspect Sentiment Classification
  via Hierarchical Reinforcement Learning'
year: 2019
streams:
- ai-solved-science
solved_by: AI+Human
epistemic_status: benchmark
distillation_status: trusted
source_tier: A
license: arXiv-OA
source_sha256: ca85f883e176e94f7447bf4f021dc3263b64ff89b21a75b60b9e1b9fcf2c00ad
one_sentence_insight: A two-level reinforcement learning policy that hierarchically
  selects aspect-relevant clauses then sentiment-bearing words within them solves
  noisy long-document aspect sentiment classification.
the_trick: 'Two stochastic LSTM-based policies operate in sequence: a high-level policy
  decides which clauses mention the target aspect via binary selection, and a low-level
  policy picks sentiment-relevant words within each selected clause via another binary
  selection. A sentiment rating predictor supplies delayed reward signals to both
  policies, while a cosine-similarity intermediate reward anchors clause selection
  to the aspect embedding, and a sparsity penalty prevents the low-level policy from
  selecting every word.'
counterfactual: Without the hierarchical decomposition, a flat model must process
  all 144–251 words uniformly, drowning in irrelevant tokens and losing the sparse
  sentiment-bearing words that form only a small subset of each clause. The model
  would have no explicit mechanism to separate aspect-relevance filtering from sentiment-signal
  extraction, forcing a single policy to solve both problems simultaneously under
  heavy noise dilution.
enabling_conditions:
- RST-style discourse parsing into Elementary Discourse Units provides finer-grained
  clause segmentation than sentence-level splitting
- A sentiment rating predictor (softmax decoder) exists to supply reward signals to
  both high-level and low-level policies
- Aspect embeddings are available to compute cosine-similarity intermediate rewards
  that anchor clause selection to the target aspect
- Three-phase training (pre-train low-level, pre-train high-level, then RL fine-tuning)
  stabilizes the hierarchical policy optimization
- REINFORCE with baseline variance reduction makes policy gradient training tractable
  despite stochastic binary actions
problem_structure:
  objects: A review document segmented into clauses (Elementary Discourse Units),
    each clause containing a sequence of word embeddings; a target aspect embedding;
    two LSTM-based stochastic policies producing binary selection actions; a softmax
    sentiment rating decoder.
  unknown: A mapping from (document, aspect) pairs to a discrete sentiment rating
    on a fixed scale (1–5 or 1–10), mediated by which clauses and words are selected
    as relevant.
  constraints: Most words and clauses in a document are irrelevant to any given aspect;
    sentiment-bearing words form a small sparse subset within each clause; external
    sentiment lexicons are often unavailable; the selection actions are discrete (binary)
    and non-differentiable, requiring policy gradient methods.
  objective: Maximize classification accuracy and minimize MSE on predicted sentiment
    ratings, while the policies learn to select only aspect-relevant clauses and sentiment-discriminative
    words via reward maximization.
  regime: Long documents averaging 144–251 words with 7 or fewer aspects per domain;
    datasets of 29,000–58,000 documents; discrete rating scales of 1–5 or 1–10 categories.
  invariants: The total number of clauses and words per document is fixed; the aspect
    embedding remains constant across all clauses; the LSTM hidden state is carried
    forward unchanged when a selection action is zero (skip), preserving information
    from previously selected units.
failed_attempts:
- approach: Flat models processing all words uniformly without hierarchical selection
  operator_class: prior_heuristic
  failure_class: expressiveness_bottleneck
  why_it_failed: A review document contains hundreds of words but only a small subset
    are sentiment-relevant to a given aspect; flat models must implicitly learn to
    ignore irrelevant content across 144–251 words, which is harder than explicitly
    selecting relevant spans, leading to noise dilution.
  span: s:020
- approach: Sentence-level segmentation instead of clause-level (EDU) splitting
  operator_class: prior_heuristic
  failure_class: expressiveness_bottleneck
  why_it_failed: Sentences are often too coarse, mixing multiple aspects within a
    single unit; the authors found that finer-grained RST-style discourse segmentation
    into Elementary Discourse Units achieved better performance than sentence-level
    segmentation.
  span: s:003
- approach: Reliance on external sentiment lexicons to guide word selection
  operator_class: prior_heuristic
  failure_class: missing_observable
  why_it_failed: External sentiment lexicons are difficult to obtain in many real-world
    applications, making them an unreliable dependency for identifying sentiment-relevant
    words within clauses.
  span: s:020
operator_interface:
  requires:
  - A sequential input decomposable into two granularity levels (coarse segments and
    fine tokens within each segment)
  - A target-conditioning signal (e.g., aspect embedding) to score segment relevance
  - A downstream scalar predictor whose output can serve as a delayed reward signal
  - A pre-training phase where all selection gates are forced open to initialize encoder
    parameters
  produces:
  - A sparse subset of selected coarse segments and, within each, a sparse subset
    of selected fine tokens
  - A scalar prediction from the selected-token representation via a decoder
  - Per-segment and per-token selection policies parameterized for gradient-based
    optimization
  conflicts_with:
  - Tasks where the relevant signal is uniformly distributed across all tokens (no
    sparsity to exploit)
  - Domains where the coarse segmentation parser is unreliable or unavailable
  - Settings where the target-conditioning signal is absent or uninformative
operator_card:
  operator_class: divide_and_conquer_or_multiscale
  abstract_form: 'A two-level stochastic gating hierarchy decomposes a long sequential
    input into coarse segments and fine tokens, applying independent binary selection
    policies at each level—conditioned on a target signal at the coarse level and
    on a delayed task reward at the fine level—to extract a sparse, task-relevant
    subsequence from a noisy full input.

    '
  before_state: 'A long sequential input of N tokens partitioned into M coarse segments,
    each containing a variable number of fine tokens, with a target-conditioning vector;
    the relevant signal occupies a small, unknown subset of segments and an even smaller
    subset of tokens within those segments.

    '
  obstacle: 'Flat processing of all tokens treats every position equally, causing
    the relevant sparse signal to be diluted by irrelevant content; the model must
    simultaneously decide which coarse segments matter and which fine tokens within
    those segments carry discriminative information, a joint selection problem whose
    search space grows combinatorially with sequence length.

    '
  transformation: '(1) A high-level LSTM policy scans coarse segments sequentially,
    producing a binary selection gate o_i ∈ {0,1} per segment, with the LSTM state
    frozen when o_i=0 and updated when o_i=1; the state concatenates the previous
    hidden/memory states, the current segment representation, and the target embedding.
    (2) For each selected segment, a low-level LSTM policy scans fine tokens with
    an analogous binary gate a_{i,j} ∈ {0,1}. (3) The final hidden states of selected
    segments and selected tokens are concatenated and fed to a decoder producing a
    scalar prediction. (4) Rewards are shaped via a cosine-similarity intermediate
    term (high-level), a delayed prediction reward (both levels), and a sparsity penalty
    (low-level), optimized via REINFORCE with baseline variance reduction.

    '
  invariant_exploited: 'The sparsity of the relevant signal: only a small fraction
    of coarse segments and fine tokens carry task-relevant information, so a two-level
    binary gating hierarchy can discard the majority of the input without information
    loss, provided the gating policies are trained with reward signals that correlate
    with downstream task performance.

    '
  cost_paid: '(1) Hard dependency on an external coarse-segmentation parser (e.g.,
    discourse parser) whose quality bounds the pipeline. (2) REINFORCE policy gradient
    training with high variance on long sequences, mitigated only by a simple trajectory-average
    baseline. (3) Hand-tuned reward-shaping hyperparameters (six coefficients) that
    must be calibrated per domain. (4) Three-phase training (pre-train low-level,
    pre-train high-level, RL fine-tune) increases training complexity. (5) Fixed sparsity
    penalty ratio rather than a learned threshold, limiting adaptability across domains
    with different signal densities.

    '
  preconditions:
  - The input sequence must be decomposable into two granularity levels (coarse segments
    and fine tokens within segments) via an external segmentation mechanism.
  - A target-conditioning embedding must be available to score coarse-segment relevance
    via a similarity metric.
  - A differentiable downstream scalar predictor must exist to provide delayed reward
    signals for policy optimization.
  - The relevant signal must be sparse within the input (a small fraction of segments
    and tokens are informative).
  failure_modes:
  - If the coarse segmentation parser produces poor or misaligned segments, the entire
    hierarchical pipeline degrades silently.
  - If no segments or tokens are selected for a given target, the model falls back
    to a random prediction with no failure signal.
  - High REINFORCE gradient variance on long sequences with many segments can destabilize
    training.
  - Misweighted reward-shaping hyperparameters can cause systematic over-selection
    (defeating sparsity) or under-selection (losing signal).
  - The fixed sparsity penalty ratio does not adapt to domains where signal density
    varies widely, potentially over-pruning or under-pruning.
sources:
- id: ARXIV-1910.09260
  title: 'Human-Like Decision Making: Document-level Aspect Sentiment Classification
    via Hierarchical Reinforcement Learning'
  url: https://arxiv.org/abs/1910.09260
solves:
- P-human-like-decision-making-document-level-aspect-sentime
uses:
- rst-discourse-segmentation
- lstm-sequential-encoding
- reinforce-policy-gradient
- cosine-similarity-reward-shaping
- sparsity-penalty-regularization
breaks_obstacle:
- noise-dilution-in-long-sequence
- flat-processing-inability-to-focus-capacity
depends_on: []
combines_with:
- W2149706766
provenance:
  domain_engineer:
    role: eng-02
    exec_on: eng-02
    box: BoxA
    port: '19002'
    tok_s: 59.25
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
    exec_on: eng-11
    box: BoxC
  faithfulness_auditor:
    role: eng-18
    exec_on: eng-17
    box: BoxE
    score: 5
  blind_critic:
    role: eng-16
    exec_on: eng-16
    box: BoxE
    score: 4
experimental_model: physical_or_computational_experiment
---

## 0. One-Sentence Insight & The Trick
- **One-Sentence Insight:** Document-level aspect sentiment classification can be cast as a semi-Markov decision process where a high-level policy selects aspect-relevant clauses and a low-level policy selects sentiment-relevant words within those clauses, guided by a sentiment rating predictor that supplies reward signals [s:004].
- **The Trick:** Instead of processing every word in a long review document, the model uses two stochastic LSTM-based policies that learn to skip noisy clauses and words via binary selection actions, with a cosine-similarity intermediate reward between aspect embeddings and clause hidden states to anchor clause selection to the target aspect [s:013].
- **Counterfactual:** Without the hierarchical decomposition—i.e., treating all words uniformly—a model would drown in irrelevant tokens across 144–251 words per document [s:034], losing the sparse sentiment-bearing words that typically form a small subset of each clause [s:020].

## 1. What Was the Problem?
Document-level aspect sentiment classification (DASC) requires predicting a sentiment rating for a specific aspect (e.g., "service" or "food") within a full review document that averages 144–251 words [s:034]. The core difficulty is that most of the document is irrelevant to any given aspect: a review discussing food quality may also mention price, ambiance, and location, but only a few clauses actually pertain to the queried aspect. The task demands both identifying which clauses are aspect-relevant and, within those clauses, which words carry sentiment signal [s:004]. Prior work used sentence-level segmentation, but the authors found that finer-grained RST-style discourse segmentation into Elementary Discourse Units (EDUs), treated as clauses, achieved better performance [s:003]. The problem is formulated over three datasets—TripUser (58,632 docs, 7 aspects), TripAdvisor (29,391 docs, 7 aspects), and BeerAdvocate (51,020 docs, 4 aspects)—with rating scales of 1–5 and 1–10 [s:034][s:035].

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)
The bottleneck is noise dilution. A review document contains hundreds of words, but only a small subset are sentiment-relevant to a given aspect [s:020]. Flat models that process all words equally must implicitly learn to ignore irrelevant content, which is harder than explicitly selecting relevant spans. The authors note that sentiment-relevant words are usually a small subset of all words inside a clause, and while external sentiment lexicons could help, they are difficult to obtain in many real-world applications [s:020]. Additionally, prior approaches that used sentence-level segmentation rather than clause-level splitting underperformed, indicating that the granularity of the unit matters: sentences are often too coarse, mixing multiple aspects in a single unit [s:003]. The lack of a mechanism to jointly decide *which clauses matter* and *which words within those clauses carry signal* left models unable to focus their capacity where it counts.

## 3. What Solution Worked
The solution is a Hierarchical Reinforcement Learning (HRL) framework with three components: a high-level LSTM policy for clause selection, a low-level LSTM policy for word selection, and a sentiment rating predictor (softmax decoder) that provides reward signals to both policies [s:002]. The high-level policy scans clauses sequentially, deciding via a binary option $o_i \in \{0,1\}$ whether each clause mentions the target aspect [s:005][s:011]. Selected clauses are passed to the low-level policy, which scans words within each clause and decides via a binary action $a_{i,j} \in \{0,1\}$ whether each word is sentiment-relevant [s:014][s:017]. The high-level reward combines three terms: a cosine-similarity intermediate reward between aspect embedding and clause hidden state, an intermediate reward from the low-level policy's word selection, and a delayed reward from the sentiment rating predictor [s:013]. The low-level reward combines a delayed rating prediction reward and a sparsity penalty proportional to the number of selected words [s:020]. Training proceeds in three phases: pre-train the low-level LSTM with all words selected, pre-train the high-level LSTM with all clauses selected, then fix the LSTM parameters and optimize the policy parameters via REINFORCE with baseline variance reduction [s:032][s:026][s:027].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)
1. **Segment into clauses.** Each review document is segmented via RST-style discourse parsing into Elementary Discourse Units (EDUs), which serve as clauses. This finer granularity outperforms sentence-level segmentation [s:003].
2. **High-level clause selection.** An LSTM $\text{LSTM}^h$ processes clauses sequentially. At each step $i$, the state $s^h_i = \hat{v}_{i-1} \oplus c^h_{i-1} \oplus v_i \oplus v_a$ concatenates the previous hidden state, memory cell, current clause representation, and aspect embedding [s:010]. A logistic function produces a binary option $o_i$: select ($o_i=1$) or skip ($o_i=0$) [s:011]. When $o_i=0$, the hidden state and memory cell are carried forward unchanged; when $o_i=1$, they are updated via the LSTM gate functions [s:007].
3. **Low-level word selection.** For each selected clause, a shared LSTM $\text{LSTM}^l$ scans words one by one. The state $s^l_{i,j} = \hat{w}_{i,j-1} \oplus c^l_{i,j-1} \oplus w_{i,j}$ feeds a logistic function to produce a binary action $a_{i,j}$ [s:016][s:017]. Selected words update the hidden state; discarded words leave it unchanged [s:015].
4. **Reward shaping.** The high-level reward $r^h_i$ includes a cosine-similarity term $\log\cos(v_a, \hat{v}_t)$ for aspect relevance, a low-level reward term $r^l(u_t)$, and a delayed rating prediction term $\log p_\theta(y|\hat{v}_n)$, weighted by $\lambda_1=0.25$, $\lambda_2=0.25$, $\lambda_3=0.5$ [s:013][s:041]. The low-level reward $r^l_{i,j}$ includes a delayed rating prediction $\log p_\theta(y|\hat{w}_{i,k_i})$ and a sparsity penalty $\gamma(-N')/N$ where $N'$ is the count of selected words [s:020].
5. **Sentiment rating prediction.** After all selections, the final hidden states $\hat{v}_n$ (clauses) and $\hat{w}_{n,k_n}$ (words) are concatenated into $z = \hat{v}_n \oplus \hat{w}_{n,k_n}$ and fed to a softmax classifier to predict the sentiment rating [s:022][s:023].
6. **Training.** Parameters $\theta$ (LSTM weights, decoder) are optimized via cross-entropy with $L_2$ regularization [s:030]. Policy parameters $\theta^h, \theta^l$ are optimized via REINFORCE policy gradient with a baseline $b(\tau)$ estimated from sampled trajectories to reduce variance [s:026][s:027][s:028][s:029]. Pre-training forces all selections on before RL fine-tuning begins [s:032].

## 5. Concrete Walkthrough / Core Equation
Consider a toy review with 3 clauses and a target aspect "food." We simulate the high-level policy's state construction and the cosine-similarity reward term. [d:toy_check]

Suppose the aspect embedding $v_a = [1, 0, 1]$ (unit-normed to $[0.707, 0, 0.707]$) and three clause hidden states are $\hat{v}_1 = [0.9, 0.1, 0.4]$, $\hat{v}_2 = [0.1, 0.9, 0.1]$, $\hat{v}_3 = [0.3, 0.2, 0.8]$. The cosine similarity reward $\log\cos(v_a, \hat{v}_t)$ should be highest for the clause most aligned with the aspect. [d:toy_check]

```python
# [d:toy_check]
import numpy as np

def cosine_sim(a, b):
    a, b = np.array(a, dtype=float), np.array(b, dtype=float)
    return np.dot(a, b) / (np.linalg.norm(a) * np.linalg.norm(b))

# Aspect embedding and clause hidden states
v_a = [1, 0, 1]
v_hats = {
    1: [0.9, 0.1, 0.4],  # clause about food quality
    2: [0.1, 0.9, 0.1],  # clause about ambiance (irrelevant)
    3: [0.3, 0.2, 0.8],  # clause partially about food
}

# Compute cosine similarity rewards
cos_rewards = {k: np.log(cosine_sim(v_a, v)) for k, v in v_hats.items()}

# Clause 1 (food-related) should have highest cosine reward
assert cos_rewards[1] > cos_rewards[2], "Food clause should score higher than ambiance clause"
assert cos_rewards[1] > cos_rewards[3], "Food clause should score higher than partial clause"

# Verify cosine similarity is in [-1, 1] before log
for k, v in v_hats.items():
    cs = cosine_sim(v_a, v)
    assert -1.0 <= cs <= 1.0, f"Cosine sim out of range for clause {k}"

# Verify the reward ordering matches aspect relevance
# Clause 1 aligns with aspect (high first+third dims), clause 2 does not
assert cos_rewards[1] > cos_rewards[2] > -np.inf, "Reward ordering is valid"
print("Cosine rewards:", {k: round(v, 4) for k, v in cos_rewards.items()})
print("Toy check passed.")
```

The cosine similarity term $\log\cos(v_a, \hat{v}_t)$ in the high-level reward [s:013] directly measures how well each clause's hidden representation aligns with the aspect embedding. Clauses semantically closer to the aspect receive higher reward, biasing the policy toward selecting them. The sparsity penalty $\gamma(-N')/N$ in the low-level reward [s:020] ensures the model doesn't select every word, keeping only the most sentiment-discriminative ones.

## 6. Verification & Where It Breaks
The model was evaluated on three datasets using Accuracy and MSE, with $t$-tests for significance [s:042]. On TripUser, the approach achieved test accuracy of **43.41** and MSE of **1.416**; on TripAdvisor, **41.39** accuracy and **1.503** MSE; on BeerAdvocate, results were reported in the development/test split [s:038][s:039]. The ablation study confirmed that clause-level splitting outperforms sentence-level segmentation [s:003].

The approach has clear failure modes. First, if no clauses or words are selected for a given aspect, the model assigns a random rating [s:024], meaning the system can silently fail without any signal that selection went wrong. Second, the RST discourse parser is a hard dependency—if segmentation produces poor EDUs, the entire pipeline degrades. Third, the reward design relies on hand-tuned hyperparameters ($\lambda_1=0.25, \lambda_2=0.25, \lambda_3=0.5, \lambda'_1=0.6, \lambda'_2=0.4, \gamma=0.8$) [s:041], and misweighting these could cause the policy to over-select or under-select. Fourth, the REINFORCE gradient with a simple trajectory-average baseline [s:027] can suffer from high variance on long documents, potentially making training unstable for reviews with many clauses. Finally, the sparsity penalty uses a fixed ratio $-N'/N$ rather than a learned threshold, which may not adapt well across domains with different sentiment density profiles [s:020].
