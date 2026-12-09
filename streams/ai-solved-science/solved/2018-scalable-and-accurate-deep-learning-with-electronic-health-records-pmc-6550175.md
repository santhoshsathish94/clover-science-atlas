---
schema_version: '2.1'
id: PMC-6550175
kind: solved_problem
title: Scalable and accurate deep learning with electronic health records
year: 2018
streams:
- ai-solved-science
solved_by: AI+Human
epistemic_status: benchmark
distillation_status: trusted
source_tier: A
license: cc-by
source_sha256: b728cea4168975e92b8908b75da0e62927ec496869539a4daa199772e8b719eb
one_sentence_insight: Feeding an entire raw electronic health record as a single temporal token sequence
  into a deep network lets the model learn its own features and predict diverse clinical outcomes without
  manual variable selection.
the_trick: Instead of extracting a curated subset of predictor variables from normalized EHR data, every
  discrete data element—including free-text notes—is mapped to FHIR resources, split into tokens, and
  arranged in strict temporal order to form one long input sequence. A deep learning model then learns
  feature representations and cross-feature interactions directly from this sequence, eliminating the
  need for hand-selected variables or cross-site data harmonization.
counterfactual: Without the unified token-sequence representation, each new prediction task requires building
  a custom dataset with hand-picked variables, consuming roughly 80% of analytic effort in preprocessing
  and preventing scalability across outcomes or health systems. Traditional approaches that select only
  a limited number of variables produce imprecise predictions where false positives overwhelm clinicians
  and false negatives miss critical events.
enabling_conditions:
- FHIR standard provides a consistent structural format for representing heterogeneous clinical data resources
  without requiring semantic harmonization across sites.
- Deep learning architectures with attention mechanisms can process extremely long token sequences (median
  ~86,000–123,000 tokens per patient) and learn which tokens are informative for each prediction task.
- Large-scale retrospective data from two academic medical centers (216,221 hospitalizations, ~47 billion
  tokens) provides sufficient training volume for the model to learn robust feature representations.
- Temporal ordering of all data elements preserves causal and clinical sequencing information that static
  feature extraction would discard.
problem_structure:
  objects: Patient electronic health records represented as temporal sequences of discrete tokens derived
    from FHIR-mapped resources, including structured data, semi-structured data, and free-text clinical
    notes, with tens of thousands of potential predictors per patient.
  unknown: A mapping from a patient's temporal token sequence to predicted probabilities for diverse clinical
    outcomes (inpatient mortality, 30-day readmission, length of stay ≥7 days, discharge diagnoses) at
    multiple prediction time points.
  constraints: Data arrives from heterogeneous health systems with no semantic interoperability; the number
    of possible predictor variables is in the thousands; free-text notes are unstructured; numeric values
    vary in scale and units across sites; no manual feature harmonization is permitted; the model must
    operate on a single architecture across all prediction tasks.
  objective: Maximize discrimination (AUROC) for each clinical outcome prediction task while maintaining
    a single model architecture and data pipeline, and reach target accuracy levels earlier (24–48 hours
    sooner) than traditional scoring baselines.
  regime: Large-sample retrospective regime with over 200,000 hospitalizations and tens of billions of
    tokens, operating at the scale where deep learning feature learning becomes viable but traditional
    variable-selection pipelines become intractable.
  invariants: Temporal ordering of clinical events is preserved; the same token-sequence representation
    and model architecture apply across all prediction tasks; FHIR structural mapping is consistent even
    when semantic harmonization is absent; the set of available tokens per patient is determined by the
    raw EHR content without manual curation.
failed_attempts:
- approach: Traditional generalized linear models with hand-selected variables (median 27 variables)
  operator_class: prior_heuristic
  failure_class: expressiveness_bottleneck
  why_it_failed: A systematic review found that predictive models built with EHR data use a median of
    only 27 variables and rely on traditional generalized linear models, which discards the vast majority
    of available information and produces imprecise predictions where false positives cause alert fatigue
    and false negatives miss clinically important events.
  span: s:010
- approach: Standardization via traditional relational databases like the OMOP standard
  operator_class: prior_heuristic
  failure_class: expressiveness_bottleneck
  why_it_failed: Significant prior research focused on time-consuming standardization of data in traditional
    relational databases, but such standards accommodate only a part of the original data, leaving free-text
    notes and semi-structured information unusable for modeling.
  span: s:011
- approach: Prior deep learning on EHR data using a subset of features from single-center ICU datasets
    (MIMIC)
  operator_class: prior_heuristic
  failure_class: expressiveness_bottleneck
  why_it_failed: Prior deep learning work on EHR data focused on a subset of features rather than all
    available data, and many studies concentrated on ICU patients from a single center using MIMIC data,
    even though non-ICU admissions outnumber ICU admissions by about sixfold in the US, limiting both
    feature coverage and generalizability.
  span: s:013
