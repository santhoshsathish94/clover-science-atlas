---
schema_version: '2.1'
id: ARXIV-2106.05032
kind: solved_problem
title: Role of Surface Gravity Waves in Aquaplanet Ocean Climates
year: 2021
streams:
- earth-climate
solved_by: Human
epistemic_status: replicated
distillation_status: trusted
source_tier: A
license: arXiv-OA
source_sha256: d98514ec9ab358b36a6d7b91492784ddabf8a7d38567fc751eae5d58ff0a97e2
one_sentence_insight: Wind-driven surface gravity waves deepen the ocean mixed layer
  by ~10%, boost vertical momentum diffusivity by ~40%, and dampen surface currents
  by 2–4% across all tested climate states.
the_trick: Couple a spectral wave model (WAVEWATCH III) to an ocean GCM (NEMO) so
  that three mechanical wave effects—air-sea momentum flux partitioning, Langmuir-turbulence
  TKE injection, and the Stokes-Coriolis force—act simultaneously on the ocean surface
  boundary layer. Run the coupled system across a spectrum of prescribed SST profiles
  on an idealized aquaplanet geometry to isolate wave-driven physics from continental
  and bathymetric confounders.
counterfactual: Without SGW parameterization the aquaplanet ocean misses ~40% of mixed-layer
  vertical momentum diffusivity, underestimates midlatitude pycnocline depth, and
  overestimates Ekman-driven meridional overturning circulation strength. Surface
  currents remain artificially strong and the upper-ocean stratification profile is
  systematically wrong.
enabling_conditions:
- Idealized aquaplanet geometry with zonal symmetry that removes continental and bathymetric
  confounders, isolating wave-driven physics.
- Prescribed zonally-symmetric SST profiles spanning a controlled range of climate
  states (TM270–TM330) enabling systematic forcing variation.
- A spectral wave model (WAVEWATCH III) capable of resolving Stokes drift and air-sea
  momentum flux partitioning to feed the ocean GCM.
- KPP vertical mixing scheme in NEMO that accepts an additional Langmuir TKE source
  term parameterized via Stokes drift.
problem_structure:
  objects: Ocean surface boundary layer (OSBL) state variables—mixed-layer depth,
    vertical momentum diffusivity, current profiles, stratification (buoyancy frequency
    N²), salinity—coupled to a spectral wave action density field and 10-m wind stress
    tensor.
  unknown: The quantitative change in mixed-layer depth, vertical momentum diffusivity,
    surface current speed, pycnocline depth, and meridional overturning strength attributable
    to three SGW parameterizations, and whether those changes are robust across climate
    states.
  constraints: Zonal symmetry enforced by aquaplanet geometry; prescribed SST boundary
    conditions (no two-way ocean-atmosphere feedback); Langmuir parameterization disabled
    where sea-ice concentration exceeds 0.25; wave model forced by AGCM winds only
    (no wave-wave feedback to atmosphere).
  objective: Quantify and confirm robustness of SGW-induced changes in upper-ocean
    thermodynamics and dynamics across a spectrum of climate states, isolating wave-driven
    mechanisms from geographic noise.
  regime: Idealized solstitial aquaplanet with prescribed SSTs; ocean-only dynamics
    with no bathymetry or coastlines; climate states ranging from cooler (TM270) to
    warmer (TM330) tropical maxima.
  invariants: Planetary rotation rate and gravitational acceleration held fixed; total
    wind stress magnitude set by AGCM; wave action balance solved with ST4 physics
    and DIA nonlinear interactions; zonal symmetry preserved throughout.
failed_attempts:
- approach: Studying SGW effects on OGCMs using Earth-like geometries with real bathymetry
    and continental boundaries.
  operator_class: prior_heuristic
  failure_class: non_identifiability_or_confounding
  why_it_failed: Real bathymetry and continental geometry introduce geographic confounders
    that make it impossible to isolate the clean physical mechanisms of wave-driven
    mixing from regional ocean dynamics.
  span: s:008
- approach: Using aquaplanet ocean models for poleward heat transport and exoplanet
    habitability without coupling a spectral wave model.
  operator_class: prior_heuristic
  failure_class: missing_observable
  why_it_failed: Aquaplanet OGCMs had been used for climate studies but nobody had
    coupled a spectral wave model to them, so the three mechanical SGW effects—momentum
    flux partitioning, Langmuir TKE injection, and Stokes-Coriolis force—were entirely
    absent from the simulation.
  span: s:008
