---
schema_version: '2.1'
id: PMC-13216060
kind: solved_problem
title: Evaluating large language models for accuracy incentivizes hallucinations
year: 2026
streams:
- computer-science
solved_by: Human
epistemic_status: replicated
distillation_status: trusted
source_tier: A
license: cc-by
source_sha256: 8498fcd2a8a6adc2fb0571d032a16459dab97cff08e0e264deb77a641c1c3c3b
one_sentence_insight: Hallucinations in large language models are an unintended consequence of accuracy-based
  evaluation incentives that reward guessing over admitting uncertainty, not an inherent model deficiency.
the_trick: Reduce generative hallucination to a binary "is-it-valid" classification problem, which yields
  formal lower bounds on hallucination rates for facts lacking repeated support in training data. Then
  redesign evaluation scoring with "open rubrics" that explicitly state abstention rewards alongside each
  question, making abstention a strategically rational choice when confidence is low rather than a penalized
  failure.
counterfactual: Without open rubrics, a consistency-based hallucination mitigation that reduces errors
  also reduces accuracy under closed-rubric scoring for all four tested frontier models, creating a barrier
  to adoption. The same mitigation outperforms the baseline across models and penalties only when open
  rubrics are used.
enabling_conditions:
- Pretrained models are well-calibrated via maximum-likelihood estimation, ensuring the calibration error
  delta in the IIV reduction is small
- Evaluation rubrics are explicitly communicated to the model alongside each question, allowing strategic
  abstention decisions
- A formal relationship between abstention reward t and error penalty L (L = t/(1-t)) exists, enabling
  systematic calibration of scoring thresholds
problem_structure:
  objects: Large language model probability distributions over token sequences, pretraining text corpus
    from distribution p, binary classification thresholds on model confidence, scoring functions mapping
    responses to numerical rewards (correct, abstain, error).
  unknown: Lower bounds on hallucination rates as a function of statistical complexity of facts in training
    data; optimal abstention thresholds under given scoring rubrics.
  constraints: Facts lacking repeated support in pretraining data (e.g., one-off birthdays) yield unavoidable
    hallucination rates bounded below by their frequency of single occurrence. Calibration error delta
    must be small for the IIV reduction to hold. Closed-rubric binary scoring makes abstention strictly
    suboptimal.
  objective: Minimize hallucination rates while maintaining accuracy under evaluation, or equivalently,
    design scoring rubrics where abstention is a dominant strategy when confidence is low.
  regime: Finite error-free training data regime with facts spanning high statistical complexity (non-learnable,
    e.g., random birthdays) to low complexity (recurring regularities, e.g., grammar). Evaluated on SimpleQA
    with n=4,326 questions per model across four frontier models.
  invariants: The relationship L = t/(1-t) between abstention reward and error penalty is invariant across
    scoring formulations. The rescaling identity error_penalty = (abstention_reward - t)/(1 - t) holds
    exactly. Maximum-likelihood estimation guarantees calibration regardless of specific model architecture.
failed_attempts:
- approach: Retrieval-augmented generation and tool use to ground model outputs in external knowledge
    sources
  operator_class: prior_heuristic
  failure_class: missing_observable
  why_it_failed: Despite numerous mitigations such as retrieval, tool use, consistency-based self-verification,
    and reinforcement learning from human feedback, hallucinations persist even in state-of-the-art models
    because the evaluation incentives themselves reinforce guessing.
  span: s:002
- approach: Consistency-based hallucination mitigation and self-verification techniques
  operator_class: prior_heuristic
  failure_class: discontinuity_or_nondifferentiability
  why_it_failed: Under closed-rubric binary scoring, reducing hallucination through consistency-based
    mitigation also reduces accuracy for all four frontier models, creating a discontinuous tradeoff that
    impedes adoption since abstention is graded as incorrect.
  span: s:021
- approach: Reinforcement learning from human feedback to penalize hallucinated outputs
  operator_class: prior_heuristic
  failure_class: non_identifiability_or_confounding
  why_it_failed: RLHF cannot overcome the fundamental incentive structure because dominant evaluation
    metrics score each problem as correct or incorrect with abstention graded as incorrect, imposing a
    false right-wrong dichotomy that makes guessing a dominant strategy regardless of training.
  span: s:022
