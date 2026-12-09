---
schema_version: '2.1'
id: ARXIV-1803.09010
kind: solved_problem
title: Datasheets for datasets
year: 2021
streams:
- computer-science
solved_by: Human
epistemic_status: replicated
distillation_status: trusted
source_tier: A
license: OA-Verified
source_sha256: a8db7ff4f2a215e581673e4e2a9b1b0438b2b23f114166970dc45311182ac65e
one_sentence_insight: Every machine learning dataset should ship with a structured datasheet documenting
  its lifecycle, forcing creators to systematically reflect on provenance, composition, and potential
  harms.
the_trick: Map the entire dataset lifecycle onto seven structured question sections—motivation, composition,
  collection process, preprocessing, uses, distribution, and maintenance—so that dataset creators are
  forced to reflect systematically on every stage. The questions were refined over roughly two years through
  iterative feedback from academic researchers, product teams at two major technology companies, and legal
  experts, ensuring each question achieves its intended objective.
counterfactual: Without a standardized documentation framework, dataset consumers lack the information
  needed to select appropriate datasets, models are more likely to reproduce or amplify unwanted societal
  biases, and reproducibility of machine learning results suffers.
enabling_conditions:
- Existence of a mature documentation analogy from another engineering discipline (electronics datasheets)
  to provide a proven template structure
- Access to real-world datasets and industry product teams for iterative testing and refinement of the
  question set
- Willingness of dataset creators to invest overhead in manual reflection rather than automated generation
- Organizational infrastructure flexible enough to accommodate new documentation workflows and incentives
problem_structure:
  objects: Machine learning datasets as static artifacts, their metadata, provenance records, and lifecycle
    documentation fields spanning creation through maintenance.
  unknown: A standardized set of documentation questions and a structured format that captures all relevant
    dataset characteristics, risks, and usage constraints.
  constraints: Documentation must not be automated (automation defeats the reflective purpose); questions
    must vary by domain and organizational context; demographic labels needed for bias identification
    may be unavailable due to privacy constraints.
  objective: Maximize transparency and accountability by ensuring dataset creators systematically reflect
    on every lifecycle stage and dataset consumers receive reliable, structured information for informed
    selection.
  regime: The regime of modern large-scale machine learning where datasets are reused across contexts,
    models are deployed in high-stakes domains, and reproducibility crises demand better provenance tracking.
  invariants: Every dataset has a lifecycle (creation, distribution, maintenance); every dataset reflects
    some collection choices that introduce potential biases; documentation quality is independent of dataset
    size but dependent on creator reflection effort.
failed_attempts:
- approach: Data provenance research from the databases community
  operator_class: prior_heuristic
  failure_class: missing_observable
  why_it_failed: Data provenance had been studied extensively in the databases community but was rarely
    discussed in the machine learning community, and documenting the creation and use of datasets received
    even less attention, leaving ML practitioners without any applicable framework.
  span: s:002
- approach: World Economic Forum high-level recommendation to document dataset provenance
  operator_class: prior_heuristic
  failure_class: missing_observable
  why_it_failed: The World Economic Forum suggested that all entities should document the provenance,
    creation, and use of machine learning datasets, but no concrete mechanism or structured question set
    existed to operationalize that suggestion into practice.
  span: s:001
- approach: Informal or ad-hoc dataset documentation without standardized structure
  operator_class: prior_heuristic
  failure_class: non_identifiability_or_confounding
  why_it_failed: Without a structured process, dataset creators had no systematic prompts to reflect on
    their assumptions, potential risks, or implications of use, and dataset consumers had no reliable
    way to obtain the information needed to make informed decisions about dataset selection.
  span: s:005
operator_interface:
  requires:
  - A dataset with identifiable lifecycle stages (creation, collection, preprocessing, distribution, maintenance)
  - At least one human creator with domain knowledge willing to answer structured reflective questions
  - A consumer community that needs to make informed selection or audit decisions about the dataset
  produces:
  - A structured multi-section documentation artifact covering motivation, composition, collection, preprocessing,
    uses, distribution, and maintenance
  - A shared vocabulary between dataset creators and consumers for discussing dataset properties and risks
  conflicts_with:
  - Fully automated or dynamic datasets that change too frequently for static documentation to remain
    accurate
  - Settings where demographic or provenance labels are legally or ethically unavailable, leaving key
    datasheet fields unanswerable
