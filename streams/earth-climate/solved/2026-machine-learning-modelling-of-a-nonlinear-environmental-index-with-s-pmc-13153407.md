---
schema_version: '2.1'
id: PMC-13153407
kind: solved_problem
title: Machine learning modelling of a nonlinear environmental index with sensitivity analysis for groundwater
  assessment
year: 2026
streams:
- earth-climate
solved_by: Human
epistemic_status: benchmark
distillation_status: trusted
source_tier: A
license: cc-by-nc-nd
source_sha256: 2f0be3f81126dfba802ba094b34a1dbaeddeefb5d7373aa4e5a66620f93489a4
raw_observation:
  what_was_getting_in_the_way: Groundwater quality depends on many interacting physicochemical parameters—pH,
    EC, TDS, TH, Na⁺, Ca²⁺, Mg²⁺, HCO₃⁻, Cl⁻, SO₄²⁻—whose relative importance varies spatially across
    the aquifer, making it hard to reduce them to a single reliable index without bias from manual weighting
    [s:003][s:004].
  what_changed: The authors coupled a correlation-weighted GWQI with three machine learning models (ANN,
    SVM, RF) and a parameter-removal sensitivity analysis to independently verify which hydro-chemical
    parameters actually drive the index, rather than relying solely on pre-assigned weights [s:006][s:018].
  what_moved: GWQI ranged from 29 in the northern recharge zone to 938 in the south, with 68% of the aquifer
    classified as poor-to-unsuitable for drinking; sensitivity analysis confirmed TDS (variation index
    27.8) and EC (15.7) as the dominant controls [s:037][s:041].
one_sentence_insight: Salinity-driven ions (TDS, EC, Cl⁻) dominate groundwater quality degradation along
  the flow path from northern carbonate recharge to southern evaporite and anthropogenic contamination
  zones [s:037][s:042].
the_trick: Using three independent ML models plus a removal-based sensitivity test to cross-validate which
  parameters matter most, rather than trusting a single weighting scheme [s:018][s:042]. Each model architecture
  captures nonlinear relationships differently, so when all three converge on the same dominant parameters,
  confidence in the ranking is high without requiring any single model to be correct in isolation.
counterfactual: Without ML-based sensitivity analysis, the relative influence of parameters like K⁺ and
  SO₄²⁻ (lowest variation indices) might have been overestimated due to their inclusion in the weighted
  index despite minimal actual impact [s:041]. A single weighting scheme could embed subjective bias that
  no independent check would catch.
enabling_conditions:
- 70 wells sampled over a decade (2010–2020) providing sufficient spatial and temporal coverage across
  the 1,986.4 km² aquifer [s:007]
- Charge balance error of 1.3% (well below 5% threshold) confirming analytical accuracy of the hydro-chemical
  measurements [s:013]
- WHO drinking water standards available as a common reference for computing quality ratios across all
  11 parameters [s:016]
- Three architecturally distinct ML models (ANN, SVM, RF) available to provide independent sensitivity
  rankings [s:019][s:020][s:021][s:022]
problem_structure:
  objects: A set of 11 physicochemical parameters (pH, EC, TDS, TH, Na⁺, Ca²⁺, Mg²⁺, HCO₃⁻, Cl⁻, SO₄²⁻,
    K⁺) measured at 70 well locations, each assigned a quality ratio q_i = (C_i / DS_i) × 100 relative
    to WHO standards, and a composite GWQI computed as a weighted sum of these ratios [s:015][s:016][s:017].
  unknown: The relative influence (sensitivity ranking) of each hydro-chemical parameter on the composite
    GWQI, and the spatial distribution of GWQI across the aquifer [s:018][s:030].
  constraints: Parameters are strongly correlated (e.g., TDS–EC r = 0.99), creating multicollinearity
    that complicates individual attribution [s:033]. Weights in GWQI are assigned a priori via correlation
    analysis, introducing potential subjective bias [s:004]. Charge balance error must remain below 5%
    for analytical validity [s:013].
  objective: Identify which physicochemical parameters most control groundwater quality degradation along
    the aquifer flow path, validated across multiple independent modeling frameworks [s:030][s:042].
  regime: Semi-arid climate (mean annual rainfall 283.6 mm) with a large unconfined carbonate aquifer
    exhibiting extreme spatial heterogeneity in mineralization (EC from 5.8 to 14,232.2 μS/cm) [s:007][s:025].
  invariants: The hydrogeological flow direction from northern recharge highlands to southern discharge
    lowlands is fixed, and the charge balance error remains below 5% across all samples, anchoring the
    chemical data to physical reality [s:013][s:038].
