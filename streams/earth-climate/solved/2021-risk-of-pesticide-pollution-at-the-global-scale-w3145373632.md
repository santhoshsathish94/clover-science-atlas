---
schema_version: '2.1'
id: W3145373632
kind: solved_problem
title: Risk of pesticide pollution at the global scale
year: 2021
streams:
- earth-climate
solved_by: Human
epistemic_status: benchmark
distillation_status: trusted
source_tier: A
license: OA-Verified
source_sha256: 7724d46db1367d71cea53a21212d10573a026d065de887c2100e5d716fb01175
one_sentence_insight: A hierarchical risk-aggregation pipeline coupling a global crop-specific
  pesticide database with compartmental fate models mapped worldwide pollution risk
  for 92 active ingredients across 168 countries.
the_trick: 'The authors built a three-layer pipeline: first, PEST-CHEMGRIDS supplied
  georeferenced, crop-specific annual application rates for 95 active ingredients
  at 5 arc-minute resolution; second, a spatially explicit environmental model predicted
  concentrations in four compartments (groundwater, surface water, soil, atmosphere)
  using globally gridded soil, hydrological, and climate covariates; third, a hierarchical
  aggregation scheme computed risk quotients per active ingredient, summed them within
  each compartment, log-transformed the sum into a "risk point," and took the maximum
  across compartments as the final risk score.'
counterfactual: Without PEST-CHEMGRIDS providing crop-specific, georeferenced application
  rates covering ~84% of global pesticide mass, the spatially explicit fate model
  would have had no input data to parameterize predicted environmental concentrations
  at any grid cell, making continent-scale risk mapping impossible.
enabling_conditions:
- PEST-CHEMGRIDS database supplying crop-specific georeferenced annual application
  rates for 95 active ingredients on 175 crops at 5 arc-minute resolution
- Globally gridded environmental covariate layers (soil porosity, bulk density, field
  capacity, organic carbon, water table depth, net recharge, rainfall, evapotranspiration,
  temperature, slope)
- Ecotoxicological PNEC values available for all 92 active ingredients from unified
  databases
- Hierarchical risk-aggregation scheme (PURE decision-support system) enabling mixture
  risk quantification via log-transformed summed risk quotients
problem_structure:
  objects: 92 active ingredients, each with physicochemical properties (degradation
    rate, volatility, adsorption coefficient) and ecotoxicological endpoints (PNEC),
    applied across 175 crop types on a global 5 arc-minute grid (~10 km × 10 km cells)
    spanning 168 countries.
  unknown: A per-grid-cell risk score (RS) representing the maximum log-transformed
    sum of risk quotients across four environmental compartments, plus a certainty
    index quantifying confidence in each cell's risk classification.
  constraints: Each grid cell contains multiple crops receiving multiple active ingredients,
    so application rates cannot be reduced to a single scalar per cell; PECs refer
    to conditions immediately after a single annual application (no chronic accumulation);
    risk quotients must be aggregated across mixtures within compartments before cross-compartment
    comparison.
  objective: Map the global geography of pesticide pollution risk by computing a risk
    score per grid cell and classifying cells into negligible, low, medium, or high
    risk categories, then overlaying risk maps with biodiversity data.
  regime: Global scale at 5 arc-minute spatial resolution (~10 km × 10 km at the equator),
    annual application frequency, covering ~84% of global pesticide mass in 2015 across
    168 countries.
  invariants: Risk quotient is always PEC/PNEC (dimensionless); risk points are log₁₀
    of summed risk quotients within a compartment; the final risk score is the maximum
    risk point across all four compartments; risk classification thresholds are fixed
    (RS ≤ 0 negligible, 0 < RS ≤ 1 low, 1 < RS ≤ 3 medium, RS > 3 high).
failed_attempts:
- approach: Local or regional pesticide risk assessments without global georeferenced
    application data
  operator_class: prior_heuristic
  failure_class: missing_observable
  why_it_failed: Prior to this work, no comprehensive georeferenced crop-specific
    global database of pesticide application rates existed, making it impossible to
    extend risk assessments beyond isolated catchment or regional scales to planetary
    coverage.
  span: s:009
- approach: Single application rate assignment per grid cell ignoring multi-crop,
    multi-AI heterogeneity
  operator_class: prior_heuristic
  failure_class: non_identifiability_or_confounding
  why_it_failed: Each grid cell of agricultural land typically consists of multiple
    crop types receiving applications of multiple active ingredients, making it impossible
    to assign a single application rate to a location without losing critical mixture
    information.
  span: s:002