operator_card:
  operator_class: unclassified_novel
  proposed_operator_class: structured_reflective_documentation_template
  abstract_form: 'Map a complex artifact''s entire lifecycle onto a fixed set of structured question sections,
    forcing the creator to systematically reflect on every stage and producing a standardized documentation
    interface for downstream consumers.

    '
  before_state: 'A complex artifact exists with rich, tacit, and undocumented provenance; consumers lack
    any standardized way to query its properties, risks, or suitability, and creators have no systematic
    prompts to surface latent assumptions or biases.

    '
  obstacle: 'The absence of a standardized documentation framework means creators are never prompted to
    reflect on their process, and consumers have no reliable interface for obtaining the information needed
    to make informed decisions—creating a dual cultural and structural gap.

    '
  transformation: 'Decompose the artifact lifecycle into a fixed taxonomy of sections (motivation, composition,
    collection, preprocessing, uses, distribution, maintenance), populate each section with open-ended
    reflective questions refined through iterative stakeholder feedback, and deliver the completed questionnaire
    as a standardized documentation artifact.

    '
  invariant_exploited: 'The lifecycle of any data-producing process admits a natural partition into a
    small number of sequential stages; by fixing the stage decomposition, the operator guarantees exhaustive
    coverage of the provenance chain without requiring domain-specific customization of the stage structure
    itself.

    '
  cost_paid: 'Manual overhead on dataset creators to answer all questions; organizational infrastructure
    and incentive changes needed to accommodate the documentation investment; questions must be adapted
    per domain; static documentation may become stale for frequently changing artifacts.

    '
  preconditions:
  - The artifact must have a discernible multi-stage lifecycle (not a single atomic event)
  - At least one creator with sufficient domain knowledge must be available to answer reflective questions
  - A consumer or audit community must exist that benefits from standardized documentation
  failure_modes:
  - Dynamic or continuously updated artifacts where static documentation becomes stale faster than it
    can be revised
  - Domains where critical metadata (e.g., demographic labels, provenance chains) are legally or ethically
    inaccessible, leaving key sections unanswerable
  - Creators who treat the questionnaire as a checkbox exercise rather than a reflective process, producing
    superficial documentation that does not surface latent biases or risks
sources:
- id: ARXIV-1803.09010
  title: Datasheets for datasets
  url: https://doi.org/10.1145/3458723
solves:
- P-datasheets-for-datasets
uses:
- structured_lifecycle_question_mapping
- iterative_stakeholder_feedback_refinement
- domain_analogy_template_transfer
breaks_obstacle:
- undocumented_data_provenance
- absent_standardized_consumption_interface
depends_on: []
combines_with:
- ARXIV-2010.05867
- PMC-6941312
provenance:
  domain_engineer:
    role: eng-01
    exec_on: eng-02
    box: BoxA
    port: '19002'
    tok_s: 58.07
  clarity_editor:
    role: eng-08
    exec_on: eng-13
    box: BoxD
  operator_normalizer:
    role: eng-10
    exec_on: eng-13
    box: BoxD
  intake_triage:
    role: eng-11
    exec_on: eng-02
    box: BoxA
  faithfulness_auditor:
    role: eng-18
    exec_on: eng-15
    box: BoxD
    score: 5
  blind_critic:
    role: eng-16
    exec_on: eng-13
    box: BoxD
    score: 4
---

## 0. One-Sentence Insight & The Trick
- **One-Sentence Insight:** Every machine learning dataset should ship with a structured datasheet—inspired by electronics component datasheets—that documents its motivation, composition, collection process, preprocessing, uses, distribution, and maintenance, thereby increasing transparency and accountability across the machine learning community [s:003].
- **The Trick:** Map the entire dataset lifecycle onto seven structured question sections (motivation, composition, collection process, preprocessing/cleaning/labeling, uses, distribution, maintenance) so that dataset creators are forced to reflect systematically on every stage, from initial purpose through ongoing maintenance [s:011].
- **Counterfactual:** Without such a standardized documentation process, dataset consumers lack the information needed to select appropriate datasets for their tasks, models are more likely to reproduce or amplify unwanted societal biases reflected in poorly documented training data, and reproducibility of machine learning results suffers [s:001][s:002].

## 1. What Was the Problem?
Data plays a critical role in machine learning: every model is trained and evaluated using data, often in the form of static datasets, and the characteristics of those datasets fundamentally influence model behavior [s:001]. When a model's deployment context does not match its training or evaluation datasets, or when datasets reflect unwanted societal biases, the consequences can be especially severe in high-stakes domains such as criminal justice, hiring, critical infrastructure, and finance [s:001]. Recent examples showed that machine learning models can reproduce or amplify unwanted societal biases reflected in training datasets [s:001]. Despite the importance of data to machine learning, there was currently no standardized process for documenting machine learning datasets [s:002]. Data provenance had been studied extensively in the databases community but was rarely discussed in the machine learning community, and documenting the creation and use of datasets had received even less attention [s:002].

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)
The bottleneck was not a lack of awareness about data quality but the absence of any standardized documentation framework [s:002]. Data provenance research existed in databases, yet it was rarely discussed in machine learning, and documentation of dataset creation and use received even less attention [s:002]. Without a structured process, dataset creators had no systematic prompts to reflect on their assumptions, potential risks, or implications of use, and dataset consumers had no reliable way to obtain the information needed to make informed decisions about dataset selection [s:005]. The World Economic Forum had suggested that all entities should document the provenance, creation, and use of machine learning datasets, but no concrete mechanism existed to operationalize that suggestion [s:001]. The gap was both cultural—creators were not prompted to think carefully—and structural—consumers had no standard format in which to receive documentation [s:002][s:003].

