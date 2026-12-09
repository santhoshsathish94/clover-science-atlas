---
schema_version: '2.1'
id: PMC-3558739
kind: solved_problem
title: Plant Species Richness and Ecosystem Multifunctionality in Global Drylands
year: 2012
streams:
- earth-climate
solved_by: Human
epistemic_status: replicated
distillation_status: trusted
source_tier: A
license: other-oa
source_sha256: cc2bbadc0cf63cffc93868fbb138e1ad086bfc62c04879a974ac46ea68f7ca2d
raw_observation:
  what_was_getting_in_the_way: Prior evidence linking biodiversity to ecosystem functioning came almost
    entirely from controlled small-scale experiments in a limited number of ecosystems, mainly in North
    America and Europe, and focused on single functions like primary productivity or nitrogen accumulation
    rather than the simultaneous maintenance of many functions [s:003].
  what_changed: The authors conducted the first global empirical survey across 224 dryland sites on all
    continents except Antarctica, measuring 14 ecosystem functions related to carbon, nitrogen, and phosphorus
    cycling, and combined them into a single multifunctionality index using Z-score averaging [s:004][s:005].
  what_moved: The best-fitting models accounted for over 55% of the variation in multifunctionality and
    always included species richness as a predictor, with removal of species richness substantially reducing
    model fit by ΔAICc values of 10.486 and 17.328 for the best and most parsimonious models, respectively
    [s:007][s:015].
one_sentence_insight: Plant species richness is positively and significantly related to ecosystem multifunctionality
  in global drylands, over and above the effects of climate and abiotic factors [s:012].
the_trick: Quantify multifunctionality as the average Z-score across 14 standardized ecosystem functions,
  placing all functions on a common scale of standard deviation units so they can be meaningfully combined
  into a single index [s:005]. Then use multi-model inference (AICc-based) across 255 candidate models
  built from seven abiotic variables plus species richness to isolate the independent contribution of
  species richness from climate and soil confounders [s:006].
counterfactual: Without the Z-score averaging approach, the 14 functions could not be compared on a common
  scale, and without the multi-model inference framework, the relative importance of species richness
  versus climate and soil variables could not be disentangled [s:005][s:006].
enabling_conditions:
- Global spatial coverage of 224 dryland sites across all continents except Antarctica, providing sufficient
  geographic and environmental variation to separate biodiversity effects from abiotic confounders [s:004].
- Standardization of 14 heterogeneous ecosystem functions via Z-scores, enabling their combination into
  a single multifunctionality index on a common scale [s:005].
- Availability of 21 climatic variables reduced to four principal components plus three site-level abiotic
  variables (sand content, slope, elevation), yielding a tractable set of seven abiotic predictors for
  multi-model inference [s:006].
- Use of both OLS and simultaneous autoregressive (SAR) regression to account for spatial autocorrelation
  in the global dataset [s:005][s:007].
problem_structure:
  objects: 224 dryland ecosystem plots, each characterized by a vector of 14 ecosystem functions (carbon,
    nitrogen, phosphorus cycling and storage), a species richness count, and seven abiotic predictor variables
    (sand content, slope, elevation, and four principal components of 21 climatic variables).
  unknown: The independent contribution of plant species richness to a composite multifunctionality index
    M, after controlling for abiotic confounders, and the relative importance of species richness versus
    climate and soil variables.
  constraints: Multifunctionality must be measured on a common scale across heterogeneous functions (Z-score
    standardization). Spatial autocorrelation must be accounted for. Species richness effects must be
    disentangled from abiotic drivers using rigorous model selection rather than simple bivariate correlation.
  objective: Identify the best-fitting subset of predictors (from 255 candidate models) that minimizes
    AICc while explaining the variance in multifunctionality M, and determine whether species richness
    contributes significantly beyond abiotic variables.
  regime: Global-scale cross-ecosystem survey regime with 224 sites spanning all dryland continents, covering
    41% of Earth's land surface, with natural (non-experimental) variation in biodiversity and climate
    [s:004].
  invariants: Each ecosystem function is standardized to zero mean and unit variance across all plots
    before averaging. The multifunctionality index M is the arithmetic mean of Z-scores, so its scale
    is invariant to the original units of individual functions. Species richness enters as a single integer
    count per plot.
