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
one_sentence_insight: Establishments with higher pre-2015 AI-task exposure are significantly
  cutting non-AI hiring while posting more AI-specific vacancies, confirming real
  labor displacement rather than sector reshuffling.
the_trick: Build a baseline (2010–2012) establishment-level AI exposure score by weighting
  three independent task-based indices (Felten, Webb, Brynjolfsson) against each establishment's
  pre-period occupational vacancy shares, then regress changes in vacancy outcomes
  on that pre-determined exposure with progressively richer fixed effects. Exclude
  AI-producing sectors (NAICS 51, 54) to isolate adopters, and add Webb's software-exposure
  index as a control to prove the effect is AI-specific rather than generic digitization.
counterfactual: Without the task-based exposure measure, one would conflate AI adoption
  with general digital-technology exposure; controlling for Webb's software index
  leaves AI-exposure coefficients virtually unchanged (17.47 vs. 16.87), confirming
  specificity. Without establishment-level online vacancy data at fine occupational
  granularity, the rapid heterogeneous shifts in skill demand driven by AI adoption
  would remain invisible to traditional surveys.
enabling_conditions:
- Near-universe panel of online US vacancies from Burning Glass (2010 onward) with
  establishment identity, six-digit SOC occupation codes, and skill-level text at
  sufficient scale
- Three independent task-based AI exposure indices (Felten et al., Webb, Brynjolfsson
  et al.) computed at the occupation level, enabling cross-validation
- Pre-determined baseline occupational shares (2010–2012) that are uncorrelated with
  subsequent AI adoption shocks, enabling quasi-experimental identification
- Ability to exclude AI-producing sectors (NAICS 51, 54) to cleanly separate AI suppliers
  from AI adopters
problem_structure:
  objects: Establishments indexed by e, each with a baseline occupational mix (2010–2012
    vacancy shares across six-digit SOC codes), a task-based AI exposure score aggregated
    from three independent indices, and time-varying vacancy outcomes (AI vs. non-AI
    postings, skill composition).
  unknown: The causal effect β of AI exposure on changes in establishment-level hiring
    outcomes—specifically the displacement of non-AI vacancies and reallocation of
    skill demand—between two time windows (2010–2012 vs. 2016–2018).
  constraints: AI adoption is not randomly assigned; naive comparisons are confounded
    by pre-existing differences in industry, firm size, and local labor markets. Exposure
    must be measured at the task level and aggregated through occupational structure.
    Baseline exposure must be predetermined (pre-2015) to avoid reverse causality.
    AI-producing sectors must be excluded to isolate adopters.
  objective: Identify and estimate the causal displacement effect of AI on non-AI
    labor demand at the establishment level, validated against generic digitization,
    and connect the empirical pattern to a task-based production model where displacement
    and productivity effects scale proportionally to exposure.
  regime: US labor market, 2010–2018, establishment-level panel drawn from near-universe
    online vacancy data; cross-sectional variation across commuting zones, industries,
    and firm sizes with within-firm longitudinal comparison.
  invariants: Baseline (2010–2012) occupational shares are fixed and pre-determined;
    the AI exposure score is constructed solely from pre-period data and does not
    absorb post-period shocks. The task-based production model implies displacement
    and productivity effects scale linearly with exposure, providing a structural
    anchor for the reduced-form estimates.
failed_attempts:
- approach: Industry-level automation studies (e.g., Graetz and Michaels 2019) applied
    to AI
  operator_class: prior_heuristic
  failure_class: non_identifiability_or_confounding
  why_it_failed: Industry-level variation cannot isolate AI-specific effects from
    broader sector trends; far fewer studies examined AI specifically, and industry
    aggregation masks the establishment-level heterogeneity in occupational exposure
    that drives displacement.
  span: s:006
- approach: Existing AI indices (Felten, Webb, Brynjolfsson) used without linking
    to establishment-level hiring outcomes
  operator_class: prior_heuristic
  failure_class: missing_observable
  why_it_failed: Each index was computed on different assumptions about AI capabilities
    and had never been connected to actual establishment-level hiring data, leaving
    a gap between theoretical task exposure and observed labor-market outcomes.
  span: s:004
- approach: Traditional survey-based data sources for measuring AI-driven skill demand
    shifts
  operator_class: prior_heuristic
  failure_class: missing_observable
  why_it_failed: Traditional surveys could not capture the near-universe of hiring
    activity at fine occupational and skill granularity, missing the rapid heterogeneous
    shifts in skill demand that characterize AI adoption in real time.
  span: s:012