## 3. What Solution Worked
The authors proposed datasheets for datasets, drawing an analogy to the electronics industry where every component is accompanied by a datasheet describing its operating characteristics, test results, recommended usage, and other information [s:003]. The datasheet consists of a set of questions grouped into seven sections that roughly match the key stages of the dataset lifecycle: motivation, composition, collection process, preprocessing/cleaning/labeling, uses, distribution, and maintenance [s:011]. The questions are not prescriptive; they are expected to vary depending on domain, organizational infrastructure, and workflows [s:007]. The process of creating a datasheet is explicitly not intended to be automated, because automation would run counter to the objective of encouraging dataset creators to carefully reflect on the process of creating, distributing, and maintaining a dataset [s:008]. The questions were refined over roughly two years through multiple rounds of feedback from academic researchers, product teams at two major US-based technology companies, and legal experts [s:008][s:009][s:010].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)
1. **Initial question design:** The authors drew on their own experiences as researchers with diverse backgrounds to produce an initial set of questions designed to elicit information about dataset characteristics, unintentional misuse, unwanted societal biases, and other issues [s:009].
2. **Testing on real datasets:** They created example datasheets for two widely used datasets—Labeled Faces in the Wild and Pang and Lee's polarity dataset—discovering gaps, redundancies, and lack of clarity in the questions [s:009].
3. **Industry feedback loop:** The refined questions were distributed to product teams in two major US-based technology companies, who helped create datasheets and identified where questions did not achieve their intended objectives [s:009].
4. **Iterative refinement:** Based on feedback, questions were added, removed, reworded to discourage yes/no answers, reordered to match dataset lifecycle stages, a "Uses" section was added, and a "Legal and Ethical Considerations" section was deleted because product teams answered legal/ethical questions more readily when integrated into lifecycle sections [s:010].
5. **Structured lifecycle mapping:** The final question set covers motivation, composition, collection process, preprocessing/cleaning/labeling, uses, distribution, and maintenance—encouraging creators to reflect on and even alter their dataset creation process [s:011].
6. **Adoption and extension:** Academic researchers adopted the proposal, Microsoft, Google, and IBM piloted datasheets internally, Google published model cards and a data card for Open Images, IBM proposed factsheets, and the Data Nutrition Project incorporated questions into their Dataset Nutrition Label [s:036].

## 5. Concrete Walkthrough / Core Equation
Consider a toy dataset of movie reviews with 1,000 instances, where 600 are labeled "positive" and 400 are labeled "negative." A datasheet would systematically record the composition ratio, sampling strategy, and potential biases. We verify a simple composition-check identity: the fraction of positive instances must sum with the fraction of negative instances to exactly 1.0, confirming that the datasheet's composition section accounts for all instances [d:toy_check].

```python
# [d:toy_check]
import numpy as np

# Toy dataset composition: 1000 movie reviews
total_instances = 1000
positive_count = 600
negative_count = 400

# Datasheet composition check: all instances accounted for
assert positive_count + negative_count == total_instances, "Instance count mismatch"

# Fraction check: proportions must sum to 1.0
frac_positive = positive_count / total_instances
frac_negative = negative_count / total_instances
assert np.isclose(frac_positive + frac_negative, 1.0), "Fractions do not sum to 1"

# Verify exact fractions
assert frac_positive == 0.6, "Positive fraction should be 0.6"
assert frac_negative == 0.4, "Negative fraction should be 0.4"

# Datasheet field: is dataset self-contained?
is_self_contained = True
external_resources = []
assert len(external_resources) == 0, "Unexpected external dependencies"
```

## 6. Verification & Where It Breaks
Datasheets for datasets have gained traction: academic researchers have released datasets with accompanying datasheets, and Microsoft, Google, and IBM have piloted them internally [s:036]. However, implementation challenges remain. Chief among them is the need for dataset creators to modify the questions and workflow based on their existing organizational infrastructure and workflows [s:037]. The questions and workflow may also pose problems for dynamic datasets that change frequently; for infrequently changing datasets, the authors recommend accompanying updated versions with updated datasheets [s:037]. Datasheets do not provide a complete solution to mitigating unwanted societal biases or potential risks, because dataset creators cannot anticipate every possible use, and identifying unwanted biases often requires demographic labels that may not be available due to data protection and privacy constraints [s:038]. Creating datasheets necessarily imposes overhead on dataset creators, and organizational infrastructure, workflows, and incentives will need to be modified to accommodate this investment [s:040]. Despite these challenges, the authors argue that the benefits—including better communication between creators and consumers and a signal of prioritizing transparency and accountability—outweigh the costs [s:041].
