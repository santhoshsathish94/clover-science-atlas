---
schema_version: '2.1'
id: W2510136745
kind: solved_problem
title: Biodiversity at multiple trophic levels is needed for ecosystem multifunctionality
year: 2016
streams:
- earth-climate
solved_by: Human
epistemic_status: replicated
distillation_status: trusted
source_tier: A
license: other-oa
source_sha256: 194fe4a4a02522409bf459348414e2d0f967662680a8a436f813951d0c5112c4
one_sentence_insight: Biodiversity across multiple trophic groups drives ecosystem
  services far more strongly than any single group alone, meaning single-taxon studies
  have greatly underestimated nature's functional importance.
the_trick: The authors simultaneously measured richness and abundance of nine trophic
  groups (4,600 taxa) alongside 14 ecosystem services across 150 real grasslands,
  then used multiple regression on environment-corrected residuals to isolate each
  group's independent contribution. This revealed that richness of different groups
  complemented each other's positive effects on multifunctionality, while abundances
  tended to dampen each other—so only a multitrophic lens captures the full picture.
counterfactual: Without multitrophic measurement, a single-group study would miss
  complementary positive effects that arise when richness across groups combines,
  yielding contradictory or incomplete conclusions about biodiversity's functional
  role. The study would also be unable to distinguish whether richness or abundance
  drives service delivery, since these two dimensions behave differently across trophic
  levels.
enabling_conditions:
- Simultaneous measurement of nine trophic groups (4,600 taxa) across 150 real grassland
  sites in three German regions
- Environment correction via residuals from linear models controlling for region,
  land-use intensity, and co-varying factors
- Multifunctionality metrics computed over all 501 possible combinations of 14 ecosystem
  services at four thresholds
- Multiple regression framework (Frisch–Waugh–Lovell) to isolate partial slopes for
  each trophic group
problem_structure:
  objects: Nine trophic groups of biodiversity (richness and abundance vectors per
    site), 14 ecosystem service measurements per site, and environmental covariates
    (region, land-use intensity, climate) across 150 grassland plots.
  unknown: The independent (partial) contribution of each trophic group's richness
    and abundance to multifunctionality, after correcting for environmental confounders
    and other trophic groups.
  constraints: Biodiversity effects must be disentangled from abiotic drivers (region,
    land-use intensity). Different trophic groups may have complementary or opposing
    effects. Measurement heterogeneity exists across groups (counts vs. cover vs.
    sequence reads). Abundance and richness of some groups are highly correlated (Spearman
    ρ > 0.6), requiring exclusion.
  objective: Identify which trophic groups' richness and abundance most strongly and
    independently predict multifunctionality across all combinations of ecosystem
    services, and determine whether multitrophic richness exceeds single-group effects.
  regime: Landscape-scale real-world grassland ecosystems with realistic gradients
    of land-use intensity, temperature (~3 °C range), and precipitation (~500 mm range)
    across 150 sites—neither simplified experimental plots nor purely theoretical
    asymptotics.
  invariants: The Frisch–Waugh–Lovell theorem guarantees that partial slopes from
    multiple regression equal slopes from residualized simple regression, so the isolation
    of each group's effect is mathematically exact regardless of which other groups
    are included as controls.
failed_attempts:
- approach: Single-trophic-group studies focusing on one taxon in isolation
  operator_class: prior_heuristic
  failure_class: non_identifiability_or_confounding
  why_it_failed: Prior studies focused on single trophic groups in isolation, which
    greatly underestimated the functional importance of biodiversity because the effects
    of different groups may complement or oppose each other, making single-group conclusions
    contradictory or incomplete [s:010][s:005].
  span: s:010
- approach: Simplified controlled experiments isolating one biodiversity dimension
  operator_class: prior_heuristic
  failure_class: non_identifiability_or_confounding
  why_it_failed: Experiments necessarily simplified the complexity of natural ecosystems
    and controlled for environmental drivers, so they could not reveal how multitrophic
    diversity interacts in realistic landscapes where biodiversity loss occurs across
    many taxa simultaneously [s:004].
  span: s:004
- approach: Single-taxon focus ignoring simultaneous biodiversity loss across taxa
  operator_class: prior_heuristic
  failure_class: missing_observable
  why_it_failed: Biodiversity loss occurs across many taxa simultaneously, not just
    within one group, so any single-taxon focus misses the full picture of how biodiversity
    drives ecosystem functioning and cannot predict multifunctionality outcomes [s:004][s:005].
  span: s:004
