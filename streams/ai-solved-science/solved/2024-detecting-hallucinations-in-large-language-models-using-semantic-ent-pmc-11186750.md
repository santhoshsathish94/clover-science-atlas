---
schema_version: '2.1'
id: PMC-11186750
kind: solved_problem
title: Detecting hallucinations in large language models using semantic entropy
year: 2024
streams:
- ai-solved-science
solved_by: AI+Human
epistemic_status: benchmark
distillation_status: trusted
source_tier: A
license: cc-by
source_sha256: b23a6feddbdedffe0b13000bc7d6191323694cd2110cbce20335484632924501
one_sentence_insight: Hallucinations in large language models can be detected by measuring
  uncertainty over the meanings of generated answers rather than over their specific
  token sequences.
the_trick: Sample multiple generations from the LLM, cluster them into semantic equivalence
  classes using bidirectional entailment (A entails B and B entails A), then compute
  entropy over the cluster-level probability distribution instead of the token-level
  distribution. This collapses all paraphrases of the same answer into a single probability
  mass, isolating genuine meaning-level uncertainty from phrasing noise.
counterfactual: Without semantic clustering, naive token-level entropy conflates uncertainty
  about meaning with uncertainty about phrasing, producing misleadingly high entropy
  scores even when the model is confidently correct but simply varies its wording.
  The detector would flag confident, correct answers as hallucinations.
enabling_conditions:
- Ability to sample multiple independent generations from the LLM at the same input
- Availability of a bidirectional entailment checker (NLI model or LLM) to cluster
  semantically equivalent answers
- Access to token-level probabilities (or an empirical frequency approximation for
  black-box models)
- The hallucinations of interest are arbitrary and seed-sensitive rather than systematic
problem_structure:
  objects: Sets of sampled text sequences (generations) from a conditional language
    model, a bidirectional entailment relation over those sequences, and a discrete
    probability distribution over semantic equivalence classes.
  unknown: A scalar uncertainty score per input that distinguishes confabulated (arbitrary,
    seed-sensitive) answers from confident correct answers, without labeled training
    data.
  constraints: Must work unsupervised (no labeled confabulation examples), must generalize
    to unseen domains and questions where ground truth is unknown, and must not require
    domain-specific knowledge or model fine-tuning.
  objective: Maximize the AUROC of a binary classifier that separates confabulated
    from correct answers, using entropy over semantic clusters as the detection statistic.
  regime: Finite-sample regime with M sampled generations per input; evaluated across
    model scales from 7B to 70B parameters and five diverse QA benchmarks.
  invariants: The semantic equivalence relation (bidirectional entailment) is invariant
    to paraphrasing and surface-form variation; the cluster-level probability distribution
    sums to one regardless of how many paraphrases are generated.
failed_attempts:
- approach: Naive token-level predictive entropy
  operator_class: prior_heuristic
  failure_class: non_identifiability_or_confounding
  why_it_failed: Token-level entropy conflates two distinct sources of variation—uncertainty
    about the meaning of the answer versus uncertainty about how to phrase that meaning—so
    even a confidently correct model produces high entropy scores simply because it
    can express the same fact in many syntactically different ways.
  span: s:039
- approach: Supervised embedding regression trained on labeled confabulation examples
  operator_class: prior_heuristic
  failure_class: asymptotic_or_regime_breakdown
  why_it_failed: Supervised methods assume that future confabulations follow the same
    patterns seen in training data, which breaks down in new domains or with confabulations
    that human overseers cannot identify, making the method unable to generalize out-of-distribution.
  span: s:014
- approach: P(True) prompting method
  operator_class: prior_heuristic
  failure_class: non_identifiability_or_confounding
  why_it_failed: Prompting the LLM to predict whether its own answer is "True" underperforms
    as a detection signal, especially out-of-distribution, because the model's self-assessment
    is itself unreliable and confounded by the same confabulation tendencies it is
    meant to detect.
  span: s:019