- approach: FHIR format alone for cross-site data representation
  operator_class: prior_heuristic
  failure_class: non_identifiability_or_confounding
  why_it_failed: The FHIR format was developed to represent clinical data consistently, but it does not
    ensure semantic consistency across health systems, meaning that identical clinical concepts may be
    encoded differently at different sites, requiring additional techniques to deal with unharmonized
    data.
  span: s:012
- approach: Manual variable selection and custom dataset construction per prediction task
  operator_class: prior_heuristic
  failure_class: quadratic_or_superlinear_scaling
  why_it_failed: Each outcome to be predicted requires creating a custom dataset with specific variables,
    and approximately 80% of the effort goes into preprocessing, merging, customizing, and cleaning datasets
    rather than analyzing them, making the approach unscalable across outcomes or sites.
  span: s:006
operator_interface:
  requires:
  - A temporally ordered event stream where each event carries typed attributes (structured, semi-structured,
    or free-text)
  - A tokenization scheme that maps heterogeneous attribute types into a single discrete vocabulary without
    cross-site value harmonization
  - Sufficient sequence length to capture the full history up to the prediction point (tens of thousands
    of tokens)
  - A deep sequence model with attention or equivalent mechanism capable of learning task-relevant feature
    subsets from the raw token stream
  produces:
  - A task-agnostic learned representation in which the same encoded sequence supports multiple downstream
    prediction heads without re-engineering the input pipeline
  - Attention-weight distributions identifying which tokens contributed to each prediction, enabling post-hoc
    explainability
  - '{''Cross-task scalability'': ''one input representation and one architecture serve N distinct prediction
    targets''}'
  conflicts_with:
  - Pipelines requiring strict cross-site value harmonization before modeling (the operator deliberately
    skips harmonization)
  - Tasks with extremely large discrete output spaces where combinatorial explosion of output codes overwhelms
    the decoder (e.g., 14k+ mutually exclusive labels with semantic near-duplicates)
  - Settings with very short training histories per sample where the token sequence is too sparse for
    the model to learn meaningful representations
operator_card:
  operator_class: problem_reduction_or_unified_interface
  abstract_form: 'A heterogeneous, multi-source input stream is mapped into a single flat token sequence
    via a universal intermediate format, and a shared sequence model learns task-specific feature representations
    end-to-end, reducing N distinct prediction problems to one input pipeline and one architecture with
    N output heads.

    '
  before_state: 'A heterogeneous information space where each prediction task requires a bespoke pipeline:
    manual variable selection from thousands of candidate predictors, cross-site semantic harmonization,
    and task-specific feature engineering. The predictor space is combinatorially large and semantically
    fragmented across sources.

    '
  obstacle: 'The combinatorial explosion of candidate predictors (tens of thousands per sample) combined
    with semantic heterogeneity across sources makes manual feature engineering the dominant cost (~80%
    of effort). Traditional approaches collapse this to a small curated subset (median ~27 variables),
    discarding most available signal and producing imprecise predictions with high false-positive and
    false-negative rates.

    '
  transformation: 'Map every attribute of every event in the input stream into discrete tokens ordered
    by time, using a universal intermediate representation that preserves source-specific semantics without
    harmonization. Feed the resulting token sequence into a deep sequence model that learns which tokens
    are predictive for each task, replacing manual variable selection with learned feature extraction.

    '
  invariant_exploited: 'Temporal ordering of events is preserved as a structural invariant; the attention
    mechanism exploits the assumption that task-relevant signal is localized to specific tokens within
    the sequence, allowing the model to discover a sparse, task-dependent subset of the full token vocabulary
    without explicit supervision on feature relevance.

    '
  cost_paid: 'Massive sequence lengths (tens of thousands of tokens per sample) impose high computational
    cost for training and inference. The absence of cross-site harmonization means the learned representation
    may not transfer to new sites without retraining on site-specific data. Output-space combinatorics
    (e.g., thousands of mutually exclusive labels) can degrade decoder accuracy.

    '
  preconditions:
  - Input data must be representable as a temporally ordered sequence of discrete tokens (structured,
    semi-structured, or free-text)
  - A universal intermediate format exists that can encode heterogeneous source attributes without lossy
    harmonization
  - Sufficient training data volume exists for the sequence model to learn meaningful token-level representations
    (hundreds of thousands of samples)
  - Downstream tasks share a common input representation (same patient/event stream) even if output targets
    differ
  failure_modes:
  - When the output label space is extremely large with semantic near-duplicates, decoder accuracy degrades
    due to combinatorial confusion among similar labels
  - When training data from a new site is too limited, the unharmonized token representation cannot generalize
    without site-specific retraining
  - When the relevant signal is distributed across very long temporal gaps exceeding the model's effective
    context window, attention cannot localize predictive tokens
  - When prospective deployment is required, retrospective validation alone cannot confirm that improved
    prediction accuracy translates to improved outcomes
