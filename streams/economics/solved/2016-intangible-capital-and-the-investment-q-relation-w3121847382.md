---
schema_version: '2.1'
id: W3121847382
kind: solved_problem
title: Intangible capital and the investment-q relation
year: 2016
streams:
- economics
solved_by: Human
epistemic_status: replicated
distillation_status: trusted
source_tier: A
license: cc-by-nc-nd
source_sha256: d01aaeac5a03ce1c978942a85a63b5dfe2fbf026eb0b310818f17ecde453e9e3
one_sentence_insight: Tobin's q explains physical and intangible investment roughly
  equally well at the firm level, and explains total investment even better, once
  intangible capital is included in the denominator of q.
the_trick: Construct "total q" by scaling firm value by the sum of physical and intangible
  capital stocks (knowledge capital from accumulated R&D and organization capital
  from accumulated SG&A), rather than by physical capital alone. This yields a theoretically
  grounded proxy for marginal q under constant returns to scale, where marginal q
  equals average q for both capital types, so a single OLS regression on total q identifies
  adjustment-cost parameters for each capital type simultaneously.
counterfactual: Without intangibles in the denominator, standard q is a mismeasured
  proxy whose errors correlate with errors in the standard investment proxy, violating
  the cumulant estimator's independence assumption and producing lower R² values.
  The q-slope for physical investment is roughly halved, implying spuriously high
  convex adjustment costs.
enabling_conditions:
- Constant returns to scale in production so that marginal q equals average q (total
  q)
- Perfect competition and perfect substitutability between physical and intangible
  capital in production and depreciation
- Ability to construct intangible capital stocks via perpetual inventory method on
  R&D and SG&A spending
- Panel data with firm and time fixed effects to absorb unobserved heterogeneity
problem_structure:
  objects: Firm-level capital stocks (physical K_phy and intangible K_int), firm value
    V, investment flows (physical, intangible, total), convex adjustment-cost parameters
    (γ_phy, γ_int), and the q ratio (firm value divided by capital stock).
  unknown: The correct q proxy that identifies adjustment-cost parameters for both
    physical and intangible investment, and the relative magnitudes of those parameters.
  constraints: Internally created intangibles are expensed and absent from balance
    sheets (mean firm purchases only 19% of intangible capital externally). Constant
    returns to scale, perfect competition, and perfect substitutability in production
    and depreciation are assumed. Measurement errors in standard q and standard investment
    proxies are correlated, violating cumulant estimator independence.
  objective: Identify convex adjustment-cost parameters γ_phy and γ_int from OLS slopes
    of investment rates on total q, and verify internal consistency via the steady-state
    capital-intensity ratio identity.
  regime: Large panel of U.S. firms over recent decades, a period when intangible
    capital has grown to roughly 34% of total capital, making omission increasingly
    costly.
  invariants: Under constant returns to scale, marginal q equals average q for both
    capital types. The steady-state ratio of intangible to physical capital equals
    γ_phy/(γ_phy + γ_int), which must equal β_int/(β_int + β_phy) from regression
    slopes. The sum of individual OLS slopes equals the slope from the total-investment
    regression.
failed_attempts:
- approach: Standard Tobin's q proxy scaling firm value by physical capital (PP&E)
    alone, excluding intangible capital from the denominator
  operator_class: prior_heuristic
  failure_class: missing_observable
  why_it_failed: The standard q proxy omits intangible capital from the denominator
    entirely, making it a mismeasured proxy for investment opportunities whose measurement
    errors correlate with errors in the standard investment proxy, violating the cumulant
    estimator's independence assumption and yielding lower explanatory power.
  span: s:007
- approach: Relying on balance-sheet-reported intangible assets to capture firms'
    intangible capital
  operator_class: prior_heuristic
  failure_class: missing_observable
  why_it_failed: Internally created intangible assets are expensed on the income statement
    and almost never appear as assets on the balance sheet—R&D, advertising within
    SG&A, and employee training are all expensed—so the vast majority of firms' intangible
    capital is simply unobservable from balance-sheet data.
  span: s:014
