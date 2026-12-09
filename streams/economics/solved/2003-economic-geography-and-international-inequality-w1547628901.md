---
schema_version: '2.1'
id: W1547628901
kind: solved_problem
title: Economic geography and international inequality
year: 2003
streams:
- economics
solved_by: Human
epistemic_status: replicated
distillation_status: trusted
source_tier: A
license: OA-Verified
source_sha256: 77faf339ddd3aa596c6bc48b47a8a0fa8ea57d67b73cf81dffc6a2b8ec4c4179
one_sentence_insight: Over 70% of cross-country income variation is explained by geographic
  access to markets and input suppliers, robust to institutional controls.
the_trick: The authors derive two composite indices—market access and supplier access—from
  a new-trade-theory general equilibrium model, then estimate a structural gravity
  equation for bilateral trade flows across 101 countries to obtain predicted values
  of these indices. By regressing wages on the predicted indices rather than raw geography,
  the gravity equation absorbs multilateral resistance and reveals both observed and
  unobserved determinants of access, sidestepping the endogeneity that plagues direct
  regressions of income on distance or openness.
counterfactual: Without the structural gravity-equation grounding, one might attribute
  income differences solely to institutions or social infrastructure, and any unmodelled
  persistent country characteristic correlated with both trade costs and wages would
  confound a direct regression of income on raw geography.
enabling_conditions:
- Structural gravity equation estimated on COMTRADE bilateral trade data for 101 countries
- New-trade-theory model with increasing returns, monopolistic competition, iceberg
  transport costs, and intermediate goods
- Instrumental variables strategy to purge endogeneity from unmodelled persistent
  country characteristics
- Robustness to physical geography, social infrastructure, and institutional quality
  controls
problem_structure:
  objects: Bilateral trade flows between 101 countries, distance-weighted market capacities
    (market access) and supply capacities (supplier access), iceberg transport cost
    matrix, CES demand elasticity, and log GDP per capita.
  unknown: The causal contribution of market access and supplier access to cross-country
    per capita income variation, net of institutional and social-infrastructure confounders.
  constraints: Labour is immobile across countries; unmodelled third variables persistent
    over time and varying across countries may correlate with both wages and access;
    market access and supplier access are highly collinear (correlation 0.88); expenditure
    and output levels are treated as exogenous (partial equilibrium).
  objective: Identify and quantify the share of cross-country income variation explained
    by geographic access to markets and suppliers, validated against structural model
    predictions and robust to omitted-variable controls.
  regime: Cross-sectional regime across 101 countries with bilateral trade data; partial-equilibrium
    setting where factor-market feedbacks are not solved in full general equilibrium.
  invariants: The identity MA = T^(1−σ) · s holds as a linear transformation of market
    capacities through the transport-cost-weighted adjacency matrix; zero-profit conditions
    under CES demand pin down the wage-access relationship; multilateral resistance
    is absorbed by the gravity equation structure.
failed_attempts:
- approach: Narrow transport-cost measurement using only freight and insurance costs
  operator_class: prior_heuristic
  failure_class: missing_observable
  why_it_failed: Transport costs narrowly defined as pure freight and insurance costs
    understate the true magnitude of barriers to trade because they omit other costs
    of transacting at a distance, such as information acquisition and monitoring costs.
  span: s:006
- approach: Standard gravity models with country and partner dummies replaced by income
    and other characteristics
  operator_class: prior_heuristic
  failure_class: non_identifiability_or_confounding
  why_it_failed: Standard gravity models did not capture multilateral resistance—the
    effect of all competing suppliers and markets on bilateral trade costs—so they
    could not isolate the geographic-access channel from other country characteristics.
  span: s:015
- approach: Direct regression of income on raw geography without structural grounding
  operator_class: prior_heuristic
  failure_class: non_identifiability_or_confounding
  why_it_failed: Any unmodelled third variable persistent over time and varying across
    countries could be correlated with both manufacturing wages and market or supplier
    access, making it impossible to simply regress income on raw geography without
    addressing this endogeneity.
  span: s:018
operator_interface:
  requires:
  - A bilateral flow matrix over N units with observed pairwise friction/cost weights
  - A structural model deriving composite indices from first principles (not ad-hoc
    proxies)
  - At least one set of exogenous instruments correlated with the friction weights
    but uncorrelated with residual unit-level heterogeneity
  - Flow data rich enough to identify both sender and receiver fixed effects (multilateral
    resistance)
  produces:
  - Predicted composite indices capturing both observed and unobserved determinants
    of a latent structural variable
  - Consistent estimates of the structural parameter linking the latent variable to
    the outcome, purged of omitted-variable bias
  conflicts_with:
  - When the composite indices are highly collinear (r > 0.85), disentangling their
    separate effects becomes unreliable
  - When expenditure/output levels are themselves endogenous to the structural variable,
    partial-equilibrium estimates are biased
