---
schema_version: '2.1'
id: ARXIV-2501.06270
kind: solved_problem
title: 'Sectorial Exclusion Criteria in the Marxist Analysis of the Average Rate of
  Profit: The United States Case (1960-2020)'
year: 2025
streams:
- economics
solved_by: Human
epistemic_status: replicated
distillation_status: trusted
source_tier: A
license: arXiv-OA
source_sha256: 97f44d9dbfa48c29d64e73a379e95e41cfc894e6df7b357f7050782680d6a052
one_sentence_insight: Marxist average rate of profit estimates were systematically
  distorted because researchers lacked a theoretically grounded criterion for which
  sectors to include, and this paper supplies that criterion.
the_trick: Classify each economic sector as productive or unproductive by asking whether
  its labor directly creates surplus-value or merely redistributes existing value
  through pure circulation, then compute the average rate of profit only over the
  productive subset. This three-part test—productive labor status, location in the
  circuit of capital, and direct link to surplus-value production—filters out finance,
  commercial trade, and government, yielding a trend that is internally consistent
  with Marx's predicted long-run decline.
counterfactual: Without the exclusion criterion, all sectors are lumped together indiscriminately,
  which can produce a non-declining ARoP trend and lead to qualitatively wrong conclusions
  about whether capitalism's profitability is sustainable. Different researchers would
  continue producing non-comparable estimates with no shared theoretical basis for
  sector inclusion.
enabling_conditions:
- Marx's theoretical distinction between productive and unproductive labor provides
  a qualitative sorting criterion rooted in the theory itself
- BEA input-output data disaggregated into 68 consolidated economic activities enables
  sector-level classification
- Multiple independent time-series decomposition methods (Daubechies wavelet, EMD,
  Hodrick-Prescott) converge on the same declining trend, providing robustness
- Hybrid sectors can be classified by examining whether their dominant function serves
  capital reproduction or household consumption
problem_structure:
  objects: 68 U.S. economic sectors, each characterized by capital stock (constant
    + variable) and surplus-value production; a binary classification map assigning
    each sector to productive or unproductive; time-series of sectoral profit rates
    from 1960 to 2020.
  unknown: The long-term trend of the aggregate average rate of profit (ARoP) computed
    over the theoretically correct subset of productive sectors.
  constraints: Sectors must be classified using Marxist categories (productive labor,
    circuit-of-capital location, surplus-value link); pure circulation sectors create
    no value by definition; government is excluded as non-profit-oriented; hybrid
    sectors require dominant-function classification; capital composition is assumed
    to change slowly over time due to data unavailability.
  objective: Produce a theoretically consistent, comparable ARoP estimate whose long-run
    trend confirms or refutes Marx's tendency of the rate of profit to fall.
  regime: 61 annual observations (1960–2020) for the U.S. economy; insufficient resolution
    for Kondratieff-scale cycles; additive seasonal decomposition assumed stable.
  invariants: Pure circulation sectors never create surplus-value regardless of period;
    the productive/unproductive classification is qualitative and stable unless a
    hybrid sector's dominant function shifts; surplus-value originates only from productive
    labor.
failed_attempts:
- approach: Naive Marxist Calculation (nMc) — including all economic sectors without
    differentiating productive from unproductive labor
  operator_class: prior_heuristic
  failure_class: non_identifiability_or_confounding
  why_it_failed: By lumping pure circulation sectors (finance, commercial trade) together
    with value-creating sectors (manufacturing, agriculture), the nMc conflated surplus-value
    creation with surplus-value redistribution, making it impossible to identify the
    true trend in profit generation and producing non-comparable, potentially misleading
    estimates across studies.
  span: s:002
- approach: Ad hoc sector inclusion without a consistent theoretical criterion
  operator_class: prior_heuristic
  failure_class: missing_observable
  why_it_failed: Different researchers included different sectors without a shared
    qualitative basis rooted in Marxist categories, so the resulting ARoP estimates
    were not comparable and some found no long-term decline at all, failing to reflect
    actual capital accumulation dynamics.
  span: s:001
