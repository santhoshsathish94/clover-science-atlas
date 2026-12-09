---
schema_version: '2.1'
id: PMC-12930514
kind: solved_problem
title: A conceptual health economic modelling framework to assess the cost-effectiveness of molecular
  target–driven treatment regimens in oncology
year: 2026
streams:
- economics
solved_by: Human
epistemic_status: theoretical
distillation_status: trusted
source_tier: A
license: cc-by
source_sha256: cd3745362fe65c1140f0bde487d4879f97ba7f3d8271dee3df2fc819e486765f
one_sentence_insight: A modular partitioned survival model with epidemiological weighting of costs and
  QALYs—never ICER ratios—enables pooled yet disaggregable cost-effectiveness assessment across tumour
  types sharing a biomarker.
the_trick: Build a separate submodel for each tumour site using site-specific OS, PFS, utilities, and
  costs, but enforce identical structural conventions across all submodels so they remain composable.
  Then weight each site's total or incremental costs and QALYs by its epidemiological share of the biomarker-positive
  population, and divide the weighted cost sum by the weighted QALY sum to obtain a single aggregated
  ICER—never by averaging site-level ICER ratios, which are mathematically incoherent.
counterfactual: Without the modular-plus-weighting architecture, decision-makers must rely on either a
  single pooled curve that silently assumes homogeneity across heterogeneous tumour sites, or fully independent
  models per site that cannot be aggregated into a coherent population-level value estimate. Both paths
  produce biased or unusable ICERs and leave reimbursement decisions under substantial uncertainty.
enabling_conditions:
- Accurate epidemiological prevalence estimates for each tumour type within the biomarker-positive population
- Structural consistency of modelling conventions (health-state definitions, time horizons, discount rates)
  across all tumour submodels
- Availability of site-specific OS, PFS, utility, and cost parameters sufficient to parameterise each
  submodel
- A mechanism to progressively disaggregate subgroups as subgroup-specific evidence matures
problem_structure:
  objects: A set of tumour-site submodels, each containing site-specific overall survival and progression-free
    survival curves, health-state utilities, cost parameters, and comparator regimens, all sharing a common
    biomarker-positive population definition and identical structural modelling conventions.
  unknown: A single aggregated incremental cost-effectiveness ratio (ICER) that correctly reflects the
    weighted average value of the therapy across all eligible tumour types, plus the ability to report
    subgroup-specific ICERs as evidence matures.
  constraints: Weights must sum to one and reflect true epidemiological shares. Ratios (ICERs) cannot
    be averaged directly—only additive quantities (costs, QALYs) may be weighted and summed. Structural
    assumptions must remain identical across submodels to preserve composability.
  objective: Derive a decision-relevant aggregated ICER that is internally consistent, reproducible, and
    extensible as new subgroup evidence arrives, while avoiding both the bias of a single pooled curve
    and the incoherence of averaging ratios.
  regime: Multi-site oncology health economic evaluation under limited and heterogeneous evidence, where
    individual subgroup sample sizes are small and long-term outcome data are sparse, but the biomarker-positive
    population spans multiple tumour types with varying prognosis and standard of care.
  invariants: The sum of epidemiological weights equals one. Each submodel uses the same health-state
    structure, time horizon, and discount rate. The aggregated ICER is always computed as (weighted incremental
    cost) / (weighted incremental QALY), never as a weighted average of site-level ICERs.
failed_attempts:
- approach: Single pooled partitioned survival model reconstructing OS and PFS from one combined Kaplan-Meier
    curve across all tumour types
  operator_class: prior_heuristic
  failure_class: expressiveness_bottleneck
  why_it_failed: A single pooled OS/PFS curve implicitly assumes homogeneity in treatment effect, disease
    trajectory, and healthcare resource use across all cancer sites, an assumption that rarely holds when
    standard of care, prognosis, and post-progression pathways vary substantially between tumour types
    expressing the same biomarker.
  span: s:014
- approach: Fully independent separate models built for each tumour site with no shared architecture
  operator_class: prior_heuristic
  failure_class: combinatorial_blowup
  why_it_failed: Building entirely separate models for each tumour site creates methodological heterogeneity,
    potential duplication of effort, and no coherent way to aggregate overall value into a single decision-relevant
    summary for the biomarker-positive population.
  span: s:033
- approach: Naive weighted average of site-level ICER ratios
  operator_class: prior_heuristic
  failure_class: discontinuity_or_nondifferentiability
  why_it_failed: Ratios cannot be meaningfully averaged because the weighted average of site-level ICERs
    does not equal the ratio of weighted incremental costs to weighted incremental QALYs, producing a
    mathematically biased and decision-irrelevant aggregate estimate.
  span: s:019
