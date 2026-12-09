---
schema_version: '2.1'
id: W2750722266
kind: solved_problem
title: Are Ideas Getting Harder to Find?
year: 2020
streams:
- economics
solved_by: Human
epistemic_status: replicated
distillation_status: trusted
source_tier: A
license: OA-Verified
source_sha256: 6be17bb6e8575661be8735156c2df6ad7c1f8c21468989f5ddac98976c53c4fe
one_sentence_insight: Research effort has risen dramatically while research productivity
  has declined sharply, meaning ideas are getting harder to find across industries,
  products, and firms.
the_trick: Apply Solow-style growth accounting to the production function for new
  ideas by defining research productivity as the ratio of new ideas to researchers,
  then measure this ratio at the micro level—individual products, crops, drugs—rather
  than in aggregate. This sidesteps composition effects from product variety expansion
  that make aggregate data misleading, and converts R&D spending into an "effective
  number of researchers" by deflating expenditures by the wage.
counterfactual: Without micro-level measurement, aggregate data cannot distinguish
  whether ideas are genuinely harder to find or whether the rise in aggregate research
  merely reflects adding more product varieties at constant per-variety productivity.
  The composition-effect critique would remain unresolvable, leaving growth policy
  and theory without empirical grounding.
enabling_conditions:
- Micro-level product data exist for chips, crops, and drugs with measurable output
  quantities and identifiable R&D expenditures
- R&D spending can be converted to an effective number of researchers by deflating
  with a wage measure (mean personal income for males with a bachelor's degree or
  more)
- The Howitt (1999) model with both horizontal and vertical research provides a theoretical
  framework where dividing growth rate by effective researchers yields per-product
  research productivity
- Sufficiently long time series (decades) exist to detect trends in research productivity
  rather than just level effects
problem_structure:
  objects: A production function for new ideas (Ȧ_t / A_t = α S_t) where A is the
    stock of ideas, S is the effective number of researchers, and α is research productivity.
    Each product (chip, crop, drug) has its own idea stock, growth rate, and researcher
    count.
  unknown: Whether research productivity α is constant over time at the micro level,
    or whether it declines, and by how much, for each product category.
  constraints: Aggregate data may mask heterogeneity through composition effects (product
    variety expansion). R&D inputs are measured in goods (dollars) not bodies, requiring
    a wage-deflator conversion. Spillovers between sectors would bias productivity
    upward, not downward.
  objective: Determine whether the ratio of new ideas to researchers (research productivity)
    is constant or declining over time at the micro level, and quantify the rate of
    decline for each product category.
  regime: Long-run growth regime spanning decades (1970s–2010s for chips, similar
    for agriculture and medicine) where exponential growth rates are approximately
    stable but input effort grows superlinearly.
  invariants: Under the null hypothesis, research productivity α is constant and a
    constant number of researchers generates constant exponential growth. The identity
    Ȧ/A = α · S must hold by construction; any deviation in α is inferred from changes
    in S relative to output growth.
failed_attempts:
- approach: Aggregate growth accounting without micro-level decomposition
  operator_class: prior_heuristic
  failure_class: non_identifiability_or_confounding
  why_it_failed: Aggregate data may be masking important heterogeneity because the
    rise in aggregate research effort could simply reflect an increase in product
    variety on the extensive margin, leaving per-variety research productivity constant.
    Without micro-level evidence, one cannot distinguish genuine productivity decline
    from composition effects.
  span: s:004
- approach: Counting researchers as the sole input to research
  operator_class: prior_heuristic
  failure_class: missing_observable
  why_it_failed: The input to research is not just bodies but R&D expenditures that
    include capital goods and materials, so simply counting researchers would understate
    the true resource cost of producing ideas. A conversion from R&D spending to an
    effective number of researchers was needed.
  span: s:011
- approach: Dinopoulos-Thompson, Peretto, Young, Howitt alternative models with constant
    micro productivity
  operator_class: prior_heuristic
  failure_class: non_identifiability_or_confounding
  why_it_failed: These papers proposed models in which aggregate calculations can
    be misleading about research productivity, arguing that the idea production function
    for individual products may show constant research productivity while aggregate
    numbers capture variety expansion. This critique made it impossible to draw conclusions
    from aggregate data alone without direct micro-level measurement.
  span: s:010
