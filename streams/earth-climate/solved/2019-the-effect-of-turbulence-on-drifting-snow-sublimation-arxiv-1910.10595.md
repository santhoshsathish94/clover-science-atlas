---
schema_version: '2.1'
id: ARXIV-1910.10595
kind: solved_problem
title: The effect of turbulence on drifting snow sublimation
year: 2019
streams:
- earth-climate
solved_by: Human
epistemic_status: replicated
distillation_status: trusted
source_tier: A
license: arXiv-OA
source_sha256: c2ac8e31596eb10d0a569836ecb9f65538afccffd3f3287ec5b1ccc76921ef17
one_sentence_insight: Near-surface snow sublimation dominates total drifting-snow
  sublimation because enormous particle concentration overwhelms a humidity deficit
  of less than one percent.
the_trick: The LES model explicitly resolves turbulent eddies larger than the grid
  scale, which carries moisture upward from the near-surface layer and creates a slight
  humidity deficit (< 1% below saturation) that permits sublimation there. This turbulent
  moisture transport couples with the exponentially decaying particle concentration
  profile so that even a tiny humidity deficit near the surface produces large sublimation
  rates due to the massive particle density at low altitudes.
counterfactual: Without turbulent moisture transport, the near-surface air remains
  fully saturated and sublimation there simply does not occur, as confirmed by test
  simulations with moisture transportation turned off. The dominant near-surface sublimation
  contribution would be entirely missed.
enabling_conditions:
- LES framework (ARPS) that resolves turbulent eddies above grid scale rather than
  relying on a simple diffusion equation
- Lagrangian particle tracking coupled to wind field and thermodynamic feedback via
  source terms in diffusion equations
- Grain-scale-dependent splash function derived from first physical principles to
  sustain steady-state particle concentration
- Validation against wind-tunnel measurements confirming simulated flux and humidity
  profiles match observations
problem_structure:
  objects: Drifting snow particles (Lagrangian tracers), turbulent wind field, air
    temperature and moisture (humidity) profiles, grain-bed splash function, and sublimation
    rate formula for ice crystals.
  unknown: Vertical partitioning of total drifting-snow sublimation rate — specifically,
    how much sublimation occurs in the near-surface saltation layer versus higher
    altitudes.
  constraints: Near-surface humidity is nearly saturated (RH > 99%), particle concentration
    decays exponentially with height, steady state requires vapor production to balance
    turbulent diffusion, and the result is independent of the initial humidity profile.
  objective: Quantify the fraction of total sublimation attributable to the near-surface
    saltation layer and identify the physical mechanism enabling it.
  regime: Turbulent boundary layer over snow-covered surfaces in cold, windy polar
    or alpine environments; both wind-tunnel (2×1×1 m) and field-scale (10×5×16 m)
    configurations.
  invariants: Steady-state water vapor production balances turbulent diffusion; sublimation
    partitioning is robust to modest changes in snow mass density; splash entrainment
    dominates over aerodynamic entrainment in steady state.
failed_attempts:
- approach: Simple diffusion equation models that did not resolve actual turbulent
    eddies for moisture transport
  operator_class: prior_heuristic
  failure_class: missing_observable
  why_it_failed: These models treated moisture diffusion through a simple diffusion
    equation rather than resolving turbulent eddies, so they could not capture the
    subtle near-surface humidity gradients created by turbulent mixing, leading to
    the assumption that near-surface air was fully saturated and sublimation there
    was negligible.
  span: s:016
- approach: Widespread belief based on measurements that a nearly saturated near-surface
    layer makes sublimation ignorable
  operator_class: prior_heuristic
  failure_class: non_identifiability_or_confounding
  why_it_failed: Numerous measurements and model predictions showed a nearly saturated
    layer near the surface, leading to the widespread belief that sublimation within
    it could be ignored, but the counter-intuitive coupling between high particle
    concentration and slight humidity deficits had never been quantified.
  span: s:020