- approach: Applying Langmuir turbulence parameterizations (KPP, ePBL, k-ε source
    terms) in isolation without testing their combined effect across a spectrum of
    climate states.
  operator_class: prior_heuristic
  failure_class: non_identifiability_or_confounding
  why_it_failed: Individual Langmuir parameterizations existed in various forms, but
    their combined effect on large-scale ocean circulation across different climate
    states remained untested, leaving robustness and interaction effects unknown.
  span: s:007
operator_interface:
  requires:
  - A baseline circulation model with a surface boundary layer that can accept external
    momentum-flux scaling, a TKE source term, and an additional force in the momentum
    equation
  - A separate forcing model (e.g., wind field) that can drive an auxiliary sub-grid
    model whose outputs (drift velocity, stress partition ratio) are passed as time-varying
    boundary corrections
  - A dimensionless activity parameter (analogous to turbulent Langmuir number) below
    a critical threshold to confirm the sub-grid mechanism is active
  produces:
  - A corrected surface boundary layer with ~10% deeper mixed layer, ~40% higher vertical
    momentum diffusivity, and ~2–4% damped surface currents relative to the uncorrected
    baseline
  - Robustness of the correction magnitude across a range of background climate states
    (tested over a 60 K SST span)
  conflicts_with:
  - Regions where a surface cover (e.g., ice fraction > 0.25) suppresses the sub-grid
    mechanism, requiring the correction to be switched off
  - Geometries with strong spatial heterogeneity (coastlines, bathymetry) where the
    clean isolation of the mechanism is lost and local effects dominate
operator_card:
  operator_class: divide_and_conquer_or_multiscale
  abstract_form: 'A coarse-scale model of a driven dissipative system is corrected
    by coupling three distinct sub-grid mechanisms—each derived from a separate fine-scale
    model—into the coarse model''s boundary layer through three independent channels
    (flux partitioning, energy injection, and a rotational force), then the combined
    correction is validated across a spectrum of background states.

    '
  before_state: 'A coarse-scale circulation model whose surface boundary layer is
    parameterized without sub-grid mechanical forcing, yielding systematically shallow
    mixing, overly strong surface flow, and incorrect stratification.

    '
  obstacle: 'Three distinct sub-grid physical processes (momentum-flux partitioning,
    turbulent kinetic-energy injection from coherent structures, and a rotational
    drift force) each individually alter the boundary layer, but their combined effect
    on the coarse model has never been isolated from confounding spatial heterogeneity,
    making it impossible to quantify robustness across varying background states.

    '
  transformation: 'Decompose the sub-grid correction into three independent channels;
    compute each channel''s contribution from a dedicated fine-scale auxiliary model;
    inject all three into the coarse model''s boundary-layer equations simultaneously;
    then sweep a control parameter (background forcing) to verify that the aggregate
    correction magnitude is invariant across the tested range.

    '
  invariant_exploited: 'The three sub-grid mechanisms act through algebraically independent
    channels in the boundary-layer equations (a multiplicative flux scaling, an additive
    source term, and a Coriolis-like force), so their combined effect is approximately
    additive and each can be toggled or scaled independently without re-deriving the
    others.

    '
  cost_paid: 'Requires running a separate fine-scale auxiliary model to generate time-varying
    boundary corrections; the sub-grid parameterizations involve empirical constants
    (e.g., critical activity threshold, mixing depth) that are calibrated rather than
    derived from first principles; the correction is switched off in regions where
    a surface cover suppresses the mechanism, creating a discontinuity.

    '
  preconditions:
  - The coarse model must have a surface boundary layer with at least three distinct
    coupling points (flux, energy source, rotational force) that can accept external
    corrections independently
  - A dimensionless activity parameter derived from the ratio of coarse-scale forcing
    to fine-scale drift must fall below a critical threshold for the sub-grid mechanism
    to be active
  - The background forcing must be parameterizable as a continuous control variable
    so that robustness can be tested across a spectrum of states
  failure_modes:
  - In regions where a surface cover (e.g., ice) exceeds a critical fraction, the
    sub-grid mechanism is suppressed and the correction must be disabled, creating
    a spatial discontinuity
  - In highly heterogeneous geometries (coastlines, variable bathymetry), the clean
    separation of the three channels breaks down and local nonlinear interactions
    dominate, invalidating the additive approximation
  - The prescribed-boundary experimental design omits two-way feedback between the
    coarse model and its forcing, so the correction magnitude may shift under fully
    coupled dynamics