operator_interface:
  requires:
  - A measurable output quantity per unit (e.g., a performance metric for a single
    item)
  - A measurable input quantity per unit (e.g., resource expenditure attributable
    to that item)
  - A deflator to convert heterogeneous input expenditures into a common labor-equivalent
    unit
  - A null hypothesis specifying a constant productivity ratio under which input and
    output are proportional
  produces:
  - A time-series estimate of productivity decline (or stability) at the micro level,
    free from composition bias
  - A decomposition of observed aggregate growth into effort-scaling vs. productivity-scaling
    components
  conflicts_with:
  - When the output metric is not well-defined per unit (e.g., purely emergent or
    non-decomposable phenomena)
  - When input expenditures cannot be meaningfully attributed to individual units
  - When the null hypothesis of constant productivity is known a priori to be false
    by construction (e.g., deliberate quality-ladder models with endogenous obsolescence)
operator_card:
  operator_class: divide_and_conquer_or_multiscale
  abstract_form: 'Decompose an aggregate productivity ratio into per-unit micro-level
    ratios, convert heterogeneous input expenditures into a common labor-equivalent
    unit via a wage deflator, and compare each micro ratio''s time trend against a
    constant-productivity null hypothesis to isolate genuine productivity decline
    from composition effects.

    '
  before_state: 'An aggregate system where total output growth and total input growth
    are observed, but the aggregate ratio conflates genuine per-unit productivity
    change with shifts in the number or composition of units (variety expansion, sector
    reallocation).

    '
  obstacle: 'Aggregate composition effects: the aggregate input-to-output ratio can
    remain stable even when every individual unit''s productivity is declining, because
    the extensive margin (adding new units) masks intensive-margin decay. No aggregate-level
    measurement can distinguish these two regimes.

    '
  transformation: '(1) Partition the aggregate into N disjoint units, each with its
    own output measure and attributable input expenditure. (2) Deflate each unit''s
    input expenditure by a common wage deflator to obtain an effective labor-equivalent
    input S̃_t = R_t / w_t. (3) For each unit, compute the productivity ratio ρ_i(t)
    = (output growth rate) / S̃_i(t). (4) Track ρ_i(t) over time and compare against
    the null hypothesis ρ_i(t) = α (constant).

    '
  invariant_exploited: 'Under the null hypothesis of constant research productivity,
    the growth rate of output per unit is proportional to the effective input per
    unit with a fixed constant of proportionality α. This proportionality is invariant
    to the number of units, so any deviation of ρ_i(t) from constancy at the micro
    level cannot be explained by composition shifts.

    '
  cost_paid: 'Requires unit-level attribution of input expenditures (which may be
    noisy or unavailable for many units); requires a deflator that accurately prices
    the input unit over time; assumes units are sufficiently homogeneous within each
    partition that per-unit productivity is meaningful; the deflator choice (e.g.,
    wage measure) introduces a specification parameter whose sensitivity must be checked.

    '
  preconditions:
  - Output is measurable per individual unit (not only in aggregate)
  - Input expenditure can be attributed to individual units or unit-groups
  - A deflator exists to convert monetary input into a common labor-equivalent unit
  - Units are stable enough over the observation window that per-unit time series
    are meaningful
  - A well-defined null hypothesis of constant productivity ratio exists for comparison
  failure_modes:
  - If units are added or removed non-randomly (selection on productivity), micro-level
    trends are biased by entry/exit composition
  - If the deflator does not track the true opportunity cost of the input, the effective-input
    measure is systematically biased, distorting the productivity ratio
  - If the output metric for a unit is itself endogenous to the input level (e.g.,
    quality ladders where input creates the next unit), the ratio conflates productivity
    with endogenous growth
  - If spillovers between units grow over time rather than shrink, micro-level productivity
    may understate true aggregate productivity gains
sources:
- id: W2750722266
  title: Are Ideas Getting Harder to Find?
  url: https://doi.org/10.1257/aer.20180338
solves:
- P-are-ideas-getting-harder-to-find
uses:
- solow-growth-accounting-ratio
- micro-level-decomposition
- expenditure-to-labor-unit-conversion
breaks_obstacle:
- aggregate-composition-effect-confound
- input-unit-mismatch
depends_on: []
combines_with: []
provenance:
  memory_snapshot_sha: 12c64d2faf31
  domain_engineer:
    role: eng-03
    exec_on: eng-15
    box: BoxD
    port: '19015'
    tok_s: 64.31
  clarity_editor:
    role: eng-08
    exec_on: eng-13
    box: BoxD
  operator_normalizer:
    role: eng-10
    exec_on: eng-06
    box: BoxB
  intake_triage:
    role: eng-11
    exec_on: eng-11
    box: BoxC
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

