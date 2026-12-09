---
schema_version: '2.1'
id: W2485420366
kind: solved_problem
title: 'GLEAM v3: satellite-based land evaporation and root-zone soil moisture'
year: 2017
streams:
- earth-climate
solved_by: Human
epistemic_status: replicated
distillation_status: trusted
source_tier: A
license: cc-by
source_sha256: 9939deb758517557b24594447b94bff7ab285326c40d483d135bb03a9a148c11
one_sentence_insight: GLEAM v3 estimates global land evaporation by combining a multi-layer
  soil water balance, a Priestley–Taylor demand model, a soil-moisture-driven stress
  factor, and anomaly-based satellite data assimilation into one coherent framework.
the_trick: The key advance is assimilating soil moisture anomalies rather than absolute
  values, which sidesteps the seasonal biases that classical CDF-matching introduced
  in earlier versions. By correcting only the deviation from the expected seasonal
  cycle, the assimilation preserves the model's own seasonal shape while nudging the
  magnitude toward observations. A unified multiplicative stress factor S, driven
  jointly by root-zone soil moisture and vegetation optical depth, replaces the fragmented
  bare-soil-versus-vegetation parameterization of v1, giving a single continuous relationship
  across all land-cover types.
counterfactual: Without anomaly-based assimilation, the seasonal biases in both soil
  moisture and evaporative fluxes would persist, degrading the reliability of multi-decadal
  hydrological records needed for climate-change impact analysis. Without the unified
  stress factor, accuracy across diverse land-cover types would remain limited because
  bare soil and vegetation stress would be parameterized independently with no shared
  physical anchor.
enabling_conditions:
- Multi-layer soil water-balance module with three distinct compartments per layer
  (unavailable water below wilting point, available water, solid phase) governing
  slow and fast drainage fluxes.
- Priestley–Taylor potential evaporation driven by observed surface meteorology (CERES
  radiation, air temperature) providing a physically grounded atmospheric demand term.
- Satellite surface soil moisture observations (ASCAT, SMOS) available for anomaly-based
  assimilation.
- Gash analytical interception model driven by observed precipitation to separately
  compute canopy interception loss per vegetation fraction.
- Multiplicative stress factor S bounded between 0 and 1, linearly scaling potential
  evaporation by root-zone soil moisture relative to wilting point and modulated by
  vegetation optical depth.
problem_structure:
  objects: 'Gridded terrestrial land surface partitioned into four cover types (bare
    soil, low vegetation, tall vegetation, open water), each with a multi-layer soil
    column subdivided into three compartments per layer (water below wilting point,
    water available for evaporation, solid phase). Evaporation is decomposed into
    five components: transpiration, bare-soil evaporation, open-water evaporation,
    interception loss, and sublimation.'
  unknown: Daily total terrestrial evaporation (and its component fluxes) per grid
    cell, plus root-zone soil moisture profiles, over multi-decadal records at global
    scale.
  constraints: Evaporation cannot be sensed directly from satellites and must be inferred
    indirectly. Actual evaporation is bounded above by potential evaporation ( Priestley–Taylor
    demand) and scaled downward by a stress factor S in [0, 1]. Soil moisture is bounded
    below by the wilting point and above by porosity. Data assimilation must not introduce
    seasonal artifacts.
  objective: 'Produce observationally validated, bias-free, long-term estimates of
    terrestrial evaporation and root-zone soil moisture that agree with in situ networks
    (target: minimize ubRMSD and maximize correlation R against ground-truth sites).'
  regime: Global land surface at daily temporal resolution over 1980–2015 (v3a), operating
    at the mesoscale-to-continental spatial regime with forcing from reanalysis or
    satellite precipitation products.
  invariants: Total continental evaporation (excluding inland water bodies) must remain
    consistent with independently reported water-balance estimates (~66 × 10³ km³
    for v3a). The evaporation partitioning identity E_actual = E_pot × S must hold.
    Soil moisture compartments must respect mass balance across layers with defined
    drainage fluxes.
failed_attempts:
- approach: Classical CDF-matching bias correction prior to data assimilation (GLEAM
    v2)
  operator_class: prior_heuristic
  failure_class: discontinuity_or_nondifferentiability
  why_it_failed: The CDF-matching approach introduced clear seasonal biases in both
    modelled soil moisture and evaporative fluxes because it forced the full distribution
    of modelled values to match the observed distribution, distorting the seasonal
    cycle rather than correcting only persistent offsets. No standard procedure existed
    to handle constant versus seasonally varying biases, leaving the choice of bias-removal
    algorithm subjective and discontinuous in its effect on the seasonal signal.
  span: s:005
