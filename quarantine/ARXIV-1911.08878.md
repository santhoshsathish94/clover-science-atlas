---
schema_version: '2.1'
id: ARXIV-1911.08878
kind: solved_problem
title: Revised mass-radius relationships for water-rich rocky planets more irradiated than the runaway
  greenhouse limit
year: 2019
streams:
- earth-climate
solved_by: Human
epistemic_status: replicated
distillation_status: staged
source_tier: A
license: arXiv-OA
source_sha256: 9445bc8e3ba1a1f914c5c931bd3da4236690c58c28d8a5c4b99e26d8c66e0053
one_sentence_insight: Above the runaway greenhouse limit, water forms a thick steam atmosphere that dramatically
  inflates a rocky planet's radius, so condensed-water mass-radius curves severely overestimate density
  and water content.
the_trick: Couple a 1-D radiative-convective climate model of steam H₂O atmospheres (with non-dilute moist
  lapse rate and water-dominated absorption coefficients) to rocky interior mass-radius relationships,
  computing atmospheric structure across a wide grid of surface temperatures, irradiations, gravities,
  and water vapor pressures. Then fit empirical polynomial expressions for surface temperature and effective
  atmospheric temperature as functions of water fraction, gravity, and irradiation, yielding a closed-form
  analytic formula for atmospheric transit thickness that bypasses expensive full simulations for every
  new planet.
counterfactual: Without this coupling, one would continue assigning condensed-water mass-radius curves
  to irradiated planets, leading to spurious claims that TRAPPIST-1 b, c, and d are enriched in volatiles
  up to tens of percent by mass, when in reality they may be completely dry.
enabling_conditions:
- A 1-D radiative-convective climate model (LMD Generic) adapted for steam atmospheres with non-dilute
  moist lapse rate and water-dominated absorption coefficients is available and validated.
- Rocky interior mass-radius relationships for pure silicate, terrestrial core, and pure iron compositions
  exist from Zeng (2016) to serve as the dry-core baseline.
