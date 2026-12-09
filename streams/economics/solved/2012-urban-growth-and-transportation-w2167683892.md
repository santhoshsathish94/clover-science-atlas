---
schema_version: '2.1'
id: W2167683892
kind: solved_problem
title: Urban Growth and Transportation
year: 2012
streams:
- economics
solved_by: Human
epistemic_status: replicated
distillation_status: trusted
source_tier: A
license: OA-Verified
source_sha256: 0ca1e085ca35404e7532298ba72cd53d0184b813eef33a8b050f1d6dd46ca376
one_sentence_insight: A 10% increase in a city's road stock causally drives about
  a 2% population increase over 20 years, but naive regression captures less than
  a quarter of this effect due to endogeneity.
the_trick: Use the 1947 planned interstate highway system and an 1898 railroad map
  as instrumental variables for 1980 road stock—both were drawn by mandates that explicitly
  did not require anticipating future population growth, yet strongly predict current
  infrastructure. The first-stage F-statistics (11–18) confirm instrument relevance,
  and Hansen's J test (p-values 0.43–0.96) fails to reject joint exogeneity, validating
  that the instruments affect growth only through their impact on road stock.
counterfactual: Without these instruments, OLS yields a road elasticity of only 0.042–0.052,
  dramatically underestimating the true causal effect of approximately 0.2, because
  cities build roads in anticipation of growth, creating reverse causation that biases
  naive estimates downward.
enabling_conditions:
- Two historical instruments (1947 highway plan, 1898 railroad map) that are strongly
  correlated with 1980 road stock but uncorrelated with future population growth shocks
- A 20-year panel across 275 US Metropolitan Statistical Areas with sufficient cross-city
  variation in both infrastructure and growth
- First-stage F-statistics exceeding Stock-Yogo critical values, ruling out weak-instrument
  bias