- approach: Separate stress parameterization for bare soil and vegetation (GLEAM v1)
  operator_class: prior_heuristic
  failure_class: non_identifiability_or_confounding
  why_it_failed: The stress module in the first version parameterized the stress factor
    separately for bare soil and vegetation without a unified relationship to root-zone
    soil moisture and vegetation optical depth, making it impossible to consistently
    identify the dominant control on evaporation stress across diverse and transitional
    land-cover types.
  span: s:006
- approach: Single-layer or compartment-less soil water balance (pre-v3 soil module)
  operator_class: prior_heuristic
  failure_class: expressiveness_bottleneck
  why_it_failed: The soil module lacked a proper multi-layer water-balance structure
    with distinct compartments for unavailable water below the wilting point, available
    water, and the solid soil phase, which meant it could not represent the slow and
    fast drainage fluxes that govern the vertical redistribution of soil moisture
    and its availability for root uptake and evaporation.
  span: s:004
operator_interface:
  requires:
  - A multi-layer state vector with at least two vertically coupled compartments,
    each partitioned into unavailable, available, and inert sub-compartments
  - An exogenous driving signal (potential rate) computed from an independent upstream
    model or observation
  - A noisy observational signal of at least one state variable, available as temporal
    anomalies (not absolute values)
  - A secondary covariate (e.g., vegetation or activity index) that modulates the
    coupling between available state and actual output rate
  produces:
  - A bias-corrected multi-layer state estimate whose temporal anomalies are nudged
    toward observations without introducing seasonal artifacts
  - A partitioned output flux (sum of sub-fluxes) bounded between zero and the exogenous
    potential rate, modulated by a stress factor in [0, 1]
  conflicts_with:
  - Regions where the observational signal has higher error than the model forecast
    (quality factor gamma < 0.5), causing assimilation to degrade rather than improve
    the state estimate
  - Regions where the exogenous driving signal (e.g., precipitation forcing) has large
    regional biases, propagating errors into all sub-fluxes
operator_card:
  operator_class: divide_and_conquer_or_multiscale
  abstract_form: 'A vertically stratified, compartment-partitioned state model is
    driven by an exogenous potential rate, modulated by a multiplicative stress factor
    in [0,1] derived from a secondary covariate, and corrected by assimilating temporal
    anomalies of an observable state variable to produce a bias-free, multi-component
    output flux.

    '
  before_state: 'A single-layer or poorly structured state model with no compartment
    decomposition, producing state estimates and derived fluxes that carry seasonal
    biases when compared to observations; no principled mechanism exists to correct
    constant or seasonally varying biases between modelled and observed states.

    '
  obstacle: 'The target flux cannot be observed directly at scale, so it must be inferred
    from a model whose state variables are only partially observable; prior assimilation
    of absolute observed values via CDF-matching introduced seasonal biases in both
    the state and the derived flux, and the stress parameterization was not unified
    across heterogeneous sub-domains.

    '
  transformation: '(1) Decompose each vertical layer into three sub-compartments (unavailable,
    available, inert), yielding a multi-layer water-balance with distinct slow and
    fast drainage fluxes. (2) Compute a potential rate from an exogenous driver. (3)
    Apply a multiplicative stress factor S in [0,1], linearly scaling the potential
    rate between a lower bound (zero available state) and an upper bound (critical
    state), modulated by a secondary covariate. (4) Partition the total output into
    additive sub-fluxes for distinct sub-domains. (5) Assimilate temporal anomalies
    of the observable state variable (not absolute values) to correct model biases
    without introducing seasonal artifacts.

    '
  invariant_exploited: 'Additive partitioning identity: the total flux equals the
    sum of sub-fluxes, each independently bounded. The multiplicative stress factor
    preserves the boundary conditions S=0 at the unavailable-state floor and S=1 at
    the critical-state ceiling, ensuring the actual rate never exceeds the potential
    rate and never goes negative. Anomaly-based assimilation exploits the separation
    of temporal mean (climatology) from temporal anomaly, so that correcting anomalies
    does not distort the seasonal cycle.

    '
  cost_paid: 'Requires external forcing data (radiation, temperature, precipitation)
    of sufficient quality; assimilation degrades accuracy in regions where observational
    error exceeds model error (quality factor gamma < 0.5); the linear stress parameterization
    is a simplification that may not capture non-linear plant-water relationships;
    multi-layer structure increases computational cost relative to single-layer models;
    sub-flux partitioning introduces additional parameter uncertainty per sub-domain.

    '
  preconditions:
  - The system must be vertically stratifiable into at least two layers with distinct
    storage and drainage dynamics
  - Each layer must admit a three-compartment decomposition (unavailable, available,
    inert) with well-defined threshold parameters
  - An exogenous driver must provide a potential rate independent of the state being
    estimated
  - At least one state variable must be observable via an external sensor, with temporal
    anomalies extractable
  - A secondary covariate must exist that correlates with the active fraction of the
    system (e.g., vegetation density)
  failure_modes:
  - In regions where the external observational signal has higher error than the model,
    anomaly assimilation degrades the state estimate rather than improving it
  - Where the exogenous driving signal (e.g., precipitation) has large regional biases,
    all sub-fluxes inherit systematic errors
  - The linear stress parameterization fails in systems with strongly non-linear or
    hysteretic responses to the controlling state variable
  - Sub-domain partitioning assumes additive independence of sub-fluxes; strong cross-domain
    coupling (e.g., feedback between sub-domains) violates this assumption
  - In regions with sparse or absent secondary covariate data, the stress modulation
    reverts to a uniform factor, losing spatial heterogeneity
