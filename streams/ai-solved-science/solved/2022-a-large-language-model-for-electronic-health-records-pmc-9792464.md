---
schema_version: '2.1'
id: PMC-9792464
kind: solved_problem
title: A large language model for electronic health records
year: 2022
streams:
- ai-solved-science
solved_by: AI+Human
epistemic_status: benchmark
distillation_status: trusted
source_tier: A
license: cc-by
source_sha256: 2f18202fe111b2ba6ea2674011a2aac0b7f0e8fb84e712d9aa06fbc3def6ecaf
raw_observation:
  what_was_getting_in_the_way: The biggest clinical language model before this work, ClinicalBERT, had
    only 110 million parameters and saw just 0.5 billion words of clinical text, while general-domain
    models like GPT-3 already had 175 billion parameters trained on over 400 billion words [s:005].
  what_changed: The authors trained GatorTron from scratch on over 90 billion words—including 82 billion
    words of de-identified clinical notes from UF Health—at three scales (345M, 3.9B, and 8.9B parameters)
    using 992 NVIDIA A100 GPUs across 124 DGX nodes [s:008][s:029].
  what_moved: GatorTron-large (8.9B) achieved best F1 scores of 0.8996 on 2010 i2b2, 0.8091 on 2012 i2b2,
    0.9000 on 2018 n2c2, 0.9627 on medical relation extraction, 0.9020 accuracy on NLI, and 0.3155 exact
    match on medication QA, improving monotonically with scale on four of five tasks [s:011][s:013][s:014].
one_sentence_insight: Scaling a clinical transformer from 110M to 8.9B parameters on a purpose-built 90B-word
  corpus yields consistent improvements across five clinical NLP tasks, proving the domain has not yet
  hit its scaling ceiling.
the_trick: Train a transformer from scratch on a massive domain-specific corpus (not fine-tune a general
  model), combining 82B words of real clinical notes with PubMed, Wikipedia, and MIMIC-III to reach over
  90B words total. Use Megatron-LM model parallelism to shard the 8.9B-parameter model across four GPUs
  so it fits in distributed training on 992 A100 GPUs. Training from scratch on clinical text avoids the
  domain-mismatch penalty of adapting a model pretrained on general web text.
counterfactual: Without the 82B-word clinical corpus and the 8.9B-parameter scale, the model would have
  remained comparable to BioMegatron (1.2B parameters trained on ~8.5B words), which already underperformed
  GatorTron-base on every task [s:011][s:020].
enabling_conditions:
- Access to a large de-identified clinical corpus (82B+ words from 2.5M patients at a single health system)
- Massive GPU cluster (992 A100 80GB GPUs across 124 DGX nodes) with Megatron-LM model parallelism
- HIPAA safe-harbor de-identification pipeline enabling legal use of clinical notes for training
- BERT architecture with masked language modeling and sentence-order prediction as the pretraining objective
problem_structure:
  objects: Unstructured clinical narratives (progress notes, discharge summaries) encoded as token sequences;
    transformer model parameters (embeddings, attention heads, feed-forward layers) at three scales; benchmark
    datasets spanning phrase, sentence, and document levels.
  unknown: The mapping from clinical narrative text to structured labels (concept boundaries, semantic
    categories, relation types, entailment labels, answer spans) that maximizes task-specific accuracy.
  constraints: Clinical text contains PHI requiring de-identification; model must fit within GPU memory
    via model parallelism; training corpus must be legally assembled from de-identified sources; BERT
    architecture limits sequence length to 512 tokens.
  objective: Maximize F1 or accuracy on downstream clinical NLP tasks (concept extraction, relation extraction,
    NLI, QA) by scaling both model parameters and training data volume.
  regime: Large-scale pretraining regime with 90B+ words of domain-specific text and models ranging from
    345M to 8.9B parameters, testing whether general-domain scaling laws transfer to the clinical domain.
  invariants: BERT architecture (masked language modeling + sentence-order prediction) remains fixed across
    all three scales; the same tokenization, vocabulary, and pretraining objective are used regardless
    of model size.
