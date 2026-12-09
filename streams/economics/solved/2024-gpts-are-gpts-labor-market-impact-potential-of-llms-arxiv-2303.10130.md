---
schema_version: '2.1'
id: ARXIV-2303.10130
kind: solved_problem
title: 'GPTs are GPTs: Labor market impact potential of LLMs'
year: 2024
streams:
- economics
solved_by: Human
epistemic_status: benchmark
distillation_status: trusted
source_tier: A
license: cc-by-sa
source_sha256: 9182ea1f7e60cf45de8a0149b4c4a42a1ae8232d19cfe44befd2220406dfbe5a
one_sentence_insight: Roughly 80% of U.S. workers face at least 10% task exposure
  to LLMs, with higher-income jobs disproportionately affected.
the_trick: A three-tier exposure rubric (E0/E1/E2) separates direct LLM access from
  LLM-powered complementary software, then both experienced human annotators and GPT-4
  itself classify thousands of O*NET occupational tasks at scale. Three aggregate
  measures (α, β, ζ) with core-vs-supplemental weighting convert per-task labels into
  occupation-level and economy-wide exposure scores.
counterfactual: Without the rubric and GPT-4-as-annotator method, labeling 19,265
  tasks across 1,016 occupations would have required prohibitively expensive expert
  annotation alone, and prior automation-exposure measures explain only 28–40% of
  the variation in LLM-specific exposure, leaving the majority of the signal unmeasured.
enabling_conditions:
- O*NET provides a pre-existing taxonomy of 19,265 tasks and 2,087 DWAs across 1,016
  occupations, crosswalked to BLS wage and employment data
- GPT-4 is capable enough to serve as its own measurement instrument, achieving high
  agreement with human labels at the occupation level
- The three-tier rubric with a 50% time-reduction threshold gives a concrete, interpretable
  decision boundary for annotators and the model alike
- Core-vs-supplemental task weighting (2:1 ratio) captures the economic significance
  of each task within an occupation
problem_structure:
  objects: 19,265 O*NET task descriptions and 2,087 Detailed Work Activities mapped
    to 1,016 occupations, each linked to BLS wage and employment figures. Each task
    carries a categorical exposure label (E0, E1, or E2) and a binary core/supplemental
    flag.
  unknown: Occupation-level and economy-wide exposure scores (α, β, ζ) representing
    the fraction of weighted task time potentially affected by LLMs, and the distribution
    of exposure across wage levels, industries, and skill groups.
  constraints: Exposure labels are ordinal (E0 < E2 < E1 in directness), core tasks
    must receive exactly twice the weight of supplemental tasks, and all weights within
    an occupation must sum to one. Human annotators are not occupationally diverse,
    introducing potential bias for unfamiliar occupations.
  objective: Produce a validated, scalable measure of LLM task exposure per occupation
    that captures both direct and complementary-software-mediated impact, and compare
    it against prior automation-exposure metrics to establish whether LLMs represent
    a qualitatively distinct technology shock.
  regime: Cross-sectional snapshot of the entire U.S. labor market (1,016 occupations,
    ~150M workers) at a single point in time, with forward-looking exposure estimates
    that do not account for adoption dynamics, regulatory barriers, or future capability
    changes.
  invariants: The three-tier rubric boundaries (E0/E1/E2) and the 50% time-reduction
    threshold remain fixed across all tasks; the core-to-supplemental weight ratio
    is constant at 2:1; the β measure always equals α + 0.5×(ζ − α) by construction.
failed_attempts:
- approach: Patent-description-to-task mapping for automation exposure
  operator_class: prior_heuristic
  failure_class: missing_observable
  why_it_failed: Patent-based measures were designed for robotics and traditional
    machine learning, capturing only 60–72% of the variance in LLM exposure and leaving
    28–40% unexplained because LLMs target cognitive and language tasks that patent
    mappings never covered.
  span: s:009
- approach: AI-capability-to-O*NET-ability linking
  operator_class: prior_heuristic
  failure_class: missing_observable
  why_it_failed: Linking earlier AI capabilities to O*NET abilities missed the fundamentally
    different task profile of LLMs, which affect non-routine cognitive work rather
    than manual or routine tasks, making the old capability taxonomy structurally
    blind to the new exposure surface.
  span: s:021