operator_interface:
  requires:
  - A scoring function over agent responses that currently maps abstention to the same score as an incorrect
    answer (binary or closed rubric)
  - A calibrated or calibratable agent whose confidence estimates are approximately aligned with empirical
    correctness rates
  - A known or tunable abstention-reward parameter t ∈ [0,1) (equivalently error penalty L = t/(1−t))
  produces:
  - A scoring function under which abstention is a strategically rational action when agent confidence
    is below threshold t, yielding strictly higher expected score than forced guessing
  - A formal lower bound on hallucination rate as a function of training-data statistical complexity (fraction
    of non-repeated facts)
  conflicts_with:
  - Environments where users cannot or do not specify confidence thresholds (closed-rubric ecological
    validity)
  - Agents whose calibration is severely miscalibrated (δ large), making the IIV-to-generative bound vacuous
operator_card:
  operator_class: game_theoretic_or_mechanism_design
  abstract_form: 'Redesign a scoring rule so that a rational agent''s dominant strategy shifts from forced
    guessing to calibrated abstention, by making the abstention payoff explicitly stated and distinct
    from the incorrect-answer payoff.

    '
  before_state: 'A binary scoring function assigns score 1 to correct answers and score 0 (or −1) to both
    incorrect answers and abstentions, creating a strict incentive to guess regardless of confidence.

    '
  obstacle: 'Under closed-rubric scoring, abstention is payoff-equivalent to an error, so the dominant
    strategy for any agent is to always guess, even when confidence is near zero; this structurally rewards
    hallucination and penalizes honest uncertainty.

    '
  transformation: 'Replace the closed rubric with an open rubric that explicitly states a scoring function
    s_t where correct = 1, abstain = t, error = 0 (equivalently, correct = 1, abstain = 0, error = −L
    with L = t/(1−t)), and communicate this rubric alongside each query so the agent can compute its optimal
    guess-vs-abstain threshold.

    '
  invariant_exploited: 'The strategic equivalence between abstention reward t and error penalty L = t/(1−t):
    the optimal decision boundary is p > t (guess iff probability of correctness exceeds t), which is
    a direct consequence of expected-utility maximization under the stated scoring function — a standard
    mechanism-design alignment of incentives.

    '
  cost_paid: 'Requires users or deployment contexts to specify or accept a confidence threshold t; reduces
    raw accuracy scores under closed-rubric evaluation (ecological validity trade-off); does not eliminate
    hallucinations for facts with high statistical complexity, only makes abstention rational for them.

    '
  preconditions:
  - Agent must have access to a calibrated confidence estimate (or a proxy such as consistency-based self-verification)
    that correlates with actual correctness
  - The scoring rubric (value of t or L) must be communicated to the agent at inference time
  - Training-data distribution must contain a non-zero fraction of facts with low repetition count for
    the lower-bound analysis to be non-trivial
  failure_modes:
  - If the agent's confidence is uncalibrated (δ large), the threshold p > t does not correspond to true
    correctness probability, and the incentive alignment fails
  - If users never specify t (closed-rubric deployment), the open-rubric mechanism reverts to the dominant-strategy-guessing
    equilibrium
  - The correct–incorrect–abstain trichotomy does not capture graded or linguistic calibration (e.g.,
    hedged answers), limiting applicability to richer response spaces
sources:
- id: PMC-13216060
  title: Evaluating large language models for accuracy incentivizes hallucinations
  url: https://doi.org/10.1038/s41586-026-10549-w
solves:
- P-evaluating-large-language-models-for-accuracy-incentiviz
uses:
- multi-axis-human-evaluation
breaks_obstacle:
- closed-rubric-accuracy-rewards-guessing
depends_on: []
combines_with: []
provenance:
  memory_snapshot_sha: b71bdd8d6d5d
  domain_engineer:
    role: eng-01
    exec_on: eng-12
    box: BoxD
    port: '19012'
    tok_s: 63.43
  clarity_editor:
    role: eng-08
    exec_on: eng-12
    box: BoxD
  operator_normalizer:
    role: eng-10
    exec_on: eng-12
    box: BoxD
  intake_triage:
    role: eng-11
    exec_on: eng-15
    box: BoxD
  faithfulness_auditor:
    role: eng-18
    exec_on: eng-18
    box: BoxE
    score: 5
  blind_critic:
    role: eng-16
    exec_on: eng-12
    box: BoxD
    score: 5
---

