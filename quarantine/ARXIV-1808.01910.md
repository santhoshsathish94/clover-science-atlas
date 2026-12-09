---
schema_version: '2.1'
id: ARXIV-1808.01910
kind: solved_problem
title: Discrete-element model for the interaction between ocean waves and sea ice
year: 2018
streams:
- earth-climate
solved_by: Human
epistemic_status: replicated
distillation_status: staged
source_tier: A
license: arXiv-OA
source_sha256: 1de7a3f5a89a68ad32ac88c0f5c8ee3d418c4bc3b7af9f3d3f44095af50ce2d6
one_sentence_insight: Replacing continuous sea ice with bonded discrete particles lets wave-driven fracture
  emerge naturally as sequential bond-breaking, with fragment size shrinking as wave amplitude grows.
the_trick: Represent the ice floe as densely packed circular particles bonded at contact points, where
  each bond sustains force and moment and breaks when stress exceeds a calibrated threshold. This eliminates
  the need for any explicit crack-tracking algorithm—macroscopic fractures and fragment size distributions
  emerge purely from the sequential removal of overloaded bonds.
counterfactual: Without the particle-bond framework, modeling wave-driven ice fracture would require continuum
  damage mechanics with ad-hoc crack criteria that cannot naturally reproduce the spatial distribution
  of micro-fractures or the emergent fragment size distributions.
enabling_conditions:
- DEM particle stiffness calibrated to macroscopic Young's modulus via K_n = ED and K_s = 0.4ED
- Bond strength thresholds calibrated to reproduce experimentally measured tensile (2.7 MPa) and compressive
  (9.7 MPa) ice strengths
- Transmitted wave properties (amplitude, wavenumber) derived from Fox and Squire linear thin-elastic-plate
  reflection-transmission theory
- Vertical velocity field prescribed to all particles to simulate wave forcing without explicit fluid-ice
  coupling
problem_structure:
  objects: A 2D assembly of ~10,000 circular bonded particles (diameter D = 0.1 m) filling an ice floe
    of thickness h = 1 m, each bond carrying normal force, shear force, and bending/twisting moments between
    neighboring particles.
  unknown: The fraction of broken bonds α as a function of wave amplitude and period, and the resulting
    fragment size distribution l as a function of forcing parameters.
  constraints: Bonds break only when normal stress σ_b exceeds σ_bMAX or shear stress τ_b exceeds τ_bMAX;
    particle stiffness is fixed by K_n = ED; the prescribed velocity field derives from linear thin-plate
    wave theory (no nonlinear fluid coupling).
  objective: Determine how wave amplitude and period control the fracture network topology and fragment
    size distribution in the Marginal Ice Zone.
  regime: Thin elastic plate regime (ice thickness h = 1 m, wavelength >> h) with small-to-moderate wave
    amplitudes (0.75–6.0 m) in the Marginal Ice Zone where flexural-gravity waves propagate through individual
    floes.
  invariants: Total particle count and packing density remain fixed; bond removal is irreversible (no
    healing); calibrated macroscopic strengths (σ_t, σ_c) are preserved across all simulations.
failed_attempts:
- approach: Continuum mechanics models treating sea ice as a continuous thin elastic plate using Bernoulli-Euler
    plate theory
  operator_class: prior_heuristic
  failure_class: expressiveness_bottleneck
  why_it_failed: Continuum approaches cannot naturally represent discrete fracture and fragmentation—crack
    nucleation, propagation, branching, and the resulting fragment size distribution—because they require
    ad-hoc damage criteria and explicit crack-tracking algorithms that are not intrinsic to the formulation.
  span: s:004
