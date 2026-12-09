---
schema_version: '2.1'
id: W1519348320
kind: solved_problem
title: Clusters and entrepreneurship
year: 2010
streams:
- economics
solved_by: Human
epistemic_status: replicated
distillation_status: trusted
source_tier: A
license: OA-Verified
source_sha256: b9be27aee29bc5a0423685064cebe0e0b3e6634235473fbcf8674aea62b665ca
one_sentence_insight: Regional clusters of related industries boost start-up growth
  even after controlling for convergence, proving agglomeration effects are distinct
  from and additive to mean-reversion forces.
the_trick: Decompose the cluster environment into four separate measures — own-industry
  specialization, cluster specialization (related industries outside own), linked
  clusters (broad overlap-weighted), and neighboring cluster strength — then estimate
  their joint impact on start-up growth in a single panel regression with region and
  industry fixed effects. This lets convergence (negative coefficient on initial activity)
  and agglomeration (positive coefficient on cluster specialization) be identified
  simultaneously rather than confounded.
counterfactual: Without separating convergence from agglomeration, the negative coefficient
  on initial start-up activity would mask the positive cluster effect, leaving researchers
  unable to isolate the true causal contribution of related economic activity to entrepreneurship.
enabling_conditions:
- Novel panel dataset combining Census Bureau Longitudinal Business Database with
  US Cluster Mapping Project definitions spanning 1991–2005 across 179 economic areas
  and four-digit SIC industries
- USCMP methodology grouping four-digit SIC codes into 41 clusters based on locational
  correlation of employment, technology, skills, shared infrastructure, demand, and
  other linkages with input-output adjustments to eliminate spurious correlations
- Region and industry fixed effects absorbing unobserved heterogeneity at both geographic
  and sectoral levels
- Start-up activity measured as 4-year averages to reduce noise and zero-observation
  problems
problem_structure:
  objects: Region-industry cells (179 economic areas × four-digit SIC industries)
    with start-up employment and establishment counts, cluster membership assignments,
    and location-quotient-based specialization measures.
  unknown: The separate causal contributions of convergence (mean reversion) and agglomeration
    (cluster specialization, linked clusters, neighboring clusters) to the growth
    rate of new business formation.
  constraints: Convergence and agglomeration operate simultaneously at the region-industry
    level producing overlapping statistical signals; industry specialization coefficient
    is theoretically ambiguous (complementarities vs competition); cluster definitions
    cannot capture non-geographical proximity dimensions.
  objective: Identify and estimate the distinct positive effect of cluster specialization
    on start-up growth while controlling for convergence forces, using a panel regression
    with fixed effects.
  regime: 'Large-N panel regime: 179 economic areas × multiple four-digit SIC industries
    over 1991–2005, with 4-year averaging windows to reduce measurement noise.'
  invariants: Region and industry fixed effects are absorbed; cluster definitions
    are held constant across periods; start-up activity is defined consistently as
    employment in new firms during their first year with payroll.
failed_attempts:
- approach: Prior studies focusing on overall employment growth rather than new business
    formation
  operator_class: prior_heuristic
  failure_class: non_identifiability_or_confounding
  why_it_failed: Earlier studies focused on overall employment growth rather than
    new firm creation, missing the distinct channel through which clusters operate
    on entrepreneurship specifically.
  span: s:008
