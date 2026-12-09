---
schema_version: '2.1'
id: W2013963437
kind: solved_problem
title: Convergence Across States and Regions
year: 1991
streams:
- economics
solved_by: Human
epistemic_status: replicated
distillation_status: trusted
source_tier: A
license: OA-Verified
source_sha256: d3d418bf4af1782f04eab5fc8cb8d501f8419ad704ef18083439fa27225ead68
one_sentence_insight: Poor U.S. states and European regions grow faster than rich
  ones, but convergence is only about 2 percent per year, so gaps close very slowly.
the_trick: Regress the log of growth rates on the log of initial income per capita
  while controlling for sectoral composition (agriculture shares, industry mix) and
  adding regional dummies, which isolates the conditional convergence coefficient
  β from confounding structural differences. The neoclassical growth equation with
  diminishing returns to capital provides the theoretical anchor, and the sectoral
  controls absorb correlated shocks to agriculture or oil that would otherwise bias
  β.
counterfactual: Without controlling for sectoral composition effects, correlated shocks
  to agriculture or oil differentially affect economies with different sectoral weights,
  biasing the estimated convergence rate. Without regional dummies, differences in
  steady-state values across regions confound β, making it impossible to distinguish
  true convergence from structural heterogeneity.
enabling_conditions:
- Long time-series panel data (47 U.S. states, 1880–1988) providing sufficient cross-sectional
  and temporal variation
- Neoclassical growth model with diminishing returns to capital and exogenous technological
  progress as theoretical foundation
- Sectoral composition variables (initial agricultural shares, sectoral weights) available
  to control for correlated structural shocks
- Regional dummies to proxy for unobserved steady-state differences across economies
- Coefficient stability of β across subperiods, verified at the 5 percent significance
  level
problem_structure:
  objects: Per capita personal income levels and growth rates for N regional economies
    (47 U.S. states, 73 European regions) observed over long time panels; sectoral
    composition vectors (agricultural shares, industry weights); regional dummy variables;
    log initial income as the key regressor.
  unknown: The conditional convergence coefficient β — the rate at which output per
    effective worker approaches its steady state — and whether β is stable across
    subperiods and regions.
  constraints: Diminishing returns to capital, exogenous technological progress, full
    employment, fixed labor-force-to-population relation, saving rates from utility-maximizing
    infinite-horizon households. Steady-state values x_i and θ_i may differ across
    economies and must be held constant to identify β.
  objective: Identify and estimate β consistently by regressing growth rates on log
    initial income while controlling for sectoral composition and regional fixed effects,
    then verify coefficient stability across subperiods and specifications.
  regime: Long-run neoclassical growth regime with large cross-sectional samples (47–73
    regions) and extended time panels (100+ years for U.S. states, 40+ years for European
    regions), where diminishing returns dominate and technology is exogenous.
  invariants: The convergence coefficient β is invariant across subperiods (stability
    accepted at 5 percent level). Pure differences in technology levels do not affect
    β. Within-region and between-region convergence rates converge toward similar
    steady-state behavior for U.S. regions.
failed_attempts:
- approach: Unconditional cross-country growth regressions without controlling for
    steady-state heterogeneity
  operator_class: prior_heuristic
  failure_class: non_identifiability_or_confounding
  why_it_failed: Without controlling for differences in steady-state values (x_i and
    θ_i) across economies due to technology, preferences, and natural resources, the
    convergence coefficient β is confounded and cannot be cleanly identified from
    the regression.
  span: s:006
- approach: Raw cross-sectional dispersion tracking without sectoral controls
  operator_class: prior_heuristic
  failure_class: non_identifiability_or_confounding
  why_it_failed: Disturbances such as war and shocks to agriculture or oil affect
    economies differentially, temporarily raising cross-sectional variance and biasing
    convergence estimates if sectoral composition effects are not held constant.
  span: s:007
- approach: Convergence estimation without regional dummies or sectoral weight variables
  operator_class: prior_heuristic
  failure_class: non_identifiability_or_confounding
  why_it_failed: Without regional dummies to proxy for differences in steady-state
    values and sectoral weight variables to absorb correlated shocks, the estimated
    β varies substantially across subperiods and cannot be distinguished from compositional
    effects.
  span: s:010