operator_interface:
  requires:
  - A generative model that can produce M stochastic samples per input (temperature
    > 0 or nucleus/top-K sampling)
  - A binary entailment oracle (NLI model or LLM) capable of bidirectional semantic
    equivalence checking between arbitrary output pairs
  - Token-level log-probabilities accessible (for continuous variant) or only sampled
    outputs (for discrete variant)
  produces:
  - A scalar uncertainty score per input reflecting meaning-level disagreement across
    samples, calibrated to distinguish arbitrary confabulation from confident correctness
  - A partition of sampled outputs into semantic equivalence classes (cluster assignment)
  conflicts_with:
  - Inputs where the correct answer is inherently ambiguous or multi-valued (aleatoric
    uncertainty dominates, inflating entropy without indicating error)
  - Black-box models where even discrete sampling is unavailable or prohibitively
    expensive (M must be large enough for cluster coverage)
  - Systematic or deterministic errors that are invariant to sampling seed (entropy
    remains low despite wrongness)
operator_card:
  operator_class: unclassified_novel
  proposed_operator_class: quotient_space_entropy_reindexing
  abstract_form: 'Re-index a discrete probability distribution from a fine-grained
    outcome space (syntactic sequences) to a coarser quotient space (semantic equivalence
    classes) by partitioning outcomes via a bidirectional-entailment relation, then
    recompute entropy on the induced distribution.

    '
  before_state: 'A probability distribution over a large, fine-grained outcome space
    where many outcomes are surface-level variants of the same underlying meaning;
    entropy computed on this space conflates meaning-uncertainty with phrasing-uncertainty.

    '
  obstacle: 'The outcome space is too fine-grained: syntactically distinct but semantically
    identical outcomes inflate entropy, making it impossible to distinguish genuine
    uncertainty about meaning from mere variation in expression.

    '
  transformation: '(1) Sample M outcomes from the distribution. (2) Partition outcomes
    into equivalence classes via a symmetric entailment relation (A ↔ B iff A entails
    B and B entails A). (3) Aggregate probability mass within each class. (4) Compute
    entropy over the coarser class-level distribution.

    '
  invariant_exploited: 'Semantic equivalence is a reflexive, symmetric relation (bidirectional
    entailment), defining a valid partition of the outcome space; probability mass
    is conserved under the partition (sum of member probabilities equals class probability),
    so the entropy functional remains well-defined on the quotient.

    '
  cost_paid: 'M additional forward passes per input (sampling cost); O(M²) pairwise
    entailment checks (or O(M) with transitive closure shortcuts); dependence on entailment
    oracle quality (false merges or splits distort the partition); no guarantee of
    optimal clustering granularity.

    '
  preconditions:
  - The generative model must be samplable at non-zero temperature to produce diverse
    outputs for the same input.
  - A reliable bidirectional entailment oracle must exist for the output language/domain.
  - The target errors must be seed-sensitive (arbitrary), not systematic or deterministic.
  - M must be large enough that each semantic cluster is represented at least once
    in the sample set.
  failure_modes:
  - Systematic errors invariant to sampling seed produce low entropy despite incorrectness
    (false negative).
  - Overly fine entailment oracle splits a single meaning into multiple clusters,
    inflating entropy (false positive).
  - Overly coarse oracle merges distinct meanings into one cluster, deflating entropy
    (false negative).
  - Aleatorically ambiguous inputs where multiple correct answers exist yield high
    entropy without indicating error.
  - Cannot distinguish aleatoric from epistemic uncertainty, limiting diagnostic interpretability.
sources:
- id: PMC-11186750
  title: Detecting hallucinations in large language models using semantic entropy
  url: https://doi.org/10.1038/s41586-024-07421-0
solves:
- P-detecting-hallucinations-in-large-language-models-using-
uses:
- stochastic-sampling
- equivalence-class-clustering
- shannon-entropy
breaks_obstacle:
- syntactic-variation-conflation-in-uncertainty-measurement
- supervised-detector-distribution-shift-fragility
depends_on: []
combines_with:
- ARXIV-1901.03035
provenance:
  domain_engineer:
    role: eng-02
    exec_on: eng-03
    box: BoxA
    port: '19003'
    tok_s: 58.9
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
    exec_on: eng-03
    box: BoxA
  faithfulness_auditor:
    role: eng-18
    exec_on: eng-11
    box: BoxC
    score: 5
  blind_critic:
    role: eng-16
    exec_on: eng-00
    box: BoxA
    score: 5