sources:
- id: W2485420366
  title: 'GLEAM v3: satellite-based land evaporation and root-zone soil moisture'
  url: https://doi.org/10.5194/gmd-10-1903-2017
solves:
- P-gleam-v3-satellite-based-land-evaporation-and-root-zone-
uses:
- multi-layer-compartmental-water-balance
- multiplicative-stress-modulation
- anomaly-based-data-assimilation
- additive-flux-partitioning
breaks_obstacle:
- seasonal-bias-from-absolute-cdf-matching
- unobservable-flux-no-direct-satellite-measurement
depends_on: []
combines_with: []
provenance:
  memory_snapshot_sha: 72adba7359ff
  domain_engineer:
    role: eng-07
    exec_on: eng-02
    box: BoxA
    port: '19002'
    tok_s: 61.22
  clarity_editor:
    role: eng-08
    exec_on: eng-01
    box: BoxA
  operator_normalizer:
    role: eng-10
    exec_on: eng-00
    box: BoxA
  intake_triage:
    role: eng-11
    exec_on: eng-14
    box: BoxD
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

- **One-Sentence Insight:** GLEAM v3 solves the problem of large-scale terrestrial evaporation estimation by combining a multi-layer soil water-balance model, a Priestley–Taylor potential evaporation module, a semi-empirical stress factor driven by root-zone soil moisture and vegetation optical depth, and a satellite data assimilation step into a single coherent framework [s:003].
- **The Trick:** The key advance is assimilating soil moisture *anomalies* rather than absolute values, which avoids introducing seasonal biases that a classical CDF-matching approach created in earlier versions [s:005].
- **Counterfactual:** Without anomaly-based assimilation, the seasonal biases in both soil moisture and evaporative fluxes would persist, degrading the reliability of multi-decadal hydrological records needed for climate-change impact analysis [s:005].

## 1. What Was the Problem?

Climate change alters the interplay between land and atmosphere, impacting processes in the global hydrological cycle, which demands long-term, observational, and consistent data sets of essential hydrological variables such as soil moisture, precipitation, and terrestrial evaporation [s:002]. The large-scale observation of terrestrial evaporation is fundamentally hampered by the inability to sense this flux directly from satellites, making it one of the most elusive and uncertain components of the global hydrological cycle [s:002]. Terrestrial evaporation acts as a critical link in hydrological and biogeochemical cycles and drives air humidity and cloud formation, yet no satellite mission measures it directly [s:002]. GLEAM v3 addresses this by deriving evaporation components—transpiration, bare soil evaporation, open-water evaporation, interception loss, and sublimation—separately for each grid cell across four land-cover types: bare soil, low vegetation, tall vegetation, and open water [s:003].

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)

The previous GLEAM version (v2) and similar models relied on a classical CDF-matching approach prior to the data assimilation step, which clearly introduced seasonal biases in both the modelled soil moisture and evaporative fluxes [s:005]. No standard procedure existed to correct constant or seasonally varying biases between modelled and observed soil moisture, leaving the choice of bias-removal algorithm to some degree subjective [s:005]. Additionally, the stress module in the first version parameterized the stress factor separately for bare soil and vegetation without a unified relationship to root-zone soil moisture and vegetation optical depth, limiting accuracy across diverse land-cover types [s:006]. The soil module also lacked a proper multi-layer water-balance structure with distinct compartments for unavailable water below the wilting point, available water, and the solid soil phase [s:004].

## 3. What Solution Worked

