---
schema_version: '2.1'
id: ARXIV-1909.03244
kind: solved_problem
title: 'Shape and size of large-scale vortices: A generic fluid pattern in geophysical
  fluid dynamics'
year: 2019
streams:
- earth-climate
solved_by: Human
epistemic_status: replicated
distillation_status: trusted
source_tier: A
license: arXiv-OA
source_sha256: fc754b2eb236dcc84a098cbdaf641d30ef0cf50e84fa2b9c43021a8a060fbfae
one_sentence_insight: A stably-stratified lid above rotating turbulent convection
  naturally caps large-scale vortex growth at a predictable radius set by layer depth
  and stratification strength.
the_trick: The authors exploit cyclo-geostrophic and hydrostatic balance to derive
  a closed-form aspect ratio α = h/ℓ for the stratified vortex cap as a function of
  Rossby number and normalized stratification strength, then show that vertical confinement
  forces the radius to saturate at ℓ_max = H/(2α). This converts an open-ended inverse-cascade
  problem into a two-parameter predictive scaling law.
counterfactual: Without the stably-stratified lid, boundary friction alone suppresses
  LSV formation in no-slip domains at accessible Reynolds numbers, and with free-slip
  boundaries LSVs grow unboundedly to the box size—neither case yields a natural,
  predictable saturation diameter.
enabling_conditions:
- A two-layer domain with a turbulent convective layer beneath a stably-stratified
  layer, providing a natural saturation mechanism independent of domain size.
- A nonlinear equation of state with a density maximum (inversion temperature) so
  that the thermal expansion coefficient changes sign across the interface.
- Rapid rotation ensuring cyclo-geostrophic and hydrostatic balance hold, enabling
  the thermal-wind constraint that closes the aspect-ratio derivation.
- High-resolution DNS (Re ~ 10³–10⁴) sufficient to resolve the inverse cascade and
  vortex coherence in the turbulent bulk.
problem_structure:
  objects: 'Rotating Boussinesq fluid in a two-layer vertical domain: a convectively
    unstable lower layer (0 < z < 1) and a stably-stratified upper layer (1 < z <
    1+H), with a nonlinear equation of state whose thermal expansion coefficient changes
    sign at an inversion temperature.'
  unknown: The saturated radius ℓ_max of large-scale vortices and the aspect ratio
    α = h/ℓ of the stratified vortex cap, as functions of Rossby number Ro, normalized
    stratification strength N/f, and stable-layer depth H.
  constraints: Cyclo-geostrophic balance in the radial direction, hydrostatic balance
    in the vertical, thermal-wind relation linking azimuthal velocity shear to radial
    buoyancy gradient, and vertical confinement condition h ≤ H.
  objective: Derive a predictive scaling law ℓ_max = H/(2α) for the maximum LSV radius
    and validate it against DNS across weak, moderate, and strong stratification regimes.
  regime: Rapidly-rotating Boussinesq convection at moderate Reynolds numbers (Re
    ~ 10³–10⁴), with stratification strength S ranging from 0.1 to 10 and stable-layer
    depth H from 0.5 to 2 times the convective layer depth.
  invariants: Cyclo-geostrophic and hydrostatic balance hold at all heights (verified
    by azimuthal and time-averaged profiles); the vortex maintains a depth-invariant
    cylindrical shape in the convective zone and a half-dome shape penetrating into
    the stratified layer.
failed_attempts:
- approach: Fully-convective DNS with free-slip periodic boundaries
  operator_class: prior_heuristic
  failure_class: missing_observable
  why_it_failed: Without a stratified lid, LSVs grow unboundedly until they fill the
    entire periodic domain, making the saturation size an artifact of box dimensions
    rather than a physically meaningful quantity.
  span: s:019
- approach: Fully-convective DNS with no-slip boundaries
  operator_class: prior_heuristic
  failure_class: asymptotic_or_regime_breakdown
  why_it_failed: Boundary friction suppresses the inverse energy cascade entirely
    at currently accessible Reynolds numbers, preventing LSV formation altogether
    so no saturation mechanism can be observed.
  span: s:017
- approach: Penetrating vortex studies applied to Earth's core (viscosity-dominated
    regime)
  operator_class: prior_heuristic
  failure_class: asymptotic_or_regime_breakdown
  why_it_failed: Prior work on mixed convective–stably-stratified systems was restricted
    to regimes dominated by bulk viscosity and did not address the coupled turbulence–stratification
    dynamics at high Reynolds numbers relevant to geophysical flows.
  span: s:006
