---
schema_version: '2.1'
id: PMC-10396962
kind: solved_problem
title: Large language models encode clinical knowledge
year: 2023
streams:
- medicine
solved_by: Human
epistemic_status: benchmark
distillation_status: trusted
source_tier: A
license: cc-by
source_sha256: 68343a0a7d7cb4b48d6a2d4e89ff5ec55c906b6d8cbcec38f931e2884b533d95
one_sentence_insight: Instruction prompt tuning on a 540B-parameter instruction-tuned
  LLM closes the safety and consensus gap between AI-generated long-form medical answers
  and clinician quality.
the_trick: Apply a lightweight domain-specific instruction prompt tuning step to Flan-PaLM
  (540B), aligning its long-form generation to medical-domain values and scientific
  consensus, producing Med-PaLM. Pair this with a multi-axis human evaluation framework
  (consensus, harm, bias, comprehension, reasoning) rather than relying solely on
  multiple-choice accuracy, so that safety-critical quality dimensions are explicitly
  measured and optimized.
counterfactual: Without instruction prompt tuning, Flan-PaLM's long-form consumer
  answers remain far below clinician quality—only 61.9% aligned with scientific consensus
  and 29.7% rated potentially harmful—making the model unsafe for real clinical use
  despite strong multiple-choice benchmark scores.
enabling_conditions:
- A sufficiently large instruction-tuned base model (Flan-PaLM 540B) whose scaling
  already yields strong multiple-choice medical QA performance
- A multi-axis human evaluation framework with clinician panels to measure factuality,
  harm, bias, and reasoning beyond single-number accuracy
- Self-consistency decoding (11 chain-of-thought samples) providing both answer selection
  and uncertainty estimation for selective prediction
- A broad medical QA benchmark (MultiMedQA) spanning professional exams, research
  queries, and consumer health questions to enable systematic evaluation
problem_structure:
  objects: A large instruction-tuned language model (Flan-PaLM, 540B parameters) mapping
    medical questions (multiple-choice or free-text consumer queries) to long-form
    natural-language answers, evaluated along multiple clinical quality axes.
  unknown: The optimal domain-alignment transformation (instruction prompt tuning)
    that maximizes scientific-consensus alignment, minimizes potentially harmful content,
    and closes the quality gap to human clinician answers across all evaluation axes.
  constraints: Answers must be factually grounded in scientific consensus, free of
    potentially harmful or biased content, complete (omitting no critical information),
    and comprehensible to lay consumers. The model must operate within a fixed parameter
    budget (no retraining from scratch), relying on prompt-level tuning. Evaluation
    must capture multi-dimensional quality, not just classification accuracy.
  objective: Maximize alignment with scientific consensus and clinician-quality judgments
    while minimizing potentially harmful, biased, or incomplete answers in long-form
    medical question answering.
  regime: Large-model regime (540B parameters) with few-shot prompting; consumer-facing
    medical QA where free-text generation quality matters more than multiple-choice
    accuracy; evaluation regime requiring human clinician judgment across seven axes
    on a 140-question sample.
  invariants: The underlying medical knowledge encoded in the model's parameters is
    fixed; instruction prompt tuning reshapes output behavior without altering the
    knowledge base. Self-consistency vote distributions reflect the model's intrinsic
    uncertainty about its medical knowledge, enabling selective prediction as a stable
    uncertainty proxy.
failed_attempts:
- approach: PubMedGPT (2.7B, trained on biomedical abstracts) for medical question
    answering
  operator_class: prior_heuristic
  failure_class: expressiveness_bottleneck
  why_it_failed: PubMedGPT's small 2.7B parameter scale and narrow biomedical-abstract
    training corpus limited its expressiveness, achieving only 50.3% on MedQA (4-option)—far
    below what clinical deployment requires—and lacking the interactive long-form
    generation capability that real clinical workflows demand.
  span: s:019
- approach: Galactica for medical multiple-choice QA
  operator_class: prior_heuristic
  failure_class: expressiveness_bottleneck
  why_it_failed: Galactica reached only 52.9% on MedMCQA, demonstrating that a general-purpose
    large model without medical-domain alignment lacks the expressiveness needed for
    reliable clinical knowledge retrieval across diverse question formats.
  span: s:019
- approach: Automated NLG metrics (BLEU, classification accuracy) for evaluating long-form
    medical answers
  operator_class: prior_heuristic
  failure_class: missing_observable
  why_it_failed: Existing automated benchmarks could not assess factuality, reasoning
    quality, potential harm, or bias in free-text medical answers—dimensions essential
    for safety-critical deployment—leaving critical quality gaps invisible until human
    clinicians evaluated the outputs directly.
  span: s:008