operator_interface:
  requires:
  - Multiple distinct predictor groups whose independent contributions must be isolated
    from shared confounders
  - A measurable response variable that can be regressed on each predictor group after
    residualization
  - Sufficient sample size relative to number of predictors to avoid overfitting in
    multiple regression
  produces:
  - Partial slopes for each predictor group corrected for all other groups and confounders
  - Quantified complementarity or opposition between predictor groups' effects on
    the response
  conflicts_with:
  - When predictor groups are highly collinear (e.g., Spearman rho > 0.6), partialling-out
    inflates variance via 1/sin^2(theta) Frisch-Waugh-Lovell factor and may exclude
    or destabilize estimates
  - When the response is non-additive across predictor groups (strong interaction
    effects), additive multiple regression on residuals misses cross-group synergy
operator_card:
  operator_class: partialling_out
  abstract_form: 'Estimate the independent contribution of each predictor group to
    a response by residualizing both the response and each focal predictor on all
    other predictors and confounders, then computing partial regression slopes (Frisch–Waugh–Lovell
    decomposition).

    '
  before_state: 'A multivariate system where multiple predictor groups and environmental
    confounders are simultaneously correlated with a response, making it impossible
    to attribute effects to any single group from marginal (unconditional) associations
    alone.

    '
  obstacle: 'Marginal correlations between each predictor group and the response are
    confounded by other predictor groups and external covariates; single-group analyses
    yield contradictory or incomplete conclusions because effects of different groups
    may complement or oppose each other.

    '
  transformation: '(1) Regress the response and each predictor group on all confounders
    and other predictor groups, retaining residuals. (2) Compute partial slopes by
    regressing residualized response on residualized focal predictor. (3) Aggregate
    partial slopes across multiple response-combination thresholds to quantify multitrophic
    complementarity.

    '
  invariant_exploited: 'Frisch–Waugh–Lovell theorem: the partial slope from regressing
    residualized y on residualized x_j equals the coefficient on x_j in the full multiple
    OLS, guaranteeing that residualization isolates the unique linear contribution
    of each predictor group.

    '
  cost_paid: 'Variance inflation by 1/(1 - R^2_j) for each predictor j (Frisch–Waugh–Lovell
    / Frisch–Waugh factor), where R^2_j is the R-squared of regressing predictor j
    on all others; when predictor groups are highly collinear (e.g., rho > 0.6), this
    inflation can be severe and may force exclusion of some predictors. Additionally,
    the additive linear model assumes no strong interaction effects between predictor
    groups.

    '
  preconditions:
  - Multiple distinct predictor groups whose independent effects must be disentangled
    from shared variance
  - A linear (or approximately linear) additive model structure between predictors
    and response after residualization
  - Sufficient sample size to estimate partial slopes without overfitting (n >> number
    of predictors + confounders)
  - Confounders are measurable and can be included as covariates in the residualization
    step
  failure_modes:
  - High collinearity among predictor groups (rho > 0.6) causes severe variance inflation
    and may require dropping predictors, losing information
  - Strong non-additive interaction effects between predictor groups are invisible
    to additive partial regression
  - Measurement heterogeneity across predictor groups (different scales, methods)
    can distort relative importance of partial slopes
  - Extrapolation beyond the observed range of predictor groups or environmental conditions
    is unreliable
sources:
- id: W2510136745
  title: Biodiversity at multiple trophic levels is needed for ecosystem multifunctionality
  url: https://doi.org/10.1038/nature19092
solves:
- P-biodiversity-at-multiple-trophic-levels-is-needed-for-ec
uses:
- multitrophic-richness-complementarity
- environment-corrected-residual-regression
- multifunctionality-threshold-combination
breaks_obstacle:
- single-group-blindness-to-multitrophic-complementarity
- confounded-biodiversity-function-relationship
depends_on: []
combines_with:
- PMC-4423209
provenance:
  memory_snapshot_sha: a56b44f7c751
  domain_engineer:
    role: eng-07
    exec_on: eng-07
    box: BoxB
    port: '19007'
    tok_s: 64.9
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