failed_attempts:
- approach: Controlled small-scale biodiversity experiments in limited ecosystems (mainly North America
    and Europe) measuring single functions
  operator_class: prior_heuristic
  failure_class: non_identifiability_or_confounding
  why_it_failed: These experiments could not establish whether biodiversity-functioning patterns held
    globally in natural settings, and by focusing on univariate measures like primary productivity or
    nitrogen accumulation they left open whether biodiversity enhances the simultaneous maintenance of
    many functions [s:003].
  span: s:003
- approach: Single-function ecosystem studies without a way to quantify multifunctionality on a common
    scale
  operator_class: prior_heuristic
  failure_class: expressiveness_bottleneck
  why_it_failed: Prior studies focused on univariate measures of ecosystem functioning rather than multifunctionality,
    leaving open whether biodiversity enhances the ability of ecosystems to maintain multiple functions
    simultaneously, because no method existed to combine heterogeneous functions into a single comparable
    index [s:002][s:003].
  span: s:002
- approach: Naive bivariate correlation of species richness with ecosystem functioning without controlling
    for abiotic confounders
  operator_class: prior_heuristic
  failure_class: non_identifiability_or_confounding
  why_it_failed: Biodiversity is by no means the only or even the primary driver of ecosystem functioning,
    which is also influenced by other biotic and abiotic factors, making it impossible to isolate the
    specific contribution of species richness without rigorous statistical controls such as multi-model
    inference [s:003].
  span: s:003
operator_interface:
  requires:
  - A set of ≥2 heterogeneous response variables measured on incommensurable scales across a common set
    of observational units
  - A candidate predictor set containing both the focal variable of interest and plausible confounders,
    with enough units to support multi-model comparison
  - A model-selection criterion (e.g., AICc) that penalizes complexity, enabling fair comparison across
    non-nested candidate models
  produces:
  - A single scalar composite response on a common standardized scale, enabling joint modeling of multiple
    heterogeneous outcomes
  - A ranked set of predictors by summed model weights, quantifying each predictor's relative importance
    across the full candidate model space
  - A quantified ΔAICc for the focal predictor, measuring its marginal contribution net of all other included
    predictors
  conflicts_with:
  - When the constituent response variables are strongly collinear, Z-score averaging double-counts shared
    variance and inflates the composite signal
  - When the focal predictor is highly collinear with confounders, multi-model inference cannot cleanly
    separate its contribution (Frisch–Waugh–Lovell variance inflation)
  - When the number of candidate predictors is very large relative to sample size, the full-subset enumeration
    becomes intractable and model-averaging weights become unstable
