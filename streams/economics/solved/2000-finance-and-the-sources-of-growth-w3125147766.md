---
schema_version: '2.1'
id: W3125147766
kind: solved_problem
title: Finance and the sources of growth
year: 2000
streams:
- economics
solved_by: Human
epistemic_status: replicated
distillation_status: trusted
source_tier: A
license: OA-Verified
source_sha256: 8b332e29f7f82337ac67f4dc29483907ec31190d89c3ea162fa6353a728d1cb8
one_sentence_insight: Banking development causally boosts total factor productivity
  growth, which drives GDP growth, but its links to capital accumulation and saving
  are tenuous.
the_trick: Use legal origin (English, French, German, Scandinavian) as an exogenous
  instrumental variable for banking development, exploiting the fact that legal systems
  were spread through colonialism and occupation rather than economic conditions.
  This isolates the causal channel from banking to productivity by breaking the simultaneity
  between finance and growth. A system GMM dynamic panel estimator then combines differenced
  and level equations to overcome the weak-instrument problem of basic difference
  GMM.
counterfactual: Without the legal-origin instrument, cross-country regressions of
  banking development on growth suffer from simultaneity bias—richer countries build
  better banks, not vice versa—making it impossible to identify whether banks cause
  productivity growth or merely correlate with it.
enabling_conditions:
- Legal origin assigned through exogenous colonial or occupation history, uncorrelated
  with current economic conditions
- Improved measurement of banking development (PRIVATE CREDIT properly deflated by
  GDP) and capital stock data
- Availability of cross-country panel spanning 63–77 countries over 1960–1995 with
  sufficient variation
- TFP measures (PROD1, PROD2, PROD3) incorporating human capital to reduce residual
  contamination
problem_structure:
  objects: 'Cross-country macroeconomic aggregates: banking sector development (PRIVATE
    CREDIT), GDP per capita growth, capital accumulation growth, total factor productivity
    growth (residual), and private saving rates, observed across 63–77 countries over
    seven five-year periods (1960–1995).'
  unknown: The causal effect of banking sector development on GDP growth and its decomposition
    into channels—capital accumulation, private saving, and TFP growth—identified
    free of simultaneity bias.
  constraints: Banking development and economic growth are jointly determined (endogeneity).
    TFP is a residual, so measurement error in capital or output contaminates it.
    The theoretical effect of banks on saving is ambiguous due to offsetting income
    and substitution effects. In a closed economy with capital externalities, better
    banking could even lower growth.
  objective: Identify and estimate the causal, positive impact of banking development
    on TFP growth (and hence GDP growth) while ruling out spurious correlations driven
    by reverse causality or omitted variables.
  regime: Cross-country panel with moderate N (63–77) and moderate T (seven five-year
    periods), requiring dynamic panel GMM methods that exploit both within-country
    time-series and cross-country variation.
  invariants: Legal origin classification is fixed by historical colonial/occupation
    events and does not change with economic conditions during the sample period.
    The capital share α = 0.3 in national income accounts is held constant across
    TFP computations.
failed_attempts:
- approach: Simple cross-country OLS regression of banking development on growth
  operator_class: prior_heuristic
  failure_class: non_identifiability_or_confounding
  why_it_failed: Banking development and economic growth are jointly determined, so
    simple cross-country regressions cannot distinguish whether banks cause growth
    or growth causes better banks, producing simultaneity bias that makes causal identification
    impossible.
  span: s:007
- approach: Inferior measures of banking development (end-of-period financial stocks
    divided by period GDP)
  operator_class: prior_heuristic
  failure_class: ill_conditioning
  why_it_failed: Dividing end-of-period financial stocks by period GDP produces misleading
    measures especially in highly inflationary environments, contaminating the estimated
    relationship between banking and growth.
  span: s:008
- approach: Arellano-Bond difference GMM dynamic panel estimator
  operator_class: prior_heuristic
  failure_class: asymptotic_or_regime_breakdown
  why_it_failed: In finite samples, lagged levels of persistent variables are poor
    instruments for their first-differenced counterparts, leading to a weak instrument
    problem that causes inefficiencies even asymptotically.
  span: s:022
- approach: Theoretical prediction that banks boost growth via higher saving rates
  operator_class: prior_heuristic
  failure_class: non_identifiability_or_confounding
  why_it_failed: The theoretical effect of better banks on savings is ambiguous due
    to offsetting income and substitution effects, and in a closed economy with capital
    externalities an improvement in banking development could even lower growth, making
    the saving channel theoretically indeterminate.
  span: s:010