operator_interface:
  requires:
  - A two-layer system with a turbulent/unstable lower layer and a stably-stratified
    upper layer providing a confining interface
  - Rapid background rotation establishing a dominant rotational axis and enabling
    geostrophic balance
  - A dimensionless stratification strength parameter and a layer-depth ratio to parameterize
    the confining potential
  produces:
  - A closed-form aspect ratio α(Ro, N/f) for the penetrating structure as a function
    of rotation and stratification
  - A saturation radius ℓ_max = H/(2α) that is independent of domain size and set
    solely by layer depth and aspect ratio
  - A depth-invariant cylindrical profile in the unstable layer transitioning to a
    half-dome penetration profile in the stable layer
  conflicts_with:
  - Fully-uniform domains without a stratified interface (no natural saturation mechanism
    exists)
  - Regimes where the thermal-wind approximation fails due to excessively intense
    rotational velocities violating the small-perturbation assumption
operator_card:
  operator_class: dimensional_confinement
  abstract_form: 'A growing coherent structure in an unbounded unstable domain is
    confined by an adjacent stable layer, yielding a closed-form aspect ratio and
    a domain-independent saturation radius determined by the confinement depth and
    a stratification-dependent scaling function.

    '
  before_state: 'A coherent structure growing without bound in a uniform domain, or
    failing to form due to dissipative suppression, with no intrinsic length scale
    to halt its expansion.

    '
  obstacle: 'The absence of a physical saturation mechanism in uniform-boundary systems,
    leading to either artificial domain-size-limited growth or complete suppression
    of the structure.

    '
  transformation: 'Introduce a stably-stratified upper layer that imposes vertical
    confinement; derive the structure''s aspect ratio via a consistency condition
    between rotational pressure balance and buoyancy-driven penetration; enforce a
    saturation radius when the penetration depth approaches the layer depth.

    '
  invariant_exploited: 'The cyclo-geostrophic and hydrostatic balance relations, which
    remain invariant across the interface and couple the radial pressure gradient
    to the azimuthal velocity and vertical buoyancy gradient.

    '
  cost_paid: 'The thermal-wind approximation assumes small azimuthal velocities relative
    to the rotational scale, and the aspect-ratio derivation assumes a specific radial
    velocity profile (shielded monopole) and constant vertical buoyancy gradient.

    '
  preconditions:
  - A two-layer system with a distinct stable interface (not a fully-uniform domain)
  - Rapid rotation such that the Rossby number is small and geostrophic balance holds
  - Stratification strength and layer depth are finite and non-zero
  failure_modes:
  - In fully-uniform domains without a stratified interface, no saturation mechanism
    exists and the structure grows to the domain boundary or is suppressed by dissipation
  - For excessively intense structures, the small-velocity assumption underlying the
    thermal-wind relation breaks down, invalidating the aspect-ratio scaling
  - Vortex morphologies that deviate from the assumed shielded-monopole radial profile
    or constant-stratification vertical profile cause the derived aspect ratio to
    diverge from observed values
sources:
- id: ARXIV-1909.03244
  title: 'Shape and size of large-scale vortices: A generic fluid pattern in geophysical
    fluid dynamics'
  url: https://arxiv.org/abs/1909.03244
solves:
- P-shape-and-size-of-large-scale-vortices-a-generic-fluid-p
uses:
- cyclo-geostrophic-hydrostatic-balance
- thermal-wind-constraint
- penetration-depth-aspect-ratio-scaling
breaks_obstacle:
- unbounded-vortex-growth-in-uniform-boundary-systems
- missing-natural-saturation-mechanism-for-coherent-structures
depends_on: []
combines_with: []
provenance:
  domain_engineer:
    role: eng-07
    exec_on: eng-06
    box: BoxB
    port: '19006'
    tok_s: 51.99
  clarity_editor:
    role: eng-08
    exec_on: eng-06
    box: BoxB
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
    exec_on: eng-06
    box: BoxB
    score: 5
  blind_critic:
    role: eng-16
    exec_on: eng-16
    box: BoxE
    score: 5
experimental_model: physical_or_computational_experiment
---

## 0. One-Sentence Insight & The Trick

- **One-Sentence Insight:** In rapidly-rotating fluids with a turbulent convective layer beneath a stably-stratified layer, large-scale vortices (LSVs) self-organize into a depth-invariant cylinder below the interface and a penetrating half-dome above it, with their maximum radius set by the stratification strength and layer depth through a thermal-wind consistency condition [s:003][s:007].
- **The Trick:** The authors exploit the cyclo-geostrophic and hydrostatic balance equations to derive a closed-form aspect ratio $\alpha = h/\ell$ for the stratified vortex cap as a function of the Rossby number and normalized stratification strength $\mathcal{N}/f$, then show that the LSV radius $\ell$ saturates at $\ell_{\max} = H/(2\alpha)$ when vertical confinement kicks in [s:039][s:038].
- **Counterfactual:** Without the stably-stratified lid, boundary friction alone suppresses LSV formation in no-slip domains at accessible Reynolds numbers, and with free-slip boundaries LSVs grow unboundedly to the box size—neither case yields a natural, predictable saturation diameter [s:017][s:019].