operator_interface:
  requires:
  - A population partitioned into subgroups sharing a common defining feature but differing in outcome
    parameters and resource-use profiles
  - Subgroup-level additive quantities (costs and effects) estimable from available evidence
  - Epidemiological prevalence weights for each subgroup, summing to unity
  - A shared structural model template applicable across all subgroups
  produces:
  - A single aggregated ratio metric derived from prevalence-weighted additive quantities, not from averaging
    subgroup ratios
  - A modular submodel architecture supporting progressive disaggregation as subgroup evidence matures
  - Joint and independent sensitivity analysis pathways at both aggregate and subgroup levels
  conflicts_with:
  - Subgroups requiring fundamentally different structural model specifications (shared template assumption
    violated)
  - Inaccurate or unstable prevalence weights that bias the aggregated metric
  - Situations where equity constraints prohibit cross-subgroup offsetting of favourable and unfavourable
    subgroup metrics
operator_card:
  operator_class: divide_and_conquer_or_multiscale
  scale_hierarchy_or_partition: 'Two-level partition: a set of subgroups sharing a common defining feature,
    each with its own submodel, aggregated via prevalence-weighted additive quantities into a single top-level
    metric; subgroups can be disaggregated back to individual analysis as evidence matures.

    '
  abstract_form: 'Partition a heterogeneous population into subgroups sharing a defining feature, build
    structurally consistent submodels for each, then aggregate by applying prevalence weights to additive
    quantities (not to ratios) to produce a single decision-relevant summary metric, while preserving
    the option to disaggregate any subgroup for dedicated analysis.

    '
  before_state: 'A heterogeneous population partitioned into subgroups that share a common defining feature
    but differ in outcome parameters, baseline trajectories, and resource-use profiles, with no established
    method to produce a coherent aggregate metric from limited and uneven subgroup evidence.

    '
  obstacle: 'A single pooled model implicitly assumes homogeneity across subgroups in effect size, trajectory,
    and resource use—an assumption that rarely holds—while building entirely separate models per subgroup
    creates methodological heterogeneity, duplication, and no coherent way to aggregate overall value.

    '
  transformation: '(1) Partition the population into subgroups by the shared defining feature. (2) Build
    a structurally consistent submodel for each subgroup with subgroup-specific parameters. (3) Apply
    prevalence weights to additive quantities (costs and effects) separately, never to ratio metrics.
    (4) Compute the aggregated ratio as the quotient of weighted additive quantities. (5) Enable progressive
    disaggregation of any subgroup into a dedicated analysis while maintaining structural consistency
    with the overarching framework.

    '
  invariant_exploited: 'Ratios are non-additive and cannot be meaningfully averaged across subgroups;
    only additive quantities (total costs, total effects) can be correctly aggregated via prevalence-weighted
    summation before forming the ratio, preserving internal consistency of the aggregate metric.

    '
  cost_paid: 'Requires accurate prevalence estimates for each subgroup; assumes structural consistency
    of model conventions across subgroups (violated when subgroups demand fundamentally different care-pathway
    or outcome representations); does not resolve equity-efficiency trade-offs inherent in cross-subgroup
    offsetting; imposes analytical burden for dynamic re-assessment as subgroup evidence matures.

    '
  preconditions:
  - Population is partitionable into subgroups sharing a common defining feature with estimable subgroup-level
    additive quantities
  - Prevalence weights for each subgroup are available and sum to unity
  - A shared structural model template (same conventions, same state definitions) is applicable across
    all subgroups
  - Subgroup-level evidence is sufficient to parameterise each submodel, even if of varying quality
  failure_modes:
  - Inaccurate or unstable prevalence weights bias the aggregated metric in unpredictable directions
  - Subgroups requiring fundamentally different structural model specifications break the shared-template
    assumption, forcing costly re-specification
  - Cross-subgroup offsetting of favourable and unfavourable metrics may violate equity constraints or
    resource-allocation thresholds
  - Frequent re-assessment imposes prohibitive analytical burden; infrequent re-assessment delays access
    or perpetuates sub-optimal resource use
  - Structural uncertainty in model design choices (e.g., care-pathway representation, omitted adverse
    events) propagates uniformly across all subgroups undetected
sources:
- id: PMC-12930514
  title: A conceptual health economic modelling framework to assess the cost-effectiveness of molecular
    target–driven treatment regimens in oncology
  url: https://doi.org/10.2340/1651-226x.2026.45088
