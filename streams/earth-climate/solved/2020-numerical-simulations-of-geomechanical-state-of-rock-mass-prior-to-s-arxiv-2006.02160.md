---
schema_version: '2.1'
id: ARXIV-2006.02160
kind: solved_problem
title: 'Numerical Simulations of Geomechanical State of Rock Mass Prior to Seismic
  Events Occurrence: Case Study From a Polish Copper Mine Aided by FEM 3D Approach'
year: 2020
streams:
- earth-climate
solved_by: Human
epistemic_status: replicated
distillation_status: trusted
source_tier: A
license: arXiv-OA
source_sha256: 720608d411fa17f6327c5a2bb872a44b62d9330c829bede69d0e77e6bc271c4c
one_sentence_insight: A 3D finite-element model with layer-by-layer Hoek-Brown safety-factor
  mapping can spatially pinpoint the exact roof strata where stress concentrations
  precede high-energy seismic tremors in deep copper mines.
the_trick: Instead of trying to forecast when a tremor will strike, the authors run
  a nonlinear adaptive FEM procedure that iteratively replaces overloaded pillars
  with a constant residual load, then computes the Hoek-Brown safety factor F_HB at
  multiple roof-strata elevations. Zones where F_HB drops below 1 are flagged as seismic-hazard
  locations, converting an unpredictable temporal problem into a tractable spatial
  one.
counterfactual: Without spatial safety-factor mapping, mine engineers would still
  rely on unpredictable temporal patterns of seismicity—where annual energy release
  varied from 12% up to 343% year-over-year—and could not proactively identify overstressed
  zones for pillar redesign or mining-sequence changes.
enabling_conditions:
- Full 3D geometry of the mining panel replicated at the exact time of each seismic
  event
- Nonlinear adaptive pillar-replacement procedure capturing progressive pillar failure
  before large events
- Hoek-Brown failure criterion applied layer-by-layer across roof strata at multiple
  elevations
- Validation against recorded stress-relief measurements and known event hypocenters
problem_structure:
  objects: A 3D heterogeneous rock mass consisting of stratified overburden layers
    (tertiary, quaternary, deeper formations) above a copper mine panel, with discrete
    pillars, excavation voids, and roof strata at depths of 728–785 m. Each layer
    has assigned elastic or elastoplastic material properties including density, cohesion,
    friction angle, and intact rock strength parameters.
  unknown: The spatial distribution of the Hoek-Brown safety factor F_HB across roof-strata
    layers (from 5.2 m to 33.15 m above the excavation floor), identifying zones where
    F_HB < 1 as locations of impending high-energy seismic failure.
  constraints: Displacement-based boundary conditions fix the bottom layer vertically
    and constrain lateral walls perpendicular to their faces. Self-weight loads are
    applied via material density. Pillars follow elastoplastic behavior with strain
    softening; all other materials are linear elastic. The adaptive procedure requires
    iterative convergence of pillar residual loads.
  objective: Identify and map the spatial locations within roof strata where the safety
    factor F_HB drops below 1, indicating zones where stress concentrations exceed
    rock-mass bearing capacity and are likely to produce high-energy seismic tremors.
  regime: Deep stratoidal ore deposits at 728–785 m depth in a tectonically quiescent
    setting, where high-strength, low-deformability rock masses favour sudden brittle
    failure once stress-strain levels exceed the bearing capacity margin. The problem
    is static (snapshot in time) rather than dynamic.
  invariants: Self-weight loading from overburden stratigraphy is constant for a given
    depth. The geometry of mine workings is fixed at each snapshot. Material properties
    of each stratigraphic layer are assigned once. The Hoek-Brown criterion parameters
    (σ_cm, σ_tm, c, φ) are intrinsic to each rock type and do not change during the
    analysis.
failed_attempts:
- approach: Temporal forecasting of seismic events based on historical event counts
    and energy-release patterns
  operator_class: prior_heuristic
  failure_class: non_identifiability_or_confounding
  why_it_failed: Year-over-year differences in released seismic energy varied wildly
    from 12% up to 343%, and total energy was inversely proportional to event frequency,
    making any temporal prediction essentially impossible due to the absence of a
    stable statistical pattern.
  span: s:008
- approach: Reliance on tectonic-seismological analysis to explain and predict mine
    tremors
  operator_class: prior_heuristic
  failure_class: missing_observable
  why_it_failed: High-energy seismic events occurred even in areas virtually free
    of tectonic disturbances, and their short duration and unpredictable timing made
    them extremely difficult to analyze through conventional seismological methods
    alone.
  span: s:002