- approach: Naive comparison of AI-using vs. non-AI-using establishments without pre-determined
    exposure controls
  operator_class: prior_heuristic
  failure_class: non_identifiability_or_confounding
  why_it_failed: AI adoption is not randomly assigned across firms, so naive comparisons
    are confounded by pre-existing differences in industry, firm size, and local labor
    markets, making it impossible to attribute hiring changes causally to AI exposure.
  span: s:016
operator_interface:
  requires:
  - A pre-treatment baseline period with stable unit-level composition shares (occupational,
    product, or task mix) that can serve as predetermined weights
  - A panel dataset linking unit identity to fine-grained activity codes at sufficient
    scale to compute composition-weighted exposure scores
  - At least two independent exposure indices built on different assumptions, enabling
    cross-validation of the exposure measure
  - Exclusion of units that produce the treatment technology, to isolate adopters
    from suppliers
  produces:
  - A quasi-experimental treatment-intensity measure (baseline exposure score) uncorrelated
    with post-treatment shocks conditional on fixed effects
  - Decomposition of aggregate outcome change into displacement and productivity components
    proportional to exposure
  - Robustness evidence distinguishing treatment-specific effects from generic confounders
    via orthogonal control indices
  conflicts_with:
  - When baseline composition shares are themselves on a differential pre-trend, the
    predetermined-exposure assumption fails and estimates are confounded by selection
  - When the treatment index is forward-looking (captures future rather than current
    capability), the realized-treatment link breaks and estimates lose robustness
  - When displacement is fully offset by reallocation across units, the operator detects
    no aggregate-level signal despite establishment-level effects
operator_card:
  operator_class: causal_identification_or_iv
  abstract_form: 'Construct a predetermined, composition-weighted treatment-intensity
    score from a baseline period, then regress post-period outcome changes on that
    score with progressively richer fixed effects and orthogonal nuisance controls
    to isolate a treatment-specific causal effect from confounded adoption.

    '
  before_state: 'A panel of units observed at two time points, each with a known baseline
    composition over fine-grained activity categories, and a set of candidate treatment-exposure
    indices computed at the category level but not yet linked to unit-level outcomes.
    Treatment adoption is non-random and confounded by unit characteristics.

    '
  obstacle: 'Treatment adoption is endogenous—units that adopt differ systematically
    in pre-existing characteristics—so naive comparisons conflate treatment effects
    with selection. Additionally, the treatment may be confounded with a broader technological
    shift, making it impossible to attribute effects to the specific treatment without
    an orthogonal control.

    '
  transformation: '(1) Aggregate category-level exposure indices to unit level using
    baseline-period composition shares as fixed weights, yielding a predetermined
    intensity measure. (2) Exclude units that produce the treatment to isolate adopters.
    (3) Regress changes in outcomes on the predetermined intensity with progressively
    richer fixed effects (industry, size, geography, unit). (4) Add an orthogonal
    nuisance-exposure index as an additional control to verify specificity.

    '
  invariant_exploited: 'Temporal precedence invariance: baseline-period composition
    shares are fixed before any post-treatment shock, so the exposure score is uncorrelated
    with future unit-level shocks conditional on fixed effects—functioning as a continuous
    instrumental variable whose exclusion restriction is tested by the orthogonal
    nuisance control.

    '
  cost_paid: 'Requires a sufficiently long and granular panel to compute stable baseline
    composition shares; excludes treatment-producing units (reducing sample); assumes
    no differential pre-trends in composition shares; the orthogonal nuisance control
    absorbs some genuine treatment variance if the two indices are correlated, potentially
    attenuating estimates.

    '
  preconditions:
  - Baseline period must be long enough to produce stable composition-share estimates
    per unit
  - At least two independent exposure indices on different theoretical assumptions
    must be available for cross-validation
  - Treatment-producing units must be identifiable and excludable
  - Outcome variables must be measurable at both time points with consistent unit
    identity
  failure_modes:
  - Units with high baseline exposure were already on differential growth trajectories
    before the baseline period, violating the predetermined-exposure assumption
  - The exposure index is forward-looking rather than capability-based, so it measures
    potential rather than realized treatment and produces non-robust estimates
  - Treatment effects are fully mediated by cross-unit reallocation, making them invisible
    at the aggregate level despite being detectable at the unit level
  - The orthogonal nuisance control is highly correlated with the primary exposure
    index, making it impossible to distinguish treatment-specific from generic effects
sources:
- id: W4224990248
  title: 'Artificial Intelligence and Jobs: Evidence from Online Vacancies'
  url: https://doi.org/10.1086/718327