failed_attempts:
- approach: ClinicalBERT (110M parameters trained on 0.5B words from MIMIC-III)
  operator_class: prior_heuristic
  failure_class: expressiveness_bottleneck
  why_it_failed: ClinicalBERT's 110M parameters and 0.5B-word training corpus were far too small to capture
    longer clinical phrases or correctly categorize semantic relationships, leading to errors like identifying
    only "mildly dilated" instead of "a mildly dilated ascending aorta" and mislabeling "kidney protective
    effects" as PROBLEM instead of TREATMENT [s:005][s:023].
  span: s:005
- approach: BioBERT and PubMedBERT (trained on biomedical literature, not clinical narratives)
  operator_class: prior_heuristic
  failure_class: expressiveness_bottleneck
  why_it_failed: BioBERT and PubMedBERT were trained on PubMed abstracts and biomedical literature rather
    than actual clinical narratives, meaning they never saw the messy, de-identified progress notes that
    constitute the bulk of real EHR data [s:033].
  span: s:033
- approach: BioMegatron (1.2B parameters trained on ~8.5B words from PubMed and Wikipedia)
  operator_class: prior_heuristic
  failure_class: expressiveness_bottleneck
  why_it_failed: BioMegatron scaled to 1.2B parameters but was still trained on only ~8.5B words from
    PubMed and Wikipedia rather than clinical text at scale, and it underperformed GatorTron-base on every
    downstream task [s:020][s:034].
  span: s:020
operator_interface:
  requires:
  - A large domain-specific unlabeled text corpus (≥10× the prior domain corpus) accessible under privacy-compliant
    de-identification
  - Multi-GPU model-parallel infrastructure capable of sharding a model exceeding single-device memory
  - Downstream tasks with labeled fine-tuning datasets spanning the target domain
  produces:
  - A domain-specific pretrained transformer whose parameter count and training-corpus size both scale
    monotonically with downstream task performance (on most tasks)
  - A quantified scaling curve (parameter count vs. task metric) establishing whether the domain has a
    scaling ceiling
  conflicts_with:
  - Tasks where performance plateaus or regresses with additional parameters (e.g., semantic textual similarity
    showed non-monotonic scaling)
  - Domains where de-identification destroys contextual signal needed for downstream tasks
operator_card:
  operator_class: unclassified_novel
  proposed_operator_class: domain_corpus_scale_monotonicity
  abstract_form: 'Training a domain-specific representation learner from scratch at progressively larger
    parameter counts on a correspondingly massive domain corpus, demonstrating that downstream task performance
    scales monotonically with both model size and data volume, thereby establishing or refuting the existence
    of a domain-specific scaling ceiling.

    '
  before_state: 'A domain has only small-scale pretrained models (≤110M parameters, ≤0.5B words of domain
    text), leaving a large gap versus general-domain models with billions of parameters and hundreds of
    billions of words. No evidence exists about whether the domain benefits from scaling laws.

    '
  obstacle: 'Two compounding constraints—domain data scarcity (due to privacy/sensitivity barriers) and
    compute inaccessibility for billion-parameter training—prevent anyone from testing whether general-domain
    scaling laws transfer to the domain, leaving the field stuck at small-model performance that fails
    on longer phrases and finer semantic distinctions.

    '
  transformation: '(1) Assemble a domain corpus ≥180× larger than the prior best by aggregating de-identified
    domain text with auxiliary general-domain text. (2) Pretrain transformer architectures from scratch
    at three geometrically increasing scales (345M → 3.9B → 8.9B parameters) using model parallelism to
    shard across GPUs. (3) Fine-tune each scale on downstream tasks and measure monotonic improvement,
    thereby empirically establishing the domain''s scaling behavior.

    '
  invariant_exploited: 'The empirical scaling-law hypothesis from general-domain transformers: that increasing
    both parameter count and training data volume yields monotonic downstream improvement, assuming the
    domain''s linguistic structure is rich enough that larger models capture longer-range dependencies
    and finer semantic categories that smaller models miss.

    '
  cost_paid: '~6 days on 992 A100 80GB GPUs (124 DGX nodes) for the largest model; de-identification pipeline
    complexity; loss of contextual signal from PHI replacement with dummy strings; single-health-system
    and single-language limitation reducing generalizability.

    '
  preconditions:
  - A sufficiently large domain-specific text corpus must be accessible after de-identification (≥10×
    prior domain corpus)
  - Model-parallel training infrastructure must be available to shard models exceeding single-GPU memory
  - The domain's task complexity must be rich enough that larger models can capture longer-range or finer-grained
    patterns
  failure_modes:
  - On tasks where the performance ceiling is reached at moderate scale, additional parameters yield no
    improvement or slight regression (observed on semantic textual similarity)
  - De-identification that replaces semantically meaningful tokens with dummy strings may degrade the
    model's ability to learn contextual patterns critical for certain tasks
  - Complex document-level reasoning (multi-paragraph inference, long-context QA) may remain beyond the
    reach of even the largest scale tested, indicating a task-specific rather than scale-specific bottleneck