- **One-Sentence Insight:** High richness across *multiple* trophic groups (multitrophic richness) has stronger positive effects on ecosystem services than the richness of any single trophic group alone, meaning that focusing on individual groups has greatly underestimated the functional importance of biodiversity in real-world ecosystems [s:004][s:010].
- **The Trick:** The authors simultaneously measured richness and abundance of nine trophic groups—comprising 4,600 above- and belowground taxa—alongside 14 ecosystem services across 150 real grasslands, then used multiple regression on environment-corrected residuals to isolate the independent contribution of each trophic group to multifunctionality [s:004][s:006][s:019].
- **Counterfactual:** Had the study examined only a single trophic group (e.g., plants), it would have missed the complementary positive effects that multitrophic richness exerts on provisioning, regulating, and cultural services, and would have greatly underestimated biodiversity's functional importance [s:005][s:010].

## 1. What Was the Problem?

Global change is causing species losses across many trophic groups, and the functional consequences of these biodiversity declines are hard to predict from studies focusing on single taxa [s:005]. Many experiments have shown that biodiversity loss reduces the capacity of ecosystems to provide multiple services on which humans depend, but experiments necessarily simplify the complexity of natural ecosystems and normally control for other important drivers such as the environment or land use [s:004]. Existing studies typically focus on the diversity of single trophic groups, neglecting the fact that biodiversity loss occurs across many taxa and that the functional effects of any trophic group may depend on the abundance and diversity of others [s:004]. The functional effects of different groups may complement or oppose each other—for example, diversity effects of plants and microbes are complementary, maximising rates of nutrient cycling, while plant and herbivore diversity have opposing effects on biomass stocks [s:005]. It was unclear whether species richness and abundance are similarly important in real-world ecosystems, given that biotic effects on ecosystem functioning are as large as those of abiotic drivers [s:006].

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)

The core bottleneck was that prior studies focused on single trophic groups in isolation, which greatly underestimated the functional importance of biodiversity [s:010]. Experiments that simplified natural complexity and controlled for environmental drivers could not reveal how multitrophic diversity interacts in realistic landscapes [s:004]. Additionally, the functional effects of different trophic groups may complement or oppose each other, making it impossible to predict multifunctionality outcomes from single-group studies alone [s:005]. For instance, plant and microbe diversity effects are complementary for nutrient cycling, while plant and herbivore diversity have opposing effects on biomass stocks—so single-group studies would yield contradictory or incomplete conclusions [s:005]. Furthermore, biodiversity loss occurs across many taxa simultaneously, not just within one group, so any single-taxon focus misses the full picture of how biodiversity drives ecosystem functioning [s:004].

## 3. What Solution Worked

The authors adopted a multitrophic approach evaluating biodiversity-multifunctionality relationships in 150 real-world grasslands across three regions of Germany [s:006][s:016]. They measured the richness and abundance of nine trophic groups—primary producers, above- and belowground herbivores and predators, detritivores, soil microbial decomposers, plant symbionts, and bacterivores—comprising 4,600 plant, animal, and microbial taxa [s:006]. These were measured alongside 14 ecosystem variables related to provisioning, supporting, regulating, and cultural services [s:006]. They used linear models on environment-corrected residuals (corrected for region, land-use intensity, and other co-varying factors) to isolate the independent effects of each trophic group's richness and abundance on individual services and on multifunctionality metrics calculated using all possible combinations of services [s:019][s:008]. The key finding was that multitrophic richness had stronger and more positive relationships with provisioning, regulating, and cultural services than plant richness alone, and that richness of different groups generally complemented each other's positive effects [s:007][s:008].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)