- approach: Setting intangible capital to zero and testing q theory on physical capital
    alone
  operator_class: prior_heuristic
  failure_class: non_identifiability_or_confounding
  why_it_failed: Excluding intangible capital entirely from the q denominator conflates
    the adjustment-cost structure of physical capital with the omitted intangible
    channel, producing a q-slope for physical investment that is roughly double what
    it should be and implying spuriously high convex adjustment costs for physical
    capital.
  span: s:005
operator_interface:
  requires:
  - A composite denominator where one or more constituent components are unobserved
    or systematically omitted
  - A theoretical model guaranteeing that the marginal value of each component equals
    the average value of the full composite (constant returns to scale, perfect competition)
  - Measurable proxies for each omitted component (e.g., via perpetual inventory accumulation
    of historically expensed flows)
  produces:
  - A corrected ratio statistic whose denominator spans all productive components,
    reducing measurement-error variance and improving explanatory power
  - Identifiable structural parameters (e.g., adjustment-cost coefficients) from OLS
    slopes on the corrected ratio, with cross-component consistency checks
  conflicts_with:
  - When omitted components cannot be proxied at all (no accumulation path from expensed
    flows)
  - When the theoretical assumption of equal marginal-to-average value across components
    is violated (e.g., increasing returns, market power)
operator_card:
  operator_class: problem_reduction_or_unified_interface
  abstract_form: 'Redefine a ratio statistic by expanding its denominator to include
    previously omitted components, reducing two separate investment-ratio problems
    into a single unified regression on the corrected ratio, with cross-component
    consistency checks that validate the expansion.

    '
  before_state: 'A ratio statistic whose denominator covers only a subset of productive
    components; the omitted components are systematically unobserved (expensed rather
    than capitalized), causing correlated measurement errors in both numerator and
    denominator that degrade explanatory power and bias structural parameter estimates.

    '
  obstacle: 'The denominator is incomplete: a large and growing share of productive
    assets is absent from the measurement base because they are expensed rather than
    capitalized, so the ratio is a mismeasured proxy for the true opportunity-cost
    signal, and the measurement errors in the ratio and in the outcome variable are
    correlated, violating standard estimation assumptions.

    '
  transformation: '(1) Construct proxies for each omitted component by accumulating
    historically expensed flows via perpetual inventory. (2) Redefine the denominator
    as the sum of observed and proxied component stocks. (3) Derive a unified theoretical
    model under constant returns to scale and perfect competition in which marginal
    value equals average value for all components, yielding a single corrected ratio
    that explains all component-level investment rates and their aggregate. (4) Identify
    structural parameters from OLS slopes on the corrected ratio and verify cross-component
    consistency via a capital-intensity identity.

    '
  invariant_exploited: 'Under constant returns to scale and perfect competition, marginal
    value equals average value for every component type, so a single corrected ratio
    simultaneously governs investment in all components; additionally, the steady-state
    capital-intensity ratio equals the ratio of structural parameters, providing an
    over-identifying restriction.

    '
  cost_paid: 'Proxies for omitted components are imperfect (internally generated components
    are never directly observed on balance sheets), introducing residual measurement
    error; the perpetual inventory method requires assumptions about depreciation
    rates and the fraction of expensed flows that constitute investment; the theoretical
    simplification (perfect competition, perfect substitutability in production) may
    not hold in all settings.

    '
  preconditions:
  - Omitted components must be proxied by accumulating historically expensed flows
    (a perpetual-inventory path must exist)
  - A theoretical framework must guarantee equal marginal-to-average value across
    all components (constant returns to scale, perfect competition)
  - Components must be perfect substitutes in production and depreciation for the
    unified ratio to apply to each component individually
  failure_modes:
  - When omitted components cannot be proxied (no accumulation path from expensed
    flows), the denominator remains incomplete and the correction fails
  - When the equal-marginal-to-average-value assumption is violated (e.g., increasing
    returns, market power, component-specific adjustment costs not captured by the
    model), the unified ratio does not simultaneously explain all component investment
    rates
  - When proxies for omitted components are so noisy that the corrected ratio's measurement
    error is not strictly smaller than the original, the correction may worsen rather
    than improve estimation
sources:
- id: W3121847382
  title: Intangible capital and the investment-q relation
  url: https://doi.org/10.1016/j.jfineco.2016.03.011
