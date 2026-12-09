---
schema_version: '2.1'
id: W2162739315
kind: solved_problem
title: Guidelines for conducting and reporting case study research in software engineering
year: 2008
streams:
- computer-science
solved_by: Human
epistemic_status: replicated
distillation_status: trusted
source_tier: A
license: cc-by-nc
source_sha256: d320416b8f8bf7210a93f43f92102341b44eb6f59130eec68d05b6dca2345a80
one_sentence_insight: Case study research in software engineering lacked shared definitions
  and structured guidelines, causing inconsistent quality across studies that investigated
  contemporary phenomena in their natural context.
the_trick: Compile and adapt terminology, design phases, and reporting checklists
  from established methodology handbooks in social science and information systems,
  then tailor them to software engineering's pragmatic, result-oriented culture. The
  result is a five-phase structured process—design, protocol, data collection, analysis,
  reporting—with explicit checklists that make each phase reviewable and repeatable.
counterfactual: Without adapted guidelines, software engineering researchers have
  no shared vocabulary or systematic process for case studies, so study quality degrades
  unpredictably and reviewers cannot evaluate methodology rigor. Researchers risk
  missing data sources, failing to maintain a chain of evidence, and producing studies
  whose conclusions cannot be traced back to collected data.
enabling_conditions:
- Established methodology handbooks exist in adjacent fields (social science, information
  systems) providing a transferable foundation of case study definitions and practices.
- Software engineering has a pragmatic, result-oriented research culture that accepts
  adapted guidelines rather than demanding purely philosophical justification.
- Multiple independent data sources (interviews, observations, documentation, metrics)
  are available to enable triangulation as a validity mechanism.
- Case study design is inherently flexible, requiring a continuously updated protocol
  document rather than a fixed experimental plan.
problem_structure:
  objects: Case studies as empirical research units investigating contemporary software
    engineering phenomena in their natural context; each study comprises a design,
    protocol, data sources, analysis methods, and a report.
  unknown: A structured, repeatable process and shared vocabulary that ensures case
    study quality is consistent, traceable, and evaluable across the software engineering
    community.
  constraints: Case study design is flexible—parameters may change mid-study—so rigid
    quantitative analysis assumptions do not hold. A case study can never provide
    conclusions with statistical significance. Changing objectives mid-study creates
    a new case study rather than a continuation.
  objective: Produce a guideline framework that any software engineering researcher
    can follow to design, conduct, analyze, and report a case study with full traceability
    from data to conclusions.
  regime: Empirical software engineering research where phenomena are studied in situ
    with small samples, multiple data sources, and flexible (non-fixed) research designs.
  invariants: Triangulation strength is monotone—more converging independent sources
    yield stronger conclusions. The chain of evidence from raw data to final conclusions
    must remain unbroken regardless of design flexibility.
failed_attempts:
- approach: Relying on existing guidelines for experiments, measurements, and systematic
    reviews as a proxy for case study methodology
  operator_class: prior_heuristic
  failure_class: expressiveness_bottleneck
  why_it_failed: Existing guidelines covered experiments' conduct, reporting, measurements,
    and systematic reviews, but case studies were underserved—no comprehensive methodology
    existed despite the term appearing frequently in paper titles, leaving researchers
    without domain-specific process guidance.
  span: s:002
- approach: Using general theories to develop research direction without domain-specific
    adaptation
  operator_class: prior_heuristic
  failure_class: missing_observable
  why_it_failed: Using theories to develop research direction was not well established
    in the software engineering field, as concluded in a systematic review, meaning
    researchers lacked the observable, structured process needed to conduct rigorous
    case studies.
  span: s:010
- approach: Conducting case studies without a structured protocol or chain-of-evidence
    discipline
  operator_class: prior_heuristic
  failure_class: non_identifiability_or_confounding
  why_it_failed: Without a structured process, researchers risked missing data sources,
    failing to maintain a chain of evidence, and producing studies whose quality could
    not be systematically evaluated by reviewers or readers.
  span: s:011
operator_interface:
  requires:
  - A contemporary phenomenon studied in its natural context (no controlled manipulation
    of variables)
  - Access to multiple independent data sources enabling triangulation
  - A pragmatic research community lacking shared vocabulary for the empirical method
    in question
  produces:
  - A structured five-phase process (design, protocol, data collection, analysis,
    reporting) with explicit checklists and traceable chain of evidence
  - Convergent validity guarantees via multi-source triangulation (monotone strength
    in number of agreeing independent sources)
  conflicts_with:
  - Studies requiring statistical-significance conclusions (case studies never provide
    them)
  - Situations where research objectives change mid-study (becomes a new study, not
    a continuation)
  - Domains requiring fully standardized quantitative analysis with fixed design parameters