operator_interface:
  requires:
  - A candidate endogenous regressor whose correlation with the dependent variable
    is confounded by reverse causality or omitted common causes
  - An exogenous variable (or set of variables) that is correlated with the endogenous
    regressor but uncorrelated with the structural error term, assigned through a
    mechanism independent of the outcome
  - A panel or cross-sectional dataset with sufficient cross-unit variation in the
    instrument to achieve identification
  produces:
  - A consistent estimate of the causal coefficient on the endogenous regressor, purged
    of simultaneity bias, under the stated exclusion restriction
  - A decomposition of the total effect into channel-specific sub-effects (e.g., productivity
    vs. capital vs. saving) each separately identified
  conflicts_with:
  - When no credible exclusion-restricting instrument exists (the instrument directly
    affects the outcome through channels other than the endogenous regressor)
  - When the instrument is weakly correlated with the endogenous regressor, inflating
    finite-sample bias and invalidating asymptotic inference
  - When the endogenous variable is not persistent enough for lag-based system GMM
    to provide additional efficiency over difference GMM
operator_card:
  operator_class: causal_identification_or_iv
  abstract_form: 'Replace a confounded endogenous regressor with a predicted component
    derived from an exogenous instrument—assigned by a mechanism independent of the
    outcome—thereby isolating the causal coefficient from simultaneity bias, optionally
    extended to a system of differenced and level moment conditions for dynamic panel
    efficiency.

    '
  before_state: 'A regression of outcome Y on endogenous regressor X, where X and
    Y are jointly determined (reverse causality or omitted common cause), so OLS or
    simple correlation yields a biased and inconsistent estimate of the structural
    parameter β.

    '
  obstacle: 'Simultaneity / endogeneity: X is correlated with the structural error
    ε, violating the exogeneity condition E[X''ε] = 0 required for consistent estimation.
    Additionally, in dynamic panel settings, lagged levels of persistent X are weak
    instruments for first-differenced X, compounding finite-sample bias.

    '
  transformation: '(1) Construct instrument Z (e.g., legal-origin dummies) that is
    correlated with X but assigned exogenously (via colonial/occupation history) and
    uncorrelated with ε. (2) Estimate β via GMM orthogonality conditions E[Z''ε] =
    0 in cross-section. (3) Extend to a system GMM that stacks Arellano-Bond differenced
    moment conditions E[x_{i,t-s}·ε_{i,t}] = 0 (s ≥ 2) with additional level equations
    instrumented by lagged differenced regressors, jointly estimating to improve efficiency
    and mitigate weak-instrument bias.

    '
  invariant_exploited: 'The exclusion restriction: Z affects Y only through X (Z ⊥
    ε conditional on X), combined with the historical exogeneity of the assignment
    mechanism (legal systems spread by conquest/colonialism, not by contemporaneous
    economic conditions). The system GMM additionally exploits the orthogonality between
    lagged differenced regressors and the fixed effects in the level equation.

    '
  cost_paid: '(1) The instrument must be genuinely exogenous—if the assignment mechanism
    has any direct channel to Y, the estimate is biased in an unquantifiable direction.
    (2) System GMM introduces potential finite-sample bias from using lagged differenced
    instruments in levels when the series is highly persistent. (3) The approach sacrifices
    external validity for internal validity: the estimated β is a local average effect
    identified only through the variation induced by Z. (4) Multiple testing across
    alternative financial-development measures and TFP definitions increases specification-search
    risk.

    '
  preconditions:
  - A valid instrument Z exists that is strongly correlated with X and satisfies the
    exclusion restriction (Z ⊥ ε)
  - The instrument's assignment mechanism is plausibly exogenous to the outcome during
    the sample period
  - The endogenous regressor X exhibits sufficient cross-unit variation driven by
    Z to avoid weak-instrument pathology
  - For system GMM: the panel is long enough (or periods wide enough) to provide valid
      lag instruments, and the regressors are weakly exogenous (uncorrelated with
      future errors)
  failure_modes:
  - If the instrument is weakly correlated with the endogenous regressor (first-stage
    F < 10), IV estimates are biased toward OLS and standard errors are unreliable
  - If the exclusion restriction fails (the instrument directly affects Y through
    a channel other than X), the causal interpretation collapses
  - In dynamic panels with highly persistent regressors, difference GMM instruments
    become weak, and system GMM may still suffer from finite-sample bias if the persistence
    is extreme
  - When multiple candidate measures of the endogenous variable yield conflicting
    causal estimates, the identification is fragile and the result is measure-dependent
    rather than robust
sources:
- id: W3125147766
  title: Finance and the sources of growth
  url: https://doi.org/10.1016/s0304-405x(00)00072-6