solves:
- P-intangible-capital-and-the-investment-q-relation
uses:
- generalized-forecast-error-variance-decomposition
breaks_obstacle:
- incomplete-denominator-measurement-error
depends_on: []
combines_with: []
provenance:
  memory_snapshot_sha: f787da19e36b
  domain_engineer:
    role: eng-03
    exec_on: eng-03
    box: BoxA
    port: '19003'
    tok_s: 63.82
  clarity_editor:
    role: eng-08
    exec_on: eng-14
    box: BoxD
  operator_normalizer:
    role: eng-10
    exec_on: eng-12
    box: BoxD
  intake_triage:
    role: eng-11
    exec_on: eng-03
    box: BoxA
  faithfulness_auditor:
    role: eng-18
    exec_on: eng-14
    box: BoxD
    score: 5
  blind_critic:
    role: eng-16
    exec_on: eng-16
    box: BoxE
    score: 5
experimental_model: physical_or_computational_experiment
---

## 0. One-Sentence Insight & The Trick

- **One-Sentence Insight:** Tobin's q explains physical and intangible investment roughly equally well at the firm level, and explains total investment even better, once intangible capital is included in the denominator of q [s:001].
- **The Trick:** Construct "total q" by scaling firm value by the sum of physical and intangible capital stocks, rather than by physical capital (PP&E) alone, yielding a superior proxy for investment opportunities [s:003].
- **Counterfactual:** Without intangibles in the denominator, the classic q theory performs worse: the literature's standard regression excluding intangible capital typically delivers lower R² values [s:004].

## 1. What Was the Problem?

The neoclassical theory of investment was developed when firms mainly owned physical assets like property, plant, and equipment (PP&E), so empirical tests focused almost exclusively on physical capital [s:002]. Since then, the U.S. economy has shifted toward service- and technology-based industries, making intangible assets like human capital, innovative products, brands, patents, software, customer relationships, databases, and distribution systems increasingly important [s:002]. Corrado and Hulten (2010) estimate that intangible capital makes up 34% of firms' total capital in recent years [s:002]. Despite this importance, researchers almost always excluded intangible capital when testing investment theories [s:002]. The core question was whether intangible capital has a role in the neoclassical theory of investment and how empirical tests must adapt [s:002].

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)

The bottleneck was twofold. First, internally created intangible assets are expensed on the income statement and almost never appear as assets on the balance sheet—R&D spending is expensed, advertising within SG&A is expensed, and employee training is expensed [s:014]. This means the vast majority of firms' intangible assets are missing from their balance sheets, with the mean firm purchasing only 19% (median 3%) of its intangible capital externally [s:015]. Second, the literature's standard q proxy scales firm value by physical capital (PP&E) alone, ignoring intangible capital entirely from the denominator [s:007]. All prior papers that examined intangible investment and q used a q proxy that excludes intangibles from the denominator [s:007]. This omission meant that standard q was a mismeasured proxy for investment opportunities, and the measurement errors in both the standard investment and standard q proxies were correlated with each other, violating the cumulant estimator's independence assumption [s:022].

## 3. What Solution Worked

The authors propose a new Tobin's q proxy—"total q"—that accounts for intangible capital by scaling firm value by the sum of physical and intangible capital stocks [s:003]. They measure intangible capital as the sum of knowledge capital (accumulated R&D via perpetual inventory method) and organization capital (accumulated fraction of past SG&A spending via perpetual inventory method) [s:003]. They also construct a total cash flow measure that adds intangible investments back into free cash flow, recognizing R&D and part of SG&A as investments rather than operating expenses [s:018]. The theory simplifies Abel and Eberly's (1994) framework to include two capital goods—physical and intangible—under constant returns to scale, perfect competition, and perfect substitutes in production and depreciation [s:008]. This yields four testable predictions: shared marginal q, shared adjustment-cost structure, OLS slope identification of adjustment-cost parameters, and a consistency check on capital intensity ratios [s:009].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)