- approach: Discrete Element Method applied to other domains (ball mills, granular flows, rock mechanics)
    without sea-ice-specific calibration
  operator_class: prior_heuristic
  failure_class: non_identifiability_or_confounding
  why_it_failed: DEM had been used in other fields but had not been systematically parameterized for sea
    ice wave interaction; bridging macroscopic ice properties (Young's modulus, tensile/compressive strength)
    to micro-scale DEM parameters (particle stiffness, bond strength) was an unsolved calibration problem.
  span: s:014
- approach: Explicit fluid-ice coupling to generate traveling-wave deformation within a particle assembly
  operator_class: prior_heuristic
  failure_class: asymptotic_or_regime_breakdown
  why_it_failed: Generating a realistic traveling-wave deformation field within the particle assembly
    without explicitly modeling the fluid-ice interface was non-trivial, requiring a workaround via prescribed
    velocity fields from linear thin-plate theory.
  span: s:021
operator_interface:
  requires:
  - A continuous medium whose macroscopic elastic moduli and failure strengths are known or measurable
  - A threshold criterion (stress or energy) for discrete element removal
  - A driving deformation field (prescribed or coupled) that induces stress accumulation in the discrete
    assembly
  - Particle diameter small enough relative to system size to resolve expected fracture wavelengths
  produces:
  - Emergent fracture networks and fragment size distributions without explicit crack-tracking algorithms
  - A monotonic relationship between driving amplitude and damage fraction (broken-bond ratio)
  - Calibrated micro-parameters (bond stiffness, bond strength) that reproduce target macroscopic strengths
  conflicts_with:
  - Systems requiring exact continuum stress fields at sub-particle resolution
  - Regimes where nonlinear fluid-structure coupling dominates and a linear prescribed deformation field
    is invalid
  - Heterogeneous or anisotropic media where uniform bond properties cannot capture spatially varying
    material response
operator_card:
  operator_class: change_of_representation
  abstract_form: 'Replace a continuous deformable body with a densely packed assembly of discrete elements
    connected by breakable bonds, so that fracture and fragmentation emerge naturally as sequential bond
    removal when local stress exceeds calibrated thresholds, eliminating the need for explicit crack-tracking
    or ad-hoc damage criteria.

    '
  before_state: 'A continuous elastic medium characterized by macroscopic constitutive laws (Young''s
    modulus, tensile/compressive strength) subjected to a time-varying deformation field, where crack
    nucleation, propagation, branching, and fragment size distribution are unknown and would require explicit
    fracture-mechanics criteria to resolve.

    '
  obstacle: 'Continuum models cannot naturally produce discrete fracture topology—crack paths, branching
    networks, and fragment size distributions—without ad-hoc damage criteria and explicit crack-tracking
    algorithms, because the continuum description lacks intrinsic discreteness at the scale where material
    separation occurs.

    '
  transformation: 'Discretize the continuous domain into densely packed elements of characteristic size
    D, connect neighboring elements via mechanical bonds that transmit forces and moments, calibrate bond
    stiffness and bond strength thresholds from known macroscopic elastic moduli and failure strengths,
    then apply the external deformation field and remove bonds sequentially whenever local stress exceeds
    the calibrated threshold, allowing macroscopic fractures to emerge from the accumulation of microscopic
    bond failures.

    '
  invariant_exploited: 'The macroscopic elastic response of the bonded-particle assembly converges to
    the target continuum constitutive law in the limit D → 0, so that calibrated micro-parameters reproduce
    the correct macroscopic stiffness and strength; fracture emerges as a purely local threshold criterion
    without requiring a global crack-tip asymptotic analysis.

    '
  cost_paid: 'Computational cost scales as O(N) where N ~ (L/D)^d is the number of discrete elements (d
    = spatial dimension), making large-domain or high-resolution simulations expensive; the prescribed
    deformation field decouples the driving mechanism from the discrete assembly, neglecting two-way coupling;
    uniform bond strengths cannot represent spatially heterogeneous material defects.

    '
  preconditions:
  - Macroscopic elastic moduli and failure strengths of the continuous medium are known or measurable
    for calibration
  - A characteristic particle size D can be chosen that resolves the expected fracture process zone while
    keeping N tractable
  - The external driving field can be approximated as a prescribed kinematic boundary condition on the
    discrete assembly (one-way coupling suffices)
  - The material response is approximately homogeneous and isotropic at the scale of the particle assembly,
    or bond properties can be spatially varied to encode heterogeneity
  failure_modes:
  - When the particle size D is too large relative to the fracture process zone, spurious lattice artifacts
    dominate the crack path and fragment distribution
  - When nonlinear or turbulent coupling between the driving medium and the discrete body is significant,
    the prescribed deformation field becomes invalid and two-way coupling is required
  - When bond strengths are uniform but the real material has spatially correlated defects, the model
    overestimates strength uniformity and misses localization triggered by weak zones
  - At very high strain rates or large deformations, the discrete element kinematics (e.g., spherical
    particles with contact bonds) may not capture the correct large-deformation constitutive response
    of the original continuum
  dimension_preserving: false
  bijective: false