- Over-identification test (Hansen's J) passing across specifications, supporting
  joint exogeneity of both instruments
problem_structure:
  objects: City-level road kilometers (R), public transit stock (buses), population
    (N), commuting costs (τ), and historical infrastructure maps (1898 railroads,
    1947 planned highways) across 275 US MSAs observed over two decades.
  unknown: The causal elasticity of population and employment with respect to road
    infrastructure stock—specifically, the parameter β in ln N = β ln R + controls,
    where β represents how much population responds to a marginal increase in roads.
  constraints: 'Road infrastructure is endogenous: it depends on past population,
    initial road stock, and fixed city characteristics, creating simultaneity between
    roads and growth. The error term in the population equation is correlated with
    road stock unless valid instruments are found. Commuting costs depend on infrastructure
    and technology, and population adjusts to commuting costs while infrastructure
    responds to population.'
  objective: Identify and estimate the causal parameter β (road elasticity of population)
    free from reverse-causation bias, using instrumental variables that satisfy relevance
    and exclusion restrictions.
  regime: Medium-run (20-year) cross-city panel regime across 275 US Metropolitan
    Statistical Areas, where agglomeration forces and commuting-cost adjustments operate
    but long-run equilibrium has not yet been reached.
  invariants: The 1947 highway plan was mandated to connect major population centers
    for inter-city trade and national defense based on mid-1940s conditions, not future
    growth projections. The 1898 railroad map reflects infrastructure built during
    and immediately after the Civil War and Industrial Revolution, long before the
    study period. Both instruments' planning logic is structurally independent of
    post-1950 population shocks.
failed_attempts:
- approach: Naive OLS regression of population growth on road stock across cities
  operator_class: prior_heuristic
  failure_class: non_identifiability_or_confounding
  why_it_failed: Cities build roads because they expect to grow, and they grow partly
    because they have roads, creating simultaneous causation that makes the road coefficient
    in OLS capture a biased mix of causal and reverse-causal effects, yielding an
    elasticity of only 0.042–0.052 instead of the true ~0.2.
  span: s:003
- approach: Cross-country growth regressions linking transportation infrastructure
    to wages or productivity
  operator_class: prior_heuristic
  failure_class: non_identifiability_or_confounding
  why_it_failed: Cross-country growth regressions are plagued by endogeneity problems
    that are extremely hard to deal with, compounded by fundamental data and country
    heterogeneity problems, making it impossible to isolate the causal effect of infrastructure
    on growth.
  span: s:004
- approach: Prior urban literature focusing on land use and land prices within cities
  operator_class: prior_heuristic
  failure_class: missing_observable
  why_it_failed: Prior urban literature focused mostly on land use and land prices
    within cities rather than the relationship between transportation costs and the
    spatial distribution of population, leaving the key agglomeration-growth feedback
    loop unexamined.
  span: s:004
operator_interface:
  requires:
  - A candidate endogenous regressor X correlated with the structural error term via
    reverse causation or omitted anticipatory feedback
  - At least one instrument Z satisfying (a) relevance—nonzero first-stage coefficient
    on X—and (b) exclusion—Z affects the outcome only through X
  - Sufficient historical or institutional detail to argue Z was assigned by a mechanism
    independent of the outcome's error term
  produces:
  - Consistent two-stage-least-squares (or equivalent) estimate of the causal elasticity
    of outcome on X, purged of simultaneity bias
  - Over-identification test statistic (e.g., Hansen J) certifying joint exogeneity
    when multiple instruments are available
  conflicts_with:
  - When no credible instrument exists (all candidate instruments are themselves correlated
    with the error term), the operator cannot break the endogeneity loop
  - When the first stage is weak (F-statistic below critical value), the IV estimate
    is biased toward OLS and inference is invalid
operator_card:
  operator_class: causal_identification_or_iv
  abstract_form: 'Replace a biased direct regression of outcome Y on endogenous regressor
    X with a two-stage procedure that projects X onto an exogenous instrument Z (correlated
    with X but uncorrelated with Y''s error term), recovering the causal parameter
    as the ratio of reduced-form to first-stage coefficients.

    '
  before_state: 'A structural equation Y = βX + ε where X is correlated with ε (simultaneous
    causation or anticipatory feedback), so OLS of Y on X yields a biased estimate
    of β.

    '
  obstacle: 'The regressor X is endogenous—it responds to the same unobserved factors
    that drive Y—so the conditional expectation E[Y|X] conflates the causal effect
    β with the correlation induced by the feedback loop, making direct estimation
    inconsistent.

    '
  transformation: '(1) First stage: regress X on instrument(s) Z to obtain fitted
    values X̂ that retain only the Z-driven variation in X. (2) Second stage: regress
    Y on X̂ to obtain β̂_IV = (reduced-form coefficient) / (first-stage coefficient).
    With multiple instruments, apply 2SLS (or LIML) and test joint exogeneity via
    an over-identification statistic.

    '
  invariant_exploited: 'The exclusion restriction: Z is assigned by a mechanism (historical
    mandate, geographic constraint, institutional rule) that is orthogonal to the
    structural error ε, so the only channel through which Z influences Y is via X—making
    the ratio γ/π an unbiased estimator of β.

    '
  cost_paid: 'Variance inflation relative to OLS (standard errors are larger by a
    factor of 1/√R² from the first stage); reliance on the unverifiable exclusion
    restriction; loss of efficiency when instruments are weak; inability to detect
    bias from a single invalid instrument without over-identification tests.

    '
  preconditions:
  - At least one instrument Z exists that is strongly correlated with X (first-stage
    F-statistic above weak-instrument critical values, e.g., F > 10)
  - The instrument Z was assigned by a mechanism plausibly independent of the outcome's
    unobserved determinants (exclusion restriction)
  - The relationship between X and Y is at least locally linear (or log-linear) so
    that a single elasticity parameter is meaningful
  failure_modes:
  - Weak instrument (low first-stage F) causes IV estimate to revert toward the biased
    OLS estimate and invalidates standard inference
  - Invalid instrument (Z correlated with ε) produces a biased IV estimate that is
    undetectable with a single instrument; with multiple instruments, over-identification
    tests can flag but not fully resolve the violation
  - Omitting key controls that mediate the instrument's effect on the outcome breaks
    the exclusion restriction, yielding a nonsensical or sign-flipped coefficient
sources:
- id: W2167683892
  title: Urban Growth and Transportation
  url: https://doi.org/10.1093/restud/rds010
