---
schema_version: '2.1'
id: W4224990248
kind: solved_problem
title: 'Artificial Intelligence and Jobs: Evidence from Online Vacancies'
year: 2022
streams:
- economics
solved_by: Human
epistemic_status: replicated
distillation_status: trusted
source_tier: A
license: cc-by-nc
source_sha256: a9f2e8e5100188ea3e50f89d869857b4a33341eabc98a2b097b8c1817de41d98
one_sentence_insight: Establishments whose workers perform AI-compatible tasks show surging AI vacancies
  and falling non-AI hiring, confirming task-level labor displacement.
the_trick: Build an establishment-level AI exposure index by weighting each establishment's baseline (2010–2012)
  occupational composition against three independent task-level AI suitability scores, then regress changes
  in vacancy outcomes on this exposure with rich fixed effects. Excluding AI-producing sectors isolates
  AI-using firms, and controlling for Webb's software exposure measure confirms the signal is AI-specific
  rather than general digitalization.
counterfactual: Without the task-based exposure index, one cannot distinguish whether AI vacancy growth
  reflects genuine task substitution or merely general ICT adoption trends. Aggregate industry-level or
  firm-level variation alone would mask the task-specific heterogeneity that drives the displacement mechanism.
enabling_conditions:
- Near-universe online vacancy data from Burning Glass covering ~40,000 company websites and job boards
  from 2010 onward, with deduplication and detailed occupational coding
- Three independent task-level AI suitability indices (Felten et al., Webb, Brynjolfsson et al.) computed
  at the six-digit SOC level, enabling cross-validation
- Baseline (2010–2012) occupational composition available per establishment to construct pre-treatment
  exposure measures
- Exclusion of AI-producing sectors (NAICS 51, 54) to isolate AI-using establishments from AI suppliers
- Rich fixed effects (industry, firm-size decile, commuting zone, firm) to absorb confounding variation
problem_structure:
  objects: Establishments characterized by baseline occupational composition vectors; task-level AI suitability
    scores at six-digit SOC level; vacancy outcome variables (AI vacancies, non-AI vacancies, skill composition
    changes) measured over two time windows.
  unknown: The causal effect of AI task exposure on establishment-level hiring changes—specifically the
    displacement coefficient and its decomposition into displacement versus productivity offset terms.
  constraints: AI adoption is heterogeneous across establishments depending on task structure; AI-producing
    sectors must be excluded to avoid circularity; the exposure measure must be pre-determined (baseline
    period) to avoid reverse causality; vacancy data may not capture all hiring activity.
  objective: Identify and estimate the net labor demand effect of AI exposure, decomposed into a displacement
    term (−1) and a productivity offset term ((ε·ρ − 1)·π), scaled by task exposure share.
  regime: US labor market, 2010–2018 window, near-population of online vacancies; early-stage AI adoption
    where displacement effects dominate productivity effects; establishment-level cross-sectional variation
    with panel structure.
  invariants: Baseline occupational composition is fixed pre-treatment; the three AI suitability indices
    are externally constructed and independent of vacancy outcomes; the displacement term (−1) is structurally
    guaranteed by the task-based model regardless of parameter values.
failed_attempts:
- approach: Existing AI exposure indices (Felten et al. AIOI, Brynjolfsson et al. SML, Webb AI Exposure)
    used in isolation
  operator_class: prior_heuristic
  failure_class: non_identifiability_or_confounding
  why_it_failed: Each index identified tasks impacted by AI but was computed on different assumptions
    about AI capabilities and could not be directly linked to establishment-level hiring outcomes, leaving
    the causal channel from AI suitability to labor displacement unidentified.
  span: s:004
- approach: Industry-level or local labor market variation from automation studies (e.g., manufacturing
    robots)
  operator_class: prior_heuristic
  failure_class: non_identifiability_or_confounding
  why_it_failed: Prior automation studies relied on industry-level or firm-level variation that could
    not capture the task-specific nature of AI, making it impossible to separate AI's displacement effect
    from its productivity effect or rule out proxying for general digital technology exposure.
  span: s:006