sources:
- id: ARXIV-1808.01910
  title: Discrete-element model for the interaction between ocean waves and sea ice
  url: https://arxiv.org/abs/1808.01910
solves:
- P-discrete-element-model-for-the-interaction-between-ocean
uses:
- bonded-particle-discretization
- threshold-based-sequential-bond-removal
- macro-to-micro-parameter-calibration
- prescribed-traveling-deformation-field
breaks_obstacle:
- explicit-crack-tracking-in-continuum-fracture
- emergent-fragmentation-from-continuous-medium
- micro-to-macro-parameter-bridging
depends_on: []
combines_with:
- ARXIV-2006.03037
provenance:
  domain_engineer:
    role: eng-07
    exec_on: eng-05
    box: BoxB
    port: '19005'
    tok_s: 59.96
  clarity_editor:
    role: eng-08
    exec_on: eng-00
    box: BoxA
  operator_normalizer:
    role: eng-10
    exec_on: eng-05
    box: BoxB
  intake_triage:
    role: eng-11
    exec_on: eng-18
    box: BoxE
---

## 0. One-Sentence Insight & The Trick
- **One-Sentence Insight:** Ocean wave energy transmitted through sea ice induces repeated bending that fractures the ice via sequential bond-breaking in a discrete-element model, and the fraction of broken bonds α increases with wave amplitude while the fragment size l decreases [s:002][s:028].
- **The Trick:** Replace the continuous elastic plate of sea ice with densely packed spherical particles bonded at contact points, so that fracture emerges naturally as the sequential removal of mechanical bonds whose stress exceeds a threshold—no explicit crack-tracking algorithm is needed [s:002][s:006][s:013].
- **Counterfactual:** Without the DEM particle-bond framework, modeling wave-driven ice fracture would require continuum damage mechanics with ad-hoc crack criteria, which cannot naturally produce the spatial distribution of micro-fractures and fragment size distributions that the DEM captures through simple bond removal [s:004][s:013].