operator_card:
  operator_class: causal_identification_or_iv
  abstract_form: 'Estimate a structural flow equation to construct predicted composite
    indices that absorb both observed and unobserved bilateral frictions, then use
    these predicted indices as instruments in a second-stage regression to identify
    the causal effect of a latent structural variable on an outcome, purging endogeneity
    from persistent unit-level heterogeneity.

    '
  before_state: 'A panel of N units with observed bilateral flows, pairwise friction
    weights, and a target outcome variable, but where the key explanatory variable
    (a composite index of weighted partner capacities) is unobservable or contaminated
    by omitted persistent unit characteristics correlated with both the index and
    the outcome.

    '
  obstacle: 'Direct regression of the outcome on raw geographic or structural proxies
    is confounded by unmodelled third variables persistent over time and varying across
    units; narrow proxies (e.g., pure freight costs) understate the true barrier magnitude
    by omitting information-acquisition and monitoring costs embedded in all bilateral
    frictions.

    '
  transformation: '(1) Estimate a structural gravity equation for bilateral flows
    using exporter capacity, importer capacity, and bilateral friction weights as
    regressors, absorbing multilateral resistance through the flow-equation structure.
    (2) From fitted values, construct predicted composite indices as friction-weighted
    sums of partner capacities. (3) Regress the outcome on predicted indices via instrumental
    variables, where the predicted indices serve as instruments that are correlated
    with the true (unobserved) indices but uncorrelated with residual unit-level heterogeneity.

    '
  invariant_exploited: 'The structural gravity equation''s additive separability of
    exporter and importer fixed effects (multilateral resistance) ensures that predicted
    flows encode the full set of bilateral frictions—observed and unobserved—so that
    friction-weighted aggregates of partner capacities yield indices that are functions
    of the estimated flow structure rather than raw noisy proxies.

    '
  cost_paid: '(1) Requires a correctly specified structural flow model; misspecification
    of the gravity equation propagates into the predicted indices. (2) High collinearity
    between the two composite indices (r ≈ 0.88 in the source) inflates variance of
    individual coefficient estimates. (3) Partial-equilibrium nature: feedback through
    factor-market clearing is not captured, so estimates may understate general-equilibrium
    amplification.

    '
  preconditions:
  - Bilateral flow data available for a sufficiently large cross-section of units
    (N ≥ ~50) to identify the gravity equation
  - Pairwise friction/cost weights observable or estimable (distance, common border,
    etc.)
  - Structural model provides a closed-form mapping from bilateral flows to the composite
    index of interest
  - At least one exogenous source of variation in friction weights (e.g., geographic
    distance) uncorrelated with omitted unit-level determinants of the outcome
  failure_modes:
  - When unmodelled persistent unit characteristics are strongly correlated with both
    the composite index and the outcome, the IV exclusion restriction fails and estimates
    remain biased
  - When the two composite indices are near-collinear, the second-stage regression
    cannot reliably separate their individual contributions
  - When the structural flow model is misspecified (e.g., wrong elasticity of substitution),
    predicted indices inherit systematic bias that IV cannot correct
  - When expenditure or output levels are endogenous to the structural variable, the
    partial-equilibrium approach understates or overstates the true causal effect
sources:
- id: W1547628901
  title: Economic geography and international inequality
  url: https://doi.org/10.1016/j.jinteco.2003.07.001
solves:
- P-economic-geography-and-international-inequality
uses:
- gravity-equation-structural-estimation
- predicted-index-iv-replacement
breaks_obstacle:
- endogeneity-from-unmodelled-persistent-heterogeneity
- narrow-proxy-underestimation-of-barrier-magnitude
depends_on: []
combines_with: []
provenance:
  memory_snapshot_sha: 7b3c2cabffb0
  domain_engineer:
    role: eng-03
    exec_on: eng-16
    box: BoxE
    port: '19016'
    tok_s: 68.1
  clarity_editor:
    role: eng-08
    exec_on: eng-06
    box: BoxB
  operator_normalizer:
    role: eng-10
    exec_on: eng-10
    box: BoxC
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