operator_interface:
  requires:
  - A heterogeneous set of sub-units each characterized by a contribution metric and
    a resource-investment metric
  - A theoretically grounded binary classification criterion that partitions sub-units
    into contributing vs. non-contributing categories
  - Sufficient temporal observations to extract a long-run trend from the resulting
    aggregate
  produces:
  - A filtered aggregate ratio computed over only the qualifying sub-unit subset,
    with a consistent long-run trend extractable by multiple independent decomposition
    methods
  conflicts_with:
  - Sub-units whose classification is ambiguous or shifts over time (hybrid categories
    that migrate between classes)
  - Cases where the excluded sub-units are deeply coupled to included sub-units such
    that exclusion severs essential feedback loops
operator_card:
  operator_class: problem_reduction_or_unified_interface
  abstract_form: 'Apply a theory-grounded binary classification to partition a heterogeneous
    set of sub-units into contributing and non-contributing categories, then compute
    a weighted aggregate ratio over only the contributing subset and extract its long-run
    trend via multiple independent decomposition methods.

    '
  before_state: 'A heterogeneous collection of sub-units, each with a contribution
    metric and a resource metric, aggregated indiscriminately into a single ratio
    whose long-run trend is ambiguous or theoretically inconsistent because the aggregation
    includes sub-units that do not generate the measured contribution.

    '
  obstacle: 'No principled criterion exists for deciding which sub-units belong in
    the aggregate, so different analysts include different subsets, producing non-comparable
    results and potentially masking or fabricating the true long-run trend.

    '
  transformation: '(1) Define a binary classification rule grounded in the system''s
    own theoretical categories (e.g., whether a sub-unit directly generates the measured
    quantity or merely redistributes it). (2) Apply the rule to each sub-unit, including
    a tie-breaking procedure for hybrid sub-units based on their dominant function.
    (3) Compute the aggregate ratio as a capital-weighted (or resource-weighted) average
    over only the qualifying subset. (4) Extract the long-run trend using three or
    more independent time-series decomposition methods and verify consistency.

    '
  invariant_exploited: 'The theoretical principle that only sub-units directly generating
    the measured quantity should enter the aggregate denominator; excluding non-generating
    sub-units preserves the internal consistency between the aggregate''s trend and
    the theory''s predicted direction.

    '
  cost_paid: 'Requires a domain-specific theoretical criterion to define the classification
    boundary; hybrid sub-units demand case-by-case adjudication; the filtered aggregate
    may be sensitive to boundary cases and to temporal drift in sub-unit classification;
    the short sample size limits resolution of long-cycle oscillations.

    '
  preconditions:
  - A theoretically justified binary criterion exists for classifying each sub-unit
    as contributing or non-contributing to the measured quantity
  - Sub-unit-level data for both contribution and resource investment are available
    over a sufficient time span
  - Hybrid sub-units can be classified by identifying their dominant function
  failure_modes:
  - Hybrid sub-units shift their dominant classification over time, making the partition
    unstable
  - Excluded sub-units become deeply coupled to included sub-units, so exclusion severs
    essential feedback and biases the aggregate
  - The theoretical criterion itself becomes inapplicable due to structural changes
    in the system (e.g., a previously non-contributing category becomes a primary
    contributor)
  - The time series is too short to resolve the relevant cycle length, or the additive
    decomposition assumption fails under structural breaks
sources:
- id: ARXIV-2501.06270
  title: 'Sectorial Exclusion Criteria in the Marxist Analysis of the Average Rate
    of Profit: The United States Case (1960-2020)'
  url: https://arxiv.org/abs/2501.06270
solves:
- P-sectorial-exclusion-criteria-in-the-marxist-analysis-of-
uses:
- theory-grounded-binary-sector-classification
- capital-weighted-aggregate-ratio
- multi-method-trend-decomposition
breaks_obstacle:
- unprincipled-inclusion-criterion-yields-non-comparable-aggregate-estimates
depends_on: []
combines_with: []
provenance:
  domain_engineer:
    role: eng-03
    exec_on: eng-04
    box: BoxB
    port: '19004'
    tok_s: 58.24
  clarity_editor:
    role: eng-08
    exec_on: eng-09
    box: BoxC
  operator_normalizer:
    role: eng-10
    exec_on: eng-04
    box: BoxB
  intake_triage:
    role: eng-11
    exec_on: eng-09
    box: BoxC
  faithfulness_auditor:
    role: eng-18
    exec_on: eng-09
    box: BoxC
    score: 5
  blind_critic:
    role: eng-16
    exec_on: eng-02
    box: BoxA
    score: 4