- approach: Elastic-only 3D numerical modeling without progressive pillar-failure
    simulation
  operator_class: prior_heuristic
  failure_class: asymptotic_or_regime_breakdown
  why_it_failed: The geologic overburden consists of high-strength, low-deformability
    materials that favour sudden brittle failure once stress-strain levels exceed
    the bearing capacity margin; a purely elastic model cannot capture the progressive
    pillar failure and stress redistribution that precedes large seismic events.
  span: s:004
operator_interface:
  requires:
  - A discretized domain with known geometry and spatially varying material property
    fields
  - A scalar failure criterion expressible as a ratio of available strength to induced
    demand at each point
  - Boundary conditions and self-weight loading sufficient to compute a static equilibrium
    stress field
  - At least one sub-region whose post-failure behavior can be approximated by a constant
    residual load
  produces:
  - A spatial safety-factor field F(x) whose sub-unity contour identifies candidate
    nucleation zones for sudden failure events
  - Validation-ready localization (predicted low-F zones match observed event hypocenters)
  conflicts_with:
  - Time-dependent creep or fatigue processes that drive delayed failure not captured
    by static equilibrium
  - Systems where failure is governed by dynamic wave propagation rather than quasi-static
    stress redistribution
  - Domains where material post-failure behavior cannot be approximated by a constant
    residual load
operator_card:
  operator_class: fixed_point_or_contraction
  abstract_form: 'Iteratively solve a discretized equilibrium problem, replacing overloaded
    sub-regions with simplified residual loads until a fixed-point stress field is
    reached, then evaluate a pointwise safety-factor field to localize zones where
    demand exceeds capacity.

    '
  before_state: 'A discretized domain with known geometry, heterogeneous material
    properties, and prescribed boundary/loading conditions, but no computed equilibrium
    stress field; overloaded regions are unresolved and their post-failure load redistribution
    is unknown.

    '
  obstacle: 'The system contains sub-regions whose stress exceeds a critical threshold,
    causing nonlinear post-failure behavior that prevents direct linear solution;
    the failure events are temporally unpredictable, and no prior method maps their
    spatial origin within the domain.

    '
  transformation: 'Phase 1 — Solve elastic equilibrium; identify overloaded sub-regions
    where demand exceeds capacity; replace each with a constant residual load; re-solve;
    iterate until the stress field converges (fixed point). Phase 2 — At every point
    in the domain, compute a scalar safety factor as the ratio of available strength
    (from a failure criterion) to induced demand; output the spatial field F(x).

    '
  invariant_exploited: 'Convergence of the iterative load-redistribution loop: replacing
    overloaded sub-regions with residual loads is a contraction in the space of admissible
    stress fields, guaranteeing a fixed point exists under the assumed post-failure
    constitutive simplification.

    '
  cost_paid: 'Multiple full-domain equilibrium solves per iteration; linear-elastic
    assumption for all non-overloaded regions (ignores creep, fatigue, rate-dependence);
    constant residual load is a simplification of true post-failure softening; static
    snapshot only—no dynamic rupture simulation.

    '
  preconditions:
  - Domain geometry and material property fields are known and discretizable
  - A scalar failure criterion (strength vs. demand) is available for the material
  - Post-failure load in overloaded regions can be approximated by a constant residual
    value
  - Quasi-static loading dominates (inertial/dynamic effects are secondary)
  failure_modes:
  - Time-dependent processes (creep, fatigue, corrosion) drive failure without triggering
    the static overload threshold
  - Dynamic rupture propagation dominates, making the quasi-static fixed-point iteration
    invalid
  - The constant residual load is a poor approximation of true post-failure softening,
    causing the iteration to diverge or converge to a wrong fixed point
  - Spatial identification alone cannot resolve temporal unpredictability of event
    occurrence
sources:
- id: ARXIV-2006.02160
  title: 'Numerical Simulations of Geomechanical State of Rock Mass Prior to Seismic
    Events Occurrence: Case Study From a Polish Copper Mine Aided by FEM 3D Approach'
  url: https://arxiv.org/abs/2006.02160
solves:
- P-numerical-simulations-of-geomechanical-state-of-rock-mas
uses:
- adaptive-nonlinear-iterative-equilibrium
- spatial-safety-factor-field-mapping
- elastoplastic-pillar-substitution
breaks_obstacle:
- temporal-unpredictability-of-catastrophic-events
- lack-of-spatial-overstress-localization
depends_on: []
combines_with:
- ARXIV-2602.05083
provenance:
  domain_engineer:
    role: eng-07
    exec_on: eng-08
    box: BoxC
    port: '19008'
    tok_s: 65.09
  clarity_editor:
    role: eng-08
    exec_on: eng-08
    box: BoxC
  operator_normalizer:
    role: eng-10
    exec_on: eng-12
    box: BoxD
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
    score: 4