- approach: Global PEC modelling without spatially explicit soil, hydrological, and
    atmospheric parameterization
  operator_class: prior_heuristic
  failure_class: missing_observable
  why_it_failed: Without spatially explicit data on soil properties, groundwater characteristics,
    and AI physicochemical properties, predictive environmental concentration models
    could not be parameterized globally across all agricultural grid cells.
  span: s:010
- approach: Unified risk-quotient calculation from scattered ecotoxicological databases
  operator_class: prior_heuristic
  failure_class: missing_observable
  why_it_failed: The ecotoxicological properties needed to derive Predicted No-Effect
    Concentrations for all relevant active ingredients were scattered across disparate
    databases, preventing a unified risk-quotient calculation at planetary scale.
  span: s:011
operator_interface:
  requires:
  - Georeferenced, crop-specific application-rate grid covering the target active
    ingredients
  - Spatially explicit environmental covariate layers (soil, hydrological, climatic)
    at compatible resolution
  - Physicochemical property table and ecotoxicological threshold (PNEC) for each
    active ingredient
  - Defined compartment set with per-compartment fate-model parameterizations
  produces:
  - Per-grid-cell risk score (log-transformed max-across-compartment summed risk quotient)
  - Risk-class classification (negligible / low / medium / high) per cell
  - Certainty index quantifying classification confidence per cell
  conflicts_with:
  - Chronic accumulation scenarios where single-application PEC assumption underestimates
    long-term build-up
  - Field-scale heterogeneity below the 5 arc-minute grid resolution
  - Systems where human-health exposure pathways (air, food, trade) must be included
    in the risk metric
operator_card:
  operator_class: divide_and_conquer_or_multiscale
  abstract_form: 'A heterogeneous multi-component risk field is decomposed into per-component,
    per-compartment risk quotients, aggregated within each compartment by summation
    and logarithmic compression, then reduced to a single scalar score by taking the
    maximum across compartments, enabling global-scale mapping from locally parameterized
    inputs.

    '
  before_state: 'A set of N active ingredients applied across M spatial grid cells,
    each cell characterized by heterogeneous environmental covariates (soil, hydrology,
    climate) and each ingredient having distinct physicochemical and ecotoxicological
    properties; no unified scalar risk metric exists at the global scale.

    '
  obstacle: 'The combinatorial explosion of ingredient × compartment × grid-cell combinations,
    coupled with the absence of a single comprehensive input database, prevents direct
    computation of a global risk surface; additionally, mixtures of multiple ingredients
    in the same cell require a principled aggregation rule that neither double-counts
    nor cancels contributions.

    '
  transformation: '(1) For each (ingredient, compartment, cell) triple, compute a
    risk quotient RQ = predicted_concentration / no_effect_threshold. (2) Within each
    compartment, sum all RQs to capture mixture effects. (3) Log-transform the sum
    to compress the dynamic range into a "risk point." (4) Take the maximum risk point
    across compartments as the cell-level risk score. (5) Classify the score into
    discrete risk bands.

    '
  invariant_exploited: 'Additivity of risk quotients within a compartment (concentration-addition
    assumption for mixtures) and the monotonicity of the logarithm, which preserves
    ordering while compressing scale, allowing a single scalar to rank cells regardless
    of which compartment dominates.

    '
  cost_paid: '(a) The concentration-addition assumption ignores synergistic or antagonistic
    interactions between ingredients. (b) The single-application PEC assumption neglects
    chronic accumulation over multiple years. (c) The 5 arc-minute grid resolution
    (~10 km) averages over field-scale heterogeneity. (d) The log-transform compresses
    high-RQ differences, potentially masking extreme tail risks. (e) Coverage is limited
    to ~84% of global pesticide mass (95 of all AIs).

    '
  preconditions:
  - A georeferenced application-rate database covering the dominant active ingredients
    and crops for the target region
  - Spatially explicit environmental covariate layers (soil properties, hydrology,
    climate) at resolution compatible with the application grid
  - Ecotoxicological thresholds (PNEC) available for each active ingredient in each
    relevant compartment
  - Compartment-specific fate models parameterizable from the available covariate
    layers
  failure_modes:
  - Chronic accumulation: repeated annual applications cause build-up not captured
      by single-event PEC estimates
  - Sub-grid heterogeneity: field-scale variation in application rate or soil type
      is averaged away at coarse resolution
  - Mixture interaction: synergistic or antagonistic effects between ingredients violate
      the concentration-addition assumption
  - Missing ingredients: active ingredients outside the application database are invisible
      to the risk surface
  - Compartment coupling: cross-compartment transport (e.g., volatilization then deposition)
      is not fully captured by independent per-compartment calculations
sources:
- id: W3145373632
  title: Risk of pesticide pollution at the global scale
  url: https://doi.org/10.1038/s41561-021-00712-5