solves:
- P-artificial-intelligence-and-jobs-evidence-from-online-va
uses:
- task-based-exposure-index-construction
- baseline-period-fixed-effect-identification
- multi-index-robustness-validation
breaks_obstacle:
- confounded-treatment-adoption
- aggregate-level-invisibility-of-displacement
depends_on:
- id: W2149530077
  span: s:011
- id: W2145038697
  span: s:011
- id: W2123627601
  span: s:011
- id: PMC-9605864
  span: s:011
- id: W2887416572
  span: s:011
- id: ARXIV-2110.02755
  span: s:011
combines_with: []
provenance:
  memory_snapshot_sha: 00090290309b
  domain_engineer:
    role: eng-03
    exec_on: eng-03
    box: BoxA
    port: '19003'
    tok_s: 64.64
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
    exec_on: eng-06
    box: BoxB
  faithfulness_auditor:
    role: eng-18
    exec_on: eng-17
    box: BoxE
    score: 5
  blind_critic:
    role: eng-16
    exec_on: eng-16
    box: BoxE
    score: 5
---

## 0. One-Sentence Insight & The Trick

- **One-Sentence Insight:** Establishments whose pre-2015 occupational mix is compatible with AI capabilities are significantly reducing hiring in non-AI positions, even as they post more AI-specific vacancies, revealing a real labor-displacement effect rather than mere sector reshuffling [s:005].
- **The Trick:** Build a baseline (2010–2012) establishment-level AI exposure score from three independent task-based indices (Felten et al., Webb, Brynjolfsson et al.), then regress changes in vacancy outcomes on that pre-determined exposure while controlling for industry, firm size, commuting zone, and firm fixed effects—turning a static occupational taxonomy into a quasi-experimental identification strategy [s:016].
- **Counterfactual:** Without the task-based exposure measure, one would conflate AI adoption with general digital-technology exposure; the authors show that controlling for Webb's "software" exposure index leaves AI-exposure coefficients virtually unchanged (17.47 vs. 16.87), confirming the effect is specific to AI rather than generic digitization [s:019].

## 1. What Was the Problem?

The labor-market consequences of artificial intelligence were almost entirely unmeasured before this work. Commentators ranged from dystopian predictions of a "jobless future" to optimistic claims about productivity enrichment, but systematic evidence on whether AI adoption had actually increased—and whether it displaced workers—was absent [s:003]. Data collection on commercial AI use had only recently begun, and no one knew whether the media frenzy reflected real deployment or mere hype [s:003]. The core empirical problem was identification: AI adoption is not randomly assigned across firms, so naive comparisons between AI-using and non-AI-using establishments would be confounded by pre-existing differences in industry, firm size, and local labor markets [s:016]. Furthermore, AI is not a single technology but a bundle of capabilities applicable to different tasks, meaning exposure must be measured at the task level and aggregated to the establishment level through its occupational structure [s:004].

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)

Prior work suffered from three compounding limitations. First, studies of automation and labor markets had focused on industry-level variation (e.g., Graetz and Michaels, 2019), local labor market effects, or firm-level variation from robotics, but there were far fewer studies examining AI specifically [s:006]. Second, existing AI indices—Felten et al.'s AI Occupational Impact, Brynjolfsson et al.'s Suitability for Machine Learning, and Webb's AI Exposure score—were each computed on different assumptions about AI capabilities and had never been linked to establishment-level hiring outcomes [s:004]. Third, the available data sources could not capture the near-universe of hiring activity at fine occupational and skill granularity; traditional surveys missed the rapid, heterogeneous shifts in skill demand that characterize AI adoption [s:012]. The bottleneck was not theoretical but empirical: no dataset combined establishment identity, detailed occupation codes, and skill-level text information at sufficient scale to trace how AI-exposed firms were changing their labor demand in real time [s:013].

## 3. What Solution Worked

The authors deployed Burning Glass data—the near-universe of online US vacancies from 2010 onward, scraped from roughly 40,000 company websites and job boards with deduplication—to construct establishment-level panels with detailed occupation and skill coding [s:012]. They computed three independent AI exposure measures at the six-digit SOC occupation level and aggregated them to establishments using baseline 2010–2012 occupational shares [s:014]. The regression specification (Equation 6) relates changes in outcomes (AI vacancies, skill changes, total hiring) between 2010–2012 and 2016–2018 to baseline AI exposure, with industry, firm-size, commuting-zone, and firm fixed effects [s:016]. Crucially, they excluded AI-producing sectors (NAICS 51 and 54) to isolate AI-using firms, and they controlled for Webb's "software" exposure to rule out generic digitization as the driver [s:019]. The theoretical backbone is a task-based production model where AI advances expand the set of algorithmically performable tasks, with displacement and productivity effects scaling proportionally to establishment AI exposure [s:010].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)

