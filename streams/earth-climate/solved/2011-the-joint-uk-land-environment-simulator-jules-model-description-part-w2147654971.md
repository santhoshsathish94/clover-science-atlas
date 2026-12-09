---
schema_version: '2.1'
id: W2147654971
kind: solved_problem
title: 'The Joint UK Land Environment Simulator (JULES), model description – Part
  1: Energy and water fluxes'
year: 2011
streams:
- earth-climate
solved_by: Human
epistemic_status: replicated
distillation_status: trusted
source_tier: A
license: cc-by
source_sha256: 4937193be812c469dbc012c8c4a1822bc42990297c29eed08563c671009b5519
one_sentence_insight: JULES partitions each grid cell into up to nine independent
  surface tiles, each running its own energy and water balance, then aggregates fluxes
  back to the atmosphere.
the_trick: Each model grid cell is tiled into up to nine distinct surface types—five
  vegetated and four non-vegetated—each carrying its own prognostic temperature, moisture,
  and snow state. Every tile solves its surface energy balance and hydrology independently
  before fluxes are weighted by land fraction and combined into a single grid-cell-mean
  output. This modular tile architecture lets heterogeneous surfaces coexist within
  one grid cell without a single bulk temperature smearing them together.
counterfactual: Without tiling, a single bulk surface temperature per grid cell would
  average away sub-grid heterogeneity such as urban heat islands adjacent to forest
  canopies, degrading both weather forecast skill and climate projections of land–atmosphere
  coupling.
enabling_conditions:
- Modular physics framework with well-defined flux interfaces allowing independent
  tile computation
- Selectable physics options for canopy radiation, albedo, urban morphology, snow
  layering, soil hydraulics, and large-scale hydrology
- Iterative surface energy balance solver closing sensible heat, latent heat, and
  ground heat fluxes simultaneously per tile
- Four-layer finite-difference soil column (0.1–2.0 m) shared across tiles for heat
  conduction and Richards equation moisture transport
- Ancillary soil and vegetation parameter tables (thermal conductivity, hydraulic
  conductivity, wilting point, leaf area index) supplied per surface type
problem_structure:
  objects: Up to nine surface tiles per grid cell, each with prognostic surface temperature,
    soil moisture across four layers, canopy water interception, leaf area index,
    snow depth and grain size, and soil carbon; ten meteorological forcing variables
    (downward shortwave and longwave radiation, rainfall, snowfall, wind components,
    temperature, specific humidity, surface pressure).
  unknown: Prognostic surface temperature T* per tile (solved iteratively), soil moisture
    and temperature profiles across four layers, canopy water interception store,
    snow layer temperature and ice/liquid water content, and resulting sensible heat,
    latent heat, and ground heat fluxes aggregated to the grid-cell mean.
  constraints: Surface energy balance must close simultaneously (H + E + G = net radiation);
    stomatal conductance couples photosynthesis to latent heat flux; soil heat conduction
    uses apparent volumetric heat capacity accounting for phase change; snow layers
    split at 20 cm and 30 cm depth thresholds; soil hydraulics follow Brooks–Corey
    or van Genuchten parameterizations; urban physics uses MORUSES resistance network
    for roof and canyon facets.
  objective: Accurately partition incoming radiative and meteorological forcing into
    sensible heat, latent heat, and ground heat fluxes at the land–atmosphere interface
    while maintaining physical consistency across all tiles and soil layers, suitable
    for both operational weather prediction and long-term climate simulation.
  regime: Land-surface regime at the atmosphere–solid-Earth boundary, spanning from
    bare soil and short grass to multi-layer snowpacks and urban canyons, driven by
    diurnal to multi-decadal meteorological forcing at grid resolutions from ~1 km
    (convection-permitting NWP) to ~100 km (global climate models).
  invariants: Surface energy balance closure (net radiation equals sum of sensible,
    latent, and ground heat fluxes) per tile at every timestep; mass conservation
    of water across canopy interception, soil layers, snow layers, and runoff; tile-level
    fluxes aggregate to grid-cell mean weighted by land fraction.