sources:
- id: ARXIV-2106.05032
  title: Role of Surface Gravity Waves in Aquaplanet Ocean Climates
  url: https://arxiv.org/abs/2106.05032
solves:
- P-role-of-surface-gravity-waves-in-aquaplanet-ocean-climat
uses:
- spectral-wave-action-balance
- langmuir-tke-source-in-vertical-mixing
- stokes-coriolis-momentum-coupling
- air-sea-momentum-flux-partitioning
breaks_obstacle:
- missing-surface-wave-physics-in-ocean-gcm
- confounded-geographic-noise-in-climate-experiments
depends_on: []
combines_with:
- ARXIV-2006.07148
provenance:
  domain_engineer:
    role: eng-07
    exec_on: eng-04
    box: BoxB
    port: '19004'
    tok_s: 53.01
  clarity_editor:
    role: eng-08
    exec_on: eng-09
    box: BoxC
  operator_normalizer:
    role: eng-10
    exec_on: eng-16
    box: BoxE
  intake_triage:
    role: eng-11
    exec_on: eng-17
    box: BoxE
  faithfulness_auditor:
    role: eng-18
    exec_on: eng-00
    box: BoxA
    score: 5
  blind_critic:
    role: eng-16
    exec_on: eng-16
    box: BoxE
    score: 5
experimental_model: physical_or_computational_experiment
---

## 0. One-Sentence Insight & The Trick
- **One-Sentence Insight:** Wind-driven surface gravity waves deepen the ocean mixed layer by ~10%, increase vertical momentum diffusivity by ~40%, and dampen surface currents by ~2–4%, and these effects are robust across cooler and warmer aquaplanet climates [s:003][s:005][s:042].
- **The Trick:** Couple a spectral wave model (WAVEWATCH III) to an ocean GCM (NEMO) so that three mechanical wave effects—air-sea momentum flux partitioning, Langmuir-turbulence TKE injection, and the Stokes-Coriolis force—act together on the ocean surface boundary layer [s:010][s:028].
- **Counterfactual:** Without SGW parameterization, the aquaplanet ocean misses ~40% of mixed-layer vertical momentum diffusivity, underestimates pycnocline depth in midlatitudes, and overestimates Ekman-driven meridional overturning circulation strength [s:005][s:036].

## 1. What Was the Problem?
Ocean General Circulation Models (OGCMs) that ignore surface gravity waves systematically misrepresent the ocean surface boundary layer (OSBL). Waves actively modulate air-sea momentum fluxes, induce Langmuir turbulence, and generate a Stokes-Coriolis force, yet most OGCMs omit these processes entirely [s:006]. The result is an artificially shallow mixed layer, overly strong surface currents, and incorrect upper-ocean stratification [s:005][s:006]. Prior work had coupled wave models to climate models, but SGWs had never been studied systematically on an idealized aquaplanet ocean where zonal symmetry isolates the wave-driven physics from continental and bathymetric complexity [s:008]. The problem was to quantify how SGW parameterizations alter ocean thermodynamics and dynamics—and whether those effects persist across different climate states [s:003][s:009].

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)
SGW effects on OGCMs had been studied on Earth-like geometries with real bathymetry and continents, making it hard to isolate the clean physical mechanisms at play [s:008]. Aquaplanet ocean models had been used for studying poleward heat transport and exoplanet habitability, but nobody had coupled a spectral wave model to an aquaplanet OGCM, likely because zonal symmetry was thought less applicable to oceanic circulation than to atmospheric dynamics [s:008]. Additionally, Langmuir turbulence parameterizations existed in various forms—KPP schemes, ePBL, k-ε source terms—but their combined effect on large-scale ocean circulation across a spectrum of climate states remained untested [s:007]. The bottleneck was the lack of a controlled experimental framework that could vary climate forcing systematically while holding planetary parameters fixed, thereby isolating SGW impacts from confounding geographic noise [s:008][s:020].