## 1. What Was the Problem?
Ocean waves interacting with sea ice in the Marginal Ice Zone (MIZ) cause fracture and fragmentation of ice floes, but predicting how wave amplitude and period control the breakup pattern and resulting fragment size distribution was an open challenge [s:003]. The MIZ is the boundary zone between open ocean and ice-covered sea, consisting of many individual ice floes of various shapes and types, where ocean waves are the primary energy source responsible for ice breakup [s:003]. Understanding this process matters because the floe size distribution across the entire MIZ depends on how individual floes break up under wave forcing [s:003]. The mechanical behavior of ice is significantly affected by the nucleation and growth of micro-fractures, and realistic models must account for these details at both small and large scales [s:004]. Prior to this work, there was no particle-based method that could simultaneously capture the flexural deformation of an ice floe under a traveling wave and the emergent fracture network that leads to fragmentation [s:004][s:005].

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)
Continuum mechanics models treat sea ice as a continuous, thin, elastic plate and can compute reflection and transmission coefficients of waves at the ice edge using Bernoulli-Euler plate theory [s:020]. However, these continuum approaches cannot naturally represent the discrete fracture and fragmentation process—crack nucleation, propagation, branching, and the resulting fragment size distribution—because they require ad-hoc damage criteria and explicit crack-tracking [s:004]. The Discrete Element Method had been applied to ball mills, granular shear flows, crushable soil agglomerates, and rock mechanics, but had not been systematically parameterized for sea ice wave interaction [s:004]. The key bottleneck was bridging the gap between macroscopic ice mechanical properties (Young's modulus, tensile and compressive strength) and the micro-scale DEM parameters (particle stiffness, bond strength) in a way that reproduces experimentally measured ice strengths [s:014][s:015]. Additionally, generating a realistic traveling-wave deformation field within the particle assembly without explicitly modeling the fluid-ice interface was non-trivial [s:021].

## 3. What Solution Worked
The authors built a DEM model where sea ice is represented by densely packed circular particles of average diameter D = 0.1 m, bonded at contact points through mechanical bonds that sustain both tensile and compressive forces and bending/twisting moments [s:002][s:006][s:016]. DEM parameters were calibrated from macroscopic ice properties: grain stiffness K_n = ED and K_s = 0.4 ED, where E = 6 GPa is the Young's modulus of ice and D is the particle diameter [s:015][s:016]. The calibrated model reproduced tensile strength σ_t = 2.7 MPa and compressive strength σ_c = 9.7 MPa, well within the literature range of 0.7–3.1 MPa and 5–25 MPa respectively [s:014][s:017]. To simulate wave forcing without modeling the fluid, the authors prescribed a vertical velocity field v(x,t) = A₂ω sin(k₂x − ωt) to all DEM particles, where A₂ and k₂ are the transmitted wave amplitude and wavenumber derived from the incident wave via Fox and Squire's reflection-transmission theory [s:021][s:022][s:020]. Fracture emerges when bond stress exceeds thresholds σ_b > σ_bMAX or τ_b > τ_bMAX, at which point the bond is removed [s:012][s:013].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)
1. **Discretize ice into bonded particles.** The ice floe of thickness h = 1 m is filled with ~10,000 circular particles of diameter D = 0.1 m, each bonded to neighbors at contact points [s:015][s:023].
2. **Calibrate DEM parameters to ice mechanics.** Set K_n = ED and K_s = 0.4 ED with E = 6 GPa; uniaxial tensile and compressive simulations confirm σ_t = 2.7 MPa and σ_c = 9.7 MPa, matching literature ranges [s:014][s:015][s:016][s:017].
3. **Compute transmitted wave properties.** Use Fox and Squire's thin-elastic-plate model to obtain the transmitted wave amplitude A₂, wavenumber k₂, and period Ω from the incident wave amplitude A₁, wavenumber k₁, and period Ω [s:019][s:020][s:022].
4. **Prescribe the wave deformation field.** Apply vertical velocity v(x,t) = A₂ω sin(k₂x − ωt) to every particle, generating a traveling flexural-gravity wave inside the ice without explicit fluid coupling [s:021][s:022][s:024].
5. **Track bond stress and break bonds sequentially.** At each time step, compute normal stress σ_b and shear stress τ_b in every bond; remove bonds where σ_b > σ_bMAX or τ_b > τ_bMAX, naturally producing micro-fractures [s:012][s:013].
6. **Observe emergent fragmentation.** The fraction of broken bonds α increases monotonically with wave amplitude, reaching ~8% for the largest amplitudes (A₁ = 3.0 m and 6.0 m), while fragment size l decreases with increasing amplitude [s:026][s:028].
7. **Identify fatigue-like repeated bending.** The traveling wave subjects the ice to repeated tensile-compressive cycles, and macroscopic cracks form predominantly in the vertical direction due to tensile failure [s:027].