- **One-Sentence Insight:** More than 70% of the cross-country variation in per capita income can be explained by the geography of access to markets and to sources of supply of intermediate inputs, and this result is robust to the inclusion of other geographical, social, and institutional characteristics [s:001].
- **The Trick:** Rather than regressing income on raw distance or openness, the authors derive from a new-trade-theory general equilibrium model two composite indices—**market access** (distance-weighted sum of partner market capacities) and **supplier access** (distance-weighted sum of partner supplier capacities)—then estimate a gravity equation for bilateral trade flows to obtain predicted values of these indices, and finally regress wages on the predicted indices, thereby using trade data to reveal both observed and unobserved determinants of access [s:013][s:008].
- **Counterfactual:** Without this structural grounding, one might attribute income differences solely to institutions or social infrastructure; but the paper shows that even after controlling for physical geography, social, political, and institutional variables proposed as fundamental determinants, the geography-of-access channel remains quantitatively dominant [s:019][s:007].

## 1. What Was the Problem?

In 1996, manufacturing wages at the 90th percentile of the cross-country distribution were more than fifty times higher than those at the 10th percentile, and despite increasing international economic integration these vast disparities had not been bid away by the mobility of manufacturing firms and plants [s:005]. Many potential reasons existed for firms' reluctance to relocate to low-wage countries—including endowments, technology, institutional quality, and geographical location—but the specific quantitative role of geographical location had never been estimated within a fully-specified structural model [s:005]. Transport costs, though a small share of gross output value, can have a very large effect on value added, and the median land-locked country's shipping costs are more than 50% higher than those of the median coastal country [s:005][s:006]. The core empirical problem was to move beyond narrow measures of freight-and-insurance costs and capture the full set of trade barriers embedded in economic geography—distance, coastline access, and openness—and link them causally to per capita income levels across 101 countries [s:006][s:014].

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)

Prior work focused on transport costs narrowly defined as pure freight and insurance costs, which may understate the true magnitude of barriers to trade if there are other costs to transacting at a distance such as costs of information acquisition and monitoring [s:006]. Standard gravity models replaced country and partner dummies with income and other country characteristics but did not capture what Anderson and van Wincoop (2000) term "multilateral resistance"—the effect of all competing suppliers and markets on bilateral trade costs [s:015]. Crucially, no prior study had introduced **supplier access** alongside market access, nor had they used trade data to reveal both observed and unobserved determinants of access at the cross-country level with labour immobile between geographical units [s:008]. The identification problem was severe: any unmodelled third variable persistent over time and varying across countries could be correlated with both manufacturing wages and market/supplier access, making it impossible to simply regress income on raw geography without addressing this endogeneity [s:018].

## 3. What Solution Worked

The authors built a three-stage empirical strategy derived directly from a new-trade-theory model with increasing returns, monopolistic competition, iceberg transport costs, and intermediate goods in production [s:009][s:010]. **Stage one:** estimate a structural gravity equation for bilateral trade flows across 101 countries using COMTRADE data, with exporter supply capacity, importer market capacity, and bilateral transport costs as regressors [s:014]. **Stage two:** use the estimated trade equation to construct predicted values of market access (MA) and supplier access (SA) for each country—these are distance-weighted sums of partner market and supplier capacities, respectively [s:013]. **Stage three:** regress log GDP per capita on predicted MA and SA (and optionally the relative price of manufacturing goods on predicted SA), using instrumental variables to address endogeneity from unmodelled persistent country characteristics [s:013][s:018]. The key innovation is that trade data reveal not just observed trade costs but also unobserved determinants of access, because the gravity equation absorbs multilateral resistance through the structure of predicted flows [s:008][s:015].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)

1. **Specify the theoretical wage equation.** From the firm's zero-profit condition under CES demand with elasticity σ, the maximum wage a firm in country *i* can afford to pay equals a function of the sum of distance-weighted market capacities of all partner countries—this is "market access" [s:011].
2. **Specify the price-index equation.** The price index for manufacturing goods in country *j* is a function of "supplier access"—the distance-weighted sum of supply capacities of all partner countries—because greater supplier access reduces the cost of intermediate goods [s:012].
3. **Estimate the gravity equation.** Using bilateral trade flow data for 101 countries from COMTRADE, estimate a structural gravity equation where exports depend on exporter supply capacity, importer market capacity, and bilateral transport costs (distance, common border, etc.), with partner dummies capturing multilateral resistance [s:014][s:015].
4. **Construct predicted market and supplier access.** From the estimated trade equation, compute predicted values of market capacities and supply capacities, then aggregate them into MA_i and SA_j using bilateral transport cost weights [s:013].
5. **Regress wages on predicted access.** Using predicted MA and SA as right-hand-side variables and log GDP per capita as the left-hand-side variable, estimate the wage equation via instrumental variables to purge endogeneity from unmodelled persistent country characteristics [s:013][s:018].
6. **Validate with the price equation.** Independently, regress the relative price of manufacturing goods on predicted supplier access to test the model's prediction that supplier access lowers production costs [s:014].
7. **Establish robustness.** Show that results survive inclusion of physical geography measures, social infrastructure variables, and institutional quality controls, confirming that geography-of-access effects are not proxies for omitted institutional factors [s:019][s:007].