solves:
- P-finance-and-the-sources-of-growth
uses:
- generalized-forecast-error-variance-decomposition
breaks_obstacle:
- endogeneity-from-joint-determination
- weak-instrument-in-differenced-moments
depends_on: []
combines_with: []
provenance:
  memory_snapshot_sha: 6b03bf00a24a
  domain_engineer:
    role: eng-03
    exec_on: eng-14
    box: BoxD
    port: '19014'
    tok_s: 64.87
  clarity_editor:
    role: eng-08
    exec_on: eng-12
    box: BoxD
  operator_normalizer:
    role: eng-10
    exec_on: eng-12
    box: BoxD
  intake_triage:
    role: eng-11
    exec_on: eng-12
    box: BoxD
  faithfulness_auditor:
    role: eng-18
    exec_on: eng-05
    box: BoxB
    score: 5
  blind_critic:
    role: eng-16
    exec_on: eng-17
    box: BoxE
    score: 4
experimental_model: physical_or_computational_experiment
---

## 0. One-Sentence Insight & The Trick

- **One-Sentence Insight:** Banking sector development exerts a large, causal impact on total factor productivity growth, which in turn causes GDP to grow, but the long-run links between banking development and both capital accumulation and private saving are more tenuous [s:001][s:002].
- **The Trick:** Use legal origin (English, French, German, Scandinavian) as an exogenous instrumental variable for banking development, exploiting the fact that legal systems were spread through occupation and colonialism rather than economic conditions, thereby isolating the causal channel from banking to productivity [s:006][s:018].
- **Counterfactual:** Without the legal-origin instrument, cross-country regressions of banking development on growth would suffer from simultaneity bias—richer countries build better banks, not vice versa—making it impossible to identify whether banks cause productivity growth or merely correlate with it [s:007][s:019].

## 1. What Was the Problem?

The central question was whether banking sector development causally drives economic growth, and if so, through which channel: capital accumulation, private saving, or total factor productivity (TFP) growth [s:004][s:005]. Two competing theoretical traditions existed: the Schumpeterian view that banks alter economic progress by choosing which firms receive savings—thereby affecting productivity and technological change—and the development economics view that banks influence growth primarily by raising domestic saving rates and attracting foreign capital [s:004]. Prior industry- and firm-level research suggested banks have a large causal impact on real per capita GDP growth, but no cross-country study had explored the channels via which banks affect growth [s:005]. The paper needed to disentangle whether banking development feeds through to GDP growth via capital accumulation, private saving, or productivity growth, using a cross-country dataset spanning 63 to 77 countries over 1960–1995 [s:019][s:020].

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)

The fundamental identification bottleneck was endogeneity: banking development and economic growth are jointly determined, so simple cross-country regressions cannot distinguish whether banks cause growth or growth causes better banks [s:007][s:019]. Prior work also used inferior measures of banking development (e.g., dividing end-of-period financial stocks by period GDP, which produces misleading measures especially in highly inflationary environments) and inferior capital data, which contaminated TFP growth estimates since TFP is a residual [s:008][s:011]. The dynamic panel approach (Arellano-Bond difference GMM) itself suffered from a weak instrument problem: in finite samples, lagged levels of persistent variables are poor instruments for their first-differenced counterparts, leading to inefficiencies even asymptotically [s:007][s:022]. Additionally, the theoretical effect of better banks on savings was ambiguous due to offsetting income and substitution effects, and in a closed economy with capital externalities, an improvement in banking development could even lower growth [s:010].

## 3. What Solution Worked

The paper deployed a dual econometric strategy: (1) a pure cross-sectional instrumental variable estimator using legal origin dummies as instruments for banking development, and (2) a system GMM dynamic panel technique that simultaneously estimates differenced and level equations, using lagged values of differenced regressors as instruments for the level equations [s:007][s:019]. The legal origin instrument works because legal systems were assigned through occupation and colonialism—making them exogenous "endowments"—while substantively affecting laws concerning bank credits, contract enforcement, and corporate disclosure standards [s:006][s:018]. The system estimator dramatically improves consistency and efficiency over the basic difference GMM by ameliorating the weak instrument deficiency [s:007]. The paper also introduced improved measures: PRIVATE CREDIT (private sector credit from all financial institutions divided by properly deflated GDP), and three TFP measures (PROD1, PROD2, PROD3) that account for human capital accumulation using Mankiw (1995) and Bils-Klenow (1996) specifications [s:008][s:013][s:014].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)