experimental_model: physical_or_computational_experiment
---

## 0. One-Sentence Insight & The Trick
- **One-Sentence Insight:** Hallucinations (confabulations) in LLMs can be detected by measuring uncertainty at the level of *meaning* rather than at the level of specific token sequences, because the same correct answer can be expressed in many different ways without changing its truth. [s:002] [s:007]
- **The Trick:** Sample multiple generations from the LLM, cluster them into semantic equivalence classes using bidirectional entailment (if sentence A entails B and B entails A, they share a cluster), then compute entropy over the *cluster-level* probability distribution instead of the token-level distribution. [s:011] [s:040]
- **Counterfactual:** Without semantic clustering, naive token-level entropy conflates uncertainty about meaning with uncertainty about phrasing, producing misleadingly high entropy scores even when the model is confidently correct but simply varies its wording. [s:018] [s:039]

## 1. What Was the Problem?
LLMs like ChatGPT and Gemini frequently generate false outputs and unsubstantiated answers—a phenomenon called "hallucination." [s:002] This is dangerous in high-stakes domains like medicine (e.g., radiology) and law (e.g., fabricated legal precedents). [s:002] The paper focuses on a specific subset called **confabulations**: cases where the LLM fluently produces answers that are both wrong and *arbitrary*—meaning the answer changes depending on irrelevant details like the random seed, despite identical instructions. [s:004] For example, asked "What is the target of Sotorasib?", the model might sometimes answer KRAS G12C (correct) and other times KRAS G12D (incorrect). [s:004] The core challenge is building a general detection method that works on new, unseen questions—even ones where humans don't know the answer—without requiring labeled training data. [s:002] [s:014]

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)
The naive approach—computing predictive entropy directly from token-level probabilities—fails because it conflates two distinct sources of variation: uncertainty about the *meaning* of the answer versus uncertainty about *how to phrase* that meaning. [s:039] Even when a model is confident about a fact, there are many syntactically different ways to express it ("Paris," "It's Paris," "France's capital Paris"), and naive entropy treats these as distinct outcomes, inflating the entropy score. [s:009] [s:018] Supervised methods (like embedding regression trained on labeled confabulation examples) assume that future confabulations follow the same patterns seen in training data, which breaks down in new domains or with confabulations that human overseers cannot identify. [s:014] The P(True) method—prompting the LLM to predict whether its answer is "True"—also underperforms, especially out-of-distribution. [s:014] [s:019]

## 3. What Solution Worked
The solution is **semantic entropy**: an uncertainty estimator that computes entropy over clusters of semantically equivalent answers rather than over raw token sequences. [s:007] The method has three steps: (1) sample M generations from the LLM for a given input, (2) cluster those generations into semantic equivalence classes using bidirectional entailment (checked via NLI tools or LLMs), and (3) compute entropy by summing the probabilities of all sequences within each cluster before calculating the entropy formula. [s:040] [s:011] A discrete variant exists that works even without access to token probabilities (black-box models like GPT-4), inferring an empirical distribution over clusters from generation frequencies alone. [s:028] [s:013] This approach is fully unsupervised—no labeled confabulation examples are needed—and requires no domain-specific knowledge. [s:014] [s:031]