- approach: Generic instruction tuning of Flan-PaLM without medical-domain prompt
    tuning for long-form consumer answers
  operator_class: prior_heuristic
  failure_class: expressiveness_bottleneck
  why_it_failed: Even though Flan-PaLM achieved strong multiple-choice scores (67.6%
    on MedQA), its long-form consumer answers revealed critical gaps—only 61.9% aligned
    with scientific consensus, 29.7% rated potentially harmful, and 47.6% omitted
    important information—showing that generic instruction tuning alone lacked the
    domain-specific expressiveness to produce safe, grounded medical text.
  span: s:037
operator_interface:
  requires:
  - A large pre-trained generative model with broad domain-agnostic instruction-following
    capability
  - A domain-specific evaluation framework spanning multiple quality axes (not a single
    scalar metric)
  - A benchmark suite aggregating diverse task formats (multiple-choice, long-form,
    consumer-facing)
  produces:
  - A domain-aligned generative model whose long-form outputs achieve near-expert
    consensus alignment and drastically reduced harmful-content rates
  - A calibrated uncertainty signal (via vote dispersion) enabling selective deferral
    of low-confidence predictions
  conflicts_with:
  - Domains where the training corpus encodes outdated or contested consensus that
    instruction tuning cannot update without retrieval augmentation
  - Tasks requiring strict factual grounding to live sources rather than parametric
    memory
operator_card:
  operator_class: problem_reduction_or_unified_interface
  abstract_form: 'A domain-specific instruction-tuning pass on a large general-purpose
    generative model, combined with a multi-axis evaluation framework and a self-consistency
    voting mechanism, reduces the open-ended domain-quality problem to a tractable
    alignment-and-measure pipeline that closes the gap between raw model output and
    expert-level output.

    '
  before_state: 'A large pre-trained generative model produces fluent but unaligned
    long-form outputs in a specialized domain; automated single-metric evaluation
    cannot detect factual errors, harmful content, or bias; the model''s multiple-choice
    competence does not transfer to free-text quality.

    '
  obstacle: 'The mapping from a general-purpose model''s latent knowledge to safe,
    complete, consensus-aligned domain answers is mediated by multiple independent
    failure axes (factual grounding, harm, bias, completeness, reasoning quality)
    that no single scalar metric can jointly optimize or measure, and generic instruction
    tuning alone does not activate domain-specific safety and completeness behaviors.

    '
  transformation: '(1) Apply a lightweight domain-specific instruction prompt tuning
    step to the large model, shifting its generation distribution toward domain-aligned
    values without retraining from scratch. (2) Aggregate N stochastic chain-of-thought
    decodes via majority vote (self-consistency) to marginalize over reasoning paths
    and extract a consensus answer. (3) Use vote dispersion as a calibrated uncertainty
    proxy for selective prediction (defer low-confidence cases). (4) Evaluate with
    a multi-axis human panel framework rather than a single automated metric, exposing
    per-axis quality gaps.

    '
  invariant_exploited: 'The model''s parametric knowledge already encodes the correct
    domain consensus at sufficient scale; the bottleneck is not knowledge absence
    but knowledge misalignment in the generation distribution—so a targeted distribution
    shift (instruction tuning) plus stochastic marginalization (self-consistency voting)
    can recover latent correctness without injecting new information.

    '
  cost_paid: 'N× inference cost for self-consistency (11 decodes per query); domain-specific
    instruction tuning data collection and compute; multi-axis human evaluation requires
    expert annotators (9 clinicians, 140 questions, bootstrap CIs); instruction tuning
    may degrade certain axes (e.g., inappropriate content rose from 16.1% to 18.7%).

    '
  preconditions:
  - A sufficiently large base model (scaling from 8B to 540B yields ~2× improvement)
    whose parametric memory already contains the target domain's consensus knowledge
  - A diverse benchmark suite spanning multiple task formats to avoid single-metric
    blind spots
  - Access to domain experts for multi-axis evaluation (automated metrics are insufficient
    for safety-critical axes)
  - A domain-specific instruction tuning dataset reflecting target-domain values and
    completeness norms
  failure_modes:
  - If the base model's training corpus encodes outdated consensus, instruction tuning
    propagates stale knowledge with no mechanism for temporal correction (requires
    retrieval augmentation)
  - Instruction tuning can over-correct on some axes while degrading others (e.g.,
    inappropriate/incorrect content increased post-tuning)
  - Self-consistency voting assumes a single correct answer exists; for genuinely
    ambiguous or open-ended queries, vote dispersion may not be a reliable uncertainty
    signal
  - Chain-of-thought prompting alone does not add domain knowledge—it primes existing
    reasoning pathways—so the operator fails when the base model lacks the requisite
    parametric knowledge entirely
  - Lay-user evaluation axes (relevance, helpfulness) may remain unsatisfied even
    when expert-aligned axes improve, indicating a residual audience-mismatch gap