operator_interface:
  requires:
  - Panel or cross-section of units observed at two or more time points with a scalar
    outcome (e.g., log income per capita)
  - Exogenous or structural controls for unit-specific steady-state determinants (sectoral
    composition, regional dummies) that are separable from the convergence coefficient
  - Diminishing-returns-to-capital or equivalent concavity assumption ensuring a negative
    feedback from distance-to-frontier
  produces:
  - A scalar convergence rate β with standard error, interpretable as the exponential
    decay rate of the gap to steady state
  - A decomposition of cross-sectional dispersion into within-group and between-group
    components, each with its own β estimate
  conflicts_with:
  - Units whose steady-state parameters differ so substantially that the single-β
    specification is misspecified (between-region β diverges from within-region β)
  - Time periods dominated by large structural shocks (war, commodity-price regime
    changes) that are not captured by the control variables, biasing β toward zero
    or producing sign reversal
operator_card:
  operator_class: partialling_out
  abstract_form: 'Regress the growth rate of a scalar outcome on its initial level
    while partialling out unit-specific fixed effects and sectoral-composition controls,
    isolating a single convergence coefficient β from confounding heterogeneity in
    steady-state targets.

    '
  before_state: 'A panel of heterogeneous units (regions, states, countries) each
    with an observed outcome level at time t=0 and t=T, where units differ in unobserved
    steady-state determinants (technology, preferences, resource endowments, sectoral
    mix) that are correlated with both initial levels and subsequent growth, making
    the raw growth-vs-initial-level slope a biased estimate of the convergence rate.

    '
  obstacle: 'The convergence coefficient β is confounded by cross-unit heterogeneity
    in steady-state values: without controlling for structural differences (sectoral
    composition, regional fixed effects), correlated shocks and persistent unit-specific
    traits inflate or deflate the estimated slope, conflating true conditional convergence
    with spurious divergence or convergence driven by omitted structural variables.

    '
  transformation: '(1) Specify a linear growth equation g_i = α − β·log(y_{i,0}) +
    γ''·S_i + δ_r + ε_i, where S_i is a vector of sectoral-composition weights and
    δ_r are regional dummies. (2) Estimate β by OLS (or GLS for panel structure),
    partialling out S_i and δ_r so that β captures only the within-group convergence
    net of steady-state heterogeneity. (3) Verify stability of β across subperiods
    and specifications (with/without controls, within-region vs. between-region) to
    confirm that the partialled-out coefficient is robust.

    '
  invariant_exploited: 'The neoclassical concavity assumption (diminishing returns
    to capital) guarantees a negative feedback from distance-to-steady-state, so that
    after partialling out additive unit-specific and sector-specific confounders,
    the residual slope on initial log-level is identified as the structural convergence
    rate β. The Frisch–Waugh–Lovell theorem ensures that the coefficient on log(y_{i,0})
    in the full regression equals the coefficient from a regression of the residualized
    growth rate on the residualized initial log-level.

    '
  cost_paid: 'Degrees-of-freedom loss from including sectoral-composition controls
    and regional dummies (k additional parameters reduce residual d.f. by k). Variance
    inflation of β̂ when sectoral weights are collinear with initial income levels,
    quantifiable via 1/(1 − R²_j) where R²_j is the R² from regressing log(y_{i,0})
    on the control set. Assumes additive separability of controls from the convergence
    channel; non-additive interactions between sectoral mix and β are not captured.

    '
  preconditions:
  - Concavity of the production function (or equivalent diminishing-returns mechanism)
    ensuring a well-defined negative β
  - Additive separability of unit-specific and sector-specific confounders from the
    convergence coefficient (no interaction between controls and the convergence channel)
  - Sufficient within-unit time variation or cross-unit dispersion to identify β after
    partialling out fixed effects
  - Control variables (sectoral shares, regional dummies) that are not themselves
    functions of the convergence process (no bad controls)
  failure_modes:
  - When steady-state parameters differ so much across groups that the single-β model
    is misspecified, the between-region β diverges from the within-region β and the
    pooled estimate is uninterpretable
  - When large structural shocks (war, commodity booms) are not captured by the control
    set, β is biased toward zero and the convergence rate is underestimated
  - When sectoral-composition controls are endogenous to the convergence process (e.g.,
    structural transformation is itself part of the convergence mechanism), partialling
    them out removes genuine convergence signal and biases β upward
  - When the number of units is small relative to the number of controls and fixed
    effects, overfitting inflates the variance of β̂ and the estimate becomes unstable
    across subperiods