failed_attempts:
- approach: Monolithic land surface schemes (predecessor MOSES and similar) without
    modular architecture
  operator_class: prior_heuristic
  failure_class: expressiveness_bottleneck
  why_it_failed: The predecessor MOSES model was not designed as a community model
    with extensible modular architecture, so adding new physics such as multi-layer
    snow, spectral albedo, or urban canyon models required entangling changes across
    the entire codebase, making it impossible to absorb the growing diversity of land
    surface processes without prohibitive development cost.
  span: s:017
- approach: Single bulk surface temperature per grid cell (no tiling)
  operator_class: prior_heuristic
  failure_class: expressiveness_bottleneck
  why_it_failed: Representing sub-grid heterogeneity—different vegetation types, urban
    surfaces, and bare soil within a single model grid cell—demanded a tile-based
    approach that could run multiple surface energy balances in parallel, which a
    single bulk surface temperature could not provide without prohibitive computational
    cost.
  span: s:009
- approach: Nonlinear coupling of surface energy balance without modular separation
  operator_class: prior_heuristic
  failure_class: ill_conditioning
  why_it_failed: The interplay between sensible heat flux, latent heat flux, and ground
    heat flux involves nonlinear couplings between surface temperature, aerodynamic
    resistance, stomatal resistance, soil thermal conductivity, and canopy radiative
    transfer that must close simultaneously, and without a modular structure these
    couplings could not be isolated, tested, or calibrated independently.
  span: s:004
operator_interface:
  requires:
  - A heterogeneous domain decomposable into discrete sub-units, each with its own
    prognostic state variables
  - A set of external forcing inputs driving each sub-unit independently
  - A well-defined aggregation rule (e.g., area-weighted averaging) to combine sub-unit
    outputs into a single grid-level flux
  - Coupled nonlinear subsystems (energy, moisture, momentum) that must close simultaneously
    at each sub-unit
  produces:
  - Grid-cell-mean fluxes (sensible heat, latent heat, radiative) obtained by weighted
    aggregation of independently solved sub-unit balances
  - Prognostic state variables per sub-unit (temperature, moisture, snow depth, etc.)
    evolved forward in time
  - A modular architecture where individual physics parameterizations can be swapped
    without entangling others
  conflicts_with:
  - Domains where sub-unit boundaries are ill-defined or continuously varying (tile
    decomposition breaks down)
  - Systems requiring full spatial continuity across sub-unit boundaries (tile independence
    assumption violated)
  - Regimes where the number of distinct sub-unit types is unbounded or dynamically
    emergent (fixed tile count insufficient)
operator_card:
  operator_class: divide_and_conquer_or_multiscale
  abstract_form: 'Partition a heterogeneous domain into discrete sub-units, solve
    a coupled nonlinear system independently on each sub-unit under shared external
    forcing, then aggregate sub-unit outputs via weighted combination to produce a
    single effective output.

    '
  before_state: 'A heterogeneous domain with sub-grid variability that must be represented
    as a single effective state, forcing a monolithic coupled system where all physics
    options are entangled and sub-grid heterogeneity is smeared into bulk averages.

    '
  obstacle: 'The coupled nonlinear subsystems (energy balance, moisture transport,
    radiative transfer) cannot be solved monolithically without either (a) smearing
    sub-grid heterogeneity into a single bulk state, destroying resolution-critical
    variance, or (b) entangling all physics parameterizations into a single codebase
    where adding or swapping one module requires rewriting the entire solver.

    '
  transformation: 'Decompose the domain into up to K discrete sub-units (tiles), each
    carrying its own prognostic state vector. On each tile, solve the coupled nonlinear
    subsystem (e.g., iterative surface temperature closure) independently under shared
    external forcing. Aggregate tile-level outputs via area-weighted averaging to
    produce the grid-cell-mean flux. Each tile''s physics module is independently
    selectable from a menu of parameterizations.

    '
  invariant_exploited: 'Additivity of fluxes over disjoint sub-domains: the grid-cell-mean
    flux equals the area-weighted sum of tile-level fluxes, provided each tile conserves
    its own energy and moisture budget locally. This additivity holds because the
    atmospheric forcing is shared and the sub-units are spatially disjoint.

    '
  cost_paid: 'Computational cost scales linearly with the number of tiles K per grid
    cell (each tile runs its own iterative solver). The fixed tile count (K ≤ 9 in
    the default configuration) cannot represent arbitrary sub-grid mosaics without
    adding new tile types. Sub-grid heterogeneity finer than the tile resolution remains
    unresolved.

    '
  preconditions:
  - The domain can be partitioned into a fixed, finite set of discrete sub-unit types
    with distinct physical properties
  - External forcing is uniform (or prescribed) across all sub-units within a grid
    cell
  - Sub-units are spatially disjoint and exchange no direct momentum/mass with each
    other (only through the shared atmosphere)
  - A well-defined weighting (e.g., area fraction) exists for aggregating sub-unit
    outputs
  failure_modes:
  - Sub-grid heterogeneity at scales finer than the tile decomposition is lost (e.g.,
    patchy land cover within a single tile type)
  - If sub-units are not truly independent (e.g., lateral subsurface flow between
    tiles), the independent-solve assumption breaks and fluxes are misestimated
  - Adding new sub-unit types requires extending the tile taxonomy, which may not
    scale to arbitrarily complex landscapes
  - Iterative closure on each tile may fail to converge under extreme forcing (e.g.,
    very high or very low surface temperatures), producing unphysical fluxes
