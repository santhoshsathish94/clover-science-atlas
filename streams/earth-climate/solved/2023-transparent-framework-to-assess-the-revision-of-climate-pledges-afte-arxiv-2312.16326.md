---
schema_version: '2.1'
id: ARXIV-2312.16326
kind: solved_problem
title: Transparent framework to assess the revision of climate pledges after the first
  Global Stocktake
year: 2023
streams:
- earth-climate
solved_by: Human
epistemic_status: replicated
distillation_status: trusted
source_tier: A
license: arXiv-OA
source_sha256: 9d607f7dbd2366f21179dd11fced0ba9b311cc6733ad27ff011bbc0ec7e6e712
one_sentence_insight: Overshooting 1.5 °C is unavoidable under current pledges, requiring
  strategies to limit further overshoot and ultimately reduce warming toward 1.5 °C.
the_trick: The paper converts heterogeneous national pledges into comparable CO₂-equivalent
  pathways by combining GWP-based aggregation, TCRE, and Zero Emissions Commitment,
  then cross-checks the result with reduced-complexity models. This creates a traceable
  bridge from national pledges to cumulative CO₂-equivalent emissions, temperature
  response, and policy-relevant overshoot assessment.
counterfactual: Without this transparent country-level scenario framework, the temperature
  effect of revising pledges after the first Global Stocktake would be harder to trace,
  compare, and connect to concrete policy options such as net-zero timing, methane
  pledges, and land-use action.
enabling_conditions:
- GWP-based aggregation of short-lived and long-lived climate forcers into comparable
  CO₂-equivalent emissions
- TCRE linear relationship linking cumulative CO₂-equivalent emissions to temperature
  change
- Zero Emissions Commitment adjustment for long-term temperature evolution after net-zero
- Cross-validation against reduced-complexity models (ACC2 and AR5 impulse response
  function)
- Transparent separation of CO₂, CH₄, N₂O, and land-use land-cover-change contributions
problem_structure:
  objects: Nationally Determined Contributions and Long-Term Strategies expressed
    as heterogeneous emission targets (CO₂, CH₄, N₂O, land-use fluxes), each with
    conditional or unconditional ranges, net-zero timing, and methane or land-use
    commitments.
  unknown: Global mean temperature change by 2100 implied by the collective set of
    national pledges, and the temperature effect of specific pledge revisions (enhanced,
    delayed, methane-expanded, or land-use-reinterpreted scenarios).
  constraints: Pledges mix near-term targets, net-zero targets, methane actions, land-use
    commitments, and conditional versus unconditional ranges; GWP100 aggregation is
    required by the Paris Agreement rulebook; methane pledges must not be double-counted
    against NDC reductions; implementation gaps (missing near-term targets or delayed
    net-zero) shift outcomes.
  objective: Determine the end-of-century warming implied by current and revised pledges,
    identify which pledge revisions could change the outcome, and quantify whether
    supplementary carbon dioxide removal or solar radiation management is needed under
    different Paris Agreement interpretations.
  regime: Global aggregate climate policy assessment at decadal-to-century timescales,
    operating in the regime where cumulative CO₂-equivalent emissions map approximately
    linearly to peak warming via TCRE, with post-net-zero adjustment governed by ZEC.
  invariants: Cumulative CO₂-equivalent emissions determine peak warming through TCRE
    regardless of the emission pathway shape; ZEC provides a fixed long-term adjustment
    after net-zero; GWP-based aggregation preserves comparability across greenhouse
    gas species within the Paris rulebook context.
failed_attempts:
- approach: Pre-COP28 studies modeling future emissions and temperatures to assess
    pledges before the first Global Stocktake concluded
  operator_class: prior_heuristic
  failure_class: asymptotic_or_regime_breakdown
  why_it_failed: Recent studies before COP28 mostly modeled future emissions and temperatures
    to assess pledges before the first Global Stocktake concluded, meaning they could
    not capture the post-GST policy revision context or the full set of updated national
    pledges.
  span: s:005
- approach: Earlier work evaluating pledges up to around COP26
  operator_class: prior_heuristic
  failure_class: asymptotic_or_regime_breakdown
  why_it_failed: Earlier work evaluated pledges only up to around COP26, leaving a
    gap in assessing the temperature effect of pledge revisions after the first Global
    Stocktake.
  span: s:005