1. **Construct baseline AI exposure:** For each establishment, compute a weighted average of occupation-level AI scores using 2010–2012 vacancy shares as weights, yielding a pre-determined exposure measure uncorrelated with subsequent shocks [s:016].
2. **Exclude AI producers:** Drop establishments in NAICS 51 (information) and NAICS 54 (professional/business services) to avoid conflating AI suppliers with AI adopters [s:014].
3. **Regress outcome changes on exposure:** Estimate β in Δy_{e,t−t₀} = α + β·AI_{e,t₀} + controls + ε, where Δy captures changes in AI vacancies, non-AI vacancies, or skill composition between 2010–2012 and 2016–2018 [s:016].
4. **Add progressively richer controls:** Move from industry-only to firm-size decile, commuting-zone, three-digit NAICS, and finally full firm fixed effects; the AI-exposure coefficient remains robust (e.g., 15.96 → 13.82 → 9.19 as controls tighten) [s:017].
5. **Validate against software exposure:** Add Webb's software-exposure measure as an additional control; AI-exposure coefficients barely move (16.87 → 17.47), confirming specificity to AI rather than generic digitization [s:019].
6. **Trace skill-level reallocation:** Show that AI-exposed establishments post significantly fewer previously-listed skills (coefficient 0.83 decline, se = 0.09) and significantly more new or previously-rare skills (coefficient 0.95 increase, se = 0.08) [s:021].
7. **Link to theory:** The displacement effect (−1 term) and productivity effect ((ε·ρ − 1)·π term) in Proposition 2 scale proportionally to exposure, matching the empirical pattern of reduced non-AI hiring at exposed establishments [s:010].

## 5. Concrete Walkthrough / Core Equation

Consider a simplified two-task establishment where task 1 is AI-exposed (γ_a increases) and task 2 is not. The key identity from Proposition 2 is: d ln ℓ_e = (−1 + (ε_e · ρ_e − 1) · π_e) · Exposure_e [s:010]. We verify this algebraically with sympy. [d:toy_check]

```python
# [d:toy_check]
import sympy as sp

# Define symbolic variables
eps, rho, pi, exposure = sp.symbols('epsilon rho pi exposure', positive=True)

# Proposition 2: d ln l_e = (-1 + (eps*rho - 1)*pi) * exposure
displacement = -1
productivity = (eps * rho - 1) * pi
dl_formula = (displacement + productivity) * exposure

# Instantiate with concrete values: eps=2, rho=0.5, pi=0.3, exposure=0.4
vals = {eps: 2, rho: sp.Rational(1,2), pi: sp.Rational(3,10), exposure: sp.Rational(2,5)}
result = dl_formula.subs(vals)

# Manual check: (-1 + (2*0.5 - 1)*0.3) * 0.4 = (-1 + 0*0.3)*0.4 = -0.4
assert result == sp.Rational(-2, 5), f"Expected -2/5, got {result}"

# Second check with different params: eps=3, rho=0.6, pi=0.5, exposure=0.2
vals2 = {eps: 3, rho: sp.Rational(3,5), pi: sp.Rational(1,2), exposure: sp.Rational(1,5)}
result2 = dl_formula.subs(vals2)
# (-1 + (3*0.6 - 1)*0.5)*0.2 = (-1 + 0.8*0.5)*0.2 = (-1+0.4)*0.2 = -0.12
assert result2 == sp.Rational(-3, 25), f"Expected -3/25, got {result2}"
print("Proposition 2 identity verified.")
```

[d:toy_check]

## 6. Verification & Where It Breaks

The Felten et al. and Webb measures produce robust, consistently negative estimates of AI exposure on non-AI hiring, with the Felten measure explaining more than one-quarter of the AI adoption variance attributable to baseline occupation structures (adjusted R² of 0.0256 vs. 0.10 for full occupation shares) [s:018]. The software-exposure robustness check confirms specificity: adding Webb's software index as a control barely shifts AI-exposure coefficients, ruling out generic digitization as the driver [s:019]. However, the SML (Suitability for Machine Learning) index from Brynjolfsson et al. does not produce robust results—consistent with its forward-looking design that captures tasks AI *could* perform rather than tasks it *currently* can [s:015]. The approach also breaks down at the aggregate level: the authors find no discernible relationship between AI exposure and aggregate employment or wages at the industry or occupation level, meaning displacement is visible at the establishment level but may be offset by reallocation across establishments [s:002]. The identification strategy assumes baseline exposure is uncorrelated with future shocks beyond industry and firm controls, which could be violated if AI-exposed establishments were already on differential growth trajectories before 2010 [s:016].