solves:
- P-a-conceptual-health-economic-modelling-framework-to-asse
uses:
- cohort-specific-treatment-effect-decomposition
breaks_obstacle:
- absence-of-shared-framework-for-comparative-assessment
depends_on: []
combines_with: []
provenance:
  memory_snapshot_sha: a3ed1d368f60
  domain_engineer:
    role: eng-03
    exec_on: eng-00
    box: BoxA
    port: '19000'
    tok_s: 65.9
  clarity_editor:
    role: eng-08
    exec_on: eng-00
    box: BoxA
  operator_normalizer:
    role: eng-10
    exec_on: eng-04
    box: BoxB
  intake_triage:
    role: eng-11
    exec_on: eng-00
    box: BoxA
  faithfulness_auditor:
    role: eng-18
    exec_on: eng-18
    box: BoxE
    score: 5
  blind_critic:
    role: eng-16
    exec_on: eng-16
    box: BoxE
    score: 5
---

## 0. One-Sentence Insight & The Trick

- **One-Sentence Insight:** Molecularly targeted cancer therapies that work across multiple tumour types sharing a common biomarker break the conventional one-tumour, one-drug, one-comparator health economic model, demanding instead a weighted, modular partitioned survival framework that pools evidence across tumour sites while preserving the ability to disaggregate subgroups as data mature [s:001][s:006].
- **The Trick:** Apply epidemiological weights to total or incremental costs and QALYs—never to ICER ratios—so that a single aggregated ICER is derived from a modular multi-site PSM, with each tumour-specific submodel maintaining structural consistency and the option to "break out" into a dedicated analysis when subgroup evidence is sufficient [s:020][s:021].
- **Counterfactual:** Without this framework, decision-makers face pooled estimates from heterogeneous early-phase evidence or single-indication analyses that inadequately capture variation in standard of care, treatment effects, and resource use across cancer sites, creating substantial uncertainty for reimbursement decisions [s:001][s:009].

## 1. What Was the Problem?

Precision oncology has shifted drug indications from tumour location to genomic alteration, meaning a single therapy may now be approved for any cancer carrying a specific molecular variant across many tumour types [s:005]. This "tumour-agnostic" or "pan-cancer" indication paradigm requires health economic evaluation to move from a framework of one tumour, one treatment, one comparator, and one value assessment to one genomic alteration, one treatment, numerous tumour types, and numerous comparators [s:006]. The evidence base for these therapies typically comes from non-randomised, single-arm basket trials with small and heterogeneous patient populations and limited long-term outcome data [s:007]. Standard of care, treatment effects, adverse event profiles, and resource use all vary across tumour sites expressing the same biomarker [s:008]. Conventional partitioned survival models (PSMs), which rely on a single Kaplan–Meier reconstruction from a phase III randomised trial, cannot accommodate this multi-site heterogeneity [s:009][s:017]. Decision-makers therefore face substantial uncertainty when determining whether and under what conditions these therapies should be reimbursed [s:009].

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)

The bottleneck is structural, not statistical. Conventional PSMs define the target population, intervention, and comparator from a single phase III trial and reconstruct OS and PFS curves from that one evidence source [s:014]. When a therapy spans multiple tumour types, each with different prognosis, different standard of care, and different post-progression pathways, a single pooled OS/PFS curve implicitly assumes homogeneity in treatment effect, disease trajectory, and healthcare resource use across cancers—an assumption that rarely holds [s:026]. The same genomic alteration may carry different prognostic significance or treatment response depending on tumour localisation [s:026]. Ignoring this heterogeneity biases the estimated ICER either upward or downward depending on the relative distribution of favourable and unfavourable subgroups [s:026]. Meanwhile, building entirely separate models for each tumour site creates methodological heterogeneity, potential duplication of effort, and no coherent way to aggregate overall value [s:033]. The real bottleneck is the absence of a modular architecture that can simultaneously support pooled estimation under limited evidence and progressive disaggregation as subgroup-specific data accumulate [s:021][s:003].

## 3. What Solution Worked

The authors propose a dynamic, weighted, modular PSM framework that integrates multiple tumour sites expressing a common biomarker within a single model structure [s:002][s:018]. Each tumour site receives its own submodel with site-specific OS, PFS, health-state utilities, and cost parameters, while structural assumptions and modelling conventions remain consistent across the full system [s:021]. Epidemiological weights—reflecting each tumour type's relative contribution to the overall biomarker-positive population—are applied to total or incremental costs and QALYs, from which a single aggregated ICER is derived [s:020]. The framework is explicitly dynamic: as evidence for a given subgroup matures, that subgroup can be "broken out" from the aggregate to run its own dedicated submodel while remaining embedded within the overarching structure [s:021]. This design promotes internal consistency, reduces duplication of analytical effort, and enables iterative re-assessment of both overall and subgroup-specific cost-effectiveness [s:003].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)