solves:
- P-risk-of-pesticide-pollution-at-the-global-scale
uses:
- hierarchical-risk-quotient-aggregation
- spatially-explicit-compartmental-fate-modelling
- global-gridded-application-rate-assembly
breaks_obstacle:
- no-global-georeferenced-application-rate-database
- heterogeneous-mixture-aggregation-across-compartments
depends_on: []
combines_with:
- W2015053255
provenance:
  domain_engineer:
    role: eng-07
    exec_on: eng-07
    box: BoxB
    port: '19007'
    tok_s: 63.3
  clarity_editor:
    role: eng-08
    exec_on: eng-19
    box: BoxE
  operator_normalizer:
    role: eng-10
    exec_on: eng-12
    box: BoxD
  intake_triage:
    role: eng-11
    exec_on: eng-06
    box: BoxB
  faithfulness_auditor:
    role: eng-18
    exec_on: eng-18
    box: BoxE
    score: 5
  blind_critic:
    role: eng-16
    exec_on: eng-03
    box: BoxA
    score: 5
experimental_model: physical_or_computational_experiment
---

## 0. One-Sentence Insight & The Trick
- **One-Sentence Insight:** By combining a global gridded pesticide-application database with a spatially explicit environmental fate model, Tang et al. mapped the worldwide geography of pollution risk from 92 active ingredients across 168 countries, revealing that 74% of global agricultural land surface water is at some risk of pesticide pollution [s:001][s:007].
- **The Trick:** The authors adopted a hierarchical risk-aggregation scheme: for each grid cell they computed a risk quotient (PEC/PNEC) per active ingredient, summed all risk quotients within each environmental compartment, log-transformed the sum to get a "risk point," and then took the maximum risk point across compartments as the overall risk score (RS) [s:002].
- **Counterfactual:** Without the PEST-CHEMGRIDS database supplying crop-specific, georeferenced application rates for 95 active ingredients covering ~84% of global pesticide mass, the spatially explicit model could not have been fed with the necessary input to produce continent-scale risk maps at 5 arc-minute resolution [s:009][s:002].

## 1. What Was the Problem?
Pesticides are widely used to protect food production and meet global food demand, but they are also ubiquitous environmental pollutants causing adverse effects on water quality, biodiversity, and human health [s:001]. The core problem was to estimate the world geography of environmental pollution risk caused by pesticide applications at a truly global scale—covering 92 active ingredients across 168 countries—rather than at isolated catchment or regional scales [s:001]. A region was defined as being at risk of pollution if pesticide residues in the environment exceeded no-effect concentrations, and at high risk if they exceeded those concentrations by three orders of magnitude [s:001]. The challenge was multi-dimensional: it required coupling pesticide application data with soil, hydrological, and atmospheric properties across every agricultural grid cell on Earth, while also accounting for mixtures of multiple active ingredients applied to the same land [s:002].

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)
Prior to this work, pesticide risk assessments were largely conducted at local or regional scales because no comprehensive, georeferenced, crop-specific global database of pesticide application rates existed [s:009]. Each grid cell of agricultural land typically consists of multiple crop types receiving applications of multiple active ingredients, making it impossible to assign a single application rate to a location [s:002]. Without spatially explicit data on soil properties (porosity, bulk density, field capacity, organic carbon content), groundwater characteristics (water table depth, thickness, net recharge rate), and AI physicochemical properties (degradation rate, volatility, adsorption capacity), predictive environmental concentration (PEC) models could not be parameterized globally [s:010]. Furthermore, the ecotoxicological properties needed to derive Predicted No-Effect Concentrations (PNEC) for all relevant active ingredients were scattered across disparate databases, preventing a unified risk-quotitient calculation at planetary scale [s:011][s:013].