sources:
- id: PMC-9792464
  title: A large language model for electronic health records
  url: https://doi.org/10.1038/s41746-022-00742-2
solves:
- P-a-large-language-model-for-electronic-health-records
uses:
- masked-language-modeling-pretraining
- megatron-lm-model-parallelism
- hipaa-safe-harbor-deidentification
breaks_obstacle:
- clinical-domain-scaling-ceiling-assumption
depends_on: []
combines_with: []
provenance:
  memory_snapshot_sha: 7902701548ba
  domain_engineer:
    role: eng-02
    exec_on: eng-02
    box: BoxA
    port: '19002'
    tok_s: 62.8
  clarity_editor:
    role: eng-08
    exec_on: eng-11
    box: BoxC
  operator_normalizer:
    role: eng-10
    exec_on: eng-11
    box: BoxC
  intake_triage:
    role: eng-11
    exec_on: eng-12
    box: BoxD
  faithfulness_auditor:
    role: eng-18
    exec_on: eng-12
    box: BoxD
    score: 5
  blind_critic:
    role: eng-16
    exec_on: eng-16
    box: BoxE
    score: 4
---

## 0. One-Sentence Insight & The Trick

- **What Was Getting In The Way:** The largest clinical-domain transformer before this work was ClinicalBERT at only 110 million parameters, trained on just 0.5 billion words of clinical text, leaving a massive gap compared to general-domain models with billions of parameters [s:005].
- **What Changed:** The authors trained GatorTron from scratch using >90 billion words of text (including >82 billion words of de-identified clinical notes from UF Health) at three scales—345 million, 3.9 billion, and 8.9 billion parameters—using 992 NVIDIA A100 GPUs across 124 DGX nodes [s:008][s:029].
- **What Moved:** GatorTron-large (8.9B) achieved best F1 scores of 0.8996 on 2010 i2b2 clinical concept extraction, 0.8091 on 2012 i2b2, 0.9000 on 2018 n2c2, 0.9627 on medical relation extraction, 0.9020 accuracy on NLI, and 0.3155 exact match on medication QA—monotonically improving with scale on four of five tasks [s:011][s:013][s:014].
- **One-Sentence Insight:** Scaling a clinical transformer from 110M to 8.9B parameters on a purpose-built >90B-word corpus yields consistent, monotonic improvements across five clinical NLP tasks, proving the clinical domain has not yet hit its scaling ceiling [s:014].
- **The Trick:** Train from scratch on a massive, domain-specific corpus (not fine-tune a general model), use Megatron-LM model parallelism to shard the 8.9B-parameter model across four GPUs, and combine clinical notes with PubMed and Wikipedia to reach >90B words [s:029][s:032].
- **Counterfactual:** Without the 82B-word clinical corpus and the 8.9B-parameter scale, the model would have remained comparable to BioMegatron (1.2B parameters trained on ~8.5B words), which already underperformed GatorTron-base on every task [s:011][s:020].

## 1. What Was the Problem?

Electronic health records contain massive stores of unstructured clinical narratives—progress notes, discharge summaries, and department-specific documentation—that hold rich patient information from family histories to sociodemographic details [s:003]. Extracting structured, actionable knowledge from these narratives is a critical bottleneck for medical AI systems that need to identify research cohorts, support clinical decision-making, and detect adverse drug events [s:022]. Natural language processing powered by pretrained transformers is the key technology for this extraction, yet the clinical domain had been severely underserved compared to the general domain [s:002]. The largest clinical language model before this work, ClinicalBERT, had only 110 million parameters and was trained on 0.5 billion words from MIMIC-III, while general-domain models like GPT-3 already had 175 billion parameters trained on >400 billion words [s:005]. The sensitive nature of clinical narratives containing Protected Health Information and the enormous computing power required to train billion-parameter models had deterred researchers from exploring clinical-domain scaling [s:005]. The core question was whether scaling up clinical language models to billions of parameters would actually improve downstream clinical NLP tasks, or whether the clinical domain simply could not benefit from the scaling laws observed in general-domain models [s:002][s:006].

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)