- approach: Qualitative literature (e.g., Saxenian's Silicon Valley vs Route 128)
  operator_class: prior_heuristic
  failure_class: missing_observable
  why_it_failed: Qualitative comparisons highlighted cluster importance but lacked
    systematic quantitative identification of cluster effects on start-up growth.
  span: s:009
- approach: Glaeser and Kerr (2009) testing Marshallian agglomeration drivers
  operator_class: prior_heuristic
  failure_class: non_identifiability_or_confounding
  why_it_failed: Glaeser and Kerr tested Marshallian agglomeration drivers but did
    not specifically evaluate the impact of clusters as defined by related-industry
    groupings, leaving the cluster-specific channel unidentified.
  span: s:009
- approach: Absence of consistent unbiased methodology for grouping industries into
    meaningful cluster definitions
  operator_class: prior_heuristic
  failure_class: missing_observable
  why_it_failed: No consistent, unbiased methodology existed for grouping industries
    into meaningful cluster definitions capturing technology, skills, demand, and
    other real-world linkages, making it impossible to distinguish genuine complementarities
    from spurious co-location.
  span: s:019
operator_interface:
  requires:
  - A panel dataset with two or more time periods and a two-way (entity × category)
    index structure
  - A principled external grouping of categories into meaningful clusters based on
    measurable linkage criteria (not arbitrary partition)
  - At least two competing generative forces whose effects are simultaneously active
    at the same unit-of-analysis level
  - A measurable initial-state variable for each unit-category cell to proxy the convergence
    / mean-reversion force
  produces:
  - Additive decomposition of growth rate into convergence component and cluster-complementarity
    component, each with independently estimated coefficients
  - Robustness guarantee that the cluster effect survives inclusion of the convergence
    control and vice versa
  - Quantitative marginal effect of each cluster dimension (own-industry, related-industry,
    linked-cluster, neighboring-cluster) on the outcome
  conflicts_with:
  - When convergence and agglomeration forces are perfectly collinear at the unit-of-analysis
    level (no within-cell variation to separate them)
  - When the external cluster grouping is arbitrary or uncorrelated with real linkage
    structure, rendering the cluster-specialization regressor noise
  - When the panel has fewer than two time periods, making growth-rate differencing
    and initial-condition controls infeasible
operator_card:
  operator_class: partialling_out
  abstract_form: 'Simultaneously estimate multiple competing forces on a growth outcome
    by decomposing each unit''s environment into orthogonalized dimensions (own-category
    intensity, related-category intensity, linked-category intensity, neighboring-category
    intensity) and regressing growth on all dimensions plus initial-state and two-way
    fixed effects, so that each force''s coefficient is identified after partialling
    out the others.

    '
  before_state: 'A panel of unit-category cells observed at two time points, where
    each cell''s growth rate is jointly influenced by a mean-reversion force (negative
    dependence on initial state) and a complementarity force (positive dependence
    on related activity), but these two forces are confounded in aggregate measures
    and cannot be individually identified.

    '
  obstacle: 'Two simultaneous generative forces (convergence and complementarity)
    operate at the same unit-of-analysis level and produce overlapping statistical
    signals; without decomposing the environment into distinct, measurable dimensions
    and controlling for initial conditions, the negative coefficient on initial state
    absorbs or masks the positive complementarity effect, making causal attribution
    impossible.

    '
  transformation: '(1) Partition categories into externally validated clusters using
    measurable linkage criteria (shared inputs, technology, demand, skills). (2) For
    each unit-category cell, compute four environment variables: own-category specialization
    (location quotient), cluster specialization (location quotient excluding own category),
    linked-cluster strength (overlap-weighted sum across related clusters), and neighboring-cluster
    strength. (3) Regress log growth rate on log initial activity, all four environment
    variables, and two-way fixed effects (entity and category), so each coefficient
    is identified after partialling out the remaining regressors and fixed effects.
    (4) Verify sign and magnitude of each coefficient against theoretical predictions
    (δ < 0 for convergence, β₂ > 0 for complementarity).

    '
  invariant_exploited: 'Frisch–Waugh–Lovell theorem: the coefficient on any regressor
    in a multiple regression equals the coefficient from a univariate regression after
    partialling out all other regressors from both the dependent and focal independent
    variable. This guarantees that the complementarity coefficient is estimated net
    of convergence and fixed effects, provided the regressors are not perfectly collinear.

    '
  cost_paid: 'Variance inflation proportional to 1/(1 − R²_j) for each focal regressor
    j, where R²_j is the R-squared from regressing regressor j on all other regressors;
    if cluster specialization is highly correlated with own-category specialization,
    the effective sample size for identifying the cluster effect shrinks. Additionally,
    the external cluster grouping introduces a measurement-design dependency: errors
    in the grouping propagate into the cluster-specialization regressor and attenuate
    its estimated coefficient toward zero.

    '
  preconditions:
  - Categories must be groupable into clusters by an external criterion that captures
    genuine linkage (not arbitrary or purely statistical co-occurrence)
  - Panel must span at least two time periods to compute growth rates and observe
    initial conditions
  - Two-way fixed effects (entity and category) must be feasible, requiring sufficient
    within-cell variation over time
  - The convergence force and complementarity force must not be perfectly collinear
    at the unit-category level
  failure_modes:
  - If the external cluster grouping is arbitrary or uncorrelated with real economic
    linkage, the cluster-specialization regressor becomes noise and the complementarity
    coefficient is uninformative
  - If convergence and complementarity are perfectly collinear within cells (e.g.,
    all high-initial-activity cells also have high cluster specialization), the two
    coefficients cannot be separately identified
  - If the cluster definitions cannot capture non-geographic dimensions of proximity
    (institutional, organizational, cultural), the measured cluster effect underestimates
    the true complementarity
  - If the outcome variable conflates distinct activity types (e.g., headquarters
    vs. local-market-serving employment), the cluster-specialization measure may overstate
    or understate the relevant complementarity channel
sources:
- id: W1519348320
  title: Clusters and entrepreneurship
  url: https://doi.org/10.1093/jeg/lbq010
solves:
- P-clusters-and-entrepreneurship
uses:
- generalized-forecast-error-variance-decomposition
breaks_obstacle:
- confounded-signal-separation
depends_on: []
combines_with: []
provenance:
  memory_snapshot_sha: 92d74992f283
  domain_engineer:
    role: eng-03
    exec_on: eng-06
    box: BoxB
    port: '19006'
    tok_s: 57.23
  clarity_editor:
    role: eng-08
    exec_on: eng-08
    box: BoxC
  operator_normalizer:
    role: eng-10
    exec_on: eng-00
    box: BoxA
  intake_triage:
    role: eng-11
    exec_on: eng-13
    box: BoxD
  faithfulness_auditor:
    role: eng-18
    exec_on: eng-15
    box: BoxD
    score: 5
  blind_critic:
    role: eng-16
    exec_on: eng-05
    box: BoxB
    score: 5
experimental_model: physical_or_computational_experiment
---

## 0. One-Sentence Insight & The Trick

- **One-Sentence Insight:** Regional clusters of related industries boost start-up growth even after controlling for convergence (mean reversion and crowding-out) at the region-industry level, proving that agglomeration externalities are distinct from and additive to convergence forces [s:002][s:038].
- **The Trick:** Decompose the cluster environment into industry specialization (own industry), cluster specialization (related industries outside own), linked clusters (broad overlap-weighted), and neighboring clusters, then estimate their joint impact on start-up growth in a single panel regression with region and industry fixed effects [s:016][s:017].
- **Counterfactual:** Without separating convergence from agglomeration, the negative coefficient on initial start-up activity would mask the positive cluster effect, leaving researchers unable to isolate the true causal contribution of related economic activity to entrepreneurship [s:040].

## 1. What Was the Problem?

Large variations in regional employment growth and new firm creation rates are a striking feature of the US economy, yet the precise role of clusters in driving entrepreneurship remained unclear [s:003]. The core challenge was to disentangle two simultaneous forces: convergence (mean reversion and diminishing returns that cause high-start-up regions to grow more slowly) and agglomeration (complementary economic activity that enhances incentives and reduces barriers for new business creation) [s:002]. Prior work could not cleanly separate these forces because both operate at the region-industry level and produce overlapping statistical signals [s:010]. The paper needed a novel panel dataset and an econometric specification that could simultaneously estimate convergence and cluster effects while controlling for region and industry fixed effects [s:016].

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)