- approach: Studies focused on AI-producing sectors or specific applications like security analysts
  operator_class: prior_heuristic
  failure_class: missing_observable
  why_it_failed: Prior studies examined narrow slices—AI-producing sectors or single occupations—leaving
    the broad establishment-level question of how AI exposure across diverse task structures affects hiring
    entirely unmeasured.
  span: s:006
operator_interface:
  requires:
  - A unit-level baseline composition vector over discrete task or activity categories
  - At least two independent task-level suitability scores defined on the same category taxonomy
  - A pre-treatment time window establishing baseline composition before treatment onset
  - A panel or repeated-cross-section design enabling within-unit fixed-effects identification
  produces:
  - A continuous unit-level exposure scalar computed as composition-weighted average of task-level scores
  - A regression-ready treatment variable orthogonalized against unit, sector, and geography fixed effects
  - A decomposition of net outcome change into displacement and productivity sub-terms via a structural
    identity
  conflicts_with:
  - When task-level suitability scores are forward-looking and the observation window is too short for
    latent capabilities to materialize
  - When treatment adoption is driven primarily by factors outside the task-composition channel (e.g.,
    novel business models)
operator_card:
  operator_class: causal_identification_or_iv
  abstract_form: 'Construct a continuous unit-level exposure measure by weighting task-level suitability
    scores with baseline composition shares, then identify treatment effects via within-unit fixed-effects
    regression while orthogonalizing against a competing technology-exposure proxy to isolate the specific
    signal.

    '
  before_state: 'A heterogeneous population of units, each characterized by a baseline composition vector
    over discrete task categories; a set of task-level suitability scores from multiple independent indices;
    and a single aggregate outcome variable with no unit-level treatment assignment observable.

    '
  obstacle: 'Treatment is heterogeneous and unobservable at the aggregate level; the treatment signal
    is confounded with a competing general-technology exposure that shares variance with the target exposure;
    and no direct unit-level treatment indicator exists.

    '
  transformation: '(1) Compute each unit''s exposure as the composition-weighted inner product of its
    baseline task-share vector with each task-level suitability score vector, yielding multiple independent
    exposure measures. (2) Regress changes in outcomes on the standardized exposure measure with unit,
    sector, size, and geography fixed effects. (3) Augment the regression with a competing technology-exposure
    covariate to partial out the general-digitalization channel, confirming the target signal is distinct.

    '
  invariant_exploited: 'Baseline composition is predetermined relative to the treatment window, so within-unit
    fixed effects absorb all time-invariant unobservables; the orthogonality between the target exposure
    and the competing exposure (after conditioning on fixed effects) allows clean signal separation.

    '
  cost_paid: 'Reliance on a single pre-treatment baseline window that may not capture later composition
    shifts; exclusion of treatment-generating sectors reduces sample coverage; the exposure measure explains
    only a fraction of adoption variance (adjusted R² ≈ 0.026), leaving substantial unexplained heterogeneity;
    vacancy-based measurement may not represent all hiring activity.

    '
  preconditions:
  - Baseline composition vector is measured before any treatment onset and is not itself contaminated
    by treatment
  - Task-level suitability scores are defined on a taxonomy that maps cleanly onto the unit composition
    categories
  - At least one competing technology-exposure measure exists to serve as a confound-control covariate
  - Panel or repeated-cross-section data with sufficient within-unit variation over time
  failure_modes:
  - Forward-looking suitability scores fail when the observation window is too short for latent capabilities
    to materialize, producing null or unstable estimates
  - When treatment adoption is driven by factors outside the task-composition channel (e.g., entirely
    new products or business models), the exposure measure loses explanatory power
  - When the competing technology-exposure covariate is highly collinear with the target exposure, variance
    inflation (Frisch–Waugh–Lovell) renders both coefficients imprecise
  - If baseline composition shifts during the treatment window (endogenous reclassification), the predetermined-composition
    assumption breaks and estimates are biased
sources:
- id: W4224990248
  title: 'Artificial Intelligence and Jobs: Evidence from Online Vacancies'
  url: https://doi.org/10.1086/718327