experimental_model: physical_or_computational_experiment
---

## 0. One-Sentence Insight & The Trick

- **One-Sentence Insight:** The Marxist average rate of profit (ARoP) has been systematically overestimated or underestimated because researchers never applied a theoretically grounded criterion for which economic sectors to include, and this paper establishes exactly that criterion using Marx's definition of productive labor, sector location in the circuit of capital, and relationship to surplus-value production [s:001][s:004].
- **The Trick:** Classify each U.S. economic sector as productive or unproductive by asking whether it directly creates value/surplus-value or merely redistributes it through pure circulation, then compute the ARoP only over the productive subset and verify the resulting trend is indeed decreasing, consistent with Marx's long-run tendency [s:006][s:008].
- **Counterfactual:** Without this criterion, the "naive Marxist Calculation" (nMc) includes all sectors indiscriminately, which can produce a non-declining ARoP trend and lead to qualitatively wrong conclusions about the sustainability of capitalist profitability [s:002].

## 1. What Was the Problem?

The long-term estimation of the Marxist average rate of profit (ARoP) suffered from a critical methodological gap: there was no theoretically grounded standard for deciding which economic activities should or should not be included in the calculation [s:001]. Different researchers included different sectors without a consistent qualitative basis, meaning the resulting ARoP estimates were not comparable across studies [s:002]. This non-uniformity was not a minor technicality—it could be a significant source of overestimation or underestimation, generating a less accurate reflection of capital accumulation dynamics [s:001]. The problem mattered because the long-term trend of the ARoP is central to understanding whether capitalism's profitability is sustainable given class antagonisms [s:002]. The paper targets the U.S. economy from 1960 to 2020, using BEA input-output data across 68 consolidated economic activities [s:018][s:020].

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)

Prior work used what the author calls "naive Marxist Calculation" (nMc), which simply includes all sectors without theoretically differentiating productive from unproductive labor [s:002]. This meant that pure circulation sectors—commercial trade, finance, certain services—were lumped together with value-creating sectors like manufacturing and agriculture [s:008]. Marx was explicit that "the mere functions performed by capital in the sphere of circulation… do not create value or surplus value" [s:008], yet prior calculations ignored this distinction entirely [s:002]. The bottleneck was not computational but theoretical: researchers lacked a decision criterion rooted in Marxist categories—productive labor, location in the circuit of capital, and relationship to surplus-value production—to systematically sort sectors [s:003][s:004]. Without this, different studies produced non-comparable results, and some found no long-term decline in the ARoP at all [s:002].

## 3. What Solution Worked

The author constructed a three-part inclusion/exclusion criterion grounded in Marxist theory: (1) whether the sector's labor is productive (creates surplus-value) or unproductive, (2) the sector's location within the complete circuit of capital, and (3) the sector's direct link to surplus-value production [s:003][s:012]. Pure circulation sectors—commercial trade, finance, and certain services—are excluded because they redistribute value rather than create it [s:008]. Government is excluded because it is not oriented toward profit maximization [s:008]. Hybrid sectors (containing both productive and unproductive labor) are classified by examining whether their dominant function serves capital reproduction [s:018][s:024]. The resulting classification was applied to 68 U.S. economic activities, and the ARoP was computed as a weighted average of sectoral profit rates over only the productive sectors [s:034]. Three time-series decomposition methods—Daubechies wavelet transform, empirical mode decomposition, and Hodrick-Prescott filter—were then used to extract the long-term trend [s:006][s:040][s:041].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)