- approach: Integrated Assessment Model community country pathways without a standardized
    methodological framework
  operator_class: prior_heuristic
  failure_class: non_identifiability_or_confounding
  why_it_failed: The Integrated Assessment Model community produced country pathways
    with more detailed approaches but called for a standardized methodological framework
    for national scenarios, meaning heterogeneous methods made cross-country comparison
    and traceability of pledge-to-temperature effects unreliable.
  span: s:007
- approach: Direct comparison of heterogeneous national pledges mixing near-term targets,
    net-zero targets, methane actions, and conditional ranges
  operator_class: prior_heuristic
  failure_class: expressiveness_bottleneck
  why_it_failed: National pledges mixed near-term targets, net-zero targets, methane
    actions, land-use commitments, and conditional or unconditional ranges, making
    their climate effect hard to compare in one transparent chain without a unifying
    conversion framework.
  span: s:005
operator_interface:
  requires:
  - A set of heterogeneous agent-level commitment targets expressed in mixed units
    (near-term reductions, net-zero dates, short-lived forcer actions, conditional
    vs unconditional ranges)
  - A linear or near-linear cumulative-emissions-to-temperature proportionality coefficient
    with known uncertainty range
  - A weighting function (e.g., GWP-based) to convert short-lived and long-lived forcers
    into a common scalar currency
  - A post-net-zero adjustment term capturing residual temperature drift after emissions
    reach zero
  produces:
  - A comparable scalar cumulative-equivalent emissions pathway per agent, traceable
    to individual commitment components
  - An aggregate temperature projection with uncertainty band, decomposable by gas
    and sector
  - A policy-relevant overshoot assessment (peak temperature, timing, and required
    supplementary action)
  conflicts_with:
  - When commitments are treated as fully realized but implementation falls short
    (e.g., 10% near-term miss or 10-year net-zero delay)
  - When short-lived forcer actions are double-counted across overlapping pledge categories
  - When the target temperature threshold is strictly non-overshoot and no supplementary
    mitigation lever is available
operator_card:
  operator_class: problem_reduction_or_unified_interface
  abstract_form: 'Reduce a heterogeneous multi-agent, multi-variable commitment set
    into a single comparable scalar currency via weighted aggregation, then map cumulative
    scalar totals to a shared outcome variable through a linear proportionality relation
    with an additive post-completion adjustment, cross-validated against an independent
    reduced-complexity model.

    '
  before_state: 'A collection of heterogeneous agent-level targets expressed in incompatible
    units (near-term percentage cuts, dated net-zero goals, short-lived forcer actions,
    conditional/unconditional ranges, land-use commitments), with no common scalar
    metric and no traceable link from individual targets to a shared aggregate outcome.

    '
  obstacle: 'The structural incomparability of multi-dimensional, multi-gas, multi-timescale
    commitments prevents direct aggregation into a single outcome projection; each
    agent''s pledge mixes near-term and long-term levers, conditional and unconditional
    ranges, and different forcer types, so no straightforward summation yields a meaningful
    aggregate outcome estimate.

    '
  transformation: '(1) Convert each agent''s heterogeneous forcer-specific targets
    into a common scalar currency using a fixed weighting function. (2) Sum scalar
    equivalents across agents and time to obtain cumulative scalar totals. (3) Map
    cumulative totals to the shared outcome variable via a linear proportionality
    coefficient. (4) Add a post-completion adjustment term for residual drift after
    the driving quantity reaches zero. (5) Cross-check the result against an independent
    reduced-complexity model.

    '
  invariant_exploited: 'Near-linear proportionality between cumulative scalar-equivalent
    emissions and peak temperature change (the transient climate response to cumulative
    emissions is approximately constant over policy-relevant timescales), enabling
    dimension reduction from a multi-gas, multi-agent, multi-timescale problem to
    a single cumulative scalar.

    '
  cost_paid: 'Linearity approximation of the emissions-to-temperature relation (ignores
    non-linear carbon-cycle feedbacks at extreme forcing levels); weighting-function
    choice (e.g., GWP100 vs GWP*) introduces a normative dependency; post-completion
    adjustment adds a small but uncertain additive term; cross-validation requires
    a second independent model.

    '
  preconditions:
  - A linear or near-linear cumulative-emissions-to-outcome proportionality holds
    over the relevant range of cumulative totals
  - A consistent weighting function is chosen and applied uniformly across all agents
    and forcer types
  - Agent-level targets are specified with enough detail to decompose into forcer-specific
    and time-resolved components
  - The post-completion adjustment term is bounded and small relative to the main
    proportionality contribution
  failure_modes:
  - Non-linear regime shifts in the outcome variable (e.g., tipping-point activation)
    invalidate the linear proportionality assumption
  - Double-counting of overlapping commitment components across agents or categories
    inflates the aggregate scalar
  - Implementation gaps between stated targets and realized actions cause systematic
    overestimation of ambition
  - The weighting function choice (e.g., GWP100 vs GWP*) materially changes the ranking
    of agent contributions, making the scalar currency policy-dependent rather than
    physically neutral