## 5. Concrete Walkthrough / Core Equation
Consider a tiny DEM ice sample with two adjacent particles A and B connected by a mechanical bond of cross-sectional area A = πR², where R = min(R_A, R_B) [s:010]. The bond breaks when the normal stress exceeds the threshold: σ_b > σ_bMAX [s:012][s:013]. The normal stress in the bond is computed from both the contact force F_gn and the bond force F_bn, divided by the bond area [s:012]. We construct a toy check: given a bond with radius R = 0.05 m (area A = πR²), a normal force F_n = 10 kN, and a tensile strength σ_bMAX = 2.7 MPa, we verify whether the bond breaks. [d:toy_check]

```python
# [d:toy_check]
import numpy as np

# Bond geometry
R = 0.05  # bond radius in meters
A = np.pi * R**2  # bond cross-sectional area

# Applied normal force
F_n = 10e3  # 10 kN

# Compute normal stress
sigma_b = F_n / A  # Pa

# Tensile strength threshold (calibrated from DEM uniaxial test)
sigma_bMAX = 2.7e6  # 2.7 MPa

# Check bond status
bond_breaks = sigma_b > sigma_bMAX

# Verify: sigma_b = 10000 / (pi * 0.05^2) ≈ 1.273 MPa < 2.7 MPa → bond survives
assert sigma_b < sigma_bMAX, "Bond should survive at 10 kN"
assert not bond_breaks, "Bond should not break at 10 kN"

# Now test with higher force: 25 kN
F_n_high = 25e3  # 25 kN
sigma_b_high = F_n_high / A
bond_breaks_high = sigma_b_high > sigma_bMAX

# Verify: sigma_b = 25000 / (pi * 0.05^2) ≈ 3.183 MPa > 2.7 MPa → bond breaks
assert sigma_b_high > sigma_bMAX, "Bond should break at 25 kN"
assert bond_breaks_high, "Bond should break at 25 kN"

print(f"sigma_b at 10 kN = {sigma_b/1e6:.3f} MPa (survives)")
print(f"sigma_b at 25 kN = {sigma_b_high/1e6:.3f} MPa (breaks)")
```

The threshold force for bond failure is F_crit = σ_bMAX × A = 2.7 × 10⁶ × π × 0.05² ≈ 21.2 kN [d:toy_check]. Forces below this keep the bond intact; forces above it trigger sequential bond removal, which is the mechanism by which macroscopic fractures emerge from the DEM assembly [s:012][s:013].

## 6. Verification & Where It Breaks
The DEM-calibrated tensile strength σ_t = 2.7 MPa and compressive strength σ_c = 9.7 MPa fall within the experimentally measured ranges of 0.7–3.1 MPa and 5–25 MPa for temperatures −10 °C to −20 °C [s:014][s:017]. The broken-bond fraction α increases monotonically with wave amplitude and reaches an asymptotic value by τ = 2 (one full wave period), with α_max increasing almost linearly with amplitude after an initial incubation stage [s:026]. Waves with small amplitudes (1.125 m for Case 1-6, 0.75 m for Case 1-7) cause negligible damage, while larger amplitudes (3.0 m for Case 1-1, 6.0 m for Case 2-1) drive α to nearly 8% [s:026]. An increase in amplitude from 1.5 m to 3.0 m leads to a 75% decrease in fragment size l [s:028]. However, the model treats sea ice as a homogeneous, isotropic material, whereas real sea ice is heterogeneous and anisotropic depending on formation processes (granular vs. columnar) [s:018]. The model also does not explicitly couple the ocean fluid to the ice, instead prescribing a velocity field derived from linear thin-plate theory, which limits applicability to scenarios where nonlinear fluid-ice interaction is negligible [s:021]. Bond strengths are uniform across all bonds, whereas natural ice contains random defects that would produce spatially varying thresholds [s:013].