sources:
- id: W2147654971
  title: 'The Joint UK Land Environment Simulator (JULES), model description – Part
    1: Energy and water fluxes'
  url: https://doi.org/10.5194/gmd-4-677-2011
solves:
- P-the-joint-uk-land-environment-simulator-jules-model-desc
uses:
- iterative-surface-energy-balance-closure
- sub-grid-tile-partitioning
- modular-physics-pipeline
breaks_obstacle:
- monolithic-coupled-physics-codebase
- sub-grid-heterogeneity-smearing
depends_on: []
combines_with:
- W2485420366
provenance:
  memory_snapshot_sha: 4b95d16dd472
  domain_engineer:
    role: eng-07
    exec_on: eng-00
    box: BoxA
    port: '19000'
    tok_s: 62.85
  clarity_editor:
    role: eng-08
    exec_on: eng-02
    box: BoxA
  operator_normalizer:
    role: eng-10
    exec_on: eng-02
    box: BoxA
  intake_triage:
    role: eng-11
    exec_on: eng-11
    box: BoxC
  faithfulness_auditor:
    role: eng-18
    exec_on: eng-17
    box: BoxE
    score: 4
  blind_critic:
    role: eng-16
    exec_on: eng-17
    box: BoxE
    score: 5
experimental_model: physical_or_computational_experiment
---

## 0. One-Sentence Insight & The Trick
- **One-Sentence Insight:** JULES solves the coupled energy–water balance at the land–atmosphere interface by partitioning surface fluxes across nine tile-based surface types, each with its own prognostic temperature, moisture, and snow state, all driven by a modular physics framework that closes the surface energy balance iteratively. [s:001][s:003][s:009]
- **The Trick:** The model tiles each grid cell into up to nine distinct surface types—five vegetated (broadleaf trees, needleleaf trees, C3 grasses, C4 grasses, shrubs) and four non-vegetated (urban, open water, bare soil, permanent land ice)—each running its own energy balance and hydrology independently before aggregating fluxes back to the atmosphere. [s:009][s:010]
- **Counterfactual:** Without the tile approach, a single bulk surface temperature per grid cell would smear sub-grid heterogeneity (e.g., urban heat islands next to forest canopies), degrading both weather forecast skill and climate projections of land–atmosphere coupling. [s:009][s:010]