1. **Define the biomarker-positive population** across all tumour types sharing a common molecular alteration, treating tumour type as a subgroup within that population rather than treating the molecular target as a subgroup within a single tumour indication [s:040].
2. **Build a modular PSM for each tumour site**, with site-specific OS and PFS curves, health-state utilities, cost parameters, and comparator regimens, while maintaining identical structural assumptions and modelling conventions across all submodels [s:021].
3. **Apply epidemiological weights** to total or incremental costs and QALYs (not to ICER ratios, since ratios cannot be meaningfully averaged), where weights reflect each tumour type's relative contribution to the overall biomarker-positive population [s:019][s:020].
4. **Derive a single aggregated ICER** from the weighted total costs and weighted total QALYs, providing a decision-relevant summary of average value across the eligible population [s:020].
5. **Enable progressive disaggregation:** as subgroup-specific evidence accumulates, break out individual tumour submodels for dedicated analysis while preserving consistency with the overarching framework [s:021].
6. **Structure sensitivity analyses** so that parameters representing common assumptions are varied jointly across tumour sites, while tumour-specific parameters are explored independently, allowing uncertainty to be examined at both aggregate and subgroup levels [s:028].
7. **Support dynamic re-assessment** by designing the model as a reusable, extensible modular system that avoids rebuilding separate models for each re-analysis or indication expansion [s:023][s:037].

## 5. Concrete Walkthrough / Core Equation

Consider a biomarker (e.g., NTRK fusion) present in three tumour types with known prevalence shares, site-specific incremental costs, and incremental QALYs. The core identity is that the **aggregated ICER** equals the ratio of the prevalence-weighted sum of incremental costs to the prevalence-weighted sum of incremental QALYs—never the weighted average of site-level ICERs [s:020]. Below is a deterministic numpy check verifying this identity [d:toy_check].

```python
# [d:toy_check]
import numpy as np

# Three tumour types sharing a biomarker
# Prevalence shares (must sum to 1)
w = np.array([0.50, 0.30, 0.20])

# Site-specific incremental costs (GBP)
dC = np.array([30000.0, 15000.0, 45000.0])

# Site-specific incremental QALYs
dQ = np.array([1.2, 0.8, 0.5])

# Correct aggregated ICER: weighted costs / weighted QALYs
aggregated_ICER = np.dot(w, dC) / np.dot(w, dQ)

# Naive (wrong) approach: weighted average of site-level ICERs
site_ICERs = dC / dQ
naive_ICER = np.dot(w, site_ICERs)

# Verify they differ (naive is biased)
assert not np.isclose(aggregated_ICER, naive_ICER), "Should differ"

# Verify aggregated ICER equals manual calculation
# weighted cost = 0.5*30000 + 0.3*15000 + 0.2*45000 = 15000+4500+9000 = 28500
# weighted QALY = 0.5*1.2 + 0.3*0.8 + 0.2*0.5 = 0.6+0.24+0.1 = 0.94
# aggregated ICER = 28500 / 0.94 ≈ 30319.15
assert np.isclose(aggregated_ICER, 28500.0 / 0.94), "Aggregated ICER mismatch"

# Verify weights sum to 1
assert np.isclose(w.sum(), 1.0), "Weights must sum to 1"
```

The naive weighted average of site-level ICERs gives a different (and incorrect) answer because ratios cannot be meaningfully averaged [s:019]. The correct procedure—weighting costs and QALYs separately, then dividing—preserves internal consistency and yields a decision-relevant aggregated ICER [s:020][d:toy_check].

## 6. Verification & Where It Breaks

The framework's validity rests on several conditions. First, weights must reflect the true epidemiological distribution of the biomarker-positive population; if prevalence estimates are inaccurate, the aggregated ICER will be biased [s:020]. Second, the assumption of structural consistency across submodels—same modelling conventions, same health-state definitions—must hold; if one tumour site requires a fundamentally different care pathway representation, the modular design may not capture that without substantial re-specification [s:028]. Third, the framework does not resolve the ethical trade-off between efficiency and equity: pooling evidence can allow subgroups with favourable cost-effectiveness to offset unfavourable ones, broadening access but potentially diverting scarce resources toward subgroups that would not independently meet cost-effectiveness thresholds [s:039]. Fourth, the timing of re-analysis remains an open challenge—frequent updates impose analytical burden, while infrequent updates risk delaying access or sub-optimal resource use [s:024]. Fifth, real-world data integration is complex due to differences in baseline prognosis, reporting of molecular profiling results, diagnostic testing variability, and post-progression treatment paradigms across tumour types [s:025]. The framework also does not capture structural uncertainty embedded in model design choices such as care pathway representation or omission of relevant adverse events [s:028]. Finally, the authors acknowledge that discrete event simulation or microsimulation may ultimately be better suited to capture complex disease trajectories, though such models currently require data that may not yet be widely available [s:032].