solves:
- P-artificial-intelligence-and-jobs-evidence-from-online-va
uses:
- task-weighted-exposure-index-construction
- fixed-effects-panel-regression
- baseline-composition-weighting
breaks_obstacle:
- heterogeneous-treatment-unobservable-at-aggregate-level
- confounded-treatment-signal-vs-general-digitalization
depends_on: []
combines_with: []
provenance:
  domain_engineer:
    role: eng-03
    exec_on: eng-06
    box: BoxB
    port: '19006'
    tok_s: 58.8
  clarity_editor:
    role: eng-08
    exec_on: eng-15
    box: BoxD
  operator_normalizer:
    role: eng-10
    exec_on: eng-16
    box: BoxE
  intake_triage:
    role: eng-11
    exec_on: eng-07
    box: BoxB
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
- **One-Sentence Insight:** AI-exposed establishments—those whose workers perform tasks compatible with current AI capabilities—show a rapid surge in AI-related vacancies while simultaneously reducing hiring in non-AI positions, confirming that AI adoption displaces labor in a task-based framework [s:002][s:005].
- **The Trick:** Build an establishment-level AI exposure index from baseline (2010–2012) occupational composition weighted by three independent task-level AI suitability scores, then regress changes in vacancy outcomes on this exposure measure with rich fixed effects, isolating the AI-specific labor market signal from general digitalization [s:004][s:016].
- **Counterfactual:** Without the task-based exposure index, one cannot distinguish whether AI vacancy growth reflects genuine task substitution or merely general ICT adoption; controlling for Webb's software exposure measure shows the AI signal is distinct from traditional digital technology effects [s:019].

## 1. What Was the Problem?
The labor market consequences of artificial intelligence were almost entirely unmeasured. Commentators offered contrasting visions—a "jobless future" versus "enriching human productivity"—but there was no systematic evidence on whether AI adoption had actually increased, let alone how it affected employment [s:003]. Data collection on commercial AI use had only recently commenced, and researchers lacked even basic facts on the prevalence of AI adoption versus media hype [s:003]. The core identification problem was that AI adoption is heterogeneous: it affects establishments differently depending on their task structures, so aggregate statistics would mask the real labor market impact [s:008]. Prior studies focused on AI-producing sectors or specific applications like security analysts, leaving the broad establishment-level question unanswered [s:006].

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)
Existing AI exposure indices—Felten et al.'s AI Occupational Impact measure, Brynjolfsson et al.'s Suitability for Machine Learning (SML) index, and Webb's AI Exposure score—each identified tasks impacted by AI but were computed on different assumptions about AI capabilities and could not be directly linked to establishment-level hiring outcomes [s:004]. Studies of automation's labor market effects relied on industry-level variation, local labor market effects, or firm-level variation from manufacturing robots, none of which captured the task-specific nature of AI [s:006]. The bottleneck was measurement: without establishment-level data linking task structures to hiring decisions, researchers could not separate AI's displacement effect from its productivity effect, nor could they rule out that AI measures were simply proxying for general digital technology exposure [s:019].

## 3. What Solution Worked
The authors constructed establishment-level AI exposure by combining baseline occupational composition (2010–2012) with three independent task-level AI suitability indices, using Burning Glass data covering the near-universe of online US vacancies from 2010 onwards [s:004][s:012]. They excluded AI-producing sectors (NAICS 51 and 54) to focus on AI-using firms, then regressed changes in vacancy outcomes on the exposure measure with industry, firm-size, commuting-zone, and firm fixed effects [s:016]. The theoretical model formalized the mechanism: AI advances expand the set of algorithmically performed tasks, displacing workers from those tasks (the "−1" displacement term), while a productivity effect partially offsets through output expansion depending on demand elasticity and pass-through rate [s:010]. This task-based framework, grounded in near-population vacancy data, provided the first systematic evidence linking AI suitability to establishment-level hiring changes [s:005].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)
1. **Data assembly:** Burning Glass collects vacancies from ~40,000 company websites and job boards, deduplicates them, and codes detailed skill and occupation information, covering the near-universe of online US vacancies from 2010 onwards [s:012].
2. **Exposure construction:** Each establishment's AI exposure is computed as the vacancy-weighted share of its baseline (2010–2012) occupations multiplied by an AI suitability score at the six-digit SOC level, using three independent indices (Felten et al., Webb, Brynjolfsson et al.) [s:004][s:014].
3. **Sector filtering:** AI-producing sectors (NAICS 51, information; NAICS 54, professional/business services) are excluded to isolate AI-using establishments from AI suppliers [s:014].
4. **Regression design:** Changes in outcomes (AI vacancies, skill changes, total hiring) between 2010–12 and 2016–18 are regressed on baseline AI exposure with industry, firm-size decile, commuting-zone, and firm fixed effects; the exposure measure is standardized by its weighted standard deviation [s:016].
5. **Key result — AI vacancies:** A one-standard-deviation increase in Felten et al. exposure is associated with a 15.96 percentage-point increase in AI vacancies (SE = 1.73), robust to controls [s:017].
6. **Key result — skill change:** AI exposure predicts significant negative skill changes (0.83 decline in per-vacancy frequency of previously-posted skills, SE = 0.09) and positive new-skill demands (0.95 increase, SE = 0.08) [s:021].
7. **Key result — non-AI hiring:** AI-exposed establishments show lower non-AI and overall hiring, consistent with the displacement effect dominating the productivity effect in the data window [s:005].
8. **Robustness to digital confound:** Adding Webb's software exposure measure leaves AI coefficients largely unchanged, confirming the signal is AI-specific rather than general digitalization [s:019].