- approach: Manual expert labeling of automation potential for a subset of occupations
  operator_class: prior_heuristic
  failure_class: quadratic_or_superlinear_scaling
  why_it_failed: Expert labeling at scale was prohibitively expensive and covered
    only a subset of occupations, while measures of manual routineness and robotics
    exposure actually showed negative correlations with LLM exposure, meaning prior
    labels pointed in the wrong direction for a large share of jobs.
  span: s:008
operator_interface:
  requires:
  - A decomposable task taxonomy where each unit is independently classifiable as
    exposed or not
  - A calibrated binary or ternary labeling instrument (human or model) with known
    agreement rate
  - Weighting scheme over sub-units (e.g., core vs. supplemental) that sums to one
  produces:
  - Occupation-level continuous exposure scores in [0,1] with interpretable lower/primary/upper
    bounds
  - Cross-occupation ranking of exposure with known variance decomposition against
    prior measures
  conflicts_with:
  - Tasks whose exposure depends on inter-task dependencies or tacit knowledge not
    captured by independent labeling
  - Domains where the labeling instrument systematically under-rates the highest-exposure
    tier (ceiling compression)
operator_card:
  operator_class: problem_reduction_or_unified_interface
  abstract_form: 'Reduce a heterogeneous, unbounded-impact technology''s effect on
    a large decomposable system to a single scalar exposure score per unit by defining
    a tiered classification rubric, deploying a scalable (possibly self-referential)
    labeling instrument, and aggregating weighted sub-unit labels into bounded continuous
    measures.

    '
  before_state: 'A large set of decomposable units (tasks within occupations), each
    belonging to a heterogeneous system potentially affected by a general-purpose
    technology, with no existing metric that captures the technology''s reach across
    all units simultaneously. Prior metrics explain only a minority of variance.

    '
  obstacle: 'The technology under study is general-purpose, spanning every domain
    and skill level, so no single-application study bounds its reach; simultaneously,
    labeling thousands of units by domain experts is prohibitively expensive, and
    prior automation-exposure measures are structurally uncorrelated (or negatively
    correlated) with the new technology''s impact profile.

    '
  transformation: '(1) Define a three-tier ordinal rubric (E0/E1/E2) with an explicit
    quantitative threshold (≥50% time reduction) separating tiers. (2) Deploy a dual-labeling
    pipeline—experienced human annotators plus the technology itself as classifier—achieving
    scalable agreement. (3) Construct three weighted aggregate measures (α, β, ζ)
    by assigning differential weights to sub-units (core vs. supplemental) and discounting
    the middle tier by a fixed factor, yielding bounded [0,1] scores per unit.

    '
  invariant_exploited: 'Additive separability of task-level exposure within each unit:
    the assumption that a unit''s total exposure is the weighted sum of independently
    labeled sub-unit exposures, with weights fixed and summing to one. This permits
    decomposition of a complex system into independently classifiable atoms whose
    aggregate is interpretable.

    '
  cost_paid: '(1) The additive-separability assumption ignores inter-task dependencies
    and tacit-skill complementarities, potentially mis-estimating exposure for occupations
    with strong task interactions. (2) The self-referential labeling instrument (LLM
    labeling LLM exposure) introduces a systematic downward bias at the highest exposure
    tier. (3) The 50% time-reduction threshold is a judgment call, not a derived constant,
    making the boundary between tiers somewhat arbitrary. (4) Exposure ≠ displacement:
    the measure captures technical feasibility, not realized labor-market outcomes.

    '
  preconditions:
  - The target system must be decomposable into a finite set of independently classifiable
    sub-units with a known taxonomy.
  - A labeling instrument (human or automated) must achieve acceptable inter-rater
    agreement on the classification rubric.
  - Sub-unit weights must be definable and sum to one within each unit.
  - The technology under study must have observable or demonstrable effects on at
    least a sample of sub-units to calibrate the rubric.
  failure_modes:
  - If sub-unit exposures are strongly interdependent (non-additive), the weighted-sum
    aggregation systematically mis-estimates unit-level exposure.
  - If the labeling instrument has domain-specific blind spots (e.g., unfamiliar occupations),
    exposure scores for those domains are biased toward the mean.
  - If the technology's capabilities evolve faster than the labeling snapshot, exposure
    scores become stale and underestimate future impact.
  - If the classification rubric's threshold is mis-calibrated (too low or too high),
    the tier boundaries shift and the α/β/ζ spread becomes uninformative.