## 5. Concrete Walkthrough / Core Equation

Consider a toy world with 3 countries to verify the market access identity. Market access for country *i* is defined as MA_i = Σ_j s_j · T_ij^(1−σ), where s_j is the market capacity of country *j* and T_ij is the iceberg transport cost [s:011][s:013]. We construct a fixed 3×3 transport cost matrix and a vector of market capacities, then verify that the market access vector computed by matrix multiplication matches the element-wise formula. `[d:toy_check]`

```python
# [d:toy_check]
import numpy as np

# 3-country toy example verifying MA_i = sum_j s_j * T_ij^(1 - sigma)
s = np.array([100.0, 200.0, 150.0])          # market capacities
sigma = 4.0                                    # CES elasticity of substitution
T = np.array([
    [1.0, 2.0, 3.0],
    [2.0, 1.0, 1.5],
    [3.0, 1.5, 1.0]
])

# Element-wise transport-cost weight: T_ij^(1 - sigma)
T_weighted = T ** (1.0 - sigma)

# Market access via matrix-vector product
MA_matrix = T_weighted @ s

# Verify element-by-element matches the summation formula
MA_manual = np.array([
    s[0] * T_weighted[0, 0] + s[1] * T_weighted[0, 1] + s[2] * T_weighted[0, 2],
    s[0] * T_weighted[1, 0] + s[1] * T_weighted[1, 1] + s[2] * T_weighted[1, 2],
    s[0] * T_weighted[2, 0] + s[1] * T_weighted[2, 1] + s[2] * T_weighted[2, 2]
])

assert np.allclose(MA_matrix, MA_manual), "Matrix-vector product must equal element-wise sum"

# Country 2 has the largest market capacity (s_2 = 200) and is closest to itself,
# so it should have the highest market access.
assert MA_matrix[1] > MA_matrix[0], "Country 2 (largest s_j, self-distance=1) should beat country 1"
assert MA_matrix[1] > MA_matrix[2], "Country 2 (largest s_j, self-distance=1) should beat country 3"

# Country 1 has smallest market capacity (s_1 = 100) and is farthest from large markets,
# so it should have the lowest market access.
assert MA_matrix[0] < MA_matrix[2], "Country 1 (smallest s_j, far from large markets) should be lowest"

# Verify all market access values are positive
assert np.all(MA_matrix > 0), "All market access values must be positive"

print("Market access values:", MA_matrix)
```

The identity MA = T^(1−σ) · s is the core structural relationship: market access is a linear transformation of market capacities through the transport-cost-weighted adjacency matrix raised to the power (1−σ) [s:011][s:013]. `[d:toy_check]`

## 6. Verification & Where It Breaks

The paper establishes several robustness checks that validate the approach. First, the estimated coefficients on market and supplier access are consistent with plausible values for the structural parameters of the model, providing an internal consistency check that the reduced-form estimates align with theory [s:001]. Second, the results are robust to the inclusion of physical geography measures (as used by Gallup, Sachs and Mellinger, 1998), social infrastructure variables (as argued by Hall and Jones, 1999), and other institutional characteristics [s:007][s:019]. Third, the authors use instrumental variables estimation to test the identifying assumption that distance only matters for per capita income insofar as it affects market access and supplier access, and they are unable to reject this assumption [s:007]. However, the approach has limitations: unmodelled third variables that are persistent over time, vary across countries, and are correlated with both manufacturing wages and market/supplier access remain a concern, particularly for domestic market/supply capacity [s:018]. The correlation between the preferred measures of market and supplier access is 0.88, indicating substantial multicollinearity that complicates disentangling their separate effects [s:019]. Finally, the analysis takes expenditure and output levels as exogenous rather than solving the full general equilibrium, which means the results are partial-equilibrium in nature and may understate feedback effects through factor market clearing [s:012].