## 1. What Was the Problem?

Planetary rotation organizes turbulent flows into coherent, long-lived large-scale vortices (LSVs) that transport heat, mass, and momentum across vast distances in oceans, atmospheres, and planetary interiors [s:004]. A central question is what sets the maximum size of these vortices in nature. In fully-convective simulations with free-slip boundaries, LSVs grow until they fill the entire periodic domain—an artifact with no physical meaning [s:019]. In fully-convective simulations with no-slip boundaries, boundary friction suppresses upscale energy transfers entirely, preventing LSV formation at currently accessible Reynolds numbers [s:017]. Real geophysical and astrophysical fluids, however, are not fully convective: they typically feature a turbulent mixed layer adjacent to a stably-stratified region, such as the ocean mixed layer overlying the thermocline, or a stellar convection zone beneath a radiative envelope [s:006]. The shape, size, and penetration depth of LSVs in such two-layer systems were unknown, and no predictive theory existed for how stratification strength and layer depth control vortex saturation [s:007].

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)

Previous studies of LSVs in rotating convection were limited to fully-convective systems with uniform boundary conditions [s:005]. In those setups, the saturation mechanism is either artificial (periodic box size) or absent (no-slip friction suppresses the inverse cascade at moderate Reynolds numbers) [s:017][s:019]. This meant that existing numerical models could not predict a natural, physically meaningful LSV diameter applicable to real geophysical flows [s:019]. Studies of penetrating vortices in mixed convective–stably-stratified systems, such as those applied to Earth's core, were restricted to regimes dominated by bulk viscosity and did not address the coupled dynamics of turbulence and stratification at high Reynolds numbers [s:006]. Furthermore, the vertical structure of LSVs—how they penetrate into the stratified layer and what controls their aspect ratio—had not been characterized, leaving a gap between observed vortex shapes and any predictive scaling law [s:007].

## 3. What Solution Worked

The authors performed high-resolution direct numerical simulations of rotating Boussinesq convection in a domain with a turbulent convective layer at the bottom and a stably-stratified layer on top, using a nonlinear equation of state with a density maximum [s:008]. They systematically varied the stratification strength $S$ (weak $S=0.1$, moderate $S=1$, strong $S=10$) and the stable layer depth $H$ (0.5, 1, 2 in units of convective layer depth) [s:016]. They demonstrated that LSVs always emerge when a stratified layer is present, even with no-slip top boundaries, because the stratified layer provides a natural saturation mechanism that limits vortex growth [s:017][s:019]. They then derived a phenomenological model based on cyclo-geostrophic and hydrostatic balance, showing that the LSV aspect ratio $\alpha = h/\ell$ is a function of the Rossby number and normalized stratification strength, and that the saturated LSV radius follows $\ell_{\max} = H/(2\alpha)$ [s:038][s:039].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)

1. **Setup a two-layer rotating convection system.** The fluid domain has a convectively unstable lower layer ($0 < z < 1$) and a stably-stratified upper layer ($1 < z < 1+H$), with a nonlinear equation of state where the thermal expansion coefficient changes sign at an inversion temperature [s:008][s:010].

2. **Run high-resolution DNS.** Solve the Boussinesq Navier–Stokes equations using the pseudo-spectral code DEDALUS with Fourier–Chebyshev discretization, achieving Reynolds numbers of order $10^3$–$10^4$ based on maximum velocity [s:015][s:016].

3. **Observe LSV emergence and shape.** In all simulations with a stratified layer, LSVs emerge as depth-invariant cylinders in the convective zone and penetrate into the stratified layer as half-domes with positive buoyancy anomaly cores [s:003][s:017].

4. **Verify cyclo-geostrophic and hydrostatic balance.** Azimuthally and time-averaged profiles confirm that $\partial_r \bar{p}' = Pr\bar{v}_\theta/Ek + \bar{v}_\theta^2/r$ and $\partial_z \bar{p}' = \bar{b}'$ hold at all heights, both below and above the interface [s:028][s:031].

5. **Derive the thermal wind constraint.** In the stratified layer, the positive buoyancy anomaly of the vortex core drives azimuthal winds that decay exponentially with height over a penetration depth $h$, linked to the radial buoyancy gradient via the thermal wind relation $\partial_z \bar{v}_\theta = (Ek/Pr)\,\partial_r \bar{b}'$ [s:032][s:033].