failed_attempts:
- approach: Traditional statistical methods (regression, PCA)
  operator_class: prior_heuristic
  failure_class: expressiveness_bottleneck
  why_it_failed: Traditional statistical methods like regression and PCA are limited by linear assumptions
    that cannot capture the nonlinear relationships between hydro-chemical parameters and groundwater
    quality [s:004].
  span: s:004
- approach: GWQI with predefined manual weights
  operator_class: prior_heuristic
  failure_class: non_identifiability_or_confounding
  why_it_failed: GWQI assigns predefined weights based on hydro-chemical importance, introducing potential
    bias from manual weighting decisions, and no sensitivity-based approach had been used to independently
    identify which parameters most influence the index [s:004][s:006].
  span: s:004
- approach: Prior ML studies on similar Iranian aquifers without sensitivity cross-validation
  operator_class: prior_heuristic
  failure_class: non_identifiability_or_confounding
  why_it_failed: Prior studies demonstrated ML models could accurately predict GWQI, but none had been
    comprehensively applied to the Marvdasht aquifer, and crucially, no sensitivity-based approach had
    been used to independently identify which parameters most influence the index across different modeling
    frameworks [s:005][s:006].
  span: s:005
operator_interface:
  requires:
  - A composite index defined as a weighted sum of normalized sub-scores, each sub-score derived from
    a measurable quantity relative to a reference standard
  - Multiple independent model families (different inductive biases) available to fit the same input-output
    mapping
  - Sufficient sample size to train each model family and perform leave-one-out perturbation
  produces:
  - A data-driven ranking of input-parameter importance that is cross-validated across model families,
    replacing a priori weight assignments
  - A spatial map of the composite index revealing dominant control zones along a gradient
  conflicts_with:
  - When input parameters are strongly collinear (e.g., r > 0.95), removal-based sensitivity indices become
    unstable and individual importance estimates are confounded
  - '{''When the composite index formula itself is the target of critique (circularity'': ''ML models
    are trained to predict the same index whose weights are being validated)''}'
operator_card:
  operator_class: unclassified_novel
  proposed_operator_class: cross_model_sensitivity_trianguation
  abstract_form: 'Replace a priori weight assignments in a weighted composite index by triangulating parameter
    importance through (a) independent ML models with different inductive biases and (b) a leave-one-out
    removal sensitivity test, then cross-validate the resulting importance rankings across all methods.

    '
  before_state: 'A composite index is defined as a weighted sum of normalized sub-indicators, where weights
    are assigned by expert judgment or fixed convention. The relative influence of each input parameter
    on the final index is assumed, not verified.

    '
  obstacle: 'Manual weight assignment in a multi-parameter composite index introduces unverifiable bias;
    no independent mechanism exists to confirm which parameters actually drive the index when parameters
    interact nonlinearly and their importance varies spatially.

    '
  transformation: '(1) Compute the composite index using correlation-derived weights. (2) Train three
    structurally distinct ML models (neural network, kernel method, ensemble trees) on the same input-parameter
    → index mapping. (3) For each parameter, remove it and recompute the index, measuring the variation
    index (mean absolute change). (4) Cross-validate: a parameter is confirmed as dominant only if it
    ranks high in both the removal sensitivity test and at least two of the three ML importance rankings.

    '
  invariant_exploited: 'Agreement across structurally independent model families (different inductive
    biases) serves as a robustness check: a parameter that is genuinely influential will be detected by
    all methods, while spurious importance from a single weighting scheme will not survive cross-model
    triangulation.

    '
  cost_paid: 'Training and tuning three separate ML models; computational overhead of leave-one-out recomputation
    for each parameter; residual multicollinearity (e.g., TDS–EC r ≈ 0.99) means individual removal indices
    are not fully additive and may understate joint contributions.

    '
  preconditions:
  - A well-defined composite index with a fixed functional form (weighted sum of normalized sub-scores)
  - At least three ML model families with sufficiently different inductive biases to provide independent
    importance estimates
  - Input parameters measured with validated analytical accuracy (e.g., charge balance error < 5%)
  - Sufficient spatial samples to train each model and produce stable importance rankings
  failure_modes:
  - Strong collinearity among input parameters causes removal-based sensitivity to distribute importance
    arbitrarily among correlated parameters
  - If all three ML models share a similar inductive bias (e.g., all tree-based), triangulation degenerates
    to a single perspective
  - The composite index formula may itself be inappropriate (e.g., wrong reference standards), in which
    case all methods validate importance within a flawed framework
  - Absence of reported model performance metrics (R², RMSE) prevents quantitative assessment of whether
    the ML models actually learned the mapping reliably
sources:
- id: PMC-13153407
  title: Machine learning modelling of a nonlinear environmental index with sensitivity analysis for groundwater
    assessment
  url: https://doi.org/10.1038/s41598-026-44906-6