sources:
- id: PMC-10396962
  title: Large language models encode clinical knowledge
  url: https://doi.org/10.1038/s41586-023-06291-2
solves:
- P-large-language-models-encode-clinical-knowledge
uses:
- instruction-prompt-tuning
- self-consistency-majority-vote
- selective-prediction-abstention
- multi-axis-human-evaluation
breaks_obstacle:
- long-form-answer-quality-gap
- evaluation-blindness-on-safety-axes
- single-task-model-limitation
depends_on:
- id: PMC-3150044
  span: s:024
- id: PMC-4820050
  span: s:024
- id: PMC-3084507
  span: s:024
- id: PMC-3544539
  span: s:016
- id: PMC-7745181
  span: s:016
- id: PMC-3645500
  span: s:024
combines_with: []
provenance:
  domain_engineer:
    role: eng-14
    exec_on: eng-03
    box: BoxA
    port: '19003'
    tok_s: 61.39
  clarity_editor:
    role: eng-08
    exec_on: eng-12
    box: BoxD
  operator_normalizer:
    role: eng-10
    exec_on: eng-09
    box: BoxC
  intake_triage:
    role: eng-11
    exec_on: eng-05
    box: BoxB
  faithfulness_auditor:
    role: eng-18
    exec_on: eng-00
    box: BoxA
    score: 5
  blind_critic:
    role: eng-16
    exec_on: eng-16
    box: BoxE
    score: 5
---

## 0. One-Sentence Insight & The Trick
- **One-Sentence Insight:** Instruction prompt tuning—a data- and parameter-efficient alignment technique applied to a large instruction-tuned LLM—dramatically closes the gap between a general-purpose LLM's long-form medical answers and those of human clinicians, raising scientific-consensus alignment from 61.9% to 92.6% and cutting potentially harmful answers from 29.7% to 5.9% [s:011].
- **The Trick:** Take Flan-PaLM (540B), apply a lightweight domain-specific instruction prompt tuning step to produce Med-PaLM, and evaluate with a multi-axis human framework (consensus, harm, bias, comprehension, reasoning) rather than relying solely on multiple-choice accuracy [s:016][s:014].
- **Counterfactual:** Without instruction prompt tuning, Flan-PaLM's long-form consumer answers remain far below clinician quality on safety-critical axes—only 61.9% aligned with scientific consensus and 29.7% potentially harmful—making it unsafe for real clinical use despite strong multiple-choice scores [s:011][s:037].

## 1. What Was the Problem?
Existing AI models for medicine were predominantly single-task systems (classification, regression, segmentation) lacking expressivity and interactive capabilities, creating a discordance between what models could do and what real-world clinical workflows demand [s:005]. Evaluations of LLMs for clinical knowledge relied on automated benchmarks (e.g., BLEU, classification accuracy) that could not assess factuality, reasoning quality, potential harm, or bias—dimensions essential for safety-critical deployment [s:008]. There was no broad medical question-answering benchmark spanning professional exams, research queries, and consumer health questions, nor any human evaluation framework capable of capturing the multi-dimensional quality of long-form medical answers [s:009][s:014]. LLMs could hallucinate convincing medical misinformation or incorporate biases exacerbating health disparities, making rigorous evaluation urgent [s:007].

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)
Prior models like PubMedGPT (2.7B, trained on biomedical abstracts) achieved only 50.3% on MedQA (4-option), and Galactica reached 52.9% on MedMCQA—both far below what clinical deployment requires [s:019][s:019]. Existing benchmarks were limited to classification accuracy or automated NLG metrics, unable to reveal whether a model's free-text answers were factually grounded, safe, or free of bias [s:008]. Even when a large LLM like Flan-PaLM achieved strong multiple-choice scores (67.6% on MedQA), its long-form consumer answers revealed critical gaps: only 61.9% aligned with scientific consensus, 29.7% rated potentially harmful, and 47.6% omitted important information [s:011][s:037][s:042]. Generic instruction tuning alone was insufficient to produce scientifically grounded, safe long-form medical answers [s:037].