sources:
- id: PMC-6550175
  title: Scalable and accurate deep learning with electronic health records
  url: https://doi.org/10.1038/s41746-018-0029-1
solves:
- P-scalable-and-accurate-deep-learning-with-electronic-heal
uses:
- temporal-token-sequence-representation
- attention-based-feature-selection
- direct-feature-learning-from-raw-input
breaks_obstacle:
- manual-variable-selection-bottleneck
- cross-site-semantic-harmonization-barrier
- limited-predictor-space-in-classical-models
depends_on: []
combines_with:
- PMC-2723002
provenance:
  domain_engineer:
    role: eng-02
    exec_on: eng-17
    box: BoxE
    port: '19017'
    tok_s: 56.78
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
    exec_on: eng-17
    box: BoxE
  faithfulness_auditor:
    role: eng-18
    exec_on: eng-13
    box: BoxD
    score: 5
  blind_critic:
    role: eng-16
    exec_on: eng-17
    box: BoxE
    score: 4
---

## 0. One-Sentence Insight & The Trick
- **One-Sentence Insight:** By representing an entire raw EHR—including free-text notes—as a single temporal sequence of FHIR-mapped tokens, a deep learning model can simultaneously learn which features matter and predict diverse clinical outcomes (mortality, readmission, length of stay, diagnoses) without any manual variable selection or cross-site data harmonization [s:009][s:040].
- **The Trick:** Instead of extracting a curated set of predictor variables from normalized EHR data (the traditional approach that discards most information), the authors feed every discrete data element ("token") in temporal order directly into a neural network, letting the model learn its own feature representations from tens of thousands of raw predictors per patient [s:002][s:040].
- **Counterfactual:** Without this unified token-sequence representation, each new prediction task would require building a custom dataset with hand-selected variables—a process that consumes roughly 80% of analytic effort in preprocessing and prevents scalability across outcomes or sites [s:006].

## 1. What Was the Problem?
Predictive modeling with EHR data is expected to drive personalized medicine and improve healthcare quality, but constructing such models is extremely labor-intensive [s:002]. Each outcome to be predicted requires creating a custom dataset with specific variables, and approximately 80% of the effort goes into preprocessing, merging, customizing, and cleaning datasets rather than analyzing them for insights [s:006]. The number of potential predictor variables in an EHR can easily number in the thousands, especially when free-text notes from doctors, nurses, and other providers are included [s:007]. Traditional modeling approaches handle this complexity by selecting only a very limited number of commonly collected variables, which produces imprecise predictions: false positives overwhelm clinicians with alert fatigue, while false negatives miss clinically important events [s:007]. Furthermore, a lack of standards and semantic interoperability across health systems makes scaling predictive models across sites extremely difficult [s:011].

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)
A recent systematic review found that predictive models built with EHR data use a median of only 27 variables, rely on traditional generalized linear models, and are built using data at a single center [s:010]. In clinical practice, simpler models are most commonly deployed, such as CURB-65 (a 5-factor model) or single-parameter warning scores [s:010]. Significant prior research focused on time-consuming standardization of data in traditional relational databases like the OMOP standard, but such standards accommodate only a part of the original data [s:011]. Prior deep learning work on EHR data focused on a subset of features rather than all available data, and many studies concentrated on ICU patients from a single center using MIMIC data, even though non-ICU admissions outnumber ICU admissions by about sixfold in the US [s:013]. The FHIR format was developed to represent clinical data consistently, but it does not ensure semantic consistency, motivating the need for additional techniques to deal with unharmonized data [s:012].