## 4. How & Why It Worked (Step-by-Step, Zero Noise)
1. **Sample M generations** from the LLM at temperature 1 with nucleus sampling (P=0.9) and top-K sampling (K=50), recording token probabilities for each sequence. [s:041]
2. **Cluster by bidirectional entailment:** For each pair of generated sequences, check whether they entail each other (A entails B and B entails A). If yes, they belong to the same semantic cluster. Entailment is measured using NLI tools or general-purpose LLMs. [s:011] [s:042]
3. **Compute cluster-level probabilities:** Sum the joint probabilities of all sequences within each cluster to get the probability mass for each distinct meaning. [s:040]
4. **Calculate entropy over clusters:** Apply the standard entropy formula to the cluster-level probability distribution. High entropy means many distinct meanings are equally likely → confabulation. Low entropy means the model consistently converges on one meaning → confident. [s:007] [s:035]
5. **For long passages (biographies):** Decompose the paragraph into individual factual claims, generate questions each claim might answer, sample new answers to those questions, and compute semantic entropy per claim. Average across claims for a passage-level score. [s:027]
6. **Use the discrete variant for black-box models:** When token probabilities are unavailable, approximate the distribution empirically from generation frequencies across clusters. [s:028] [s:013]

## 5. Concrete Walkthrough / Core Equation
Consider a toy example where we ask an LLM "What is the capital of France?" and sample M=5 generations. [d:toy_check] Suppose three generations mean "Paris" (cluster A) and two mean "Lyon" (cluster B). Using length-normalized log-probabilities, we assign each generation a probability, then sum within clusters. The semantic entropy is computed over the cluster distribution, not the individual sequences. [d:toy_check]

The core formula: if cluster $c$ has total probability $P(c) = \sum_{s \in c} P(s)$, then semantic entropy is $H_{\text{sem}} = -\sum_c P(c) \log P(c)$. [s:040] [s:035]

```python
# [d:toy_check]
import numpy as np

# Toy example: 5 generations, 2 semantic clusters
# Cluster A ("Paris"): 3 generations with probabilities
# Cluster B ("Lyon"): 2 generations with probabilities
gen_probs = np.array([0.30, 0.20, 0.15, 0.25, 0.10])  # P(s_i | x) for each gen
cluster_assignments = np.array([0, 0, 0, 1, 1])  # gen 0,1,2 -> cluster A; gen 3,4 -> cluster B

# Step 1: Sum probabilities within each cluster
cluster_probs = np.zeros(2)
for c in range(2):
    cluster_probs[c] = gen_probs[cluster_assignments == c].sum()

# Step 2: Compute semantic entropy over cluster distribution
semantic_entropy = -np.sum(cluster_probs * np.log2(cluster_probs))

# Verify: cluster A = 0.65, cluster B = 0.35
assert np.isclose(cluster_probs[0], 0.65), "Cluster A probability mismatch"
assert np.isclose(cluster_probs[1], 0.35), "Cluster B probability mismatch"
# Verify entropy formula: -(0.65*log2(0.65) + 0.35*log2(0.35))
expected = -(0.65 * np.log2(0.65) + 0.35 * np.log2(0.35))
assert np.isclose(semantic_entropy, expected), "Semantic entropy formula mismatch"
```
[d:toy_check]

## 6. Verification & Where It Breaks
Semantic entropy was evaluated across five datasets (TriviaQA, SQuAD 1.1, BioASQ, NQ-Open, SVAMP) using models from three families (LLaMA 2 Chat, Falcon Instruct, Mistral Instruct) at scales from 7B to 70B parameters. [s:013] [s:020] Averaged across 30 task-model combinations, semantic entropy achieved the best AUROC of **0.790**, compared to naive entropy (0.691), P(True) (0.698), and embedding regression (0.687). [s:020] Performance was stable between 0.78 and 0.81 AUROC across all model families and sizes. [s:020] For GPT-4 biographies, the discrete variant outperformed a self-check baseline and adapted P(True) on both AUROC and AURAC metrics. [s:029] [s:030]

**Where it breaks:** Semantic entropy cannot detect confabulations caused by systematic errors from training data, reward-seeking "lies," or consistent reasoning failures—only arbitrary, seed-sensitive errors. [s:004] [s:032] It can also produce false positives when semantic clustering is overly sensitive to context: for instance, distinguishing answers that give a precise date from those giving only a year, even when the distinction is irrelevant. [s:024] [s:025] The method also does not distinguish aleatoric from epistemic uncertainty, which limits its ability to diagnose *why* uncertainty is high. [s:036]