sources:
- id: ARXIV-2312.16326
  title: Transparent framework to assess the revision of climate pledges after the
    first Global Stocktake
  url: https://arxiv.org/abs/2312.16326
solves:
- P-transparent-framework-to-assess-the-revision-of-climate-
uses:
- cumulative-emissions-to-temperature-proportionality
- global-warming-potential-weighted-aggregation
- zero-emissions-commitment-post-net-zero-adjustment
- reduced-complexity-model-cross-validation
breaks_obstacle:
- heterogeneous-pledge-comparability
- multi-gas-emission-aggregation-opacity
- policy-to-temperature-traceability-gap
depends_on: []
combines_with: []
provenance:
  domain_engineer:
    role: eng-07
    exec_on: eng-19
    box: BoxE
    port: '19019'
    tok_s: 55.21
  clarity_editor:
    role: eng-08
    exec_on: eng-08
    box: BoxC
  operator_normalizer:
    role: eng-10
    exec_on: eng-09
    box: BoxC
  intake_triage:
    role: eng-11
    exec_on: eng-12
    box: BoxD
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
experimental_model: physical_or_computational_experiment
---

## 0. One-Sentence Insight & The Trick
- **One-Sentence Insight:** Overshooting 1.5 °C is unavoidable under current pledges, requiring strategies to limit further overshoot and ultimately reduce warming toward 1.5 °C [s:003][s:004].
- **The Trick:** The paper converts heterogeneous national pledges into comparable CO₂-equivalent pathways by combining GWP-based aggregation, TCRE, and Zero Emissions Commitment, then cross-checks the result with reduced-complexity models [s:007].
- **Counterfactual:** Without this transparent country-level scenario framework, the temperature effect of revising pledges after the first Global Stocktake would be harder to trace, compare, and connect to concrete policy options such as net-zero timing, methane pledges, and land-use action [s:003][s:007][s:028].

## 1. What Was the Problem?
The problem was to assess how future revisions of climate pledges after the first Global Stocktake would affect global warming, using a simple and transparent framework for developing country-level emission and temperature scenarios [s:003]. The Paris Agreement relies on Nationally Determined Contributions and Long-Term Strategies, whose collective ambition is to hold warming well below 2 °C and pursue efforts toward 1.5 °C [s:005]. The paper’s baseline showed that current pledges with unconditional targets lead to global warming of 1.96 (1.39–2.6) °C by 2100 [s:003]. The policy question was therefore not only “what do pledges say?” but “what warming do they imply, and which pledge revisions could change the outcome?” [s:003][s:029].

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)
The bottleneck was that national pledges mixed near-term targets, net-zero targets, methane actions, land-use commitments, and conditional or unconditional ranges, making their climate effect hard to compare in one transparent chain [s:005][s:013][s:015][s:016]. Recent studies before COP28 mostly modeled future emissions and temperatures to assess pledges before the first Global Stocktake concluded, while earlier work evaluated pledges up to around COP26 [s:005]. The Integrated Assessment Model community produced country pathways with more detailed approaches and called for a standardized methodological framework for national scenarios [s:007]. The missing piece was a traceable bridge from national pledges to cumulative CO₂-equivalent emissions, temperature response, and policy-relevant overshoot assessment [s:007][s:024].