sources:
- id: W2013963437
  title: Convergence Across States and Regions
  url: https://doi.org/10.2307/2534639
solves:
- P-convergence-across-states-and-regions
uses:
- partialling-out-with-regional-fixed-effects
breaks_obstacle:
- confounded-convergence-coefficient-from-heterogeneous-steady-states
depends_on: []
combines_with:
- W2133207356
provenance:
  memory_snapshot_sha: e857de125849
  domain_engineer:
    role: eng-03
    exec_on: eng-06
    box: BoxB
    port: '19006'
    tok_s: 59.64
  clarity_editor:
    role: eng-08
    exec_on: eng-06
    box: BoxB
  operator_normalizer:
    role: eng-10
    exec_on: eng-09
    box: BoxC
  intake_triage:
    role: eng-11
    exec_on: eng-02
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
    score: 4
experimental_model: physical_or_computational_experiment
---

## 0. One-Sentence Insight & The Trick

- **One-Sentence Insight:** Poor U.S. states and European regions grow faster than rich ones, but the convergence rate is only about 2 percent a year, meaning the gap between a typical poor and rich state diminishes very slowly [s:002].
- **The Trick:** Regress the log of growth rates on the log of initial income per capita, controlling for sectoral composition and regional dummies, to isolate the conditional convergence coefficient β from confounding structural differences across economies [s:006][s:014].
- **Counterfactual:** Without controlling for sectoral composition effects (agriculture shares, industry mix), the estimated convergence rate would be biased because correlated shocks to agriculture or oil differentially affect economies with different sectoral weights [s:007][s:013].

## 1. What Was the Problem?

The central question was whether poor countries or regions tend to converge toward rich ones, specifically whether the poor countries of Africa, South Asia, and Latin America would grow faster than developed countries, whether southern Italy would catch up to the north, and how fast eastern Germany would attain western prosperity after unification [s:001]. The empirical evidence for convergence had been a subject of debate, with some economic theories predicting convergence but conflicting empirical results [s:001]. The authors needed to examine growth and dispersion of personal income across U.S. states since 1880, relate state-level patterns to regional behavior, and analyze the interplay between net migration and economic growth [s:001]. They also needed to forecast the convergence process for eastern regions of unified Germany based on historical patterns [s:002].

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)

The key bottleneck was distinguishing between two concepts: β convergence (poor economies growing faster than rich ones) and σ convergence (decline over time in cross-sectional dispersion of per capita income) [s:006]. Without controlling for differences in steady-state values (x_i and θ_i), which may differ across economies due to technology, preferences, and natural resources, the convergence coefficient β would be confounded [s:006]. Disturbances such as war and shocks to agriculture or oil affect economies differentially, temporarily raising cross-sectional variance and biasing estimates if not held constant [s:007]. The authors needed to isolate β empirically by holding constant differences in steady-state values, but variations in these values seemed minor across U.S. states [s:006].

## 3. What Solution Worked

The solution was a growth equation deriving from the neoclassical model with diminishing returns to capital, exogenous technological progress, and full employment, where the convergence coefficient β indicates the rate at which output per effective worker approaches its steady state [s:003]. The authors estimated β by regressing growth rates on initial income levels across 47 U.S. states from 1880 to 1988, finding a strong negative correlation (-0.93) between average growth rate and log of initial per capita personal income [s:009]. They controlled for sectoral composition effects using initial agricultural shares and sectoral weight variables to account for correlated shocks [s:013][s:014]. The joint estimate for nine subperiods was β = 0.0224 (s.e. = 0.0022), accepting the hypothesis of coefficient stability at the 5 percent level, suggesting β convergence at a rate somewhat above 2 percent a year [s:014].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)

