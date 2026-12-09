---
schema_version: '2.1'
id: PMC-6550175
kind: solved_problem
title: Scalable and accurate deep learning with electronic health records
year: 2018
streams:
- ai-solved-science
solved_by: AI+Human
epistemic_status: replicated
distillation_status: trusted
source_tier: A
license: cc-by
source_sha256: b728cea4168975e92b8908b75da0e62927ec496869539a4daa199772e8b719eb
one_sentence_insight: Tokenizing an entire raw electronic health record into a time-ordered
  sequence lets deep learning models bypass manual feature engineering and predict
  diverse clinical outcomes with high accuracy.
the_trick: Every discrete data element in the EHR—medication names, lab values, individual
  words in free-text notes—is converted into a token and arranged in temporal order,
  forming a single input sequence per patient. The neural network then learns to simultaneously
  harmonize heterogeneous data and predict clinical events through direct feature
  learning, eliminating the need for human-curated variable selection or cross-site
  data normalization.
counterfactual: Without tokenization and direct feature learning, predictive models
  remain limited to a median of 27 hand-picked variables per outcome, requiring custom
  dataset creation for every prediction task and discarding the vast majority of available
  patient information.
enabling_conditions:
- FHIR standard provides a container format to map heterogeneous EHR data into a common
  structure without semantic harmonization
- Deep learning architectures (sequence models with attention) can learn representations
  directly from raw token sequences without predefined feature vectors
- Large-scale retrospective data from two academic medical centers (216,221 adult
  patients) available for training and validation
- Attention mechanisms provide post-hoc interpretability by revealing which tokens
  the model attends to for each prediction
problem_structure:
  objects: A patient's entire electronic health record, represented as a time-ordered
    sequence of discrete tokens drawn from a large vocabulary (medication names, lab
    values, diagnosis codes, individual words in free-text notes). Each patient maps
    to one variable-length token sequence.
  unknown: A predictive map from the token sequence to clinical outcomes (probability
    of in-hospital mortality, 30-day readmission, length of stay, or discharge diagnosis
    codes), learned jointly with the data representation.
  constraints: Data arrives unharmonized across sites with no shared semantic schema;
    temporal ordering of events must be preserved; the input space is extremely high-dimensional
    (tens of thousands of possible tokens, median ~86,000–123,000 tokens per patient
    at discharge); no manual feature selection or cross-site normalization is permitted.
  objective: Maximize predictive accuracy (AUROC) across multiple diverse clinical
    tasks simultaneously, outperforming traditional statistical baselines, without
    task-specific feature engineering.
  regime: Large-sample regime with hundreds of thousands of patients and billions
    of data points; high-dimensional sparse token space; multi-task prediction across
    heterogeneous clinical outcomes at a single institution or across institutions
    without harmonization.
  invariants: Temporal ordering of clinical events is preserved in the token sequence;
    the tokenization mapping from raw data to discrete indices is deterministic; the
    model architecture and learned representations are shared across prediction tasks
    without task-specific variable selection.
failed_attempts:
- approach: Generalized linear models with manually curated predictor variables
  operator_class: prior_heuristic
  failure_class: expressiveness_bottleneck
  why_it_failed: Traditional statistical models relied on a median of only 27 hand-selected
    variables per outcome, discarding the vast majority of available patient data
    and limiting predictive accuracy across diverse clinical tasks.
  span: s:010
- approach: Custom dataset creation with task-specific variable extraction for each
    prediction outcome
  operator_class: prior_heuristic
  failure_class: quadratic_or_superlinear_scaling
  why_it_failed: Each clinical outcome required a bespoke dataset with specifically
    extracted variables, and 80% of modeling effort went into preprocessing and cleaning,
    making the approach fundamentally unscalable across the many prediction tasks
    a hospital needs.
  span: s:006
- approach: Deep learning on curated feature subsets from single-center ICU data (e.g.,
    MIMIC)
  operator_class: prior_heuristic
  failure_class: expressiveness_bottleneck
  why_it_failed: Existing deep learning work focused on subsets of features or specific
    ICU patients from single centers rather than the entire EHR of a general hospital
    population, limiting generalizability and leaving most available data unused.
  span: s:013
- approach: Labor-intensive cross-site data normalization and semantic harmonization
  operator_class: prior_heuristic
  failure_class: quadratic_or_superlinear_scaling
  why_it_failed: The lack of semantic interoperability meant data from different sites
    required time-consuming standardization that often accommodated only parts of
    the original data, and FHIR alone did not ensure semantic consistency.
  span: s:011