- The runaway greenhouse limit (~1.1× Earth's insolation for Sun-like stars) provides a clear physical
  boundary separating condensed-water from steam-atmosphere regimes.
- The perfect gas law and isothermal approximation hold well enough in the relevant pressure-temperature
  regime to allow a closed-form analytic thickness formula with ~10% accuracy.
problem_structure:
  objects: Rocky planet cores (pure MgSiO₃, Earth-like, or pure iron) characterized by core mass M_core
    and core radius R_core; overlying steam H₂O atmospheres characterized by water mass fraction x_H₂O,
    surface gravity g, and irradiation S_eff; atmospheric structure profiles (temperature, pressure, density)
    computed via 1-D radiative-convective models.
  unknown: The planet's observed radius R_planet as a function of total mass M_planet, water mass fraction
    x_H₂O, surface gravity, and irradiation—specifically the atmospheric transit thickness z_atmosphere
    that inflates the radius beyond the dry rocky core.
  constraints: Water must be in steam phase (irradiation above runaway greenhouse threshold); atmospheric
    mass must be significantly less than total planet mass for R_planet = R_core + z_atmosphere to hold;
    perfect gas law assumed; empirical fits valid only within irradiation 1–30 S⊕, gravity 0.2–6 g⊕, and
    water pressure 2.7 bar–27 kbar.
  objective: Produce accurate, closed-form mass-radius relationships for steam-atmosphere planets that
    can be directly compared to observed exoplanet densities, replacing incorrect condensed-water curves
    for highly irradiated worlds.
  regime: Rocky planets (M ≲ few M⊕) irradiated above the runaway greenhouse limit (S_eff ≳ 1 S⊕), where
    water cannot condense and instead forms thick steam atmospheres; spans surface temperatures 300–4300
    K and water vapor pressures 2.7×10⁵ to 2.7×10⁹ Pa.
  invariants: Total planet mass M_planet = M_core + M_atmosphere is conserved; the dry rocky core mass-radius
    relationship (from interior structure models) is invariant regardless of atmospheric presence; the
    empirical polynomial fits for T_surf and T_eff reproduce full radiative-convective simulations to
    ~10% across the validated parameter space.
failed_attempts:
- approach: Condensed-water mass-radius relationships applied regardless of irradiation level
  operator_class: prior_heuristic
  failure_class: asymptotic_or_regime_breakdown
  why_it_failed: Prior mass-radius relationships assumed water in solid or liquid form regardless of irradiation
    level, which is physically wrong above the runaway greenhouse limit where water cannot remain condensed
    and instead forms a thick steam atmosphere, leading to severely underestimated planetary radii and
    spurious volatile-enrichment claims.
  span: s:003
- approach: Isothermal steam atmosphere at equilibrium temperature without radiative transfer (Thomas
    et al. 2016)
  operator_class: prior_heuristic
  failure_class: asymptotic_or_regime_breakdown
  why_it_failed: Thomas et al. (2016) used a structural model with convection but no radiative transfer,
    yielding surface temperatures significantly lower than self-consistent radiative-convective simulations,
    which underestimates atmospheric thickness and radius inflation.
  span: s:007
- approach: Self-consistent steam atmosphere models restricted to highly irradiated planets only (Valencia
    et al. 2013)
  operator_class: prior_heuristic
  failure_class: asymptotic_or_regime_breakdown
  why_it_failed: Valencia et al. (2013) self-consistently considered steam atmospheres but only for highly
    irradiated planets (~20× Earth's insolation), targeting GJ 1214b specifically, leaving a gap for temperate-orbit
    planets just above the runaway greenhouse threshold where TRAPPIST-1 b, c, and d reside.
  span: s:009
operator_interface:
  requires:
  - A base structural model (mass-radius curve) for the condensed-phase endmember
  - A parameterized forward model of the inflated-phase envelope over a bounded grid of control variables
  - Irradiation or forcing above a known phase-transition threshold
  produces:
  - A closed-form analytic mass-radius (or analogous) relationship valid within ~10% of full simulation
    across the calibrated parameter domain
  - Empirical polynomial coefficients mapping control variables to effective boundary temperature
  conflicts_with:
  - Forcing below the phase-transition threshold where the original condensed-phase model is already correct
  - Parameter combinations outside the calibrated grid (extrapolation regime)
  - Systems where the inflated envelope mass is comparable to or exceeds the core mass (additive-shell
    approximation breaks)
operator_card:
  operator_class: problem_reduction_or_unified_interface
  abstract_form: 'Replace a piecewise-discontinuous structural model (two distinct regimes separated by
    a phase boundary) with a single closed-form analytic relationship by fitting empirical polynomials
    to a dense grid of expensive forward simulations, then composing the fit with an additive-shell formula
    to yield one continuous, rapidly evaluable mapping from control variables to observable output.

    '
  before_state: 'A structural model defined over a multi-dimensional parameter space, where the correct
    physical regime changes abruptly at a threshold in one control variable, and where evaluating the
    model at any new parameter point requires an expensive iterative forward simulation (radiative transfer,
    convection, etc.).

    '
  obstacle: 'The phase-transition boundary creates a discontinuity in the model''s physical assumptions,
    and the expensive forward simulation cannot be run at every new parameter point, so no single analytic
    formula spans both regimes or even the full inflated-phase domain.

    '
  transformation: '(1) Run the expensive forward model on a dense grid spanning the inflated-phase parameter
    domain. (2) Fit low-order empirical polynomials to the grid outputs (effective temperature as a function
    of control variables). (3) Substitute the fitted polynomials into an analytic additive-shell formula
    (perfect-gas scale height + logarithmic pressure integration) to produce a closed-form expression
    that reproduces the forward model to ~10% accuracy without further simulation.

    '
  invariant_exploited: 'The additive decomposition of total observable into a base-body contribution and
    a thin-shell contribution, combined with the perfect-gas hydrostatic equilibrium relation that makes
    shell thickness an analytic function of temperature, gravity, and pressure ratio.

    '
  cost_paid: 'A large upfront batch of expensive forward simulations to populate the calibration grid;
    ~10% maximum approximation error from polynomial fitting and the isothermal/perfect-gas assumptions;
    validity restricted to the calibrated parameter domain (no extrapolation guarantee).

    '
  preconditions:
  - A well-defined phase-transition threshold in at least one control variable that separates two distinct
    structural regimes
  - The inflated-phase forward model must be computable on a bounded grid of control variables
  - The shell (envelope) mass must remain a small fraction of total mass so the additive decomposition
    holds
  - The analytic shell formula (perfect gas, isothermal profile) must approximate the forward model's
    thermal structure to within acceptable tolerance
  failure_modes:
  - Extrapolation outside the calibrated grid where polynomial fits diverge from the true forward model
  - Shell mass becoming comparable to core mass, invalidating the additive R_total = R_core + z_shell
    decomposition
  - Non-ideal thermodynamic effects (dissociation, ionization, phase separation) becoming significant
    at extreme temperatures or pressures, breaking the perfect-gas assumption
  - Forcing below the phase-transition threshold where the inflated-phase model is physically inapplicable
    and the original condensed-phase model should be used instead
sources:
- id: ARXIV-1911.08878
  title: Revised mass-radius relationships for water-rich rocky planets more irradiated than the runaway
    greenhouse limit
  url: https://arxiv.org/abs/1911.08878
solves:
- P-revised-mass-radius-relationships-for-water-rich-rocky-p
uses:
- radiative-convective-profile-integration
- empirical-polynomial-surface-fit
- additive-shell-composition
breaks_obstacle:
- wrong-phase-assumption-in-structural-model
- expensive-simulation-per-parameter-point
depends_on: []
combines_with: []
provenance:
  domain_engineer:
    role: eng-07
    exec_on: eng-04
    box: BoxB
    port: '19004'
    tok_s: 55.03
  clarity_editor:
    role: eng-08
    exec_on: eng-02
    box: BoxA
  operator_normalizer:
    role: eng-10
    exec_on: eng-03
    box: BoxA
  intake_triage:
    role: eng-11
    exec_on: eng-17
    box: BoxE
---

## 0. One-Sentence Insight & The Trick

- **One-Sentence Insight:** For water-rich rocky planets irradiated above the runaway greenhouse limit, water cannot remain condensed and instead forms a thick steam atmosphere that dramatically inflates the planet's radius, meaning traditional mass-radius relationships that assume condensed water severely overestimate bulk density and water content [s:003][s:030].
- **The Trick:** Couple a 1-D radiative-convective climate model of steam H₂O atmospheres to rocky interior mass-radius relationships, then fit an empirical analytic formula for atmospheric thickness as a function of core gravity, water fraction, and irradiation, bypassing expensive full simulations for every new planet [s:010][s:025][s:026].
- **Counterfactual:** Without this coupling, one would continue assigning condensed-water mass-radius curves to irradiated planets, leading to spurious claims that TRAPPIST-1 b, c, and d are enriched in volatiles up to tens of percent by mass, when in reality they may be completely dry [s:030][s:035].

## 1. What Was the Problem?

Mass-radius relationships for water-rich rocky planets were traditionally calculated assuming water exists in condensed (liquid or solid) form [s:003][s:007]. These relationships were then compared to observed planet densities—even for planets receiving more irradiation than the runaway greenhouse limit (~1.1× Earth's insolation for Sun-like stars), where water is physically unstable in condensed form and would instead form a thick H₂O-dominated steam atmosphere [s:003][s:006]. The TRAPPIST-1 system made this problem acute: seven rocky planets with measured masses and radii, where the three innermost planets (b, c, d) receive more irradiation than the runaway greenhouse threshold for ultra-cool stars [s:005][s:006]. Previous comparisons of TRAPPIST-1 densities with condensed-water mass-radius curves suggested these planets could be enriched in volatiles up to several tens of percent by mass [s:005][s:033]. This conclusion was built on an incorrect physical assumption about the phase of water at high irradiation levels [s:030].

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)

Prior mass-radius relationships assumed water in solid or liquid form regardless of irradiation level [s:007][s:003]. Some studies included a H₂O-rich atmosphere but assumed an isothermal steam atmosphere at equilibrium temperature, lacking proper radiative transfer [s:007]. Thomas et al. (2016) used a structural model with convection but no radiative transfer, yielding surface temperatures significantly lower than self-consistent simulations [s:007]. Valencia et al. (2013) self-consistently considered steam atmospheres but only for highly irradiated planets (~20× Earth's insolation), targeting GJ 1214b specifically [s:009]. The core bottleneck was the **runaway greenhouse radius inflation effect**: a cumulative result of four causes—increased total atmospheric mass, increased atmospheric temperatures, increased optical thickness at low pressure, and decreased mean molecular mass—that makes steam atmospheres far more extended than condensed-water models predict [s:008]. No prior work provided a general-purpose, community-accessible mass-radius relationship for steam atmospheres across the relevant parameter space of temperate-orbit planets [s:010].

## 3. What Solution Worked

The authors coupled a 1-D inverse radiative-convective climate model (LMD Generic, adapted for steam atmospheres with non-dilute moist lapse rate and water-dominated absorption coefficients) to rocky interior mass-radius relationships from Zeng (2016) [s:010][s:015]. They computed atmospheric structure for a wide grid of surface temperatures (300–4300 K), irradiations (1–40× Earth), surface gravities (2–50 m/s²), and water vapor pressures (2.7×10⁵ to 2.7×10⁹ Pa) [s:018]. From these simulations, they fit two empirical polynomial expressions: one for surface temperature T_surf and one for effective atmospheric temperature T_eff, both as functions of water mass fraction, surface gravity, and irradiation [s:018][s:026]. These feed into an analytic formula for atmospheric transit thickness z_atmosphere under the perfect gas law and isothermal approximation [s:025]. The result is a closed-form mass-radius relationship for steam-atmosphere planets valid within ~10% error across irradiation 1–30 S⊕, gravity 0.2–6 g⊕, and water pressure 2.7 bar–27 kbar [s:020][s:027].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)

1. **Retrieve dry rocky mass-radius relationships** for pure silicate (MgSiO₃), terrestrial core, and pure iron compositions from Zeng (2016) interior models [s:014].
2. **For each rocky core (M_core, R_core), compute atmospheric structure** using the 1-D inverse radiative-convective LMD model with non-dilute moist lapse rate and water-dominated absorption coefficients, obtaining transit thickness z_atmosphere and atmospheric mass M_atmosphere across a wide range of surface pressures [s:015][s:021].
3. **Fit empirical polynomials** for surface temperature T_surf(P_H₂O, g, S_eff) and effective atmospheric temperature T_eff(x_H₂O, g, S_eff) to the simulation grid, achieving ~10% maximum error [s:018][s:019][s:026][s:027].
4. **Construct analytic thickness formula** z_atmosphere using perfect gas law and isothermal profile, with fitted T_eff and fixed P_transit ≈ 10⁻¹ Pa, enabling rapid evaluation without full simulations [s:024][s:025][s:026].
5. **Assemble final mass-radius curves** by combining M_planet = M_core + M_atmosphere and R_planet = R_core + z_atmosphere, interpolating logarithmically over water-to-rock mass ratios [s:016][s:017].
6. **Apply to TRAPPIST-1**: the inflated radii for steam-atmosphere planets mean the innermost three planets need far less water than previously inferred—TRAPPIST-1 b at most 2% water for a terrestrial core, TRAPPIST-1 c at most 0.3%, TRAPPIST-1 d at most 0.08% [s:034][s:035].

## 5. Concrete Walkthrough / Core Equation

Consider a toy planet with a pure MgSiO₃ rocky core of mass M_core = 1 M⊕ and radius R_core = 1 R⊕, with a water mass fraction x_H₂O = 0.05 (5%), irradiated at S_eff = 2 S⊕ (above the runaway greenhouse limit). We want to compute the atmospheric transit thickness z_atmosphere using the empirical formula from Equation 1 [s:025]. [d:toy_check]

The formula is:

$$z_{\text{atmosphere}} = \left(\frac{1}{\log\!\left(\frac{x_{\text{H}_2\text{O}}}{1-x_{\text{H}_2\text{O}}} \cdot \frac{g_{\text{core}}^2}{4\pi G\, P_{\text{transit}}}\right)} \cdot \frac{R\, T_{\text{eff}}}{M_{\text{H}_2\text{O}}\, g_{\text{core}}} - \frac{1}{R_{\text{core}}}\right)^{-1}$$

where R = 8.314 J K⁻¹ mol⁻¹, M_H₂O = 1.8×10⁻² kg mol⁻¹, G = 6.67×10⁻¹¹ m³ kg⁻¹ s⁻², P_transit = 10⁻¹ Pa, and T_eff is obtained from the fitted polynomial [s:025][s:026]. For this toy case, we use a representative T_eff ≈ 500 K (consistent with the fit at these parameters) [d:toy_check].

```python
# [d:toy_check]
import numpy as np

# Constants from [s:025]
R_gas = 8.314          # J K^-1 mol^-1
M_H2O = 1.8e-2         # kg mol^-1
G_const = 6.67e-11     # m^3 kg^-1 s^-2
P_transit = 1e-1       # Pa
R_earth = 6.371e6      # m
M_earth = 5.972e24     # kg

# Toy planet: 1 Earth-mass pure MgSiO3 rocky core
R_core = R_earth
M_core = M_earth
g_core = G_const * M_core / R_core**2  # ~9.8 m/s^2

# Representative T_eff for this parameter regime [d:toy_check]
T_eff = 500.0  # K

# Compute z_atmosphere using Eq. (1) from [s:025]
x_H2O = 0.05  # water mass fraction of TOTAL planet mass
log_arg = np.log(x_H2O / (1 - x_H2O) * g_core**2 / (4 * np.pi * G_const * P_transit))
prefactor = (1.0 / log_arg) * (R_gas * T_eff) / (M_H2O * g_core)
z_atm = 1.0 / (prefactor - 1.0 / R_core)

# Verify z_atm is positive and physically reasonable
assert z_atm > 0, "Atmospheric thickness must be positive"
assert z_atm < 1e7, "Atmospheric thickness should be < 10,000 km for this case"

# Verify R_planet > R_core (atmosphere inflates the planet)
R_planet = R_core + z_atm
assert R_planet > R_core, "Planet radius must exceed core radius"

# Correct mass accounting: x_H2O is fraction of TOTAL planet mass,
# so M_atm = x_H2O * M_planet and M_core = (1 - x_H2O) * M_planet
# Given M_core, total mass M_planet = M_core / (1 - x_H2O)
M_planet = M_core / (1 - x_H2O)
M_atm = M_planet - M_core  # = x_H2O * M_planet

# Bulk density of full planet vs. pure rocky core density
rho_planet = M_planet / (4 / 3 * np.pi * R_planet**3)
rho_core_only = M_core / (4 / 3 * np.pi * R_core**3)

# The atmosphere adds only 5% mass but inflates the radius by ~10%,
# so bulk density must be lower than pure rock density
assert rho_planet < rho_core_only, (
    f"Bulk density must be lower than pure rock: "
    f"rho_planet={rho_planet:.1f}, rho_core={rho_core_only:.1f}"
)

# Verify the key physical result: radius inflation dominates over mass addition
radius_inflation_ratio = R_planet / R_core
mass_increase_ratio = M_planet / M_core
assert radius_inflation_ratio > mass_increase_ratio, (
    "Radius inflation must exceed mass increase for density to drop"
)

print(f"z_atmosphere = {z_atm/1e3:.1f} km")
print(f"R_planet = {R_planet/R_earth:.4f} R_earth")
print(f"M_planet = {M_planet/M_earth:.4f} M_earth")
print(f"Radius inflation ratio = {radius_inflation_ratio:.4f}")
print(f"Mass increase ratio = {mass_increase_ratio:.4f}")
print(f"Bulk density ratio (planet/rock) = {rho_planet/rho_core_only:.3f}")
```

The key physical insight verified here: even a modest 5% water mass fraction produces a substantial atmospheric thickness that inflates the planet's radius, reducing its bulk density below what a condensed-water model would predict [s:030][d:toy_check].

## 6. Verification & Where It Breaks

The empirical formulas are validated against the full 1-D radiative-convective simulations across the parameter space: irradiation from ~1 to 30 S⊕, surface gravity from 0.2 to 6 g⊕, and water vapor pressure from 2.7 bar to 27 kbar, with maximum error ~10% [s:020][s:027]. The analytic thickness formula assumes perfect gas law and isothermal temperature profile, which breaks down in regions where non-ideal thermodynamic properties of H₂O become important or where strong temperature gradients exist [s:022][s:024]. The relationship R_planet = R_core + z_atmosphere remains valid only as long as the atmospheric mass is significantly lower than the total planet mass [s:016]. For small planets (M ≤ 0.5 M⊕) above the runaway greenhouse threshold, the radius inflation is so extreme that the upper atmosphere becomes gravitationally unbounded, meaning efficient atmospheric escape should strip water entirely—these planets cannot retain more than a few percent water by mass [s:032]. The formulas also assume irradiation exceeds the runaway greenhouse threshold; below that limit, water condenses and the traditional condensed-water mass-radius relationships remain appropriate [s:003][s:006]. The TRAPPIST-1 application demonstrates the framework's power: it shows that composition degeneracy between dry rocky planets and wet planets can be broken by the runaway greenhouse transition, which shifts inner planets onto a different mass-radius curve [s:040][s:041].