## 5. Concrete Walkthrough / Core Equation

Consider a simplified two-task establishment where task 1 (data entry) is AI-exposed and task 2 (management) is not. The core displacement equation from Proposition 2 states: d ln ℓ_e = (−1 + (ε_e · ρ_e − 1) · π_e) · Exposure_e [s:010]. We verify this identity with concrete numbers: suppose the establishment has 50% of its task weight in AI-exposed tasks (Exposure = 0.5), faces a demand elasticity ε = 2, a pass-through rate ρ = 0.8, and AI delivers a 30% cost reduction in automated tasks (π = 0.3). The displacement term is −1, and the productivity term is (2 × 0.8 − 1) × 0.3 = 0.6 × 0.3 = 0.18. So d ln ℓ = (−1 + 0.18) × 0.5 = −0.41, meaning a 41% decline in non-AI labor demand [d:toy_check].

```python
# [d:toy_check]
import numpy as np

# Parameters from Proposition 2 (eq. 5) [s:010]
exposure = 0.5       # share of task weight in AI-exposed tasks
epsilon  = 2.0       # demand elasticity (>1)
rho      = 0.8       # pass-through rate
pi       = 0.3       # average percent cost reduction in AI tasks

# Core formula: d ln l_e = (-1 + (epsilon * rho - 1) * pi) * exposure
displacement = -1.0
productivity = (epsilon * rho - 1.0) * pi
d_ln_l = (displacement + productivity) * exposure

# Verify the identity step by step (use np.isclose for float safety)
assert np.isclose(productivity, 0.18), f"Productivity term should be 0.18, got {productivity}"
assert np.isclose(d_ln_l, -0.41), f"d ln l should be -0.41, got {d_ln_l}"

# Verify displacement dominates: without productivity, effect is -0.5
d_ln_l_displacement_only = displacement * exposure
assert np.isclose(d_ln_l_displacement_only, -0.50)
assert d_ln_l > d_ln_l_displacement_only, "Productivity partially offsets displacement"
```

## 6. Verification & Where It Breaks

The Felten et al. and Webb measures produce robust, consistent results across specifications, but the SML (forward-looking) index does not perform as well—likely because it captures tasks AI *could* perform rather than tasks it *currently* can, and the 2010–2018 data window is too short for future-facing capabilities to materialize [s:015][s:005]. The AI exposure measure explains only about one-quarter of the variance in AI adoption that baseline occupation shares explain (adjusted R² of 0.0256 vs. 0.10), meaning substantial heterogeneity in AI adoption remains unexplained by task structure alone [s:018]. The analysis cannot rule out that AI activity has other drivers such as new products or business models beyond task substitution [s:020]. The finding of negative hiring effects is specific to the 2014–2018 window; the authors note that human-complementary AI effects—where algorithms raise worker productivity in exposed tasks—could reverse the sign if they materialize at scale [s:011]. Finally, the establishment-level estimates rely on Burning Glass vacancy data, which may not perfectly represent all hiring activity, though its occupational and industry composition closely aligns with OES and JOLTS benchmarks [s:013].