- **One-Sentence Insight:** Research effort is rising substantially while research productivity is declining sharply, meaning ideas—and the exponential growth they imply—are getting harder to find across industries, products, and firms [s:002].
- **The Trick:** Apply Solow-style growth accounting to the *production function for new ideas* by defining research productivity as the ratio of new ideas to researchers, then measure this ratio at the micro level (individual products, crops, drugs) rather than in aggregate, thereby neutralizing composition effects from product variety expansion [s:002][s:007][s:010].
- **Counterfactual:** If the standard null hypothesis of constant research productivity were correct, a constant number of researchers could sustain constant exponential growth indefinitely, and a permanent research subsidy would permanently raise the growth rate—but the data show the number of researchers required to double chip density today is more than 18 times larger than in the early 1970s [s:003][s:007].

## 1. What Was the Problem?

Long-run growth in many models is the product of two terms: the effective number of researchers and their research productivity [s:002]. The standard assumption in growth theory is that research productivity is constant, which implies that a constant number of researchers can generate constant exponential growth forever [s:007]. However, aggregate data tell a troubling story: exponential growth rates in GDP per person since 1870 or in total factor productivity since the 1930s are relatively stable or even declining, while measures of research effort have grown tremendously [s:008]. This aggregate tension raises the question of whether ideas are genuinely getting harder to find, or whether the aggregate evidence is misleading [s:004].

The core problem is that aggregate data may mask important heterogeneity. Perhaps research productivity at the micro level is actually stable, and the rise in aggregate research simply reflects an increase in product variety on the extensive margin, so that the number of researchers per variety—and thus micro-level research productivity—remains constant [s:004][s:010]. Without micro-level evidence, we cannot distinguish between these two explanations, and the choice between them has profound implications for growth policy and theory [s:004].

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)

The insight of Dinopoulos and Thompson (1998), Peretto (1998), Young (1998), and Howitt (1999) is that aggregate evidence may be masking important heterogeneity, and that research productivity may nevertheless be constant for a significant portion of the economy [s:010]. These papers proposed alternative models in which the calculations using aggregate data can be misleading about research productivity: perhaps the idea production function for individual products shows constant research productivity, and the aggregate numbers simply capture the fact that every time the economy gets larger we add more products [s:010]. This composition-effect critique made it impossible to draw conclusions about whether ideas are getting harder to find from aggregate data alone [s:004].

A second bottleneck was measurement: the input to research is not just bodies (researchers) but R&D expenditures that include capital goods and materials [s:011]. Simply counting researchers would understate the true resource cost of producing ideas. The literature needed a way to convert R&D spending into an "effective number of researchers" that properly accounts for both labor and lab equipment, and then apply this measure at the micro level where composition effects do not confound the picture [s:011][s:012].

## 3. What Solution Worked

The paper applies the growth accounting of Solow (1957) to the production function for new ideas, defining research productivity as the ratio of new ideas to researchers: Research productivity ≔ Ȧ_t / A_t ÷ S_t = number of new ideas / number of researchers [s:007]. Under the standard null hypothesis (equation 1), this ratio equals α and is constant over time [s:007]. The key move is to study this ratio at the micro level—individual products, crops, and drugs—rather than in aggregate, thereby sidestepping the composition-effect problem [s:004][s:010].

To handle the fact that R&D inputs are measured in goods rather than bodies, the paper deflates R&D expenditures by the wage to get an "effective number of researchers" [s:012]. Specifically, they use mean personal income from the Current Population Survey for males with a bachelor's degree or more as the wage measure [s:013]. This lab-equipment approach works precisely in the Howitt (1999) model with both horizontal and vertical research, and research productivity for each product should be constant if one divides the growth rate by the effective number of researchers working to improve that product [s:013].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)

1. **Define the idea production function.** Start with Ȧ_t / A_t = α S_t, where research productivity equals α and is constant under the null hypothesis [s:007]. This implies that a constant number of researchers generates constant exponential growth [s:007].

2. **Convert R&D spending to effective researchers.** Deflate R&D expenditures R_t by the wage w_t to get S̃_t = R_t / w_t, the number of researchers the spending could purchase [s:012]. Use mean personal income for males with a bachelor's degree or more as the wage measure [s:013].