GLEAM v3 introduces four key advances: (1) a multi-layer soil water-balance module with three compartments per layer—water below wilting point, water available for evaporation, and the solid phase [s:004]; (2) a revised stress module using a multiplicative stress factor S ranging from 0 (maximum stress, no evaporation) to 1 (no stress, potential evaporation), driven by root-zone soil moisture and vegetation optical depth [s:006]; (3) anomaly-based assimilation of satellite surface soil moisture instead of absolute CDF-matching, eliminating seasonal biases [s:005]; and (4) a Gash analytical interception model driven by observed precipitation [s:003]. The system produces three data set variants: v3a (1980–2015, reanalysis-forced), v3b (2003–2015, satellite-forced), and v3c (2011–2015, SMOS-based forcing only) [s:015].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)

1. **Soil water balance:** Each soil layer is subdivided into three compartments—water retained below wilting point (unavailable for root uptake), water between wilting point and porosity (available for evaporation), and the solid phase—governing slow and fast drainage fluxes [s:004].
2. **Potential evaporation:** The Priestley–Taylor equation, driven by observed surface meteorology (radiation from CERES, air temperature), computes the atmospheric demand for evaporation [s:003].
3. **Stress modulation:** A multiplicative stress factor S scales potential evaporation downward based on root-zone soil moisture relative to wilting point and vegetation optical depth (VOD), capturing water availability and phenological constraints [s:006].
4. **Interception loss:** The Gash analytical model, driven by observed precipitation, separately computes canopy interception loss for each vegetation fraction [s:003].
5. **Data assimilation:** Satellite surface soil moisture anomalies (not absolute values) are assimilated, correcting model biases without introducing seasonal artifacts [s:005].
6. **Validation:** The v3a data set achieves ubRMSD of 0.059 m³ m⁻³ and R of 0.64 for surface soil moisture (w(1)) against 1119 in situ sites over the complete record [s:009].
7. **Continental totals:** Total continental evaporation (excluding inland water bodies) amounts to 66 × 10³ km³ for v3a, agreeing well with previously reported values from independent sources [s:014].

## 5. Concrete Walkthrough / Core Equation

Consider a single soil layer where the stress factor S is computed as a linear function of volumetric soil moisture w between the wilting point w_wp and a critical soil moisture threshold. When w equals or exceeds the critical value, S = 1 (no stress, full potential evaporation). When w drops to or below w_wp, S = 0 (maximum stress, no evaporation). Between these bounds, S scales linearly. The actual evaporation is then E = E_pot × S [s:006]. Below is a deterministic numpy check verifying this linear stress relationship and the evaporation partitioning identity [d:toy_check].

```python
# [d:toy_check]
import numpy as np

# Fixed parameters from GLEAM stress module illustration [s:006]
w_wp = 0.1       # wilting point (m3 m-3)
w_crit = 0.5     # critical soil moisture (m3 m-3)
E_pot = 5.0      # potential evaporation (mm day-1)

# Test cases: soil moisture values spanning stress range
w_values = np.array([0.05, 0.1, 0.2, 0.3, 0.4, 0.5, 0.6])

# Compute stress factor S (linear between w_wp and w_crit)
S = np.clip((w_values - w_wp) / (w_crit - w_wp), 0.0, 1.0)

# Compute actual evaporation
E_actual = E_pot * S

# Verify boundary conditions
assert S[0] == 0.0, "Below wilting point: S must be 0"
assert S[1] == 0.0, "At wilting point: S must be 0"
assert S[5] == 1.0, "At critical moisture: S must be 1"
assert S[6] == 1.0, "Above critical moisture: S must be 1"
assert np.allclose(S[3], 0.5), "Midpoint moisture: S must be 0.5"
assert np.allclose(E_actual[3], 2.5), "Midpoint: E_actual = 2.5 mm/day"
```

## 6. Verification & Where It Breaks

Validation against extensive in situ measurements shows that v3a achieves ubRMSD of 0.059 m³ m⁻³ and R of 0.64 for surface soil moisture (w(1)) across 1119 sites, improving over v2 which reported 0.060 m³ m⁻³ and R of 0.61 [s:009]. For the second soil layer (w(2)), v3a reaches ubRMSD of 0.048 m³ m⁻³ and R of 0.53 across 1216 sites, compared to v2's 0.051 m³ m⁻³ and R of 0.47 [s:009]. The data assimilation system improves surface soil moisture correlations for most regions, though in some areas like the eastern and western coasts of the CONUS, assimilation of satellite soil moisture may decrease model performance, particularly for v3a [s:012]. The quality factor γ, which balances model and observation errors, indicates that values above 0.5 signal lower error in observations relative to GLEAM [s:011]. The system's accuracy is sensitive to precipitation forcing quality—v3b and v3c show lower improvement in regions where TMPA 3B42v7 precipitation underperforms relative to MSWEP [s:012]. Differences in annual evaporation totals between v3a and v2a amount to 100 mm yr⁻¹ in several regions, with overall less evaporation under short vegetation and more in deserts and tropical regions [s:014].