operator_card:
  operator_class: partialling_out
  abstract_form: 'Standardize heterogeneous response variables to a common scale via Z-score averaging
    into a single composite index, then apply exhaustive-subset multi-model inference (AICc-weighted)
    to isolate the marginal contribution of a focal predictor from a set of correlated confounders.

    '
  before_state: 'Multiple heterogeneous response variables measured on incommensurable scales across observational
    units, with a focal predictor of interest entangled with several correlated nuisance predictors whose
    independent contributions are unknown.

    '
  obstacle: 'The heterogeneous response variables cannot be directly compared or jointly modeled due to
    scale incompatibility, and the focal predictor is confounded with nuisance predictors, making its
    independent contribution inseparable without a principled model-selection framework.

    '
  transformation: '(1) Standardize each response variable to zero-mean unit-variance (Z-score), then average
    across all responses to produce a single composite index on a common scale. (2) Enumerate all 2^k
    subsets of k candidate predictors, fit each, rank by AICc, compute Akaike weights, and sum weights
    per predictor to obtain relative importance. (3) Quantify the focal predictor''s marginal contribution
    by computing ΔAICc between each model containing it and the corresponding model without it.

    '
  invariant_exploited: 'The Z-score transformation is location-scale invariant, placing all response variables
    on a common standard-deviation scale so that their arithmetic mean is meaningful; AICc provides an
    information-theoretic ranking that penalizes model complexity, enabling fair comparison of non-nested
    models and isolating each predictor''s marginal predictive contribution.

    '
  cost_paid: 'Z-score averaging implicitly assumes equal weighting of all response dimensions and may
    mask trade-offs among them; multi-model inference over 2^k subsets incurs exponential enumeration
    cost (mitigated by keeping k small); the focal predictor''s effect is estimated net of correlated
    nuisance predictors, incurring Frisch–Waugh–Lovell variance inflation proportional to 1/(1 − R²_focal|nuisance).

    '
  preconditions:
  - Each response variable must be measurable across all observational units with sufficient variance
    for standardization to be meaningful
  - The number of candidate predictors k must be small enough that 2^k subset enumeration is computationally
    feasible
  - The focal predictor must not be perfectly collinear with any nuisance predictor (otherwise its coefficient
    is unidentifiable)
  - Residual spatial or temporal autocorrelation should be addressed (e.g., via SAR models or quadratic
    terms) to avoid inflated significance
  failure_modes:
  - When constituent response variables are strongly positively correlated, Z-score averaging double-counts
    shared variance, inflating the composite and overstating the focal predictor's apparent importance
  - When the focal predictor is highly collinear with nuisance predictors, ΔAICc differences become small
    and the marginal contribution is poorly identified
  - When k is large relative to sample size, the full-subset enumeration is intractable and Akaike weights
    become unstable or overfit
  - When response variables have fundamentally different distributional shapes (e.g., heavy-tailed), Z-score
    standardization may not achieve genuine commensurability, biasing the composite index
sources:
- id: PMC-3558739
  title: Plant Species Richness and Ecosystem Multifunctionality in Global Drylands
  url: https://doi.org/10.1126/science.1215442
solves:
- P-plant-species-richness-and-ecosystem-multifunctionality-
uses:
- multifunctionality-threshold-combination
breaks_obstacle:
- averaging-masks-tradeoffs-among-many-functions
- confounded-biodiversity-function-relationship
depends_on: []
combines_with: []
provenance:
  memory_snapshot_sha: 66d5e9d9f670
  domain_engineer:
    role: eng-07
    exec_on: eng-17
    box: BoxE
    port: '19017'
    tok_s: 74.03
  clarity_editor:
    role: eng-08
    exec_on: eng-19
    box: BoxE
  operator_normalizer:
    role: eng-10
    exec_on: eng-00
    box: BoxA
  intake_triage:
    role: eng-11
    exec_on: eng-17
    box: BoxE
  faithfulness_auditor:
    role: eng-18
    exec_on: eng-18
    box: BoxE
    score: 5
  blind_critic:
    role: eng-16
    exec_on: eng-17
    box: BoxE
    score: 5
---

## 0. One-Sentence Insight & The Trick

- **What Was Getting In The Way:** Prior evidence linking biodiversity to ecosystem functioning came almost entirely from controlled small-scale experiments in a limited number of ecosystems, mainly in North America and Europe, and focused on single functions like primary productivity or nitrogen accumulation rather than the simultaneous maintenance of many functions [s:003].
- **What Changed:** The authors conducted the first global empirical survey across 224 dryland sites on all continents except Antarctica, measuring 14 ecosystem functions related to carbon, nitrogen, and phosphorus cycling, and combined them into a single multifunctionality index using Z-score averaging [s:004][s:005].
- **What Moved:** The best-fitting models accounted for over 55% of the variation in multifunctionality and always included species richness as a predictor, with removal of species richness substantially reducing model fit by ΔAICc values of 10.486 and 17.328 for the best and most parsimonious models, respectively [s:007][s:015].
- **One-Sentence Insight:** Plant species richness is positively and significantly related to ecosystem multifunctionality in drylands at a global scale, over and above the effects of climate and abiotic factors [s:012].
- **The Trick:** Quantify multifunctionality as the average Z-score across 14 standardized ecosystem functions, then use multi-model inference (AICc-based) across 255 candidate models to isolate the independent contribution of species richness from abiotic confounders [s:005][s:006].
- **Counterfactual:** Without the Z-score averaging approach, the 14 functions could not be compared on a common scale, and without the multi-model inference framework, the relative importance of species richness versus climate and soil variables could not be disentangled [s:005][s:006].