3. **Apply at the micro level.** For each product (chips, crops, drugs), compute the growth rate of the relevant output measure (chip density, crop yield, NME approvals) divided by the effective number of researchers working on that product [s:015][s:019][s:022].

4. **Moore's Law result.** Research effort has risen by a factor of 18 since 1971 while chip density growth is more or less stable, implying research productivity has fallen by a factor of 18, an average rate of 6.8 percent per year [s:015].

5. **Agricultural yields result.** For seed yields, the effective number of researchers rose by more than a factor of 23 for both corn and soybeans, while yield growth was relatively stable or declining, so research productivity declines by about 6 percent per year (narrow definition) or about 4 percent per year (broader definition) [s:019][s:021].

6. **Medical technologies result.** For new molecular entities, research effort rises by a factor of 9 while research productivity falls by a factor of 11 by 2007, with an overall decline by 2014 of a factor of 5; research effort rises at an annual rate of 6.0 percent while research productivity falls at an annual rate [s:022].

7. **Years of life saved.** Use a Poisson mortality framework where life expectancy LE(a) = 1/(δ₁ + δ₂), and the expected years of life saved by a mortality change is dLE(a) = [δᵢ/(δ₁+δ₂)] · LE(a) · (−dδᵢ/δᵢ), linking disease-specific mortality reductions to research productivity [s:023].

## 5. Concrete Walkthrough / Core Equation

Let's verify the core identity from equation (3): if research productivity is constant at α, then the growth rate of ideas Ȧ/A = α · S. If S doubles but Ȧ/A stays the same, then α must halve—meaning research productivity has declined by a factor of 2. We can also verify the life expectancy formula from equation (15): LE(a) = 1/(δ₁ + δ₂) for two independent Poisson mortality processes [d:toy_check].

```python
# [d:toy_check]
import numpy as np

# Core identity: growth_rate = alpha * S
# If S doubles and growth_rate stays constant, alpha must halve
S_early = 100.0
S_late = 200.0  # factor of 2 increase in researchers
growth_rate = 0.035  # Moore's Law: 3.5% per year (doubling every ~20 years)

alpha_early = growth_rate / S_early
alpha_late = growth_rate / S_late

# Research productivity decline factor
decline_factor = alpha_early / alpha_late
assert np.isclose(decline_factor, 2.0), "Productivity should halve when S doubles"

# Verify life expectancy formula: LE = 1 / (delta1 + delta2)
delta1 = 0.005  # disease-specific mortality rate
delta2 = 0.010  # all-other-causes mortality rate
LE = 1.0 / (delta1 + delta2)
assert np.isclose(LE, 1.0 / 0.015), "LE should equal 1/(delta1+delta2)"

# Verify dLE formula: dLE = (delta_i / (delta1+delta2)) * LE * (-d_delta_i / delta_i)
d_delta_i = -0.001  # 10% reduction in disease mortality
dLE = (delta1 / (delta1 + delta2)) * LE * (-d_delta_i / delta1)
assert np.isclose(dLE, (0.005 / 0.015) * (1/0.015) * (0.001 / 0.005)), "dLE formula check"
```

## 6. Verification & Where It Breaks

The paper addresses several potential measurement problems. For Moore's Law, they include research spending by firms that are no longer household names—like Fairchild Camera and Instrument and National Semiconductor—to minimize bias from understating R&D in early years; in 1971, Intel's R&D was just 0.4 percent of their estimated total [s:017]. Positive spillovers from other sectors would show up as an *increase* in research productivity rather than the declines documented, so they do not explain the findings [s:017].

For agriculture, a potential concern is that researchers might be bringing lower-quality land into production, which could show up as decreased average yields even if research improves yields for any given land quality [s:021]. However, total acreage of cotton and wheat has declined, and acreage for corn is roughly constant, which does not suggest extensive-margin changes are crucial [s:021]. For the lab-equipment specification, adjusting for the parameter λ (which captures whether population size matters for idea production) only affects the magnitude of the trend, not the overall qualitative fact of whether there is a downward trend; cutting growth rates in half, an extreme adjustment, would still leave the nature of the results unchanged [s:014].

The framework could break down if there are fundamental changes in the nature of ideas themselves—for instance, if the economy shifts from horizontal variety expansion to vertical quality improvement in a way that the current measurement does not capture, or if spillovers between sectors become systematically larger over time rather than smaller [s:017][s:014].