sources:
- id: ARXIV-2303.10130
  title: 'GPTs are GPTs: Labor market impact potential of LLMs'
  url: https://doi.org/10.1126/science.adj0998
solves:
- P-gpts-are-gpts-labor-market-impact-potential-of-llms
uses:
- tiered-exposure-rubric
- llm-as-annotator-classifier
- weighted-task-aggregation
breaks_obstacle:
- prior-automation-measures-explain-only-28-40pct-variance
- prohibitive-cost-of-expert-labeling-at-scale
- general-purpose-technology-has-no-single-application-boundary
depends_on:
- id: ARXIV-2111.03611
  span: s:007
- id: ARXIV-2403.17515
  span: s:038
- id: ARXIV-2006.14243
  span: s:038
- id: W2145038697
  span: s:007
- id: PMC-6525504
  span: s:049
- id: PMC-6697221
  span: s:007
combines_with:
- ARXIV-2411.03026
provenance:
  domain_engineer:
    role: eng-03
    exec_on: eng-10
    box: BoxC
    port: '19010'
    tok_s: 51.0
  clarity_editor:
    role: eng-08
    exec_on: eng-05
    box: BoxB
  operator_normalizer:
    role: eng-10
    exec_on: eng-05
    box: BoxB
  intake_triage:
    role: eng-11
    exec_on: eng-17
    box: BoxE
  faithfulness_auditor:
    role: eng-18
    exec_on: eng-03
    box: BoxA
    score: 5
  blind_critic:
    role: eng-16
    exec_on: eng-16
    box: BoxE
    score: 5
---

## 0. One-Sentence Insight & The Trick
- **One-Sentence Insight:** Around 80% of the U.S. workforce could have at least 10% of their work tasks affected by LLMs, and approximately 19% of workers may see at least 50% of their tasks impacted, with higher-income jobs potentially facing greater exposure [s:002].
- **The Trick:** Build a three-tier exposure rubric (E0/E1/E2) that distinguishes direct LLM access from LLM-powered software, then deploy both human annotators and GPT-4 itself as classifiers to label thousands of O\*NET occupational tasks at scale [s:006][s:028].
- **Counterfactual:** Without this rubric and the GPT-4-as-annotator method, measuring LLM exposure across 1,016 occupations and 19,265 tasks would have required prohibitively expensive expert labeling alone, and prior automation-exposure measures explain only 28–40% of the variation in LLM-specific exposure [s:009][s:024].

## 1. What Was the Problem?
The U.S. labor market needed a systematic way to measure how large language models could affect worker tasks across all occupations, not just a few hand-picked examples [s:002]. The challenge was that LLMs are general-purpose technologies whose impact spans every industry and wage level, making it impossible to assess their reach by studying individual applications alone [s:011]. The authors needed a framework that could classify whether a given task—say, "Study scripts to determine project requirements"—could be accelerated by LLM access, and then aggregate those task-level judgments into occupation-level and economy-wide exposure estimates [s:024]. Crucially, they had to account not just for raw LLM capabilities but for the complementary software built on top of LLMs, which dramatically expands the exposure surface [s:005][s:017].

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)
Previous automation-exposure measures—such as mapping patent descriptions to worker tasks, linking AI capabilities to O\*NET abilities, or labeling automation potential for a subset of occupations—were designed for earlier waves of technology like robotics or traditional machine learning [s:021]. These measures explain only 60–72% of the variance in the new LLM exposure metric, leaving 28–40% of variation unaccounted for, and measures of manual routineness and robotics exposure actually show negative correlations with LLM exposure [s:009]. The key bottleneck was that LLMs differ fundamentally from prior automation: they target cognitive and language tasks rather than manual ones, and their impact is not confined to routine work [s:008]. Furthermore, labeling thousands of tasks requires either massive human annotation effort or a scalable automated classifier, and no prior work had successfully used an LLM itself as the measurement instrument [s:023].