## 1. What Was the Problem?
The land surface sits at the boundary between the atmosphere and the solid Earth, exchanging energy and water through tightly coupled fluxes: sensible heat, latent heat (evapotranspiration), ground heat conduction, and radiative transfer. [s:001][s:004] Prior to JULES, land surface schemes in weather and climate models were often monolithic, hard to extend, and lacked a modular structure that could accommodate new physics—such as carbon cycling, urban processes, or multi-layer snow—without rewriting the entire codebase. [s:002][s:017] The model needed to handle ten meteorological forcing inputs (downward shortwave and longwave radiation, rainfall, snowfall, wind components, temperature, specific humidity, and surface pressure) and produce prognostic variables spanning surface temperature, soil moisture across multiple layers, canopy water interception, leaf area index, snow depth and grain size, and soil carbon. [s:002][s:003] The challenge was to build a single, community-accessible model that could serve both operational numerical weather prediction and long-term climate change simulation, while representing the full suite of surface exchange processes—photosynthesis, stomatal conductance, soil hydraulics, snow physics, and urban canyon heat transfer—in a modular, testable framework. [s:017][s:010]

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)
The predecessor model, the Met Office Surface Exchange Scheme (MOSES), had established the foundation but was not designed as a community model with extensible modular architecture. [s:017] As atmospheric model resolution and accuracy increased, there was a growing need for a wider diversity of land surface processes—river flow, flooding, groundwater, crop yields—each requiring new areas of expertise that monolithic codebases could not easily absorb. [s:002] A key bottleneck was the surface energy balance itself: the interplay between sensible heat flux H, latent heat flux E, and ground heat flux G involves nonlinear couplings between surface temperature, aerodynamic resistance, stomatal resistance, soil thermal conductivity, and canopy radiative transfer, all of which must close simultaneously. [s:004] Without a modular structure, adding options like multi-layer snow, spectral albedo, or the MORUSES urban canyon model would require entangling changes across the entire codebase. [s:010] Furthermore, representing sub-grid heterogeneity—different vegetation types, urban surfaces, and bare soil within a single model grid cell—demanded a tile-based approach that could run multiple surface energy balances in parallel without prohibitive computational cost. [s:009][s:010]

## 3. What Solution Worked
JULES was built as a modular land surface model with a clear separation of physics modules connected by well-defined flux interfaces. [s:004][s:010] The surface exchange module computes sensible heat, latent heat, and ground heat fluxes using the energy balance equations: H = ρc_p / r_a · (T* − T_A), E = ρ / (r_a + r_s) · (Q_sat(T*) − Q1), and G = ν[σϵ/ϵ_s · (T*⁴ − T_s1⁴) + ρc_p / r_acan · (T* − T_s1)] + (1−ν)λ_soil(T* − T_s1), where T* is the iterative surface temperature solution. [s:004] Each grid cell is tiled into up to nine surface types, each with its own set of prognostic variables and parameters, and the model offers a menu of selectable physics options for canopy radiation, albedo, urban morphology, snow layering, soil hydraulics, and large-scale hydrology. [s:009][s:010] The soil column uses a four-layer finite-difference scheme (0.1, 0.25, 0.65, and 2.0 m thicknesses, totaling 3 m) for both heat conduction and the Richards equation for soil moisture, with options for Brooks–Corey or van Genuchten hydraulic parameterizations. [s:014][s:010] The multi-layer snow scheme tracks temperature, ice content, liquid water content, and grain size per layer, with layer splitting triggered at 20 cm and 30 cm thresholds in the default configuration. [s:008][s:012]

## 4. How & Why It Worked (Step-by-Step, Zero Noise)
1. **Meteorological forcing** is ingested: ten variables including downward shortwave and longwave radiation, rainfall, snowfall, wind components, temperature, specific humidity, and surface pressure drive the model at each timestep. [s:002]
2. **Surface energy balance** is solved iteratively for each tile's surface temperature T*, closing the equations for sensible heat H, latent heat E, and ground heat flux G simultaneously, with options for thermal inertia and radiative coupling between vegetation and soil. [s:004][s:010]
3. **Stomatal conductance** is computed from a photosynthesis model that links leaf-level CO₂ uptake to surface resistance r_s, which feeds back into the latent heat flux calculation. [s:006]
4. **Canopy interception** holds precipitation on leaf surfaces up to a capacity C_m = A_m + B_m · L, where L is leaf area index; excess water reaches the soil surface, and evaporative depletion of canopy water adjusts the energy balance consistently. [s:009][s:007]
5. **Snow physics** uses either a zero-layer or multi-layer scheme; in the multi-layer option, snow layers split as depth exceeds thresholds, and each layer evolves its temperature, ice mass, liquid water content, and grain size under conductive heat transfer, compaction (with compactive viscosity η₀ = 10⁷ Pa·s), and refreezing. [s:008][s:011][s:012]
6. **Soil thermodynamics** solve a finite-difference heat conduction equation with apparent volumetric heat capacity C_a that accounts for phase changes, using either the Cox et al. (1999) or Dharssi et al. (2009) thermal conductivity formulation. [s:014][s:015]
7. **Soil hydrology** updates moisture content via a finite-difference Richards equation, with options for super-saturation handling (restricted drainage or infiltration into lower layers) and large-scale runoff partitioning via TOPMODEL or the Probability Distributed Model (PDM). [s:014][s:016][s:017]
8. **Urban physics** uses the MORUSES scheme, representing roofs and canyon facets with a resistance network for heat transfer through recirculation and ventilation regions, providing a physically based roughness length for temperature. [s:005][s:008]
9. **Albedo** can be computed as bulk values or spectrally in visible and near-infrared bands, with snow-covered albedo blending snow-free albedo via f_s = d_s / (d_s + 10z₀), where d_s is snow depth and z₀ is roughness length. [s:013]
10. **Flux aggregation** combines tile-level fluxes weighted by each tile's land fraction to produce grid-cell-mean sensible, latent, and radiative fluxes passed back to the atmospheric model. [s:009][s:017]