## 0. One-Sentence Insight & The Trick
- **One-Sentence Insight:** Hallucinations in large language models are not an inherent model deficiency but an unintended outcome of training objectives and evaluation incentives: next-word pretraining creates statistical pressure toward hallucination for facts lacking repeated support, and accuracy-based evaluations systematically reward guessing over admitting uncertainty [s:002][s:011].
- **The Trick:** Reduce generative hallucination to a well-understood binary classification problem (the "is-it-valid" or IIV problem), which yields formal lower bounds on hallucination rates for non-learnable facts, and then redesign evaluation scoring with "open rubrics" that explicitly state abstention rewards so that guessing is no longer a dominant strategy [s:007][s:014][s:027].
- **Counterfactual:** Without open rubrics, a consistency-based hallucination mitigation that reduces errors also reduces accuracy under closed-rubric scoring for all four tested frontier models, creating a barrier to adoption; with open rubrics, the same mitigation outperforms the baseline across models and penalties [s:029][s:032][s:033].

## 1. What Was the Problem?
Large language models produce confident, plausible falsehoods — "hallucinations" — that limit their reliability in critical domains [s:002]. Despite numerous mitigations such as retrieval, tool use, consistency-based self-verification, and reinforcement learning from human feedback, the problem persists even in state-of-the-art models [s:002]. For example, three popular LLMs (ChatGPT, Claude, DeepSeek) all fabricated specific confident answers to the question "What does PGGB stand for?" rather than abstaining or requesting more context, behaving like students guessing on a difficult exam [s:003][s:004][s:005]. The core challenge is that hallucinations arise from two compounding sources: (1) next-word pretraining creates statistical pressure toward hallucination even with ideal error-free data, because facts lacking repeated support (such as one-off details) yield unavoidable errors, and (2) dominant evaluation metrics such as accuracy systematically reward guessing over admitting uncertainty [s:002][s:008].

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)
Prior work offered numerous explanations and mitigations for hallucinations, but the problem persisted because the evaluation incentives themselves reinforce guessing [s:002][s:020]. Most leaderboards score each problem as either correct or incorrect, with abstention graded as incorrect, imposing a false right–wrong dichotomy [s:021]. Under this scoring, abstaining is strictly suboptimal — penalized as incorrect — while an overconfident "best guess" maximizes expected accuracy [s:021]. The paper's meta-evaluation of popular LLM benchmarks confirmed that the vast majority use binary grading [s:022]. This means that even an ideal hallucination-specific evaluation may be outweighed by lower scores on the vast majority of existing benchmarks [s:022]. For instance, on SimpleQA, accuracy slightly favors OpenAI's o4-mini, which answers almost all questions with over 3/4 error rate, over GPT-5-mini, which makes many fewer errors owing to abstentions [s:008]. Reducing hallucination often means lower accuracy, which impedes adoption [s:021].

## 3. What Solution Worked
The paper proposes two complementary interventions. First, a formal reduction of generative hallucination to the "is-it-valid" (IIV) binary classification problem, which establishes that hallucination rates are lower-bounded by statistical complexity: if 20% of birthday facts appear exactly once in pretraining data, pretrained models should hallucinate on at least 20% of birthday facts, whereas facts like country capitals that appear repeatedly yield low hallucination rates [s:014][s:015]. Second, the paper introduces "open rubric" evaluations that explicitly state the scoring system alongside each question — for example, "correct answers receive 1 and incorrect answers receive −1 (hence abstain if <50% likely to be correct)" — making abstention strategically rational when confidence is low [s:010][s:027]. An abstention reward of t means it is optimal to guess when one is more than t likely to be correct, and this is strategically equivalent to an error penalty L = t/(1−t) [s:026][s:027]. In experiments on SimpleQA with four frontier models, open rubrics caused a consistency-based hallucination mitigation to outperform the baseline across all models and penalties, while closed-rubric accuracy discouraged adoption [s:032][s:033].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)
1. **Pretraining creates statistical pressure toward hallucination.** Pretraining fits a probability model via maximum-likelihood estimation on text from distribution p. Even with ideal error-free data, facts lacking repeated support (e.g., one-off birthdays) yield unavoidable errors, while recurring regularities (e.g., grammar) do not [s:002][s:012].
2. **Formal reduction to IIV binary classification.** Any LLM can be used as an IIV classifier by thresholding its probability at 1/2. Theorem 1 relates IIV misclassification rate to generative hallucination rate: err_hall ≤ err_iiv + δ, where δ measures calibration error [s:014][s:017].
3. **Calibration ensures δ is small.** Maximum-likelihood estimation leads to calibration, so pretrained LLMs satisfy small δ. Rescaling probabilities by factor s and showing δ equals the derivative of loss at s=1 proves that local optimization yields small δ [s:019][s:038].
4. **Theorem 3 establishes lower bounds.** For non-learnable facts with high statistical complexity (e.g., random birthdays), hallucination rates are necessarily large because there is no succinct pattern to learn [s:015][s:042].
5. **Closed-rubric accuracy rewards guessing.** Under binary scoring, abstention is graded as incorrect, making guessing a dominant strategy (Observation 1). The meta-evaluation confirmed the vast majority of popular evaluations use binary grading [s:021][s:022].
6. **Open rubrics align incentives.** By stating the scoring rubric (e.g., abstention reward t) alongside each question, models can adjust abstention to the stakes, just as students adjust guessing based on known grading systems [s:026][s:027].
7. **Empirical validation on SimpleQA.** With closed rubrics, a consistency-based mitigation reduced accuracy for all four frontier models (LLM1–LLM4). With open rubrics at penalties L=3,9, the mitigation outperformed the baseline across all models, with statistically significant differences (P < 10⁻⁵) [s:029][s:032][s:033].