solves:
- P-urban-growth-and-transportation
uses:
- simultaneous-causality-endogeneity
- historical-plan-as-exogenous-shock
- over-identification-exogeneity-test
breaks_obstacle:
- reverse-causation-confounding
- endogenous-regressor-correlation
depends_on: []
combines_with: []
provenance:
  memory_snapshot_sha: d24a3eaa3f24
  domain_engineer:
    role: eng-03
    exec_on: eng-00
    box: BoxA
    port: '19000'
    tok_s: 62.58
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
    exec_on: eng-00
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

- **One-Sentence Insight:** A 10% increase in a city's stock of roads causes about a 2% increase in its population and employment over 20 years, but naive OLS dramatically underestimates this causal effect because transportation infrastructure is endogenous to predicted population growth [s:001][s:003].
- **The Trick:** Use the 1947 planned interstate highway system and an 1898 map of railroads as instrumental variables for 1980 roads—both predict current road stock but were drawn by mandates that explicitly did not require anticipating future population growth [s:013][s:017].
- **Counterfactual:** Without these instruments, OLS yields a road elasticity of only 0.042–0.052, while the true causal IV estimate is approximately 0.2, meaning OLS captures less than a quarter of the real effect [s:018][s:019].

## 1. What Was the Problem?

Cities build roads because they expect to grow, and they grow partly because they have roads, creating a fundamental endogeneity problem [s:003]. The paper investigates how changes to a city's supply of major roads and public transit in 1980 affect its growth over the next 20 years across 275 US Metropolitan Statistical Areas [s:002][s:009]. Naive estimates of the effect of transportation infrastructure on growth are confounded by the fact that transportation infrastructure depends on predicted population growth, making it impossible to simply regress growth on road stock and recover a causal parameter [s:003]. The theoretical model shows that road infrastructure evolves according to past population levels, initial road stock, and fixed city characteristics, meaning the error term in the population equation is correlated with the road stock unless suitable instruments are found [s:008].

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)

The standard empirical approach to economic growth suggests investigating the relationship between transportation infrastructure and wages or productivity, but this inquiry is problematic in the context of 'open' cities where lower commuting costs improve accessibility, attract more workers, and generate agglomeration effects that feed back into population [s:006]. Cross-country growth regressions are plagued by endogeneity problems that are extremely hard to deal with, compounded by fundamental data and country heterogeneity problems [s:004]. Prior urban literature focused mostly on land use and land prices within cities rather than the relationship between transportation costs and the spatial distribution of population [s:004]. The core bottleneck is that a city's transportation infrastructure depends on its past population levels, its initial infrastructure, and the suitability of its geography for building roads—meaning any direct regression of growth on infrastructure captures a biased mix of causal and reverse-causal effects [s:003][s:008].

## 3. What Solution Worked

The solution uses two instrumental variables for 1980 road kilometers: the 1947 planned interstate highway system and Gray's 1898 map of railroads [s:013][s:014]. The 1947 plan was drawn by a National Interregional Highway Committee considering a strategic highway network suggested by the War Department, military establishments, interregional traffic demand, and the distribution of population and economic activity at that time—explicitly without requiring planners to anticipate future population growth [s:013][s:017]. The 1898 railroad map captures infrastructure built mostly during and immediately after the Civil War and the Industrial Revolution, long before the study period [s:018]. The first-stage F-statistics of 11.01–18.21 pass Stock and Yogo (2005) weak instrument tests, and Hansen's J over-identification test yields p-values of 0.43–0.96 across specifications, failing to reject joint exogeneity [s:015][s:016][s:019][s:020].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)