## 5. Concrete Walkthrough / Core Equation
Let us verify the snow-covered albedo blending formula from Eq. 44–45: α = f_s · α_s + (1 − f_s) · α₀, where f_s = d_s / (d_s + 10z₀). [d:toy_check] Suppose a snow-covered grass tile has snow depth d_s = 0.15 m, roughness length z₀ = 0.10 m, snow-covered albedo α_s = 0.60, and snow-free albedo α₀ = 0.20 (matching the C3 grass defaults from Table 5). [s:011] We compute f_s = 0.15 / (0.15 + 10 × 0.10) = 0.15 / 1.15 ≈ 0.1304, then α = 0.1304 × 0.60 + 0.8696 × 0.20 ≈ 0.2522. [d:toy_check]

```python
# [d:toy_check]
import numpy as np

# Parameters from Table 5 for C3 grasses [s:011]
alpha_s = 0.60   # snow-covered albedo for large LAI
alpha_0 = 0.20   # snow-free albedo for large LAI
d_s     = 0.15   # snow depth in metres
z0      = 0.10   # roughness length in metres

# Eq. 45: fraction of snow-covered area [s:013]
f_s = d_s / (d_s + 10.0 * z0)

# Eq. 44: blended albedo [s:013]
alpha = f_s * alpha_s + (1.0 - f_s) * alpha_0

# Verify f_s is between 0 and 1
assert 0.0 < f_s < 1.0, f"f_s={f_s} out of range"

# Verify blended albedo is between snow-free and snow-covered
assert alpha_0 < alpha < alpha_s, f"alpha={alpha} out of expected range"

# Verify exact value: f_s = 0.15/1.15, alpha = f_s*0.6 + (1-f_s)*0.2
expected_f_s = 0.15 / 1.15
expected_alpha = expected_f_s * 0.60 + (1.0 - expected_f_s) * 0.20
assert np.isclose(f_s, expected_f_s, atol=1e-12), "f_s mismatch"
assert np.isclose(alpha, expected_alpha, atol=1e-12), "alpha mismatch"
```

## 6. Verification & Where It Breaks
JULES is used in both operational weather forecasting at the Met Office and in leading climate change simulations, making it one of the few land surface models validated across these two very different regimes. [s:017] The model's modular design allows individual physics options—such as the Brooks–Corey versus van Genuchten soil hydraulics, or the zero-layer versus multi-layer snow schemes—to be swapped and tested independently, which aids calibration. [s:010] However, the model's accuracy depends on ancillary data quality: soil thermal conductivity, saturated hydraulic conductivity, wilting point, and saturation point must be specified for each soil type, and errors in these parameters propagate directly into soil moisture and temperature profiles. [s:005][s:014] The Dharssi et al. (2009) simplification of the Johansen thermal conductivity formulation was specifically derived to avoid requiring mineral content data, which is generally unavailable in latest soil datasets, and it generally gives larger conductivity values that reduce errors in simulated air temperature for numerical weather prediction. [s:015] The tile-based approach, while capturing sub-grid heterogeneity, is limited by the fixed number of surface types (nine by default) and cannot represent arbitrary land-cover mosaics without adding new tiles. [s:009] The multi-layer snow scheme adds computational cost proportional to the number of snow layers, with layer splitting at 20 cm and 30 cm thresholds in the default configuration, which may be insufficient for deep snowpacks in high-latitude or mountainous regions. [s:008][s:012]