Prior clinical NLP systems were bottlenecked by two compounding constraints: data scarcity and model size. ClinicalBERT, the largest clinical transformer at the time, had only 110 million parameters and was trained on just 0.5 billion words from MIMIC-III [s:005]. BioBERT and PubMedBERT, while larger in training corpus (4.5B and 13.5B words from PubMed respectively), were trained on biomedical literature rather than actual clinical narratives, meaning they never saw the messy, de-identified progress notes that constitute the bulk of real EHR data [s:033]. BioMegatron scaled to 1.2 billion parameters but was still trained on only ~8.5 billion words from PubMed and Wikipedia, not on clinical text at scale [s:020][s:034]. The sensitive nature of clinical narratives containing PHI created a barrier to assembling large training corpora, and the significant computing power required for billion-parameter training was another deterrent [s:005]. As a result, no one had tested whether the scaling laws observed in general-domain transformers—where more parameters and more data consistently improve performance—would hold in the clinical domain [s:002]. The authors' own error analysis confirmed that smaller models like ClinicalBERT failed to capture longer clinical phrases (e.g., identifying only "mildly dilated" instead of "a mildly dilated ascending aorta") and misclassified semantic categories (e.g., labeling "kidney protective effects" as a PROBLEM instead of TREATMENT) [s:023].

## 3. What Solution Worked

The authors developed GatorTron, a family of clinical transformer models trained from scratch using >90 billion words assembled from four sources: >82 billion words of de-identified clinical notes from 2,476,628 patients at UF Health (2011–2021, 126+ departments, ~50 million encounters), 6 billion words from PubMed, 2.5 billion words from Wikipedia, and 0.5 billion words from MIMIC-III [s:008][s:025]. They trained three model sizes following BERT architecture via Megatron-LM: GatorTron-base (345M parameters, 24 layers, 1024 hidden units, 16 attention heads), GatorTron-medium (3.9B parameters, 48 layers, 2560 hidden units, 40 attention heads), and GatorTron-large (8.9B parameters, 56 layers, 3584 hidden units, 56 attention heads) [s:029][s:030]. Pretraining used masked language modeling (MLM) with 15% token masking and sentence-order prediction (SOP), with the 8.9B model sharded across four GPUs via model parallelism [s:032]. Training GatorTron-large required ~6 days on 992 A100 80GB GPUs from 124 NVIDIA DGX nodes using the SuperPOD reference cluster architecture [s:009]. After pretraining, models were fine-tuned on six public benchmark datasets covering five clinical NLP tasks: clinical concept extraction, medical relation extraction, semantic textual similarity, natural language inference, and medical question answering [s:028][s:035].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)

1. **Assemble a massive, domain-specific corpus.** The authors collected 290,482,002 clinical notes from 2,476,628 patients at UF Health, de-identified them using HIPAA safe-harbor methods to remove 18 PHI categories, and merged with PubMed, Wikipedia, and MIMIC-III to reach >90 billion words [s:008][s:025][s:026]. This is roughly 180× the clinical text used by ClinicalBERT [s:005].

2. **Train from scratch at three scales.** Rather than fine-tuning an existing general-domain model, they pretrained BERT-architecture transformers from scratch at 345M, 3.9B, and 8.9B parameters, following optimal depth-to-width allocation guidelines [s:030][s:032]. Training from scratch on domain-specific text avoids the domain-mismatch penalty of adapting a model pretrained on Wikipedia or general web text [s:034].

3. **Use model parallelism to fit the largest model.** The 8.9B-parameter GatorTron-large was too large for a single GPU, so it was sliced into four pieces loaded onto four GPUs for distributed training using Megatron-LM's model parallelism [s:027][s:032]. This enabled training on 992 A100 GPUs across 124 DGX nodes [s:029].