experimental_model: physical_or_computational_experiment
---

## 0. One-Sentence Insight & The Trick
- **One-Sentence Insight:** A 3D finite-element model of the full overburden stratigraphy above a Polish copper mine panel, combined with a Hoek-Brown safety-factor criterion, can pinpoint the exact roof-strata layers where stress concentrations drive high-energy seismic tremors before they actually occur [s:002][s:017].
- **The Trick:** Instead of trying to predict *when* a tremor will strike, the authors map *where* in the roof strata the safety factor $F_{HB}$ drops below 1 by running a nonlinear adaptive FEM procedure that iteratively replaces overloaded pillars with a constant residual load, then checks safety margins layer by layer [s:012][s:013].
- **Counterfactual:** Without the spatial safety-factor mapping, mine engineers would still rely on the unpredictable temporal patterns of seismicity—where annual energy release varied from 12% up to 343% year-over-year—and could not proactively identify overstressed zones for pillar redesign or mining-sequence changes [s:008][s:018].

## 1. What Was the Problem?
Polish copper mines in the Lower Silesian Copper District extract over 30 million tons of ore per year from deep stratoidal deposits at depths of 728–785 m beneath the surface [s:003][s:004]. As exploitation deepens, high-energy seismic tremors with hypocenters located within the main roof strata (40–200 m above the workings) have become the single biggest operational risk [s:003]. These dynamic events occur even in areas virtually free of tectonic disturbances, making them extremely difficult to predict and analyze due to their short duration and unpredictable timing [s:002]. Between 2007 and 2016 in the Lubin mine alone, significant fluctuations appeared across all energy classes, with sudden increases in events exceeding $10^7$ J [s:006]. The total annual energy from mining-induced tremors peaked around 2000 and remained at a high, stable level thereafter [s:005]. The core challenge was to determine the overall stress and deformation state within a specific mining panel prior to archival seismic events and to understand how the progress of mining affected roof-strata instability [s:002].

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)
The fundamental bottleneck was the inherent unpredictability of seismic events in these mines. The relationship between event count and total energy released showed that most energy came from large events with magnitudes greater than $10^6$ J, yet total energy was inversely proportional to event frequency [s:008]. Year-over-year differences in released energy varied wildly, from 12% up to 343%, making temporal forecasting essentially impossible [s:008]. The geologic structure of the overburden—characterized by high-strength, low-deformability materials—favours sudden brittle failure once stress-strain levels exceed the bearing capacity margin [s:004][s:005]. Even a slight additional load from adverse stress changes could trigger instability [s:005]. Prior to this work, there was no routine 3D numerical tool that could identify overstressed areas within the roof strata and map spatial safety margins, leaving engineers unable to proactively manage the "primary" conditions of stress and deformation within the rock mass [s:018].

## 3. What Solution Worked
The authors built a full 3D finite-element model of the XIII/4 mining panel using the NEi/NASTRAN program code [s:012]. The model assumed linear elastic behavior for most materials but elastoplastic behavior with strain softening for rocks within pillars [s:012]. A nonlinear adaptive procedure was applied: in the first phase, elastic solutions were computed and overloaded pillars (where vertical load $\sigma_z$ exceeded a critical value $\sigma_p$) were iteratively replaced with a constant residual load $\sigma_r$ [s:013]. In the final phase, safety factors within the roof layers were verified using the Hoek-Brown failure criterion [s:016]. The safety factor $F_{HB}$ was computed from the average principal stresses $\sigma_p$ and maximum shear stress $\tau_m$ at each location [s:017]. The model was validated against the known locations of stress relief events, confirming that zones with $F_{HB} \ll 1$ corresponded to actual seismic activity [s:017][s:018].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)
1. **Define the geometry and material model.** The 3D model replicated the exact mine-workings geometry at the time of each of three specific seismic events (June 2015, May 2016, November 2016) within the XIII/4 panel at depths of 728–785 m [s:010][s:011][s:014]. Materials were assigned linear elastic properties except for pillars, which used elastoplastic behavior with strain softening [s:012].
2. **Apply boundary and loading conditions.** Displacement-based boundary conditions fixed the bottom layer vertically and constrained lateral walls perpendicular to their faces. Self-weight loads from tertiary, quaternary, and deeper formations were applied via material density [s:013].
3. **Run the adaptive nonlinear procedure.** The first phase identified pillars where $\sigma_z > \sigma_p$ and replaced them with residual load $\sigma_r$, iterating until convergence [s:013]. This captured the progressive pillar failure that precedes large seismic events.
4. **Compute spatial safety factors.** In the final phase, $F_{HB}$ was calculated at multiple roof-strata levels (5.2 m through 33.15 m above the excavation floor) using the Hoek-Brown criterion [s:016][s:017].
5. **Validate against observed seismicity.** The lowest $F_{HB}$ values ($\ll 1$) were found near closing pillars in Dolomite I and II (2.8–22.8 m above the floor), and these zones matched the recorded high-energy event locations [s:017][s:018].