## 1. What Was the Problem?

Ecosystems are valued for their ability to maintain multiple functions and services simultaneously, but the relationship between biodiversity and this multifunctionality had never been assessed globally in natural ecosystems [s:002][s:003]. Two decades of research had revealed causal linkages between biodiversity and univariate measures of ecosystem functioning, such as primary productivity or nitrogen accumulation, in many terrestrial and aquatic habitats, but these single-function studies could not tell us whether biodiversity loss would impair the simultaneous maintenance of many functions [s:003]. Drylands, which collectively cover 41% of Earth's land surface and support over 38% of the global human population, host many endemic species and are highly vulnerable to global environmental change and desertification, yet the relationship between biodiversity and ecosystem functioning had seldom been studied in these ecosystems [s:004]. The problem was whether preserving plant biodiversity is crucial for maintaining the multiple functions that dryland ecosystems provide, and how this relationship compares to the effects of abiotic factors like climate and soil texture [s:003][s:011].

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)

Existing knowledge about biodiversity and ecosystem functioning came from controlled small-scale experiments from a limited number of ecosystems, mainly in North America and Europe, which could not establish whether the patterns held globally in natural settings [s:003]. Biodiversity is by no means the only, or even the primary, driver of ecosystem functioning, which is also influenced by other biotic and abiotic factors, making it difficult to isolate the specific contribution of species richness without rigorous statistical controls [s:003]. Prior studies focused on univariate measures of ecosystem functioning rather than multifunctionality, leaving open whether biodiversity enhances the ability of ecosystems to maintain multiple functions simultaneously [s:002][s:003]. The complexity of natural ecosystems, with multiple interacting drivers, meant that a rigorous examination was needed of the role of biodiversity in maintaining multifunctionality at large spatial scales [s:003]. Without a way to quantify multifunctionality on a common scale and a method to separate species richness effects from abiotic confounders, the question could not be answered [s:005][s:006].

## 3. What Solution Worked

The authors surveyed 30 m × 30 m plots in 224 dryland ecosystems sampled from all continents except Antarctica, assessing 14 ecosystem functions related to the cycling and storage of carbon, nitrogen, and phosphorus [s:004]. They quantified multifunctionality by calculating Z-scores (standardized deviates) of the 14 functions and averaging them into a single multifunctionality index M for each plot, which measures all functions on a common scale of standard deviation units [s:005]. They then used a multi-model inference approach based on information theory and OLS regression, building models with seven abiotic variables (sand content, slope, elevation, and four principal components of 21 climatic variables) plus species richness as potential predictors, and selected the best-fitting models that minimized the second-order Akaike information criterion (AICc) from among 255 possible combinations [s:006]. The best and most parsimonious models explained more than 55% of the variance in multifunctionality and included species richness, with removal of species richness substantially reducing model fit [s:007].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)