operator_interface:
  requires:
  - A spatially resolved turbulent flow field capable of resolving eddies above grid
    scale
  - A concentration field with steep exponential decay from a boundary source
  - A thermodynamic closure linking humidity deficit to phase-change rate
  produces:
  - Height-resolved partitioning of phase-change rate between near-boundary and elevated
    layers
  - Steady-state humidity and temperature profiles coupled to particle concentration
  conflicts_with:
  - Grid resolution too coarse to resolve subgrid moisture gradients (deficit remains
    artificially zero)
  - Particle concentration profile not steeply decaying (near-boundary dominance vanishes)
operator_card:
  operator_class: divide_and_conquer_or_multiscale
  abstract_form: 'Resolve a sub-grid-scale transport process that a coarse model cannot
    capture by explicitly simulating the fine-scale turbulent mixing, then integrate
    the resolved fine-scale fluxes across all scales to obtain a corrected aggregate
    rate that was previously attributed to a single dominant layer.

    '
  before_state: 'A coupled multi-component system (particles, flow field, thermodynamic
    fields) where one component''s near-boundary concentration decays exponentially
    with distance from the boundary, and a competing component''s driving potential
    (humidity deficit) is assumed uniform and saturated at the boundary, yielding
    zero net flux there.

    '
  obstacle: 'The coarse-scale model enforces a saturation constraint at the boundary,
    making the driving potential identically zero in the region of highest concentration;
    the product of a near-zero potential and a large concentration is incorrectly
    treated as negligible, hiding the dominant contribution.

    '
  transformation: 'Replace the coarse diffusion closure with an explicit fine-scale
    turbulent transport model that resolves eddies larger than the grid scale, allowing
    moisture to be mixed vertically from lower to higher elevations; this creates
    a small but nonzero potential deficit at the boundary where concentration is maximal,
    and the product of the small deficit and large concentration dominates the vertically
    integrated rate.

    '
  invariant_exploited: 'Exponential decay of concentration with height: even a sub-percent
    driving-potential deficit at the boundary, multiplied by orders-of-magnitude higher
    concentration there, overwhelms larger deficits at heights where concentration
    has decayed by many orders of magnitude.

    '
  cost_paid: 'Computational cost of resolving turbulent eddies at grid scale (LES)
    rather than using a simple parameterized diffusion equation; additionally, the
    absolute rates depend on splash-function parameters and grid resolution, introducing
    sensitivity to sub-model choices.

    '
  preconditions:
  - A spatially resolved turbulent flow field (not a bulk-parameterized one)
  - A particle or tracer concentration field with steep exponential decay from a boundary
    source
  - A thermodynamic or chemical closure that converts a small potential deficit into
    a nonzero rate
  failure_modes:
  - Grid resolution too coarse to resolve the subgrid moisture gradients, leaving
    the boundary artificially saturated and the dominant contribution invisible
  - Concentration profile not steeply decaying (e.g., well-mixed), so near-boundary
    dominance vanishes and the fine-scale correction is negligible
  - Validation data cover only the region above the dominant layer, leaving the corrected
    near-boundary rates unverifiable
sources:
- id: ARXIV-1910.10595
  title: The effect of turbulence on drifting snow sublimation
  url: https://arxiv.org/abs/1910.10595
solves:
- P-the-effect-of-turbulence-on-drifting-snow-sublimation
uses:
- lagrangian_particle_tracking
- large_eddy_simulation
- sublimation_rate_formula
- splash_entrainment_function
breaks_obstacle:
- saturation_assumption_blindness
- subgrid_turbulence_unresolved
depends_on: []
combines_with:
- ARXIV-2409.03494
provenance:
  domain_engineer:
    role: eng-07
    exec_on: eng-07
    box: BoxB
    port: '19007'
    tok_s: 58.6
  clarity_editor:
    role: eng-08
    exec_on: eng-08
    box: BoxC
  operator_normalizer:
    role: eng-10
    exec_on: eng-07
    box: BoxB
  intake_triage:
    role: eng-11
    exec_on: eng-12
    box: BoxD
  faithfulness_auditor:
    role: eng-18
    exec_on: eng-17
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
- **One-Sentence Insight:** Snow sublimation in the saltation layer near the surface dominates overall drifting-snow sublimation, despite an only marginal departure from humidity saturation (< 1%), because of a large particle concentration [s:001].
- **The Trick:** The LES model explicitly resolves turbulent diffusion of moisture from lower to higher elevations, which allows the air humidity near the surface to become undersaturated and thus permits sublimation to occur there — a process that most previous models missed by assuming near-surface humidity was fully saturated [s:001][s:016].
- **Counterfactual:** Without turbulent moisture transport, the humidity near the surface remains fully saturated and snow sublimation near the surface simply does not take place, as confirmed by test simulations with moisture transportation turned off [s:021].