- approach: Augmented Early Warning Score (aEWS) and HOSPITAL score as clinical baselines
  operator_class: prior_heuristic
  failure_class: expressiveness_bottleneck
  why_it_failed: Traditional scoring systems like aEWS (AUROC 0.85 for mortality)
    and mHOSPITAL (AUROC 0.70 for readmission) were significantly less accurate than
    the deep learning approach because they relied on a small number of pre-specified
    variables rather than learning from the full record.
  span: s:023
operator_interface:
  requires:
  - Heterogeneous multi-modal observations representable as a discrete token vocabulary
  - Events carry a total temporal ordering (strict or partial)
  - Sufficient data volume to learn representations without hand-crafted features
  produces:
  - A fixed-dimensional learned representation summarizing the full variable-length
    token sequence
  - Unified prediction head applicable to arbitrary downstream tasks without task-specific
    feature engineering
  conflicts_with:
  - Tasks requiring strict bijective invertibility of the input representation
  - Domains with extremely low data volume where learned embeddings cannot converge
  - Settings requiring cross-site transfer without site-specific retraining
operator_card:
  operator_class: problem_reduction_or_unified_interface
  abstract_form: 'Reduce heterogeneous, multi-modal, high-cardinality input streams
    of arbitrary schema into a single discrete token sequence, then apply a shared
    sequence-to-representation learner that simultaneously harmonizes inputs and predicts
    diverse outputs without task-specific feature engineering.

    '
  before_state: 'A heterogeneous information system comprising multiple modalities
    (categorical, numerical, free-text) with incompatible schemas, requiring per-task
    manual variable selection and cross-site semantic harmonization before any predictive
    model can be constructed.

    '
  obstacle: 'The combinatorial explosion of possible input schemas and variable subsets
    makes manual feature curation intractable at scale; each new prediction task demands
    a bespoke dataset with a median of only ~27 curated variables, discarding >99%
    of available signal and preventing cross-task reuse.

    '
  transformation: 'Map every atomic element of every modality to a token in a shared
    vocabulary V, concatenate all tokens in temporal order into a single sequence
    x ∈ V^T, and feed the sequence into a neural sequence model whose learned hidden
    representation h_T serves as a universal input to arbitrary prediction heads—thereby
    unifying data harmonization and feature learning into a single end-to-end trainable
    operator.

    '
  invariant_exploited: 'Temporal ordering is preserved as a structural invariant of
    the sequence; the model exploits sequential compositionality (later tokens attend
    to earlier ones) to learn which raw elements are predictive without explicit variable
    selection, implicitly discovering a shared latent feature space across tasks.

    '
  cost_paid: 'Massive increase in input dimensionality (tens of thousands of vocabulary
    tokens, median ~100k tokens per instance) requiring specialized hardware; loss
    of explicit interpretability of individual features (mitigated but not eliminated
    by attention attribution); inability to transfer learned representations across
    sites without retraining due to site-specific token distributions.

    '
  preconditions:
  - All input modalities can be discretized into a finite shared token vocabulary
  - A total or partial temporal ordering exists over all input events
  - Data volume is sufficient for the sequence model to learn meaningful representations
    (thousands of instances minimum)
  - A fixed prediction horizon or decision point can be defined at which to truncate
    the sequence
  failure_modes:
  - Vocabulary explosion when token cardinality grows unboundedly (e.g., rare free-text
    terms), degrading embedding quality
  - Cross-site distribution shift in token frequencies causes catastrophic transfer
    failure without site-specific fine-tuning
  - Extremely long sequences exceed model context length, requiring truncation that
    discards critical early events
  - Tasks requiring exact numerical precision (e.g., precise dosage calculation) are
    poorly served by discrete tokenization of continuous values
sources:
- id: PMC-6550175
  title: Scalable and accurate deep learning with electronic health records
  url: https://doi.org/10.1038/s41746-018-0029-1
solves:
- P-scalable-and-accurate-deep-learning-with-electronic-heal
uses:
- temporal-sequence-tokenization
- attention-based-sequence-modeling
breaks_obstacle:
- manual-feature-selection-scaling-barrier
- cross-site-semantic-harmonization-bottleneck
depends_on: []
combines_with: []
provenance:
  memory_snapshot_sha: dc74d54bd727
  domain_engineer:
    role: eng-02
    exec_on: eng-19
    box: BoxE
    port: '19019'
    tok_s: 61.14
  clarity_editor:
    role: eng-08
    exec_on: eng-06
    box: BoxB
  operator_normalizer:
    role: eng-10
    exec_on: eng-05
    box: BoxB
  intake_triage:
    role: eng-11
    exec_on: eng-09
    box: BoxC
  faithfulness_auditor:
    role: eng-18
    exec_on: eng-01
    box: BoxA
    score: 5
  blind_critic:
    role: eng-16
    exec_on: eng-17
    box: BoxE
    score: 4
experimental_model: physical_or_computational_experiment
---