## 3. What Solution Worked
The authors introduced three key contributions. First, **MultiMedQA**, a benchmark of seven medical QA datasets (MedQA, MedMCQA, PubMedQA, LiveQA, MedicationQA, MMLU clinical topics, and the new HealthSearchQA with 3,173 consumer questions) [s:009][s:013]. Second, a **multi-axis human evaluation framework** assessing factuality, comprehension, reasoning, harm, bias, completeness, and helpfulness [s:014]. Third, **instruction prompt tuning** applied to Flan-PaLM 540B to produce Med-PaLM, a domain-aligned model for medical long-form generation [s:016]. For multiple-choice tasks, Flan-PaLM used few-shot prompting with self-consistency (11 chain-of-thought decodes, marginalized to select the most consistent answer), achieving 67.6% on MedQA, 57.6% on MedMCQA, and 79.0% on PubMedQA [s:015][s:028]. For long-form generation, instruction prompt tuning aligned Med-PaLM to medical-domain values, substantially reducing harm and improving consensus alignment [s:011].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)
1. **Instruction tuning of the base LLM** (Flan-PaLM) over domain-agnostic tasks already boosted performance over baseline PaLM across all model sizes, with gains most pronounced on PubMedQA (8B Flan-PaLM outperformed 8B PaLM by over 30%) [s:023].
2. **Scaling** from 8B to 540B parameters yielded approximately 2× improvement; the 540B Flan-PaLM outperformed the 62B variant by more than 14% and the 8B variant by more than 24% on MedQA and MedMCQA [s:025].
3. **Self-consistency** with 11 chain-of-thought decodes improved MedQA accuracy by more than 7% over standard few-shot prompting, by marginalizing over multiple reasoning paths to select the most consistent answer [s:028].
4. **Selective prediction** using self-consistency as an uncertainty proxy: deferring 45% of MedQA questions raised accuracy to 82.5%, demonstrating that LLMs encode uncertainty about their medical knowledge [s:031].
5. **Instruction prompt tuning** (the key step for long-form quality) adapted Flan-PaLM to the medical domain, producing Med-PaLM. This raised scientific-consensus alignment from 61.9% to 92.6% (clinicians: 92.9%), reduced potentially harmful answers from 29.7% to 5.9% (clinicians: 5.7%), and cut omission of important information from 47.6% to 15.3% (clinicians: 11.1%) [s:011][s:037][s:042].
6. **Human evaluation** by a panel of nine clinicians (USA, UK, India) on 140 questions confirmed Med-PaLM's improvements across consensus, harm, bias, comprehension, retrieval, and reasoning axes, with non-parametric bootstrap (1,000 replicas, 95% percentile intervals) for statistical rigor [s:036][s:033].

## 5. Concrete Walkthrough / Core Equation
The self-consistency mechanism marginalizes over multiple chain-of-thought decodes to select the most frequent answer. Here is a toy instantiation: suppose we have 11 decodes for a MedQA question with options {A, B, C, D}, and the decodes vote as follows: A appears 6 times, B appears 3 times, C appears 1 time, D appears 1 time. Self-consistency selects A (the majority vote). We verify this selection logic with a deterministic numpy computation. [d:toy_check]

```python
# [d:toy_check]
import numpy as np

# Simulated self-consistency votes from 11 chain-of-thought decodes
# Options: A=0, B=1, C=2, D=3
votes = np.array([0, 0, 1, 0, 2, 0, 1, 0, 3, 0, 1])  # A:6, B:3, C:1, D:1

# Count occurrences per option
counts = np.bincount(votes, minlength=4)
assert counts[0] == 6, f"Expected 6 votes for A, got {counts[0]}"
assert counts[1] == 3, f"Expected 3 votes for B, got {counts[1]}"
assert counts[2] == 1, f"Expected 1 vote for C, got {counts[2]}"
assert counts[3] == 1, f"Expected 1 vote for D, got {counts[3]}"

# Self-consistency selects the argmax of vote counts
selected = np.argmax(counts)
assert selected == 0, f"Self-consistency should select A (index 0), got {selected}"

# Verify majority fraction: 6/11 ≈ 0.545
majority_fraction = counts[selected] / len(votes)
assert abs(majority_fraction - 6/11) < 1e-10, "Majority fraction mismatch"
```

## 6. Verification & Where It Breaks
**Verified strengths:** Flan-PaLM 540B achieved state-of-the-art on MedQA (67.6%), MedMCQA (57.6%), PubMedQA (79.0%), and MMLU clinical topics (83.8% professional medicine) [s:015][s:021]. Med-PaLM's instruction prompt tuning brought scientific-consensus alignment to 92.6%, nearly matching clinicians at 92.9% [s:037]. Selective prediction via self-consistency uncertainty showed that deferring 45% of questions raised MedQA accuracy to 82.5% [s:031].

**Where it breaks:** Instruction prompt tuning *degraded* performance on inappropriate/incorrect content—18.7% of Med-PaLM answers contained such content versus 16.1% for Flan-PaLM and only 1.4% for clinicians [s:041]. Lay users still rated Med-PaLM answers as inferior to clinician answers on relevance and helpfulness [s:035]. The authors explicitly note that many limitations must be overcome before clinical viability, particularly around safety, equity, and bias [s:012]. Models may reflect outdated scientific consensus from their training corpora, motivating future work in continual learning and retrieval from evolving sources [s:038]. Chain-of-thought prompting alone did not improve multiple-choice performance over standard few-shot prompting, suggesting COT primes reasoning rather than adding medical knowledge [s:026].