1. **Define total capital and total q.** Total capital K_tot = K_phy + K_int, and total q equals firm value divided by total capital, providing a theoretically grounded denominator that captures all productive assets [s:008].
2. **Measure intangible capital stocks.** Knowledge capital is built by accumulating past R&D spending using the perpetual inventory method; organization capital is built by accumulating a fraction of past SG&A spending using the same method [s:003].
3. **Derive the investment-q relation.** Under constant returns to scale and perfect competition, marginal q equals average q (total q) for both capital types, so physical and intangible investment rates are both explained by total q in an OLS panel regression with firm and time fixed effects [s:009].
4. **Identify adjustment-cost parameters.** The OLS slope on total q equals 1/γ for each capital type, where γ is the convex adjustment-cost parameter; the slope for total investment equals 1/γ_phy + 1/γ_int [s:010].
5. **Empirically validate.** Total q explains intangible investment slightly better than physical investment in the full sample, and explains total investment even better; the within-firm correlation between physical and intangible investment is 31% but drops to 17% after controlling for total q [s:020].
6. **Correct for measurement error.** The cumulant estimator is applied, but the authors note that standard q and standard investment proxies have correlated measurement errors, violating the estimator's assumptions—motivating the new total q proxy [s:022].

## 5. Concrete Walkthrough / Core Equation

Consider a toy firm with physical capital K_phy = 100, intangible capital K_int = 50, and firm value V = 600 [d:toy_check]. Total capital is K_tot = 150, so total q = 600/150 = 4.0 [d:toy_check]. Suppose the convex adjustment-cost parameters are γ_phy = 2 and γ_int = 4, meaning intangible capital is twice as costly to adjust [s:005]. Then the OLS slope of physical investment on total q equals 1/γ_phy = 0.5, and the slope of intangible investment on total q equals 1/γ_int = 0.25 [s:010]. The slope for total investment equals 1/γ_phy + 1/γ_int = 0.75 [s:010]. The ratio of intangible to physical capital in steady state equals γ_phy/(γ_phy + γ_int) = 2/6 = 1/3, which should equal β_int/(β_int + β_phy) = 0.25/(0.25 + 0.5) = 1/3, confirming Prediction 4's consistency check [s:011].

```python
# [d:toy_check]
import numpy as np

# Toy firm values
K_phy, K_int, V = 100.0, 50.0, 600.0

# Total q
K_tot = K_phy + K_int
q_tot = V / K_tot  # = 4.0

# Adjustment-cost parameters (intangible costlier: gamma_int = 2 * gamma_phy)
gamma_phy, gamma_int = 2.0, 4.0

# OLS slopes from Prediction 3 [s:010]
beta_phy = 1.0 / gamma_phy   # 0.5
beta_int = 1.0 / gamma_int   # 0.25
beta_tot = beta_phy + beta_int  # 0.75

# Prediction 4 consistency check: K_int/K_tot = beta_int/(beta_int+beta_phy) [s:011]
lhs = gamma_phy / (gamma_phy + gamma_int)  # steady-state capital ratio
rhs = beta_int / (beta_int + beta_phy)     # regression-slope ratio

assert abs(q_tot - 4.0) < 1e-9, f"q_tot={q_tot}"
assert abs(beta_tot - 0.75) < 1e-9, f"beta_tot={beta_tot}"
assert abs(lhs - rhs) < 1e-9, f"Prediction 4 fails: lhs={lhs}, rhs={rhs}"
print("All identities verified.")
```

## 6. Verification & Where It Breaks

The theory's predictions hold robustly in the data. Total q explains intangible investment slightly better than physical investment, and explains total investment even better [s:021]. The standard deviation of total q is 74% lower than for the standard q proxy, and total q exceeds 10 in only 1% of observations compared to 7% for standard q, suggesting total q is a more reliable measure [s:019]. The classic q theory performs better in firms and years with more intangible capital: total and even physical investment are better explained by q and are less sensitive to cash flow in high-intangible subsamples [s:001]. Accounting for intangibles roughly doubles the q-slope for physical investment, implying significantly lower convex adjustment costs for physical capital than previously believed [s:005]. However, the measure has limitations: internally created intangibles are imperfectly measured since they appear nowhere on the balance sheet [s:017], and the authors acknowledge that an imperfect proxy for intangible capital is better than setting it to zero [s:017]. The theory also does not explain why it fits better in high-intangible settings—there is no robust evidence that high-intangible firms are closer to perfect competition, and they arguably face more financing constraints [s:006].