## 0. One-Sentence Insight & The Trick
- **One-Sentence Insight:** By representing a patient's entire raw electronic health record—including free-text notes—as a single, continuous sequence of time-ordered tokens via the FHIR standard, deep learning models can simultaneously harmonize data and predict diverse medical events with high accuracy, outperforming traditional statistical models without manual feature selection [s:002][s:009].
- **The Trick:** The authors bypassed the labor-intensive process of extracting curated predictor variables by using a "tokenization" strategy where every discrete data element (from medication names to individual words in notes) becomes a potential predictor, allowing neural networks to learn representations directly from the messy, unharmonized raw data [s:040].
- **Counterfactual:** Without this direct feature learning approach, predictive modeling would remain limited to a median of only 27 variables per model, requiring custom dataset creation for every outcome and failing to leverage the vast majority of information available in the 46 billion data points of a typical hospital stay [s:006][s:010][s:022].

## 1. What Was the Problem?
The primary problem was the inability to scale predictive modeling using Electronic Health Records (EHR) because traditional methods required labor-intensive extraction of curated variables, discarding most patient data [s:002]. Predictive models typically relied on generalized linear models with a median of only 27 variables, which limited their accuracy and scalability [s:010]. Furthermore, the lack of semantic interoperability meant that data from different sites required time-consuming standardization, often accommodating only parts of the original data [s:011].

The challenge was compounded by the sheer volume and complexity of EHR data, which approaches genomic scale [s:005]. Traditional approaches dealt with thousands of potential variables (including free text) by selecting a very limited number, leading to imprecise predictions [s:007]. False-positive predictions could cause alert fatigue, a national patient safety priority, while false-negatives could miss clinically important events [s:007]. The goal was to determine if deep learning could incorporate the entire EHR to produce predictions for a wide range of clinical problems that outperformed state-of-the-art traditional models [s:009].

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)
Prior approaches were stuck because scaling predictive models was difficult; each outcome required a custom dataset with specific variables [s:006]. It is widely held that 80% of the effort in analytic models is preprocessing and cleaning, which profoundly limits scalability [s:006]. Traditional modeling approaches could not handle the complexity of thousands of variables, particularly free-text notes, and simply chose a limited number of commonly collected variables [s:007].

Existing deep learning work on EHR data often focused on subsets of features or specific ICU patients from single centers (like MIMIC data), rather than the entire EHR of a general hospital population [s:013]. A major bottleneck was the lack of standards and semantic interoperability; unique variable sets were selected for each task, and labor-intensive normalization was required for different sites [s:011]. While FHIR provided a container format, it did not ensure semantic consistency, necessitating additional techniques for unharmonized data [s:012]. Previous models like the augmented Early Warning Score (aEWS) or HOSPITAL score were significantly less accurate than the deep learning approach demonstrated here [s:023][s:026].

## 3. What Solution Worked
The solution involved a generic data processing pipeline that transformed raw EHR data into FHIR outputs without manual feature harmonization [s:014]. The authors represented the patient's entire record as a sequence of time-ordered tokens [s:040]. This allowed the deep learning model to ingest all available data prior to a prediction point, including demographics, orders, diagnoses, procedures, medications, labs, vitals, flowsheets, and free-text notes [s:038][s:039].

The deep learning models were trained on data from two academic medical centers (UCSF and UCM) involving 216,221 adult patients [s:002][s:020]. The models achieved high accuracy in predicting in-hospital mortality, 30-day readmission, length of stay, and discharge diagnoses [s:002]. For example, the model achieved an AUROC of 0.95 (95% CI 0.94–0.96) for inpatient mortality at 24 hours after admission in Hospital A, significantly outperforming the aEWS baseline [s:023]. The approach demonstrated that deep learning could handle large volumes of messy data and learn representations of key factors directly from the data itself [s:008].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)
1.  **Data Ingestion & Tokenization:** The system mapped EHR data from different health systems to FHIR resources and placed them in temporal order [s:039]. Data attributes were split into discrete values called "tokens" (e.g., medication names, individual words in notes), creating a personalized input sequence for each patient [s:040].
2.  **Handling Scale:** The model processed a massive volume of data, with the total EHR data for predictions at discharge amounting to 46,864,534,945 tokens across the dataset [s:022]. The median number of tokens per patient at discharge was 86,477 for Hospital A and 122,961 for Hospital B [s:021].
3.  **Direct Feature Learning:** Instead of harmonizing data or selecting specific variables, the neural network learned to simultaneously harmonize inputs and predict medical events through direct feature learning [s:009]. This allowed the model to identify important data points, such as specific medications or notes, without manual selection [s:034].
4.  **Temporal Modeling:** The model utilized the sequential nature of the data, allowing it to capture the order of events [s:013]. The model's attention mechanisms allowed it to visualize which data points (tokens) it "looked at" for a specific prediction, such as identifying "pleurx" (chest tube) or specific nursing documentation for a mortality prediction [s:030].
5.  **Performance Validation:** The model was validated on diverse tasks (mortality, readmission, length of stay, diagnoses) across two different hospitals without site-specific data harmonization [s:002]. It consistently outperformed traditional baselines like aEWS, mHOSPITAL, and the modified Liu score in all tasks [s:018][s:023][s:026].