## 3. What Solution Worked
The authors designed a three-tier exposure rubric: E0 (no exposure), E1 (direct exposure via ChatGPT or OpenAI Playground reducing task time by at least 50%), and E2 (exposure only achievable through complementary LLM-powered software) [s:028]. They then collected labels from both experienced human annotators familiar with GPT-3/3.5/4 outputs and from GPT-4 itself, using a prompt tuned for agreement with human labels [s:031][s:032]. Three aggregate measures were constructed: α (lower bound, E1 only), β (E1 + 0.5×E2, the primary measure), and ζ (upper bound, E1 + E2) [s:033]. These were applied to 19,265 O\*NET tasks and 2,087 Detailed Work Activities across 1,016 occupations, then weighted by core vs. supplemental task status and linked to BLS wage and employment data [s:024][s:026].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)
1. **Define the exposure rubric** with three tiers (E0/E1/E2) and a 50% time-reduction threshold, chosen for ease of interpretation and to correspond closely to whether an LLM could perform the core part of a task [s:028][s:029].
2. **Collect O\*NET task and DWA data** covering 1,016 occupations, 19,265 tasks, and 2,087 DWAs, crosswalked to BLS wage and employment figures [s:024][s:026].
3. **Deploy human annotators** experienced with GPT outputs to label DWAs and a subset of tasks, then aggregate DWA scores to the task level [s:031].
4. **Deploy GPT-4 as a parallel classifier** on all task/occupation pairs using a prompt tuned for agreement with human labels, achieving high agreement rates at the occupation level [s:032][s:036].
5. **Construct three exposure measures** (α, β, ζ) with core tasks weighted twice as heavily as supplemental tasks, all weights summing to one [s:030][s:033].
6. **Aggregate to occupations and industries**, revealing that higher-wage occupations show higher exposure, science/critical-thinking skills correlate negatively, and programming/writing skills correlate positively [s:008].
7. **Compare to prior automation measures**, finding 28–40% of variance unexplained by earlier frameworks, confirming LLMs represent a qualitatively distinct technology shock [s:009].

## 5. Concrete Walkthrough / Core Equation
Consider a toy occupation with three tasks. Task 1 is labeled E1 (directly exposed), Task 2 is labeled E2 (exposed only via complementary software), and Task 3 is labeled E0 (no exposure). Task 1 is a core task; Tasks 2 and 3 are supplemental. Core tasks receive twice the weight of supplemental tasks, and all weights sum to one [s:030]. The β measure equals E1 + 0.5×E2, where E1 and E2 are the weighted proportions of tasks in each category [s:033]. We verify the β formula on this toy example:

```python
# [d:toy_check]
import numpy as np

# Three tasks: E1, E2, E0
# Task 1 is core, Tasks 2 & 3 are supplemental
# Core weight = 2, supplemental weight = 1; normalize to sum to 1
raw_weights = np.array([2, 1, 1])  # core, supplemental, supplemental
weights = raw_weights / raw_weights.sum()  # [0.5, 0.25, 0.25]

# Exposure labels: E1=1, E2=1, E0=0
e1_indicator = np.array([1, 0, 0])
e2_indicator = np.array([0, 1, 0])

# Compute measures
alpha = np.dot(weights, e1_indicator)          # lower bound
beta = np.dot(weights, e1_indicator) + 0.5 * np.dot(weights, e2_indicator)  # primary
zeta = np.dot(weights, e1_indicator) + np.dot(weights, e2_indicator)        # upper bound

# Verify exact values
assert np.isclose(alpha, 0.5), f"alpha should be 0.5, got {alpha}"
assert np.isclose(beta, 0.5 + 0.5 * 0.25), f"beta should be 0.625, got {beta}"
assert np.isclose(zeta, 0.5 + 0.25), f"zeta should be 0.75, got {zeta}"
```

The β measure yields 0.625, reflecting that half the weighted task mass is directly exposed and a quarter is partially exposed through complementary tools [d:toy_check].

## 6. Verification & Where It Breaks
The authors validate their approach by showing high agreement between human and GPT-4 annotations at the occupation level, though GPT-4 tends to rate occupations slightly lower than humans at the highest exposure levels [s:036]. Several limitations are acknowledged: the human annotators were not occupationally diverse, potentially biasing judgments about unfamiliar occupations [s:034]; the task-based framework may not capture tacit skills or inter-task dependencies [s:037]; and the analysis is inherently forward-looking, so new LLM capabilities or unforeseen adoption barriers could shift exposure estimates [s:039]. The authors also note that technical feasibility does not guarantee labor productivity or automation outcomes due to social, economic, and regulatory determinants [s:007]. Disagreements between humans and GPT-4 cluster around tasks requiring habit changes, human oversight norms, or where existing automation already applies [s:040]. The measure captures exposure, not displacement—it is a proxy for potential economic impact without distinguishing between labor-augmenting and labor-displacing effects [s:006].