## 1. What Was the Problem?
Sublimation of drifting snow is significant for the mass and energy balances of polar ice sheets, yet it is a complex physical process involving intercoupling between ice crystals, wind field, temperature, and moisture [s:001]. Drifting snow — the wind-driven transport of snow — is common in high and cold regions and may slow down global warming due to heat-trapping during snow crystal sublimation [s:002]. The sublimation rate of drifting snow particles is generally larger than that of ground snow because of the larger area of exposure, and drifting snow accumulates for up to 1/3 of the duration of winter in polar regions [s:002]. The specific problem was that sublimation was believed to be negligible within the nearly saturated layer near the surface, and the actual contribution of near-surface sublimation to the overall mass and energy balance had not yet been quantified [s:003][s:020].

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)
Most previous drifting-snow sublimation models did not account for turbulent diffusion of moisture from lower to higher elevations [s:001]. Without this mechanism, the air near the surface was assumed to remain at full humidity saturation, making sublimation there appear negligible [s:020][s:021]. Numerous measurements and model predictions had indeed shown that a nearly saturated layer exists near the surface, leading to the widespread belief that sublimation within this layer could be ignored [s:020]. However, these models treated diffusion through a simple diffusion equation rather than resolving actual turbulent eddies, which meant they could not capture the subtle moisture gradients created by turbulent mixing [s:016]. The result was a systematic underestimation of near-surface sublimation — a gap that persisted because the counter-intuitive coupling between particle concentration and slight humidity deficits had not been quantified [s:003].

## 3. What Solution Worked
The solution was a three-dimensional drifting-snow sublimation model embedded in a large-eddy simulation (LES) framework using the Advanced Regional Prediction System (ARPS) [s:003]. This LES model resolves turbulence eddies larger than the grid scale, providing a means to explore the diffusion features of moisture and heat in the turbulent flow — more sophisticated than modeling diffusion through a simple diffusion equation [s:016]. The model couples snow particle dynamics (Lagrangian tracking with splash entrainment), wind field, and thermodynamic feedback by introducing temperature and moisture source terms into the corresponding diffusion equations [s:003]. Sublimation of mid-air snow particles is modeled using the sublimation rate formula of ice crystals, and grain-bed interactions use a grain-scale-dependent splash function derived from first physical principles [s:003][s:007]. Two configurations were simulated: a wind-tunnel setup (2×1×1 m domain) and a field-scale setup (10×5×16 m domain) [s:015].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)
1. **Generate drifting snow in a turbulent boundary layer:** Snow particles are entrained when local shear stress exceeds a critical threshold, through aerodynamic entrainment and splash entrainment from grain-bed impacts [s:003][s:005]. Splash entrainment dominates in steady state, so exact parameters of the aerodynamic entrainment formula do not significantly affect final results [s:005].
2. **Track particle trajectories via Lagrangian method:** Each snow particle's motion is computed under gravity and drag force, with wind speed at the particle location determined by linear interpolation of surrounding grid points [s:005][s:006]. The drag coefficient uses a Reynolds-number-dependent formula [s:006].
3. **Resolve turbulent moisture diffusion:** The LES resolves eddies larger than the grid scale, enabling turbulent diffusion of moisture from lower to higher elevations — this is what creates the slight near-surface humidity deficit (< 1% below saturation) [s:001][s:016].
4. **Couple sublimation to temperature and moisture fields:** Sublimation rate of each particle is computed from the ice-crystal sublimation formula, and feedback effects on air temperature and moisture are introduced as source terms in the diffusion equations [s:003].
5. **Reach steady state:** The simulated steady state is reached when the production of water vapor balances turbulent diffusion, and it does not depend on the choice of the initial humidity profile [s:019].
6. **Quantify sublimation partitioning:** By identifying humidity threshold layers (e.g., z₉₉%, z₉₅%) and comparing sublimation within each to total sublimation, the model reveals that sublimation below the mean saltation height accounts for more than half of overall sublimation [s:020][s:021].