solves:
- P-machine-learning-modelling-of-a-nonlinear-environmental-
uses:
- W2158662288
- PMC-8323609
breaks_obstacle:
- manual-weighting-bias-in-composite-index
depends_on: []
combines_with: []
provenance:
  memory_snapshot_sha: 33b53c0e9036
  domain_engineer:
    role: eng-07
    exec_on: eng-02
    box: BoxA
    port: '19002'
    tok_s: 55.67
  clarity_editor:
    role: eng-08
    exec_on: eng-02
    box: BoxA
  operator_normalizer:
    role: eng-10
    exec_on: eng-10
    box: BoxC
  intake_triage:
    role: eng-11
    exec_on: eng-00
    box: BoxA
  faithfulness_auditor:
    role: eng-18
    exec_on: eng-01
    box: BoxA
    score: 4
  blind_critic:
    role: eng-16
    exec_on: eng-01
    box: BoxA
    score: 4
---

## 0. One-Sentence Insight & The Trick

- **What Was Getting In The Way:** Groundwater quality depends on many interacting physicochemical parameters—pH, EC, TDS, TH, Na⁺, Ca²⁺, Mg²⁺, HCO₃⁻, Cl⁻, SO₄²⁻—whose relative importance varies spatially across the aquifer, making it hard to reduce them to a single reliable index without bias from manual weighting [s:003][s:004].
- **What Changed:** The authors coupled a correlation-weighted GWQI with three machine learning models (ANN, SVM, RF) and a parameter-removal sensitivity analysis to independently verify which hydro-chemical parameters actually drive the index, rather than relying solely on pre-assigned weights [s:006][s:018].
- **What Moved:** GWQI ranged from 29 in the northern recharge zone to 938 in the south, with 68% of the aquifer classified as poor-to-unsuitable for drinking; sensitivity analysis confirmed TDS (variation index 27.8) and EC (15.7) as the dominant controls [s:037][s:041].
- **One-Sentence Insight:** Salinity-driven ions (TDS, EC, Cl⁻) dominate groundwater quality degradation along the flow path from northern carbonate recharge to southern evaporite and anthropogenic contamination zones [s:037][s:042].
- **The Trick:** Using three independent ML models plus a removal-based sensitivity test to cross-validate which parameters matter most, rather than trusting a single weighting scheme [s:018][s:042].
- **Counterfactual:** Without ML-based sensitivity analysis, the relative influence of parameters like K⁺ and SO₄²⁻ (lowest variation indices) might have been overestimated due to their inclusion in the weighted index despite minimal actual impact [s:041].

## 1. What Was the Problem?

The Marvdasht aquifer in southern Iran serves approximately half a million residents across 1,986.4 km² but faces severe groundwater quality degradation in a semi-arid climate with mean annual rainfall of only 283.6 mm [s:007]. Groundwater supplies potable water for nearly 50% of the global population, and in arid regions, low recharge rates and high evapotranspiration exacerbate depletion and quality decline [s:002]. The aquifer's groundwater chemistry showed extreme spatial heterogeneity: EC ranged from 5.8 to 14,232.2 μS/cm, TDS averaged 1957.9 mg/L (only 26% of samples below the 600 mg/L drinking threshold), and Cl⁻ reached 5127.3 mg/L with 20.5% of samples exceeding WHO limits [s:025][s:026][s:027]. Traditional hydro-chemical assessments using individual parameters cannot provide a comprehensive suitability evaluation, while the GWQI—which combines multiple parameters into a single index—requires careful weighting and validation to avoid bias [s:003][s:004].

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)

Traditional statistical methods like regression and PCA are limited by linear assumptions that cannot capture the nonlinear relationships between hydro-chemical parameters and groundwater quality [s:004]. While GWQI provides a standardized metric, it assigns predefined weights based on hydro-chemical importance, introducing potential bias from manual weighting decisions [s:004]. Prior studies in similar Iranian aquifers demonstrated that ML models could accurately predict GWQI, but none had been comprehensively applied to the Marvdasht aquifer, and crucially, no sensitivity-based approach had been used to independently identify which parameters most influence the index across different modeling frameworks [s:005][s:006]. The bottleneck was not prediction accuracy alone but understanding which physicochemical parameters actually control groundwater quality degradation along the aquifer's flow path from northern recharge zones to southern contamination areas [s:030][s:038].

## 3. What Solution Worked

The authors integrated three complementary approaches: (1) a correlation-weighted GWQI calculation using 11 physicochemical parameters with weights assigned via Pearson correlation analysis, where TDS received the highest weight (QW = 50.9) and pH the lowest (QW = 7.5) [s:035][s:036]; (2) three machine learning models—ANN with multilayer perceptron architecture, SVM with kernel-based nonlinear regression, and RF with ensemble decision trees—all trained on the same 10 input parameters to predict GWQI [s:019][s:020][s:021][s:022]; and (3) a parameter-removal sensitivity analysis calculating variation indices to quantify each parameter's contribution to the overall GWQI [s:018]. The models were validated using R², mean error, and RMSE, with GIS-based IDW interpolation mapping spatial GWQI distribution across the 1,986.4 km² aquifer [s:023][s:024].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)