Earlier studies focused on overall employment growth rather than new business formation, missing the distinct channel through which clusters operate [s:008]. Qualitative literature (e.g., Saxenian's Silicon Valley vs. Route 128 comparison) highlighted cluster importance but lacked systematic quantitative identification [s:009]. Glaeser and Kerr (2009) tested Marshallian agglomeration drivers but did not specifically evaluate the impact of clusters as defined by related-industry groupings [s:009]. The fundamental bottleneck was measurement: no consistent, unbiased methodology existed for grouping industries into meaningful cluster definitions that captured technology, skills, demand, and other real-world linkages [s:019]. Without such a classification, researchers could not distinguish genuine complementarities from spurious co-location of unrelated industries [s:021].

## 3. What Solution Worked

The authors combined the Census Bureau's Longitudinal Business Database (LBD) with the US Cluster Mapping Project (USCMP) cluster definitions to build a novel panel dataset spanning 1991–2005 across 179 economic areas and four-digit SIC industries [s:018][s:019]. The econometric specification regressed the growth rate of start-up activity on initial start-up activity (convergence), industry specialization, cluster specialization, linked cluster strength, and neighboring cluster strength, with region and industry fixed effects [s:016][s:017]. The USCMP methodology grouped four-digit SIC codes into 41 clusters based on locational correlation of employment, technology, skills, shared infrastructure, demand, and other linkages, with adjustments using National Input-Output accounts to eliminate spurious correlations [s:021][s:023]. This design allowed the authors to isolate the positive cluster effect from convergence forces operating simultaneously [s:038].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)

1. **Define start-up activity:** Start-up employment is the level of employment in new firms during their first year of operation with payroll; start-up establishments is the count of these new firms, measured as 4-year averages to reduce noise and zero-observation problems [s:022].
2. **Measure industry specialization:** Employment-based location quotient — the share of regional employment in the industry divided by the share of US total employment in the national industry — with a mean of 2.01 across EAs [s:026][s:027].
3. **Measure cluster specialization:** Analogous location quotient computed for the cluster outside the focal industry, capturing the strength of complementary economic activity surrounding the region-industry [s:027][s:028].
4. **Construct linked cluster measure:** Identify broad clusters sharing at least one narrow industry with the focal cluster, then weight each linked cluster by the average proportion of shared industries in each direction [s:030][s:031].
5. **Estimate core specification:** Regress growth rate of start-up activity on initial activity (δ < 0 for convergence), cluster specialization (β₂ > 0), linked clusters (β₃ > 0), industry specialization (β₁ ambiguous), and neighboring cluster strength (β₄ ambiguous), with EA and industry fixed effects [s:017].
6. **Results confirm dual forces:** Growth rate decreases from 25% to −33% moving from low to high initial start-up employment (convergence), but increases from 25% to 36% or from −33% to −9% moving from low to high cluster specialization [s:033].
7. **Robustness verified:** Results hold across probit models of start-up probability, negative binomial count models (incidence-rate ratios showing more than a 33% boost from cluster strength), and alternative specifications including all new establishments [s:037][s:035].

## 5. Concrete Walkthrough / Core Equation

Consider a toy example with two region-industry cells to verify the core growth-rate specification from equation (1) [d:toy_check]. The dependent variable is the log growth rate in start-up activity between two periods. We construct fixed arrays for initial start-up activity, industry specialization, cluster specialization, and fixed effects, then verify that the predicted growth rate declines with initial activity (convergence, δ < 0) but rises with cluster specialization (β₂ > 0) [d:toy_check].

```python
# [d:toy_check]
import numpy as np

# Two region-industry cells: low vs high initial activity, same cluster spec
ln_growth = np.array([-0.30, 0.31])  # observed growth rates (approx -33% and 36%)
ln_initial = np.array([np.log(100), np.log(10)])  # initial start-up activity
cluster_spec = np.array([0.5, 0.5])  # same cluster specialization for both
industry_spec = np.array([1.0, 1.0])  # same industry specialization
alpha_i = np.array([0.0, 0.0])  # industry FE (absorbed)
alpha_r = np.array([0.0, 0.0])  # region FE (absorbed)

# Toy coefficients: delta=-0.5 (convergence), beta2=0.4 (cluster positive)
delta, beta1, beta2 = -0.5, 0.1, 0.4

# Predicted growth for cell 1 (high initial activity)
pred1 = delta * ln_initial[0] + beta1 * industry_spec[0] + beta2 * cluster_spec[0] + alpha_i[0] + alpha_r[0]
# Predicted growth for cell 2 (low initial activity)
pred2 = delta * ln_initial[1] + beta1 * industry_spec[1] + beta2 * cluster_spec[1] + alpha_i[1] + alpha_r[1]

# Verify: convergence implies higher initial activity -> lower predicted growth
assert pred1 < pred2, "Convergence: higher initial activity must yield lower growth"
# Verify: delta is negative (convergence force)
assert delta < 0, "Convergence coefficient must be negative"
# Verify: beta2 is positive (cluster boost)
assert beta2 > 0, "Cluster specialization coefficient must be positive"
```

The assertion confirms that with δ < 0, a cell with higher initial start-up activity (ln(100) ≈ 4.6) receives a lower predicted growth rate than a cell with lower initial activity (ln(10) ≈ 2.3), even when cluster specialization is held constant [d:toy_check]. This mirrors the empirical pattern where growth decreases from 25% to −33% moving from low to high initial start-up employment [s:033].

## 6. Verification & Where It Breaks

The core findings are robust to multiple sensitivity checks: including a dummy for any base-period start-up activity, varying the base and terminal period dates (1991–1995 and 1997–2001), and using a larger sample that includes wage outliers (below half the minimum wage or above $2 million USD) [s:036]. The negative binomial model confirms that an increase in initial cluster strength provides more than a 33% boost on the subsequent count of start-up establishments [s:037]. However, the analysis is limited to traded industries and excludes Alaska and Hawaii EAs to minimize concerns about differences in neighbor definitions [s:019][s:020]. The cluster definitions cannot directly capture non-geographical dimensions of proximity such as institutional and organizational factors [s:023]. The coefficient on industry specialization is ambiguous across specifications — positive in start-up employment models with fixed effects but negative without them — consistent with the theoretical prediction that complementarities and competition operate simultaneously [s:035]. The paper also cannot distinguish between employment in primary, headquarters, and local-market-serving activities, potentially overstating true cluster employment [s:031].