1. **Define the causal question:** Does banking sector development (PRIVATE CREDIT) causally affect GDP growth, capital growth, productivity growth, and private saving? [s:005]
2. **Construct the instrument:** Classify each country by legal origin (English common law, French civil law, German civil law, Scandinavian civil law), exploiting colonial/occupation origins as exogenous variation uncorrelated with current economic conditions [s:006][s:017][s:018].
3. **Cross-sectional IV estimation:** Regress each dependent variable (GROWTH, CAPGROWTH, PROD1–3, SAVING) on PRIVATE CREDIT instrumented by legal origin dummies, controlling for a vector of conditioning variables X, using GMM orthogonality conditions E[Z'ε] = 0 [s:019].
4. **Dynamic panel estimation:** Extend to a panel of 77 countries over seven non-overlapping five-year periods (1960–1995), using a system GMM estimator that combines difference equations (Arellano-Bond moment conditions E[x_{i,t-s} · ε_{i,t}] = 0 for s ≥ 2) with level equations instrumented by lagged differenced regressors [s:020][s:021][s:022].
5. **Improve measurement:** Use PRIVATE CREDIT (all financial institutions, properly deflated), improved capital stock data assuming steady-state capital-output ratio in 1950, and three TFP measures incorporating human capital with capital share α = 0.3 [s:011][s:013][s:014].
6. **Result:** Banks exert a large, causal impact on TFP growth (which feeds through to GDP growth), but the long-run links to capital growth and private saving are more tenuous and not robust across alternative financial development measures [s:002][s:009].

## 5. Concrete Walkthrough / Core Equation

Consider the paper's core TFP residual formula (PROD1): productivity growth equals GDP growth minus capital share times capital growth [s:013]. We verify this identity with a concrete numerical example using fixed values. [d:toy_check]

Suppose a country has GROWTH = 0.05 (5% per capita GDP growth), CAPGROWTH = 0.08 (8% per capita capital growth), and capital share α = 0.3. Then PROD1 = 0.05 − 0.3 × 0.08 = 0.026, meaning 2.6% TFP growth [d:toy_check].

```python
# [d:toy_check]
import numpy as np

# Fixed inputs from paper's PROD1 formula: PROD1 = GROWTH - alpha * CAPGROWTH
GROWTH = 0.05        # real per capita GDP growth rate
CAPGROWTH = 0.08     # real per capita capital growth rate
alpha = 0.3          # capital share in national income accounts

# Compute PROD1 (TFP growth residual)
PROD1 = GROWTH - alpha * CAPGROWTH

# Verify the identity holds exactly
assert np.isclose(PROD1, 0.026), f"Expected 0.026, got {PROD1}"

# Verify PROD2 with human capital: PROD2 = GROWTH - 0.3*CAPGROWTH - 0.5*GSCHOOL
GSCHOOL = 0.02  # growth rate in average years of schooling
PROD2 = GROWTH - 0.3 * CAPGROWTH - 0.5 * GSCHOOL
assert np.isclose(PROD2, 0.016), f"Expected 0.016, got {PROD2}"

# Verify PROD3 with Mincerian human capital: PROD3 = [GROWTH - 0.3*CAPGROWTH - 0.7*A(E*phi(E))]/0.7
A_E_phi_E = 0.015  # composite human capital term
PROD3 = (GROWTH - 0.3 * CAPGROWTH - 0.7 * A_E_phi_E) / 0.7
assert np.isclose(PROD3, (0.05 - 0.024 - 0.0105) / 0.7)
```

[d:toy_check]

## 6. Verification & Where It Breaks

The cross-sectional IV results are robust for TFP growth: banking development has a large, causal positive impact on productivity growth across multiple specifications [s:002][s:009]. However, the results break down for capital accumulation and private saving: different measures of banking sector development (PRIVATE CREDIT vs. LIQUID LIABILITIES vs. COMMERCIAL-CENTRAL BANK) yield different and often conflicting conclusions regarding the link to physical capital accumulation and private savings [s:009][s:011]. The dynamic panel system GMM estimator relies on the assumption that explanatory variables are weakly exogenous—uncorrelated with future error realizations but potentially affected by current and past dependent variable realizations [s:021]. The difference GMM component loses the cross-country dimension and exploits only within-country time-series variation, and the weak instrument problem in first-differenced equations remains a concern even with the system extension [s:022]. The legal origin instrument's validity depends on the assumption that legal systems were truly exogenous to economic growth during the 1960–1995 sample period, which holds for countries whose legal systems were assigned through occupation or colonialism but may be weaker for countries with endogenous legal institutional change [s:018]. The paper's descriptive statistics show considerable variation: PRIVATE CREDIT ranges from 4% in Zaire to 141% in Switzerland, GDP per capita growth from −2.8 1% in Zaire to 7.16% in Korea, and private saving rates from 1.05% in Sierra Leone to 33.92% in Japan [s:016].