1. **Define productive labor** using Marx's criterion: labor that produces surplus-value for the capitalist, as opposed to unproductive labor that is exchanged against revenue rather than capital [s:013][s:014].
2. **Map each sector's location in the circuit of capital**: sectors involved in production (manufacturing, agriculture, construction, transportation of goods) are included; pure circulation sectors (finance, wholesale/retail trade) are excluded because they "do not create value or surplus value" [s:008].
3. **Classify hybrid sectors** by examining whether their dominant activity facilitates surplus-value production (e.g., utilities, warehousing, professional services contracted by productive firms) or serves household consumption [s:024][s:026].
4. **Compute sectoral profit rates** as the ratio of sectoral surplus to total capital invested (constant + variable capital) [s:034][s:036].
5. **Aggregate into a weighted ARoP** using each productive sector's share of total productive capital as the weight [s:034][s:035].
6. **Extract the long-term trend** using Daubechies wavelet (8 vanishing moments, depth J=4), empirical mode decomposition, and Hodrick-Prescott filter with Gibbs sampler [s:037][s:040][s:041].
7. **Verify** that the extracted trend is decreasing, confirming internal theoretical consistency with Marx's tendency of the rate of profit to fall [s:006][s:042].

## 5. Concrete Walkthrough / Core Equation

Consider a toy economy with three sectors: Manufacturing (M), Finance (F), and Agriculture (A). [d:toy_check] Manufacturing produces surplus-value with capital $K_M = 200$ and surplus $S_M = 40$; Agriculture produces surplus-value with $K_A = 100$ and $S_A = 15$; Finance is a pure circulation sector that redistributes value and creates no surplus, with $K_F = 50$ and $S_F = 0$. [d:toy_check] Under the naive calculation (nMc), all sectors are included: $\text{ARoP}_{\text{naive}} = (40 + 15 + 0) / (200 + 100 + 50) = 55/350 \approx 0.1571$. [d:toy_check] Under the paper's criterion, Finance is excluded: $\text{ARoP}_{\text{productive}} = (40 + 15) / (200 + 100) = 55/300 \approx 0.1833$. [d:toy_check] The productive ARoP is higher because the denominator excludes non-value-creating capital, demonstrating how inclusion criteria shift the estimate. [d:toy_check]

```python
# [d:toy_check]
import numpy as np

# Sector data: (capital, surplus)
K_M, S_M = 200, 40   # Manufacturing (productive)
K_A, S_A = 100, 15   # Agriculture (productive)
K_F, S_F = 50, 0     # Finance (pure circulation - excluded)

# Naive calculation: include all sectors
arop_naive = (S_M + S_A + S_F) / (K_M + K_A + K_F)

# Productive-only calculation: exclude finance
arop_productive = (S_M + S_A) / (K_M + K_A)

# Verify: productive ARoP > naive ARoP (finance drags it down)
assert arop_productive > arop_naive, "Productive ARoP should exceed naive"
# Verify exact values
assert np.isclose(arop_naive, 55/350, atol=1e-10), f"Naive ARoP mismatch: {arop_naive}"
assert np.isclose(arop_productive, 55/300, atol=1e-10), f"Productive ARoP mismatch: {arop_productive}"
print(f"Naive ARoP: {arop_naive:.4f}, Productive ARoP: {arop_productive:.4f}")
```

## 6. Verification & Where It Breaks

The paper verifies its criterion through internal theoretical consistency: if the classification is correct, the long-term trend of the ARoP computed over productive sectors should exhibit a decreasing tendency, as Marx's theory predicts [s:006]. Three independent decomposition methods—Daubechies wavelet transform with 8 vanishing moments at depth $J=4$ [s:037], empirical mode decomposition [s:040], and Hodrick-Prescott filter via Gibbs sampler [s:041]—all confirm a declining trend, and unit root tests (ADF, ERS, KPSS, Phillips-Perron) are applied to assess stationarity [s:042]. The criterion could break down in cases where hybrid sectors shift their composition over time (e.g., a services sector becoming predominantly unproductive), or where financialization deepens such that finance becomes inseparable from productive capital's circuit [s:012][s:024]. The paper also acknowledges that disaggregated data for capital stock and intermediate consumption by sector are unavailable, requiring an assumption that capital composition changes slowly over time [s:034][s:037]. The 61-observation sample (1960–2020) limits resolution of Kondratieff-scale cycles [s:019], and the additive filter assumption relies on stable seasonality, which the author verifies but which could fail under structural breaks [s:032][s:033].