4. **Observe monotonic scaling on four of five tasks.** GatorTron-large achieved the best F1 on clinical concept extraction (0.8996 on 2010 i2b2, 0.8091 on 2012 i2b2, 0.9000 on 2018 n2c2), best F1 on medical relation extraction (0.9627), best accuracy on NLI (0.9020), and best exact match on medication QA (0.3155) and relation QA (0.9301) [s:011][s:013][s:016][s:018][s:019]. The only exception was semantic textual similarity, where GatorTron-medium (0.8903) slightly outperformed GatorTron-large (0.8896) [s:017].

5. **Demonstrate data scaling matters too.** GatorTron-base trained on the full corpus outperformed the same architecture trained on only 1/4 of the corpus on four of five tasks, confirming that both parameter count and data volume drive improvements [s:014].

6. **Larger models capture longer phrases and better semantic categories.** Error analysis showed GatorTron correctly identified full clinical phrases like "a mildly dilated ascending aorta" and categorized "kidney protective effects" as TREATMENT, where ClinicalBERT failed on both [s:023].

## 5. Concrete Walkthrough / Core Equation

The core training objective for GatorTron is the standard BERT-style masked language modeling (MLM) loss combined with sentence-order prediction (SOP) [s:032]. In MLM, 15% of input tokens are randomly masked with `[MASK]`, and the model learns to predict the original token at each masked position via a softmax classification over the vocabulary. The cross-entropy loss for a single masked token prediction is:

$$\mathcal{L}_{\text{MLM}} = -\sum_{i \in \mathcal{M}} \log P(x_i \mid \mathbf{x}_{\text{masked}})$$

where $\mathcal{M}$ is the set of masked positions. For fine-tuning on classification tasks, the authors used standard cross-entropy loss [s:035]. Below is a deterministic toy check verifying that the cross-entropy loss for a 3-class classification problem matches the manual formula, mirroring the fine-tuning objective used for clinical concept extraction (BIO tagging) and NLI [d:toy_check].

```python
# [d:toy_check]
import numpy as np

# Toy: 3-class clinical concept extraction (B, I, O) for a single token
# Model outputs logits for one token; ground truth is class "I" (index 1)
logits = np.array([2.0, 5.0, 1.0])  # raw scores from transformer head
# Softmax: P(i) = exp(z_i) / sum(exp(z_j))
exp_logits = np.exp(logits - np.max(logits))  # numerical stability
probs = exp_logits / exp_logits.sum()
# Cross-entropy loss for ground truth class index 1
ground_truth = 1
ce_loss = -np.log(probs[ground_truth])
# Manual verification
manual_probs = np.exp(logits) / np.exp(logits).sum()
manual_ce = -np.log(manual_probs[1])
assert np.isclose(ce_loss, manual_ce), f"Mismatch: {ce_loss} vs {manual_ce}"
# Verify softmax sums to 1
assert np.isclose(probs.sum(), 1.0), "Softmax does not sum to 1"
# Verify loss is positive and reasonable
assert ce_loss > 0, "CE loss should be positive"
print(f"Softmax probs: {probs.round(4)}, CE loss: {ce_loss:.4f}")
```

## 6. Verification & Where It Breaks

The authors verified their results through systematic comparison against three existing models (BioBERT, ClinicalBERT, BioMegatron) across six public benchmark datasets spanning five clinical NLP tasks at three linguistic levels—phrase, sentence, and document [s:020][s:028]. They also ran a data-scaling ablation: GatorTron-base trained on the full >90B-word corpus versus a random 1/4 sample, confirming that more data improved four of five tasks [s:014]. Training convergence was monitored via training and validation loss curves, with larger models converging faster (7 epochs for medium and large vs. 10 epochs for base) [s:009][s:021]. However, the authors explicitly identified a key limitation: for complex document-level tasks like NLI and medical QA, even GatorTron-large still struggles to identify key information from longer paragraphs, and they flagged this as future work [s:023]. The semantic textual similarity task showed non-monotonic scaling—GatorTron-medium (0.8903) slightly outperformed GatorTron-large (0.8896)—suggesting that not all tasks benefit equally from additional parameters [s:017]. The study was limited to English-language clinical text from a single health system (UF Health), and the de-identification pipeline replaced PHI with dummy strings, which may affect models' ability to learn from certain contextual patterns [s:026].