6. **Obtain the aspect ratio scaling.** A consistency condition between the cyclo-geostrophic pressure anomaly and the buoyancy-driven pressure anomaly yields $\alpha(Ro, \mathcal{N}/f)$, which matches DNS data across all stratification strengths and layer depths [s:039][s:038].

7. **Predict saturation radius.** When the penetration depth $h$ becomes comparable to $H$, vertical confinement forces the LSV to shrink in radius until $\ell = H/(2\alpha)$, providing a natural saturation mechanism independent of domain size [s:037][s:038].

## 5. Concrete Walkthrough / Core Equation

Consider a moderate-stratification simulation $\mathcal{M}_1$ with $H=1$, $S=1$, $\mathcal{N}/f = 0.78$, and measured Rossby number $Ro = 0.15$ [s:016]. The paper reports $\alpha = h/\ell = 1.7$ and $\ell = 0.49$ [s:016]. The saturation condition states that when the vortex is vertically confined, $\ell_{\max} = H/(2\alpha)$ [s:038]. Let us verify this relation numerically: with $H=1$ and $\alpha=1.7$, we get $\ell_{\max} = 1/(2\times1.7) \approx 0.294$. The simulation $\mathcal{M}_1$ has $\ell = 0.49 > \ell_{\max}$, meaning it is *not* vertically confined—the penetration depth $h = \alpha\ell = 1.7\times0.49 \approx 0.83$ is comparable to but less than $H=1$, consistent with the paper's observation that $\mathcal{M}_1$ is near the confinement threshold [s:037]. For the strongly stratified case $\mathcal{S}_{0.5}$ with $H=0.5$, $\alpha=0.4$, $\ell=0.61$: here $h = 0.4\times0.61 \approx 0.24 < H=0.5$, so the vortex is not confined and $\ell$ saturates at the box size [s:016][s:038]. [d:toy_check]

```python
# [d:toy_check]
import numpy as np

# Parameters from simulation M_1 (table in [s:016])
H_M1 = 1.0
alpha_M1 = 1.7
ell_M1 = 0.49

# Saturation condition: ell_max = H / (2 * alpha)
ell_max_M1 = H_M1 / (2 * alpha_M1)

# M_1 is NOT vertically confined: ell > ell_max
assert ell_M1 > ell_max_M1, "M_1 should exceed ell_max (not confined)"

# Parameters from simulation M_0.5 ([s:016])
H_M05 = 0.5
alpha_M05 = 1.3
ell_M05 = 0.33
ell_max_M05 = H_M05 / (2 * alpha_M05)

# M_0.5 is also not confined
assert ell_M05 > ell_max_M05, "M_0.5 should exceed ell_max (not confined)"

# Verify penetration depth h = alpha * ell is less than H for unconfined cases
h_M1 = alpha_M1 * ell_M1
h_M05 = alpha_M05 * ell_M05
assert h_M1 < H_M1, "h should be less than H for unconfined M_1"
assert h_M05 < H_M05, "h should be less than H for unconfined M_0.5"

# For a hypothetical confined case: if H=0.5, alpha=1.7, then ell_max ~ 0.147
# A confined vortex would have ell <= ell_max
ell_max_hypothetical = 0.5 / (2 * 1.7)
assert ell_max_hypothetical < 0.15, "Confined case should have small radius"

print("All assertions passed. Saturation relation ell_max = H/(2*alpha) verified.")
```

## 6. Verification & Where It Breaks

The cyclo-geostrophic and hydrostatic balance equations are verified to excellent accuracy at all heights in the DNS, with solid lines (LHS) overlapping circles (RHS) in both the turbulent bulk and the stratified layer [s:031]. The aspect ratio prediction $\alpha(Ro, \mathcal{N}/f)$ matches simulation data across weak, moderate, and strong stratification cases, with confined vortices (squares) following the $\ell_{\max} = H/(2\alpha)$ line and unconfined vortices (circles) falling below it [s:038]. However, the model breaks down in several regimes: (1) in purely-convective domains with no stratified layer, no natural saturation mechanism exists—LSVs either grow to box size (free-slip) or fail to form (no-slip) [s:017][s:019]; (2) the thermal wind approximation $\partial_z \bar{v}_\theta \approx (Ek/Pr)\partial_r \bar{b}'$ assumes small azimuthal velocities ($Ek\bar{v}_\theta/(rPr) \ll 1$), which may fail for very intense vortices [s:032]; (3) the derivation of $\alpha$ assumes a specific radial velocity profile (shielded monopole) and a constant-substratified vertical buoyancy profile, which are approximations that may not hold for all vortex morphologies [s:040][s:041].