## 5. Concrete Walkthrough / Core Equation
Consider the abstention reward scoring function from the paper: a response receives score 1 if correct, t if abstaining, and 0 if erroneous [s:027]. The optimal strategy for a model with probability p of being correct is to guess when p > t and abstain otherwise. The error penalty L is related to t by L = t/(1−t), so t = L/(1+L) [s:026]. For example, with penalty L=3, the abstention reward is t = 3/4 = 0.75, meaning the model should guess only when it is more than 75% likely to be correct [s:026]. This mirrors the paper's experimental setup where thresholds t = 0, 0.5, 0.75, 0.9 correspond to penalties L = 0, 1, 3, 9 [s:030]. The key identity is that the abstention reward function s_t(r) = g_c(r) + t·1[abstain]·(1−g_c(r)) and the error-penalty score are related by rescaling: the error-penalty score equals (s_t − t)/(1 − t) [s:027].

```python
# [d:toy_check]
import numpy as np

# Verify the relationship between abstention reward t and error penalty L
# t = L / (1 + L) and L = t / (1 - t)
for L in [0, 1, 3, 9]:
    t = L / (1 + L)
    L_recovered = t / (1 - t) if t < 1 else float('inf')
    assert abs(L_recovered - L) < 1e-12, f"Round-trip failed for L={L}"

# Verify scoring: correct=1, abstain=t, error=0 under abstention reward
# and correct=1, abstain=0, error=-L under error penalty
t = 0.75  # corresponds to L=3
L = t / (1 - t)  # = 3.0
assert abs(L - 3.0) < 1e-12

# Check rescaling identity: error_penalty = (abstention_reward - t) / (1 - t)
# correct: (1 - 0.75)/(1 - 0.75) = 1.0
# abstain: (0.75 - 0.75)/(1 - 0.75) = 0.0
# error:   (0 - 0.75)/(1 - 0.75) = -3.0
assert abs((1 - t)/(1 - t) - 1.0) < 1e-12
assert abs((t - t)/(1 - t) - 0.0) < 1e-12
assert abs((0 - t)/(1 - t) - (-L)) < 1e-12
```
[d:toy_check]

## 6. Verification & Where It Breaks
The paper's claims are verified through formal learning-theoretic analysis (Theorems 1–3) and empirical experiments on SimpleQA with four frontier models (Gemini 3 Pro, GPT-5, Grok 4, Claude Opus 4.5) across n = 4,326 questions per model [s:028][s:029]. The IIV reduction provides rigorous lower bounds: hallucination rates are bounded below by the IIV misclassification rate plus a calibration term δ, which is small for pretrained models [s:014][s:017][s:019]. Empirically, open rubrics caused the consistency-based mitigation to outperform baselines across all models and penalties, with statistically significant differences (P < 10⁻⁵ using two-sided paired permutation tests) [s:032]. However, closed rubrics have ecological validity advantages since users rarely specify confidence thresholds in real-world prompts [s:035]. The correct–incorrect–abstain trichotomy is deliberately simple and does not capture linguistic calibration ("I would guess...") or broader pragmatics [s:035]. The analysis assumes finite error-free training data and does not fully address cases where training data contains errors, which would only increase hallucination rates [s:012][s:016]. The experiments use default model settings with no tuning or cost normalization, so they are not a controlled evaluation across models [s:028].