## 3. What Solution Worked
The authors developed a generic data processing pipeline that takes raw EHR data as input and produces FHIR outputs without manual feature harmonization, making it relatively easy to deploy at a new hospital [s:014]. They represented the entire EHR in temporal order: data organized by patient and by time, where each event is derived from a FHIR resource and its attributes are split into discrete tokens [s:040]. For notes, text was split into a sequence of tokens (one per word); numeric values were normalized [s:040]. The entire time-ordered token sequence from the beginning of a patient's record until the point of prediction formed the model's input [s:040]. Deep learning models then learned to simultaneously harmonize inputs and predict medical events through direct feature learning, without explicit variable selection [s:009]. This was validated on 216,221 adult hospitalizations from two US academic medical centers, with data unrolled into 46,864,534,945 tokens [s:002].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)
1. **Raw EHR → FHIR mapping without harmonization:** Data from each health system was mapped to appropriate FHIR resources and placed in temporal order, without standardizing or harmonizing values across sites [s:039]. This preserved all information including free-text notes, structured data, and semi-structured data [s:038].
2. **Tokenization into a unified sequence:** Each FHIR resource attribute was split into discrete tokens; notes were tokenized word-by-word; numeric values were normalized [s:040]. The median number of tokens at discharge was 86,477 (Hospital A) and 122,961 (Hospital B) [s:021].
3. **Deep learning learns features directly:** Rather than specifying which predictor variables to consider, neural networks learned representations of key factors and interactions from the data itself [s:008]. The model had access to tens of thousands of predictors per patient, including free-text notes, and identified which data were important for each prediction [s:034].
4. **Single architecture for all tasks:** The same data structure and model architecture were used to predict inpatient mortality, 30-day readmission, length of stay ≥7 days, and discharge diagnoses—demonstrating scalability across divergent clinical domains [s:031][s:041].
5. **Superior accuracy over traditional baselines:** For inpatient mortality at 24h, AUROC was 0.95 (Hospital A) and 0.93 (Hospital B) vs. aEWS baseline of 0.85 and 0.86 [s:023]. For readmission at discharge, AUROC was 0.77/0.76 vs. modified HOSPITAL score of 0.70/0.68 [s:026]. For long length of stay at 24h, AUROC was 0.86/0.85 vs. modified Liu score of 0.76/0.74 [s:026].
6. **Explainability via attention:** The model's attention mechanisms highlighted which specific tokens (medications, nursing flowsheets, clinical notes) were attended to for each prediction, providing clinicians with credible evidence for each decision [s:030][s:037].

## 5. Concrete Walkthrough / Core Equation
Consider a simplified version of the AUROC computation used to evaluate the model's mortality predictions [d:toy_check]. AUROC equals the probability that a randomly chosen positive (deceased) patient receives a higher predicted risk score than a randomly chosen negative (survived) patient. We construct a small fixed example with 4 patients and verify the AUROC formula directly. [d:toy_check]

```python
# [d:toy_check]
import numpy as np

# Toy example: 4 patients, predicted mortality risk scores and true labels
# Labels: 1 = died, 0 = survived
scores = np.array([0.9, 0.7, 0.4, 0.2])
labels = np.array([1, 1, 0, 0])

# AUROC = P(score_positive > score_negative)
# Count concordant pairs (positive score > negative score)
positives = scores[labels == 1]  # [0.9, 0.7]
negatives = scores[labels == 0]  # [0.4, 0.2]

concordant = sum(1 for p in positives for n in negatives if p > n)
total_pairs = len(positives) * len(negatives)
auroc = concordant / total_pairs

# All 4 pairs are concordant: (0.9>0.4), (0.9>0.2), (0.7>0.4), (0.7>0.2)
assert concordant == 4, f"Expected 4 concordant pairs, got {concordant}"
assert auroc == 1.0, f"Expected AUROC=1.0, got {auroc}"

# Now a harder case: one negative scores higher than one positive
scores2 = np.array([0.9, 0.5, 0.6, 0.2])
labels2 = np.array([1, 1, 0, 0])
positives2 = scores2[labels2 == 1]  # [0.9, 0.5]
negatives2 = scores2[labels2 == 0]  # [0.6, 0.2]
concordant2 = sum(1 for p in positives2 for n in negatives2 if p > n)
# Concordant: (0.9>0.6), (0.9>0.2), (0.5>0.2) = 3 out of 4
assert concordant2 == 3, f"Expected 3 concordant pairs, got {concordant2}"
assert concordant2 / total_pairs == 0.75, "Expected AUROC=0.75"
```

The formula AUROC = concordant_pairs / total_pairs is the core evaluation metric used throughout the paper to compare the deep learning model against baselines like aEWS, modified HOSPITAL, and modified Liu scores [s:018][s:023].

## 6. Verification & Where It Breaks
The study was validated on 216,221 hospitalizations from two geographically distinct academic medical centers (UCSF and UCM), with the deep learning model consistently outperforming traditional baselines across all four prediction tasks at every time point [s:018][s:023][s:026]. The model achieved higher discrimination at every prediction time compared to baselines and reached similar accuracy levels 24–48 hours earlier than traditional models [s:025]. The false alert rate was roughly halved: at 24h, the work-up-to-detection ratio was 7.4 vs. 14.3 (Hospital A) and 8.0 vs. 15.4 (Hospital B) [s:025]. However, the study has important limitations: it is retrospective, prospective trials are needed to demonstrate that accurate predictions actually improve care, and the current approach does not harmonize data between sites, which limits model transfer to new sites or cohorts with limited historical training data [s:035]. The methods are computationally intensive and currently require specialized infrastructure [s:035]. Additionally, discharge diagnosis prediction remains challenging due to the exponential combinatorics of 14,025 possible ICD-9 codes and clinically similar but numerically distinct codes that introduce random error [s:036].