1. **Site selection across real landscapes:** 150 grassland sites (50 m × 50 m) were selected in three regions of Germany covering a gradient of land-use intensities, with ~3 °C range in mean annual temperature and 500 mm in annual precipitation, ensuring realistic landscape-scale variation [s:016].
2. **Multitrophic biodiversity measurement:** Nine trophic groups were measured, including richness and abundance of primary producers, above- and belowground herbivores and predators, detritivores, soil microbial decomposers, plant symbionts, and bacterivores, totaling 4,600 taxa [s:006][s:017].
3. **Ecosystem service quantification:** Fourteen ecosystem services were measured across four categories—provisioning (fodder production and quality), supporting (potential nitrification, P retention, root biomass, decomposition rate, mycorrhizal colonization, soil aggregate stability), regulating (soil carbon, pollinator abundance, pest control, resistance to pathogens), and cultural (flower cover, bird diversity) [s:006][s:018].
4. **Environment correction via residuals:** All biotic predictors and functioning measures were corrected for co-varying factors (region, land-use intensity) by calculating residuals from linear models, isolating the independent biodiversity effects [s:019].
5. **Multifunctionality metrics:** Multifunctionality was calculated using all possible combinations of 1–9 services (N = 501 combinations) and four thresholds, allowing robust testing across different levels of multifunctionality [s:008][s:014].
6. **Multiple regression analysis:** Linear models with Gaussian error distribution were used to evaluate relationships between richness/abundance of each trophic group and each service, reporting slopes corrected for all other variables in the model [s:019].
7. **Key result — multitrophic complementarity:** Multitrophic richness had stronger positive effects on ecosystem services than any single group, with aboveground herbivorous insects, primary producers, and soil microbial decomposers being particularly important, related to multifunctionality in 43–72% of the 501 possible service combinations [s:007][s:009].
8. **Abundance vs. richness distinction:** The abundances of different trophic groups tended to dampen each other's effects, while richness of different groups generally complemented each other's positive effects on ecosystem services [s:008].

## 5. Concrete Walkthrough / Core Equation

The core analytical approach is a multiple regression where the independent effect of each trophic group on a service is estimated as a partial slope, corrected for all other predictors in the model [s:019]. Below is a toy instantiation using fixed `numpy` arrays to verify that in a multiple regression, the partial slope for one predictor equals the coefficient obtained when regressing the residualized response on the residualized predictor (the Frisch–Waugh–Lovell theorem) [d:toy_check].

```python
# [d:toy_check]
import numpy as np

# Fixed toy data: 6 sites, 2 predictors (richness of group A, richness of group B), 1 response (service)
X = np.array([[1, 4],
              [2, 3],
              [3, 5],
              [4, 2],
              [5, 6],
              [6, 1]], dtype=float)
y = np.array([2.0, 3.5, 5.0, 4.0, 7.0, 3.0])

# Full OLS: beta = (X'X)^-1 X'y
XtX_inv = np.linalg.inv(X.T @ X)
beta_full = XtX_inv @ X.T @ y

# Frisch-Waugh: residualize y and X[:,0] on X[:,1], then regress
X1 = X[:, 1:]  # control variable
M = np.eye(6) - X1 @ np.linalg.inv(X1.T @ X1) @ X1.T
y_resid = M @ y
x0_resid = M @ X[:, 0]
beta_partial = (x0_resid @ y_resid) / (x0_resid @ x0_resid)

# Verify: partial slope from FW equals coefficient from full regression
assert np.isclose(beta_partial, beta_full[0]), "FW theorem check failed"
```

This confirms that the multiple-regression slopes reported in the paper—which isolate the independent effect of each trophic group's richness after correcting for all other variables—are mathematically equivalent to residualizing both the response and the focal predictor on all controls and then computing a simple regression slope [s:019][d:toy_check].

## 6. Verification & Where It Breaks

The study's results were robust across multiple sensitivity checks: they remained when using raw data instead of environment-corrected residuals, when using different combinations of ecosystem services, and when accounting for well-established links between predictor and service in the models (e.g., plant cover vs. biomass) [s:007]. The finding that multitrophic richness had increasingly positive effects as more services were considered was consistent across a wide range of levels of multifunctionality thresholds [s:008]. However, the relationships between richness, abundance, and ecosystem services were not always positive—negative relationships might be explained by interference between species within a given trophic group, or compositional shifts leading to declines in ecosystem functioning [s:009]. The study's scope is limited to grassland ecosystems in three regions of Germany, and the trophic groups were measured using different methods (individual counts for arthropods, cover for plants, relative sequence read proportions for microbes), which introduces measurement heterogeneity [s:016][s:017]. Additionally, abundances of protists and detritivores were excluded due to high correlation with richness (Spearman's ρ > 0.6), meaning the full multitrophic picture may be slightly incomplete [s:017]. The study demonstrates that biodiversity effects on multiple ecosystem services in realistic landscapes are as strong or even stronger than those of the environment or land-use intensity, but this conclusion is grounded in a specific European grassland context [s:010].