## 5. Concrete Walkthrough / Core Equation
The core insight is that sublimation rate at each height depends on both the humidity deficit (1 − RH) and the local particle concentration, which decays exponentially with height [s:021]. Even a tiny humidity deficit near the surface produces large sublimation because particle concentration is enormous there. We construct a toy model to verify this: sublimation at height $z$ is proportional to $(1 - \text{RH}(z)) \times C(z)$, where $C(z) = C_0 \exp(-z/h)$ is the exponentially decaying particle concentration and RH approaches 1 near the surface but drops at higher elevations [d:toy_check].

```python
# [d:toy_check]
import numpy as np

# Toy parameters
C0 = 1000.0          # particle concentration at surface (arbitrary units)
h_decay = 0.01       # exponential decay scale (m) — concentration drops fast
z = np.array([0.001, 0.005, 0.01, 0.05, 0.1])  # heights in meters

# Particle concentration decays exponentially with height [s:021]
C = C0 * np.exp(-z / h_decay)

# Humidity deficit: <1% near surface, larger aloft
RH = np.array([0.995, 0.992, 0.990, 0.97, 0.90])
deficit = 1.0 - RH

# Sublimation rate proportional to deficit * concentration
subl_rate = deficit * C

# Near-surface (z=0.001) should dominate despite tiny deficit
# Compare sublimation at z=0.001 vs z=0.1
assert subl_rate[0] > subl_rate[-1], \
    "Near-surface sublimation must dominate despite small humidity deficit"

# Specifically: deficit at z=0.001 is 0.005, at z=0.1 is 0.10 (20x larger)
# But concentration at z=0.001 is ~1000*exp(-0.1)≈905, at z=0.1 is ~1000*exp(-10)≈0.045
# So ratio of sublimation rates: (0.005*905)/(0.10*0.045) ≈ 1005 — near-surface wins by ~1000x
ratio = subl_rate[0] / subl_rate[-1]
assert ratio > 100, \
    f"Near-surface sublimation should dominate by >100x, got ratio={ratio:.1f}"

print(f"Sublimation rate ratio (near-surface / high-altitude): {ratio:.1f}")
print("PASS: Exponential concentration decay overwhelms larger humidity deficits aloft.")
```

The assertion confirms that even though the humidity deficit at high altitude is 20× larger, the particle concentration there is roughly 20,000× smaller due to exponential decay, so near-surface sublimation dominates by a factor of ~1000 [d:toy_check]. This directly reproduces the paper's counter-intuitive finding [s:021].

## 6. Verification & Where It Breaks
The model was validated against wind-tunnel measurements: simulated snow transport flux profiles and relative humidity profiles were compared with experimental data from Wever et al. (2009), showing agreement that gives confidence the numerical model captures the essential physics [s:017][s:031]. For configuration 2 (field scale), sublimation rate versus friction velocity was also compared with observations [s:031]. However, the authors acknowledge that there is no certainty about the appropriateness of model assumptions because the experimental data used for evaluation cover only the region above the saltation layer [s:017]. The model also assumes that particle suspension effects are captured through hop-time ratios, but the contribution of near-surface layers to overall sublimation is expected to be even stronger than what the model finds, because some particles with very short residence times (those transported in lower layers) may not be fully accounted for [s:023]. The model's conclusions about the dominance of near-surface sublimation are robust to modest changes in parameters such as snow mass density [s:021], but the absolute sublimation rates depend on the splash function parameters and the turbulence resolution of the LES grid [s:015].