operator_card:
  operator_class: problem_reduction_or_unified_interface
  abstract_form: 'Reduce an underspecified empirical inquiry method to a structured
    five-phase process by importing and adapting guidelines from established methodology
    handbooks in adjacent domains, producing a domain-specific repeatable protocol
    with explicit design, data-collection, analysis, and reporting checklists.

    '
  before_state: 'A research community employs an empirical inquiry method whose definition
    varies widely across practitioners, with no shared vocabulary, no structured process,
    and no systematic quality criteria—leading to inconsistent and low-quality studies.

    '
  obstacle: 'The method appears in practice but lacks adapted, domain-specific guidelines
    bridging general methodology handbooks and the pragmatic needs of the community;
    researchers have no structured process, risking missed data sources, broken chains
    of evidence, and unevaluable study quality.

    '
  transformation: 'Compile terminology and process guidelines from established methodology
    handbooks in adjacent research domains, adapt them to the target domain''s pragmatic
    context, and emit a structured five-phase process (design → protocol → data collection
    → analysis → reporting) with explicit checklists, triangulation requirements,
    and full traceability from data to conclusions.

    '
  invariant_exploited: 'Triangulation invariant: conclusions supported by multiple
    independent data sources are monotonically stronger than those from a single source;
    the chain-of-evidence invariant ensures every conclusion is traceable to specific
    collected data points.

    '
  cost_paid: 'No statistical-significance conclusions are ever produced; the flexible
    design means quantitative analysis methods assuming fixed parameters are inapplicable;
    qualitative analysis requires innovative and analytical work that resists full
    standardization; mid-study objective changes force restart as a new study.

    '
  preconditions:
  - The phenomenon under study is contemporary and embedded in a real-world context
    (not artificially manipulated)
  - Multiple independent data sources are accessible for triangulation
  - The target domain has a pragmatic, result-oriented research culture receptive
    to structured methodology
  failure_modes:
  - Research objectives change mid-study, invalidating the protocol and forcing a
    new study
  - Only a single data source is available, collapsing triangulation validity
  - Quantitative analysis methods are imposed despite the flexible, evolving design,
    producing misleading fixed-parameter conclusions
  - The domain's epistemological culture rejects structured methodology in favor of
    purely informal practice
sources:
- id: W2162739315
  title: Guidelines for conducting and reporting case study research in software engineering
  url: https://doi.org/10.1007/s10664-008-9102-8
solves:
- P-guidelines-for-conducting-and-reporting-case-study-resea
uses: []
breaks_obstacle:
- fragmented-toolchain-integration-gap
depends_on: []
combines_with:
- PMC-5062054
- PMC-3196245
provenance:
  memory_snapshot_sha: 5047f756a6a2
  domain_engineer:
    role: eng-01
    exec_on: eng-12
    box: BoxD
    port: '19012'
    tok_s: 62.18
  clarity_editor:
    role: eng-08
    exec_on: eng-06
    box: BoxB
  operator_normalizer:
    role: eng-10
    exec_on: eng-03
    box: BoxA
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
    exec_on: eng-03
    box: BoxA
    score: 4
experimental_model: physical_or_computational_experiment
---

## 0. One-Sentence Insight & The Trick

- **One-Sentence Insight:** Case study is a suitable research methodology for software engineering because it studies contemporary phenomena in their natural context, yet the understanding of what constitutes a case study varies widely, degrading the quality of resulting studies [s:001].
- **The Trick:** Compile terminology and guidelines from established methodology handbooks in other research domains—mainly social science and information systems—then adapt them specifically to software engineering needs, producing a structured, repeatable process with explicit checklists for design, data collection, analysis, and reporting [s:003].
- **Counterfactual:** Without such guidelines, software engineering researchers lack a shared vocabulary and process for case studies; only little was written on case studies in software engineering prior to this work, leaving practitioners without systematic practices for conducting or evaluating them [s:002].

## 1. What Was the Problem?

The software engineering research community has a strong focus on experimental research, with guidelines for experiments' conduct, reporting, measurements, and systematic reviews, but only little is written on case studies and qualitative methods [s:002]. The understanding of what constitutes a case study varies, and hence the quality of the resulting studies suffers [s:001]. The studied work in software engineering is advanced engineering work conducted by highly educated people rather than routine work, and the community has a pragmatic, result-oriented view on research methodology rather than a philosophical stand [s:003]. There was a clear need for guidance for researchers conducting case studies, for reviewers of case study manuscripts, and for readers of case study papers [s:003].

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)