1. The authors first evaluated the direct relationship between species richness and multifunctionality at the global scale using both non-spatial (ordinary least squares) and spatial (simultaneous autoregression) regression models, finding that multifunctionality was positively and significantly (P < 0.05) related to species richness according to both OLS and SAR models [s:005].
2. They then built 255 possible models using all combinations of seven abiotic variables plus species richness as predictors, and selected the best-fitting models that minimized AICc, finding that the best and most parsimonious models contained 9 and 7 predictor variables, respectively, both explained more than 55% of the variance, and both included species richness [s:006][s:007].
3. Whenever a model included species richness, they compared its AICc to that of the corresponding model without species richness, finding that differences of 10.486 and 17.328 in AICc for the best and most parsimonious models indicated that removing species richness substantially reduced model fit [s:006][s:015].
4. To quantify the relative importance of different predictors, they summed the Akaike weights for each predictor across all models in which it occurred, finding that the two most important predictors were annual mean temperature and sand content of the soil, with species richness having very similar importance to these variables and being more important than climatic variables such as mean annual rainfall [s:008].
5. The positive effects of species richness on multifunctionality may be mediated through increased net primary production or through complementarity in the use of resources such as water, which has been demonstrated in drylands and can occur without changes in NPP [s:009].
6. The results were robust to the analytical methods used, including SAR regression and OLS models with quadratic terms to account for autocorrelation and non-linear effects, and to the choice of multifunctionality indices proposed in the literature [s:007].

## 5. Concrete Walkthrough / Core Equation

The multifunctionality index M is calculated as the average Z-score across all measured ecosystem functions for each plot [s:005]. A Z-score standardizes each function by subtracting the mean and dividing by the standard deviation, placing all functions on a common scale. Here is a concrete example with three functions: [d:toy_check]

```python
# [d:toy_check]
import numpy as np

# Three ecosystem functions measured across 5 plots
carbon_storage = np.array([2.1, 3.5, 1.8, 4.2, 2.9])
nitrogen_cycling = np.array([0.8, 1.2, 0.6, 1.5, 1.0])
phosphorus_cycling = np.array([0.15, 0.22, 0.12, 0.28, 0.18])

# Calculate Z-scores for each function
carbon_z = (carbon_storage - carbon_storage.mean()) / carbon_storage.std()
nitrogen_z = (nitrogen_cycling - nitrogen_cycling.mean()) / nitrogen_cycling.std()
phosphorus_z = (phosphorus_cycling - phosphorus_cycling.mean()) / phosphorus_cycling.std()

# Multifunctionality index M = average Z-score across all functions
multifunctionality_M = (carbon_z + nitrogen_z + phosphorus_z) / 3

# Verify that mean of Z-scores is zero for each function
assert np.allclose(carbon_z.mean(), 0, atol=1e-10)
assert np.allclose(nitrogen_z.mean(), 0, atol=1e-10)
assert np.allclose(phosphorus_z.mean(), 0, atol=1e-10)

# Verify multifunctionality index calculation
expected_M = (carbon_z + nitrogen_z + phosphorus_z) / 3
assert np.allclose(multifunctionality_M, expected_M)
```
[d:toy_check]

## 6. Verification & Where It Breaks

The best-fitting models accounted for over 55% of the variation in multifunctionality, leaving substantial unexplained variation that likely reflects factors not measured in the global survey, including the intensity of herbivory, historical patterns of land use, the presence of keystone and invasive species, and differences in components of biodiversity such as soil fauna [s:010]. By itself, species richness accounted for only a small fraction of the observed variation in multifunctionality of drylands, with the direct OLS relationship showing R² = 0.030 and P = 0.009, and the SAR relationship showing R² = 0.022 and P = 0.027 [s:013]. Species richness was also an important factor in separate models of carbon and nitrogen cycling, but had weaker effects on phosphorus cycling [s:007]. The positive relationship between species richness and multifunctionality found is consistent with experimental results obtained in temperate grasslands, microbial, biological soil crust, and aquatic communities, suggesting that the correlation may be a general pattern in nature that reflects a cause-and-effect linkage [s:012]. However, the outcomes of climate change on ecosystem functioning are uncertain because of complex interactions and contrasting effects of increases in temperature, which reduce multifunctionality, and increases in atmospheric carbon dioxide concentrations, which can ameliorate water stress in dryland vegetation and potentially minimize biodiversity losses [s:011].