1. **Establish the theoretical foundation:** The neoclassical model assumes diminishing returns to capital, exogenous technological progress, full employment, and a fixed relation between labor force and population, with saving rates derived from utility-maximizing households over an infinite horizon [s:003].

2. **Define the convergence equation:** The coefficient β measures the rate at which output per effective worker approaches its steady-state value, with the error term being a distributed lag of disturbances between dates t-T and t [s:003].

3. **Measure β convergence empirically:** Plot average growth rates from 1880 to 1988 against log of per capita personal income in 1880 for 47 U.S. states, revealing a correlation of -0.93, with southern states having low initial income and high growth [s:009].

4. **Control for sectoral composition:** Include initial agricultural shares and sectoral weight variables (S_it) that reflect shocks to agriculture, oil, and other sectors interacting with state concentration, to isolate the convergence coefficient from compositional effects [s:013][s:014].

5. **Add regional dummies:** Introduce regional dummies for each subperiod to proxy for differences in steady-state values and absorb fixed regional effects in the error term, improving fits and reducing variation in β over subperiods [s:010].

6. **Verify stability across specifications:** The joint estimate of β = 0.0224 (s.e. = 0.0022) with sectoral controls, and β = 0.0187 (s.e. = 0.0069) for between-region convergence, both accept coefficient stability, suggesting regions converge toward similar steady-state behavior [s:014][s:015].

7. **Examine σ convergence separately:** Track the unweighted cross-sectional standard deviation of log per capita personal income, which declined from above 0.5 to a plateau around 0.15-0.20, showing long-term σ convergence [s:016].

## 5. Concrete Walkthrough / Core Equation

Consider a simplified convergence equation where the growth rate of output per worker is a linear function of the log of initial output per worker: g_i = α - β·log(y_i,0), where β is the convergence coefficient [d:toy_check]. For three states with initial log incomes of 1.0, 2.0, and 3.0, and β = 0.0224 (the empirical estimate from the paper), the growth rates should be inversely related to initial income [d:toy_check]. The algebraic identity to verify is that the difference in growth rates equals -β times the difference in log initial incomes [d:toy_check].

```python
# [d:toy_check]
import numpy as np

# Three states with different initial log incomes
log_y0 = np.array([1.0, 2.0, 3.0])
beta = 0.0224  # convergence coefficient from paper
alpha = 0.05   # constant term

# Calculate growth rates
growth_rates = alpha - beta * log_y0

# Verify: growth rate difference equals -beta * log income difference
# For states 0 and 1: growth_0 - growth_1 should equal -beta * (log_y0_0 - log_y0_1)
growth_diff_01 = growth_rates[0] - growth_rates[1]
expected_diff_01 = -beta * (log_y0[0] - log_y0[1])

assert np.isclose(growth_diff_01, expected_diff_01, rtol=1e-10), \
    "Growth rate difference identity failed"

# Verify: poorer state (lower log_y0) has higher growth rate
assert growth_rates[0] > growth_rates[1] > growth_rates[2], \
    "Convergence pattern violated"
```

## 6. Verification & Where It Breaks

The empirical estimates show β convergence at approximately 2 percent a year across U.S. states from 1880 to 1988, with the joint estimate of β = 0.0224 (s.e. = 0.0022) when controlling for sectoral composition [s:014]. The same framework applied to 73 regions of Western Europe since 1950 yields a similar convergence rate of about 2 percent a year [s:002]. However, the convergence process is not rapid: the gap between the typical poor and rich state diminishes at roughly 2 percent a year, meaning convergence will occur but only at a slow pace [s:002]. The results for eastern Germany are "not very encouraging" based on the histories of U.S. states and European regions [s:002].

The approach breaks down when steady-state values differ substantially across economies, because the convergence coefficient β assumes similar underlying parameters of technology and preferences [s:004]. The authors note that pure differences in technology levels do not affect β, so convergence coefficients can be similar across economies that appear very different in other respects [s:004]. However, if economies differ substantially in steady-state behavior after holding constant regional differences and sectoral composition, the between-region β convergence would not match within-region convergence [s:015]. The findings suggest that U.S. regions are converging toward similar steady-state behavior, but this may not generalize to economies with fundamentally different structural characteristics [s:015].