1. **Specify the endogeneity:** The model posits that commuting costs depend on infrastructure and technology, and population adjusts to commuting costs, while infrastructure itself responds to population—creating simultaneous causation between roads and growth [s:007][s:008].
2. **Identify valid instruments:** The 1947 highway plan predicts 1980 roads (first-stage coefficient 0.030–0.048, significant at 1%) but was mandated to connect major population centers for inter-city trade and national defense as of the mid-1940s, not to anticipate future growth [s:013][s:015][s:017].
3. **Add a second instrument:** The 1898 railroad map provides an independent source of variation (first-stage coefficient 0.064–0.125, significant at 1–5%) from a completely different historical era with different planning logic [s:015][s:018].
4. **Estimate via TSLS:** The preferred specification yields a road elasticity of approximately 0.18–0.23, meaning a 10% road increase causes about a 2% population increase, stable across eight specifications with different controls [s:019][s:020].
5. **Validate exogeneity:** The 1947 plan's correlation with future population growth is not statistically significant, confirming it was not drawn to anticipate growth; the plan diverged quickly from actual construction, consistent with mandated myopia [s:017].
6. **Confirm robustness:** OLS estimates of 0.042–0.052 are dramatically smaller than IV estimates of ~0.2, confirming that endogeneity bias was severe and that the instruments successfully isolate the causal effect [s:018][s:019].

## 5. Concrete Walkthrough / Core Equation

Consider the core structural relationship: commuting cost τ_t = K_t · R_t^(−c) · N_d_t, and population evolves as a function of commuting costs [s:007]. The reduced-form infrastructure equation is ln R_it = Σ F_j ln N_i,t−j + G ln R_i0 + H Z_i + μ_it [s:008]. In the IV estimation, the key identity is that the TSLS estimator of the road elasticity equals the ratio of the reduced-form coefficient (growth on instrument) to the first-stage coefficient (roads on instrument). [d:toy_check]

```python
# [d:toy_check]
import numpy as np

# Toy example: two cities, two instruments (railroads, highways)
# First stage: ln(Roads) = pi1 * ln(Rail) + pi2 * ln(Hwy) + controls
# Reduced form: ln(Pop_growth) = gamma1 * ln(Rail) + gamma2 * ln(Hwy) + controls

# Simulated first-stage coefficients (from Table 2, column 3)
pi_rail = 0.098   # ln(Railroad routes) coefficient on ln(1980 road km)
pi_hwy = 0.033    # ln(Planned Interstate Hwy) coefficient on ln(1980 road km)

# Simulated reduced-form coefficients (implied by TSLS estimate ~0.177)
# TSLS = (gamma1 * pi_rail + gamma2 * pi_hwy) / (pi_rail^2 + pi_hwy^2)
# For a single-instrument ratio: beta = gamma / pi
beta_true = 0.177  # from Table 4, column 3

# Verify: if gamma_rail = beta * pi_rail, then gamma_rail / pi_rail = beta
gamma_rail = beta_true * pi_rail  # = 0.017346
gamma_hwy = beta_true * pi_hwy    # = 0.005841

# The IV estimate recovers beta exactly
beta_recovered_rail = gamma_rail / pi_rail
beta_recovered_hwy = gamma_hwy / pi_hwy

assert np.isclose(beta_recovered_rail, 0.177, atol=1e-10)
assert np.isclose(beta_recovered_hwy, 0.177, atol=1e-10)
assert np.isclose((gamma_rail * pi_rail + gamma_hwy * pi_hwy) /
                  (pi_rail**2 + pi_hwy**2), 0.177, atol=1e-10)
```

[d:toy_check]

## 6. Verification & Where It Breaks

The over-identification test (Hansen's J) yields p-values of 0.61, 0.57, 0.51, 0.96, 0.66, 0.43, and 0.93 across seven specifications, failing to reject the null of joint exogeneity for both instruments [s:020]. However, column 8—which uses only 1950 population as a control—yields a p-value of 0.00 and a nonsensical negative road coefficient of −0.286, indicating that omitting the full population history breaks the exclusion restriction [s:019]. The instruments are relevant: first-stage F-statistics range from 11.01 to 18.21, passing Stock and Yogo (2005) critical values for LIML and TSLs size and bias tests [s:016]. The paper also finds that a 10% increase in large buses causes about a 0.8% population increase but a small increase in poverty, while roads cause a small decrease in poverty—suggesting reallocating money from roads to buses would be growth-improving at the margin [s:002]. The effect of roads (elasticity ~0.2) is stronger than that of human capital or dynamic externalities and about the same magnitude as climate effects, but unlike climate, road provision is a policy variable [s:021].