## 3. What Solution Worked
The solution combined three elements into a single spatially explicit modelling pipeline [s:002]. First, the PEST-CHEMGRIDSv1 database provided global georeferenced, crop-specific annual application rates for the top 20 AIs used on 175 crops (95 AIs total, ~84% of pesticide mass), gridded at 5 arc-minutes (~10 km × 10 km at the equator) [s:009][s:008]. Second, a spatially explicit environmental model predicted PECs in four compartments—groundwater, surface water, soil, and atmosphere—using geo-referenced environmental datasets and AI physicochemical properties as inputs [s:002][s:010]. Third, a hierarchical risk-aggregation approach (adopted from the PURE decision-support system) computed a risk quotient (PEC/PNEC) per AI, summed risk quotients within each compartment, log-transformed the sum, and took the maximum across compartments as the final risk score (RS) [s:002]. This pipeline was run for all 92 AIs across 168 countries, producing global maps of risk scores and AI counts [s:001][s:007].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)
1. **Application-rate assembly:** PEST-CHEMGRIDS supplied crop-specific, georeferenced annual application rates for 95 AIs on 175 crops, constrained against FAOSTAT country-level data, covering ~84% of global pesticide mass in 2015 [s:009].
2. **PEC calculation per compartment:** For each grid cell and each AI, PECs were computed in groundwater (using soil porosity, bulk density, field capacity, organic carbon, water table depth, groundwater thickness, net recharge, degradation rate, volatility, and adsorption), surface water (using slope, rainfall depth, and runoff-available fraction), and soil top 2 cm (using application rate and bulk density) [s:010].
3. **Environmental covariate layers:** Groundwater table depth, soil thickness (from ORNL/DAAC), net recharge (rainfall minus evapotranspiration), daily rainfall (CPC Global Unified), actual evapotranspiration, temperature (GHCN-Daily), and terrain slope (HWSD v1.2) were assembled as globally gridded inputs [s:011].
4. **Risk-quotient aggregation:** For each AI, the risk quotient was PEC/PNEC; all risk quotients within a compartment were summed, log-transformed to yield a "risk point," and the maximum risk point across compartments became the grid-cell risk score (RS) [s:002].
5. **Risk classification:** RS ≤ 0 was negligible, 0 < RS ≤ 1 low, 1 < RS ≤ 3 medium, RS > 3 high [s:007].
6. **Uncertainty quantification:** A certainty index (CI) was computed as the probability of a grid cell falling into its estimated risk class; ~22% of cells had CI = 1 (high certainty), and AI application rates controlled uncertainty in >42% of cells [s:012].
7. **Biodiversity overlay:** Risk maps were intersected with gridded tetrapod species richness, revealing that 34.1% of global high-risk areas (~4.18 million km²) overlap high-biodiversity regions [s:003].

## 5. Concrete Walkthrough / Core Equation
Consider a toy grid cell with two active ingredients (AI₁ and AI₂) applied to surface water [d:toy_check]. AI₁ has PEC = 0.04 µg/L and PNEC = 0.01 µg/L, giving a risk quotient RQ₁ = 4.0. AI₂ has PEC = 0.002 µg/L and PNEC = 0.001 µg/L, giving RQ₂ = 2.0. The hierarchical aggregation sums the risk quotients within the compartment: ΣRQ = 4.0 + 2.0 = 6.0. The risk point is the log-transformed sum: RP = log₁₀(6.0) ≈ 0.778. If this is the maximum risk point across all compartments, then RS = 0.778, which falls in the "low risk" class (0 < RS ≤ 1) [s:002][s:007].

```python
# [d:toy_check]
import numpy as np

# Risk quotients for two AIs in surface water
pec = np.array([0.04, 0.002])   # predicted environmental concentrations (ug/L)
pnec = np.array([0.01, 0.001])  # predicted no-effect concentrations (ug/L)

# Step 1: risk quotient per AI
rq = pec / pnec  # [4.0, 2.0]

# Step 2: sum risk quotients within compartment
sum_rq = np.sum(rq)  # 6.0

# Step 3: log-transformed risk point
risk_point = np.log10(sum_rq)  # log10(6.0)

# Step 4: verify exact algebraic identity
assert np.isclose(risk_point, np.log10(6.0)), "Risk point mismatch"
assert np.isclose(sum_rq, 6.0), "Sum of risk quotients mismatch"
assert np.isclose(rq[0], 4.0) and np.isclose(rq[1], 2.0), "RQ mismatch"

# Step 5: risk classification
rs = risk_point  # max across compartments (only surface water here)
assert 0 < rs <= 1, "Should be low risk class"
print(f"Risk Score = {rs:.4f} → Low risk")
```

## 6. Verification & Where It Breaks
The authors quantified uncertainty through a certainty index (CI): approximately 22% of grid cells achieved CI = 1 (high certainty), while fewer than 9% had CI < 0.6 (low certainty) [s:012]. Among uncertain cells, AI application rates were the dominant source of uncertainty, controlling >42% of grid cells, which is why the combined quality index (QI) merged CI with the data quality of PEST-CHEMGRIDS [s:012]. The estimated PECs refer to conditions immediately following a single annual application and are not cumulated over time, meaning chronic accumulation effects are not captured [s:010]. The study's sole focus is environmental health; human health exposure via air, water, food, and international trade pathways is acknowledged as an important but unaddressed dimension requiring a separate global strategy [s:004]. Groundwater was found to be relatively protected from pesticide pollution due to low aquifer net recharge, while surface water was the most susceptible compartment, with 74% of global agricultural land surface water at some risk [s:007][s:016]. The 5 arc-minute resolution (~10 km × 10 km at the equator) may miss field-scale heterogeneity in application rates and soil properties [s:008].