1. **Data collection and validation:** 70 wells sampled over 2010–2020; charge balance error calculated at 1.3% (well below the 5% acceptance threshold), confirming analytical accuracy [s:010][s:012][s:013].
2. **GWQI calculation:** Weights assigned via correlation analysis (TDS highest at QW = 50.9, EC at 28.1, Cl⁻ at 28.7); quality ratios computed as $q_i = (C_i / DS_i) \times 100$ using WHO standards; final GWQI computed as weighted sum $\sum GWr \times q_i$ [s:015][s:016][s:017][s:036].
3. **Spatial analysis:** IDW interpolation in ArcGIS Pro 3.2.2 mapped GWQI values, revealing excellent-to-good quality (GWQI < 100) in northern highlands and poor-to-unsuitable quality (GWQI > 300 in 44% of aquifer) in southern lowlands [s:023][s:037][s:038].
4. **Sensitivity analysis:** Parameter-removal method showed TDS (variation index 27.8) and EC (15.7) as most influential; K⁺ and SO₄²⁻ showed lowest variation indices [s:041].
5. **ML validation:** ANN and RF both identified Cl⁻ as most influential, followed by TDS, Na⁺, Mg²⁺, EC, Ca²⁺; SVM identified TDS as highest, followed by Cl⁻ and Na⁺, confirming salinity and ionic composition as dominant controls [s:042].
6. **Hydro-chemical interpretation:** Piper diagram showed Ca–Mg–SO₄–Cl type (45% of samples) from carbonate/sulphate dissolution, Ca–Mg–HCO₃ type (40%) from carbonate recharge, and Na–Cl–SO₄ type (<1%) from evaporation and ion exchange [s:028].

## 5. Concrete Walkthrough / Core Equation

The GWQI formula from the paper is $\text{GWQI} = \sum GWr \times q_i$, where $q_i = (C_i / DS_i) \times 100$ and $GWr = Gw_i / \sum Gw_i$ [s:015][s:016][s:017]. To verify this algebraic identity, we construct a small toy example with three parameters using purely illustrative values (not from the paper's data). Suppose we have three parameters with measured concentrations C, WHO-style standard limits DS, and integer importance weights Gw. We compute relative weights, quality ratios, and the final GWQI, then assert the result matches a hand-calculated value. This confirms the weighted-sum aggregation formula is implemented correctly. [d:toy_check]

```python
# [d:toy_check]
import numpy as np

# Toy example with illustrative values (not from paper data)
C = np.array([100.0, 200.0, 50.0])   # illustrative concentrations
DS = np.array([50.0, 100.0, 25.0])   # illustrative standard limits
Gw = np.array([3, 2, 1])             # illustrative integer weights

# Step 1: Relative weights
GWr = Gw / Gw.sum()

# Step 2: Quality ratios
qi = (C / DS) * 100.0

# Step 3: GWQI as weighted sum
GWQI = np.sum(GWr * qi)

# Hand calculation: GWr = [0.5, 1/3, 1/6], qi = [200, 200, 200]
# GWQI = 0.5*200 + (1/3)*200 + (1/6)*200 = 100 + 66.667 + 33.333 = 200.0
assert abs(GWQI - 200.0) < 1e-9, f"GWQI mismatch: {GWQI}"
```
[d:toy_check]

## 6. Verification & Where It Breaks

The study's findings are internally consistent: the charge balance error of 1.3% validates analytical accuracy [s:013], the spatial GWQI distribution aligns with hydrogeological flow from northern recharge to southern discharge [s:038], and all three ML models converge on salinity parameters (TDS, Cl⁻, EC) as dominant controls [s:042]. However, the analysis has limitations: specific industrial pollutants like heavy metals were not analyzed, though EC, TDS, Na⁺, Cl⁻, SO₄²⁻, and NO₃⁻ serve as proxies for anthropogenic impacts [s:040]. The GWQI calculation relies on WHO drinking water standards, which may not capture local water quality requirements for agriculture or industry [s:016]. The sensitivity analysis uses a removal method that assumes parameter independence, but strong correlations (e.g., TDS-EC r = 0.99) suggest multicollinearity may affect individual parameter importance estimates [s:033]. Finally, while ML models showed consistent patterns, the study does not report specific R² or RMSE values for model performance, making it difficult to assess predictive accuracy quantitatively [s:024][s:042].