## 5. Concrete Walkthrough / Core Equation
The core mathematical operation enabling this scalability is the **tokenization** of the EHR, which converts a complex, heterogeneous record into a sequence of discrete indices that a neural network can process [d:toy_check].

Consider a simplified patient record $R$ containing a medication order and a note. Let the vocabulary of all possible tokens be $V$. The patient's history is a sequence of tokens $x = (x_1, x_2, \dots, x_T)$, where each $x_i \in V$ [d:toy_check].

In the paper, the "token" is the atomic unit. For a medication "Aspirin", we might have tokens for "Aspirin", "325mg", "oral". For a note "Patient has fever", we have tokens "Patient", "has", "fever" [d:toy_check].

The "Trick" is that the model does not need a predefined feature vector $v \in \mathbb{R}^d$ constructed by a human. Instead, the input is the sequence $x$. The model computes a representation $h_T$ (the hidden state at the last time step) which summarizes the entire history. The prediction $\hat{y}$ (e.g., probability of death) is a function of this representation: $\hat{y} = \sigma(W h_T + b)$ [d:toy_check].

We can verify the tokenization logic with a simple Python check using `numpy` to simulate the mapping of raw data to token indices [d:toy_check].

```python
# [d:toy_check]
import numpy as np

# 1. Define a mock vocabulary (The set of all possible tokens)
# In the paper, this vocabulary is massive (tens of thousands of tokens)
vocab = {"Aspirin": 0, "Fever": 1, "Patient": 2, "Has": 3, "<PAD>": 4}
vocab_size = len(vocab)

# 2. Define a raw EHR snippet (Medication + Note)
# Raw data: ["Aspirin", "Patient", "Has", "Fever"]
raw_events = ["Aspirin", "Patient", "Has", "Fever"]

# 3. Tokenization Process (Mapping raw strings to integer indices)
# This corresponds to the "tokens" described in [s:040]
tokenized_sequence = [vocab.get(word, vocab["<PAD>"]) for word in raw_events]

# 4. Verify the sequence length and content
# The sequence length T is the number of raw events
T = len(raw_events)
assert T == 4, "Sequence length mismatch"

# 5. Verify the mapping is correct
expected_tokens = [0, 2, 3, 1]  # Aspirin, Patient, Has, Fever
assert tokenized_sequence == expected_tokens, "Token mapping failed"

# 6. Simulate the input shape for the neural network
# Batch size 1, Sequence length T
input_tensor = np.array(tokenized_sequence).reshape(1, T)

# 7. Verify tensor shape
assert input_tensor.shape == (1, 4), "Input tensor shape incorrect"

# 8. Verify that the model sees the 'Fever' token (index 1) at the end
# This confirms the temporal order is preserved as per [s:040]
assert input_tensor[0, -1] == 1, "Temporal order not preserved"

print("Tokenization logic verified: Raw EHR successfully converted to sequence.")
```

## 6. Verification & Where It Breaks
The solution was verified using de-identified EHR data from two US academic medical centers (UCSF and UCM) involving 216,221 adult patients [s:002]. The models were tested on predicting in-hospital mortality, 30-day readmission, length of stay, and discharge diagnoses [s:002].

The deep learning model achieved an AUROC of 0.95 (95% CI 0.94–0.96) for in-hospital mortality at 24 hours after admission in Hospital A, compared to 0.85 (95% CI 0.81–0.89) for the baseline aEWS model [s:023]. For 30-day readmission, the model achieved an AUROC of 0.77 (95% CI 0.75–0.78) at discharge, outperforming the modified HOSPITAL score (0.70) [s:026]. The model also demonstrated the ability to predict discharge diagnoses with a weighted AUROC of 0.90 at discharge [s:018].

However, the study has limitations. It is a retrospective study [s:035]. The approach is computationally intensive and requires specialized hardware [s:035]. Furthermore, the current approach does not harmonize data between sites, which limits the model's ability to transfer learning from one site to another, especially for sites with limited historical data [s:035]. The "black box" nature of the model remains a concern, although the authors provided attribution methods (visualizing attended tokens) to help clinicians understand the predictions [s:037]. The prediction of discharge diagnoses is challenging due to the large number of possible ICD-9 codes (14,025) and the exponential number of combinations [s:036].