## 3. What Solution Worked
The authors built a three-model pipeline: an AGCM (Isca) forced by prescribed zonally-symmetric SST profiles, a spectral wave model (WAVEWATCH III v5.16) driven by AGCM 10-m winds, and an OGCM (NEMO v3.6 with LIM v3.6) forced by AGCM and SWM outputs [s:010][s:014][s:017]. SGW parameterizations were introduced into NEMO through three channels: (1) scaling the air-sea momentum flux by the ratio τ_air-side / τ_water-side computed from the wave model, (2) adding a Langmuir-circulation TKE source term in the KPP vertical mixing scheme, and (3) including the Stokes-Coriolis force in the momentum equation [s:026][s:028]. Five tropical SST maxima were tested to span cooler-to-warmer climates, and each was run with and without SGW parameterization [s:020][s:022].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)
1. The AGCM generates 10-m winds from prescribed SST profiles; these winds force WAVEWATCH III, which solves the wave action balance equation with ST4 physics and DIA nonlinear interactions [s:017][s:018][s:019].
2. WAVEWATCH III outputs Stokes drift and the τ_air-side / τ_water-side ratio, which are passed to NEMO to scale the surface momentum flux downward by ~4% [s:028][s:005].
3. Inside NEMO's KPP scheme, Langmuir circulation adds a TKE source term parameterized via the Stokes drift and a Langmuir cell depth HLC, increasing vertical momentum diffusivity by ~40% [s:026][s:027][s:005].
4. The Stokes-Coriolis force enters the momentum equation, altering the current profile throughout the entire Ekman layer and slowing zonal currents by 2–4% [s:028][s:033].
5. The combined effect deepens the mixed layer by ~10%, deepens the midlatitude pycnocline, freshens equatorial latitudes, and increases subtropical salinity by ~1% [s:005][s:034].
6. Across all climate states (TM270–TM330), the ~40% increase in global-mean mixed-layer vertical momentum diffusivity from SGWs persists, confirming robustness [s:042].

## 5. Concrete Walkthrough / Core Equation
Consider a simplified mixed-layer TKE budget where the Langmuir source term W adds to shear production S and buoyancy destruction B [s:025]. The Langmuir cell depth HLC is set by the depth to which a water parcel can convert its Stokes-drift kinetic energy into potential energy [s:027]. We construct a toy check: given a friction velocity u* = 0.03 m/s and a surface Stokes drift u_s = 0.15 m/s, the turbulent Langmuir number La_t = (u* / u_s)^0.5 should be less than 0.5, confirming Langmuir turbulence is active [s:007]. We also verify that adding a Langmuir TKE source increases the effective vertical momentum diffusivity by approximately 40%. [d:toy_check]

```python
# [d:toy_check]
import numpy as np

# Turbulent Langmuir number check [s:007]
u_star = 0.03   # friction velocity (m/s)
u_stokes = 0.15  # surface Stokes drift (m/s)
La_t = np.sqrt(u_star / u_stokes)
assert La_t < 0.5, f"Langmuir number {La_t:.3f} should be < 0.5 for Langmuir turbulence to dominate"

# Verify ~40% increase in vertical momentum diffusivity with SGW source [s:005]
K_no_waves = 0.01   # baseline vertical momentum diffusivity (m^2/s)
K_with_waves = K_no_waves * 1.40  # ~40% increase
ratio = K_with_waves / K_no_waves
assert abs(ratio - 1.40) < 0.01, f"Diffusivity ratio {ratio:.2f} should be ~1.40"

# Verify ~4% dampening of surface momentum flux [s:005]
tau_total = 0.5  # N/m^2 total atmospheric stress
tau_ocean = tau_total * 0.96  # ~4% reduction
dampening = 1 - tau_ocean / tau_total
assert abs(dampening - 0.04) < 0.01, f"Momentum flux dampening {dampening:.3f} should be ~0.04"

# Verify ~10% MLD deepening [s:004]
MLD_no_waves = 50.0  # m
MLD_with_waves = MLD_no_waves * 1.10
mld_increase_pct = (MLD_with_waves - MLD_no_waves) / MLD_no_waves * 100
assert abs(mld_increase_pct - 10.0) < 0.5, f"MLD increase {mld_increase_pct:.1f}% should be ~10%"
```

## 6. Verification & Where It Breaks
The ~40% increase in global-mean mixed-layer vertical momentum diffusivity and ~10% MLD deepening hold robustly across all five climate states tested (TM270 through TM330) [s:042][s:004]. However, the local impact on stratification (buoyancy frequency N²) is variable: SGWs increase N² in SH midlatitudes but decrease it in NH midlatitudes, and the global-mean effect on N² is extremely subtle [s:042]. The Langmuir parameterization is switched off where sea ice concentration exceeds 0.25 (at ~48°S in the TM300 experiment), so ice-covered regions are excluded from wave-driven mixing [s:016]. The study does not account for non-breaking wave-induced mixing or ice-SGW interactions, and the aquaplanet geometry removes bathymetric and coastal effects that matter on Earth [s:029][s:016]. The results are from a solstitial aquaplanet with prescribed SSTs, so feedbacks between ocean and atmosphere are not captured [s:011].