## 3. What Solution Worked
The solution was a transparent TCRE+GWP+ZEC framework that converts emissions of short-lived and long-lived climate forcers into CO₂-equivalent emissions, relates cumulative CO₂-equivalent emissions to temperature change, and incorporates long-term temperature adjustment after net-zero [s:007]. The method was supplemented and supported by the reduced-complexity climate model ACC2 and the AR5 impulse response function [s:007]. The paper applied the framework to current pledges, enhanced pledges, delayed pledges, methane expansion, and land-use interpretations [s:013][s:014][s:016][s:018]. It then explored whether novel carbon dioxide removal and solar radiation management could comply with different interpretations of the Paris temperature objective [s:024][s:025].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)
1. Build country-level emissions and temperature pathways from pledges, including CO₂, CH₄, and N₂O, with land-use land-cover-change fluxes shown separately in the projection [s:009].  
2. Aggregate greenhouse gases using GWP100 for the Paris Agreement rulebook context, while the method description also identifies GWP* and GWP100 as established concepts for converting short-lived and long-lived climate forcers into CO₂-equivalent emissions [s:007][s:009].  
3. Convert cumulative CO₂-equivalent emissions into temperature change using TCRE, then add long-term adjustment after net-zero using ZEC [s:007].  
4. Cross-check the TCRE+GWP+ZEC temperature response against ACC2 and AR5 impulse response function calculations [s:007][s:011].  
5. Test enhanced and delayed pledges, including conditional versus unconditional targets, methane expansion, net-zero timing, and land-use interpretations [s:013][s:014][s:016][s:018].  
6. Quantify whether supplementary carbon dioxide removal or solar radiation management is needed under different Paris Agreement interpretations [s:024][s:025].

## 5. Concrete Walkthrough / Core Equation
Core relation: temperature change is approximated as cumulative CO₂-equivalent emissions multiplied by TCRE, with a ZEC adjustment after net-zero [s:007]. For a toy country, suppose annual CO₂-equivalent emissions are 10, 8, 6, and 4 GtCO₂eq/yr over four years, so cumulative emissions are 28 GtCO₂eq [d:toy_check]. If TCRE is 0.45 °C per 1000 GtCO₂, the direct warming is 28 × 0.45 / 1000 = 0.0126 °C [d:toy_check]. If ZEC adds 0.0004 °C after net-zero, the toy total is 0.0130 °C [d:toy_check]. This mirrors the paper’s logic of linking cumulative CO₂-equivalent emissions to temperature through TCRE and ZEC, while the paper’s full country pathways are evaluated with the transparent framework and cross-checked with ACC2 and IRF [s:007][s:011][d:toy_check].

```python
# [d:toy_check]
import numpy as np

# Toy annual emissions in GtCO2eq/yr; deterministic values only [d:toy_check]
annual_emissions = np.array([10.0, 8.0, 6.0, 4.0])

# Toy TCRE and ZEC values for arithmetic verification [d:toy_check]
tcre_c_per_1000gt = 0.45
zec_c = 0.0004

cumulative_emissions = float(np.sum(annual_emissions))
direct_warming = cumulative_emissions * tcre_c_per_1000gt / 1000.0
total_warming = direct_warming + zec_c

assert cumulative_emissions == 28.0
assert abs(direct_warming - 0.0126) < 1e-12
assert abs(total_warming - 0.0130) < 1e-12
```

## 6. Verification & Where It Breaks
Verification used multiple layers: the TCRE+GWP+ZEC temperature response was compared with ACC2 and AR5 impulse response function results, and the paper reports comparable end-of-century projections under unconditional and conditional pledges [s:007][s:011]. The framework also separates CO₂, CH₄, N₂O, and land-use land-cover-change contributions, making the emissions pathway traceable rather than a single opaque aggregate [s:009]. It breaks if pledges are treated as fully realized when implementation is weaker, because missing near-term targets by 10% or delaying net-zero targets by 10 years could each add 0.1 °C to end-of-century warming [s:029]. It also breaks if methane pledges are double-counted, since the paper keeps the baseline conservative by treating GMP as part of, not additional to, CO₂-equivalent reduction in NDCs [s:018]. Finally, it cannot make 1.5 °C overshoot-free without near-term solar radiation management, given the paper’s assessment that achieving 1.5 °C without overshoot is not feasible even with supplementary strategies [s:003][s:025][s:029].