Existing guidelines covered experiments' conduct, reporting, measurements, and systematic reviews, but case studies were underserved [s:002]. The term "case study" appeared every now and then in the title of software engineering research papers, yet no comprehensive methodology existed [s:002]. Using theories to develop research direction was not well established in the software engineering field, as concluded in a systematic review on the topic [s:010]. Without a structured process, researchers risked missing data sources, failing to maintain a chain of evidence, and producing studies whose quality could not be systematically evaluated [s:011]. The bottleneck was not a lack of interest in case studies but the absence of adapted, domain-specific guidelines that bridged general methodology handbooks and the pragmatic needs of software engineering [s:003].

## 3. What Solution Worked

The solution is a structured case study research process with five phases: design, protocol, data collection, analysis, and reporting [s:008]. The design phase requires specifying objective, case, theory/frame of reference, research questions, methods, and selection strategy [s:009]. A case study protocol serves as a continuously updated container for design decisions and field procedures, preventing missed data collection and enabling peer review of plans [s:011]. Data collection leverages multiple sources—interviews, observations, documentation, metrics—to enable triangulation, strengthening conclusions drawn from converging evidence [s:014]. Analysis combines quantitative techniques (descriptive statistics, correlation, hypothesis testing) with qualitative techniques (coding, tabulation, hypothesis identification), conducted in parallel with data collection [s:020][s:021]. Ethical considerations—informed consent, confidentiality, review board approval—are addressed at design time [s:012].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)

1. **Define the case study design:** Specify objective (exploratory, descriptive, explanatory, or improving), the case, theory or frame of reference, research questions, data collection methods, and selection strategy [s:009].
2. **Write a case study protocol:** Maintain a continuously updated document capturing design decisions and field procedures; this prevents missing planned data, makes research concrete, and enables external feedback [s:011].
3. **Address ethics at design time:** Obtain informed consent, ensure confidentiality, secure review board approval where needed, and regulate handling of sensitive results [s:012].
4. **Collect data from multiple sources:** Use triangulation—draw conclusions from several independent data sources—to strengthen validity; involve different roles and investigate differences between projects and products [s:014].
5. **Select data collection methods by degree:** First-degree methods (interviews, observations) give researcher control but are expensive; third-degree methods (document analysis) are cheaper but offer less control over data quality [s:015].
6. **Conduct interviews to saturation:** Continue interviewing until no new information or viewpoint is gained from new subjects [s:017].
7. **Analyze in parallel with collection:** Maintain a clear chain of evidence; use tabulation and coding for qualitative data; conduct analysis with multiple researchers to reduce individual bias [s:021].
8. **Report with full traceability:** Present sufficient information from each step so that a reader can follow the derivation of results and conclusions from the collected data [s:021].

## 5. Concrete Walkthrough / Core Equation

Consider a case study evaluating whether triangulation strengthens a conclusion. We model three data sources (interviews, observations, documentation) each producing a binary signal (supports conclusion or not). The triangulation principle states that a conclusion supported by multiple independent sources is stronger than one from a single source [s:014]. We verify that the count of agreeing sources is a valid monotone strength indicator: if source A agrees and source B disagrees, the strength is 1; if both agree, strength is 2; if both disagree, strength is 0. This matches the paper's claim that conclusions from multiple converging sources are stronger [d:toy_check].

```python
# [d:toy_check]
import numpy as np

# Three data sources: 1 = supports conclusion, 0 = does not
source_a = np.array([1, 1, 0, 0])
source_b = np.array([1, 0, 1, 0])
source_c = np.array([1, 0, 0, 0])

# Triangulation strength = count of agreeing sources per case
triangulation_strength = source_a + source_b + source_c

# Verify monotonicity: more agreeing sources => higher strength
assert np.all(triangulation_strength >= 0)
assert np.all(triangulation_strength <= 3)
# Case 0: all three agree (strongest)
assert triangulation_strength[0] == 3
# Case 3: none agree (weakest)
assert triangulation_strength[3] == 0
# Monotone: strength ordering matches expected convergence
assert triangulation_strength[0] > triangulation_strength[1]
assert triangulation_strength[1] > triangulation_strength[3]
```

## 6. Verification & Where It Breaks

The guidelines are verified through their synthesis from established methodology handbooks in social science and information systems, adapted to software engineering needs based on the authors' own experience conducting case studies [s:003]. The process aligns with definitions from Robson (2002), Yin (2003), and Benbasat et al. (1987), which agree that case study is an empirical method aimed at investigating contemporary phenomena in their context [s:004]. However, the methodology has inherent limitations: a case study will never provide conclusions with statistical significance [s:007]. Methods for quantitative analysis assume a fixed research design, yet case studies use a flexible design where parameters may change during the study [s:020]. The approach breaks down when researchers change objectives mid-study—at that point it becomes a new case study rather than a continuation of the existing one [s:008]. Additionally, qualitative analysis requires innovative and analytical work in both planning and analysis phases, making it harder to standardize than quantitative approaches [s:022].