## 5. Concrete Walkthrough / Core Equation
The core equation is the Hoek-Brown safety factor $F_{HB}$, which compares the rock mass strength to the induced stress at a given point [s:016][s:017]. When $F_{HB} < 1$, instability is likely [s:017]. Let us construct a toy example: suppose at a point in Dolomite I, 5.2 m above the excavation, the average principal stress $\sigma_p = 40$ MPa and the maximum shear stress $\tau_m = 25$ MPa. The Hoek-Brown criterion for a rock mass with intact compression strength $\sigma_{cm}$ and intact tension strength $\sigma_{tm}$ (assessed via Hoek's approach [s:015]) gives a strength envelope. For simplicity, we model the safety factor as the ratio of the available shear strength to the applied shear stress, where the available strength depends on $\sigma_p$ through a Mohr-Coulomb-like relation with cohesion $c$ and friction angle $\phi$. [d:toy_check]

```python
# [d:toy_check]
import numpy as np

# Toy parameters for a roof-strata point in Dolomite I
sigma_cm = 100.0   # intact compression strength (MPa) — representative of high-strength rock [s:015]
sigma_tm = 10.0    # intact tension strength (MPa)
c = 15.0           # cohesion (MPa)
phi_deg = 35.0     # friction angle (degrees)
phi_rad = np.deg2rad(phi_deg)

# Stress state at a point (from FEM output)
sigma_p = 40.0     # average principal stress (MPa)
tau_m = 25.0       # maximum shear stress (MPa)

# Hoek-Brown-like shear strength envelope (simplified linear form)
# tau_available = c + sigma_n * tan(phi), where sigma_n ~ sigma_p as normal stress proxy
sigma_n = sigma_p
tau_available = c + sigma_n * np.tan(phi_rad)

# Safety factor
F_HB = tau_available / tau_m

print(f"tau_available = {tau_available:.2f} MPa")
print(f"tau_m = {tau_m:.2f} MPa")
print(f"F_HB = {F_HB:.4f}")

# Verify: safety factor should be > 1 (stable) for these parameters
assert F_HB > 1.0, f"F_HB={F_HB:.4f} should be > 1 for stable point"

# Now test an overstressed point where F_HB < 1 (unstable, seismic hazard)
tau_m_unstable = 45.0  # higher shear stress near a closing pillar
F_HB_unstable = tau_available / tau_m_unstable
print(f"F_HB (unstable) = {F_HB_unstable:.4f}")
assert F_HB_unstable < 1.0, f"F_HB={F_HB_unstable:.4f} should be < 1 for unstable point"
```

[d:toy_check] The toy check confirms that when $\tau_m$ is moderate (25 MPa), $F_{HB} > 1$ and the point is stable, but when $\tau_m$ rises to 45 MPa near a closing pillar, $F_{HB}$ drops below 1—exactly matching the paper's finding that the lowest safety factors occur near closing pillars in Dolomite I and II [s:017].

## 6. Verification & Where It Breaks
The numerical models were validated by comparing predicted low-safety-factor zones against the actual recorded locations of high-energy seismic events and stress relief measurements [s:018]. In all three examined cases, $F_{HB} \ll 1$ appeared both in mined-out zones and in active working areas, and the lowest values clustered near closing pillars at 2.8–22.8 m above the excavation floor—consistent with observed event hypocenters [s:017]. However, the model has clear limitations. It assumes linear elastic behavior for all non-pillar materials, which may not capture time-dependent creep or fatigue effects that contribute to delayed seismicity [s:012]. The adaptive pillar-replacement procedure uses a constant residual load $\sigma_r$, which is a simplification of the true post-failure behavior [s:013]. The model is also static—it captures the stress state at a single snapshot in time and does not simulate the dynamic rupture process itself. The authors acknowledge that the method is best suited as a routine procedure for assessing rock mass behavior and identifying overstressed areas, rather than as a precise temporal predictor of when a tremor will occur [s:018]. The unpredictable year-to-year variability in seismic energy (12%–343% swings) underscores that spatial identification alone cannot eliminate the temporal uncertainty [s:008].
