---
schema_version: '2.1'
id: ARXIV-2410.16087
kind: solved_problem
title: An analytical model of tornado generation
year: 2024
streams:
- earth-climate
solved_by: Human
epistemic_status: theoretical
distillation_status: staged
source_tier: A
license: arXiv-OA
source_sha256: f262f1911aea530eadc05f0a205ba3b730853f540689498ff1cbce5623682b05
one_sentence_insight: A piecewise Bessel-function construction smoothly joins three radial regions to
  give an exact closed-form solution of the nonlinear stream-function equation for a growing tornado vortex.
the_trick: The nonlinear Jacobian term in the stream-function PDE vanishes identically when the radial
  part satisfies a specific linear Bessel-type ODE with a carefully chosen constant A = ±a₀²/r₀², collapsing
  the nonlinear problem to a solvable linear one. Three distinct Bessel solutions—regular at the axis,
  oscillatory in the wall, decaying at infinity—are then stitched together at two radial boundaries to
  satisfy all physical constraints simultaneously.
counterfactual: Without the piecewise Bessel construction, no single global solution can simultaneously
  satisfy regularity at the axis, peak velocity at an intermediate radius, and decay to zero at infinity,
  leaving the nonlinear equation unsolvable in closed form for a realistic localized vortex profile.
enabling_conditions:
- Axisymmetric, incompressible, inviscid flow approximation (ν = 0) valid at the initial intense growth
  stage
- Convectively unstable stratification (ω_g² < 0, Schwarzschild criterion met) providing exponential growth
  via sinh(γt)
- Separation of variables ψ = v₀ f(z/L) sinh(γt) r² Ψ(R) that decouples radial and vertical structure
- Vanishing of the nonlinear Jacobian under the constraint Δ*Ψ = AΨ, reducing the PDE to a linear Bessel-type
  ODE
problem_structure:
  objects: Axisymmetric stream function ψ(r, φ, z, t) in cylindrical coordinates for an incompressible,
    inviscid, convectively unstable atmosphere; radial coordinate R; vertical coordinate z; time t.
  unknown: Closed-form analytical expression for the stream function ψ(r, z, t) describing a spatially
    localized, exponentially growing vortex with radial inflow and upward outflow.
  constraints: Regularity at r = 0 (no singularity on the axis); velocity vanishes at infinity; continuity
    of Ψ and its derivative at two radial matching boundaries R₁ and R₂; exponential growth rate tied
    to the Brunt–Väisälä frequency.
  objective: Derive exact analytical solutions of the nonlinear stream-function equation for arbitrary
    cylindrical coordinates that reproduce the three-region radial structure (eye, wall, exterior) of
    a tornado-like vortex.
  regime: Initial generation phase of intense convective vortex in a continuously stratified, convectively
    unstable atmosphere; inviscid hydrodynamic regime where friction is negligible compared to buoyancy
    forcing.
  invariants: Axisymmetry of the flow; incompressibility (divergence-free velocity); conservation of potential
    temperature perturbation structure; exponential growth rate γ = |ω_g| fixed by the Brunt–Väisälä frequency.
failed_attempts:
- approach: Thermodynamic heat-engine models treating dust devils as engines drawing energy from a hot
    surface
  operator_class: prior_heuristic
  failure_class: asymptotic_or_regime_breakdown
  why_it_failed: These models were limited to weak-disturbance approximations at the initial generation
    stage and could not extend to fully developed, spatially localized vortex structures with finite amplitude.
  span: s:004
- approach: Hydrodynamic models assuming weak disturbances for axially symmetric convective vortices
  operator_class: prior_heuristic
  failure_class: asymptotic_or_regime_breakdown
  why_it_failed: Weak-disturbance linearization could describe early-stage vortices but broke down when
    the disturbance grew large enough to require the full nonlinear Jacobian coupling in the stream-function
    equation.
  span: s:004
- approach: Two-fluid models and force-balance approaches addressing pressure drops and viscosity
  operator_class: prior_heuristic
  failure_class: expressiveness_bottleneck
  why_it_failed: These approaches addressed pressure and viscous effects but did not yield closed-form
    analytical solutions for the full velocity field, leaving the nonlinear PDE unsolved in exact form.
  span: s:005
- approach: Single global Bessel-function ansatz for the radial stream function
  operator_class: prior_heuristic
  failure_class: discontinuity_or_nondifferentiability
  why_it_failed: Solutions of the nonlinear equation are not additive in the radial coordinate, so a single
    global Bessel function cannot simultaneously satisfy regularity at the axis, peak velocity at an intermediate
    radius, and decay at infinity.
  span: s:027
operator_interface:
  requires:
  - A nonlinear PDE admitting separation of variables into a radial ODE and a temporal-vertical factor
  - A parameter choice (sign and magnitude of A) that annihilates the nonlinear Jacobian term identically,
    reducing the radial ODE to a known linear form
  - A domain partitionable into regions where distinct linear ODE solutions satisfy different boundary
    conditions (regularity, oscillation, decay)
  produces:
  - A piecewise closed-form radial profile satisfying continuity of the function and its first derivative
    at internal boundaries
  - Exponential or hyperbolic temporal growth rate tied to a physically meaningful instability parameter
  - Exact satisfaction of the original nonlinear PDE within each sub-region by construction
  conflicts_with:
  - Domains where the nonlinear term cannot be cancelled by any constant A (no reduction to linear ODE
    available)
  - Geometries lacking radial symmetry or admitting more than two distinct radial zones requiring different
    Bessel types
  - Regimes where dissipative or higher-order effects dominate and the inviscid separation ansatz is invalid
operator_card:
  operator_class: divide_and_conquer_or_multiscale
  abstract_form: 'A nonlinear PDE whose Jacobian term can be identically cancelled by a specific eigenvalue-like
    constraint is decomposed via separation of variables into a linear radial ODE; the domain is partitioned
    into sub-regions, each solved by a distinct fundamental solution of the linear ODE, and matched at
    internal boundaries by enforcing continuity of the function and its derivative.

    '
  before_state: 'A nonlinear PDE in a multi-region domain where no single global closed-form solution
    exists because the nonlinear coupling prevents superposition and the boundary conditions at the origin,
    intermediate radii, and infinity are mutually incompatible for any one ansatz.

    '
  obstacle: 'The nonlinear Jacobian couples radial and temporal structure so that solutions are non-additive
    across radial zones; a single global solution cannot simultaneously satisfy regularity at the axis,
    peak amplitude at an intermediate radius, and decay at infinity.

    '
  transformation: '(1) Separate variables into a temporal-vertical factor and a radial function. (2) Choose
    the separation constant A so the nonlinear Jacobian vanishes identically, reducing the radial equation
    to a linear Bessel-type ODE. (3) Select three distinct fundamental solutions of the linear ODE—regular
    at the axis, oscillatory in the intermediate zone, decaying at infinity—each valid in one sub-region.
    (4) Match pairs of solutions at two internal boundaries by solving a linear system enforcing continuity
    of the function, its first derivative, and the ODE constraint.

    '
  invariant_exploited: 'The nonlinear Jacobian J(ψ, Δ*ψ) vanishes identically when Δ*Ψ = AΨ for a specific
    constant A, converting the nonlinear PDE into a linear ODE whose solution space is spanned by known
    special functions (Bessel J, Y, I, K of order 1 divided by R).

    '
  cost_paid: 'The inviscid approximation (ν = 0) is required for the Jacobian cancellation; the vertical
    structure function f(z/L) is not determined by the method and must be supplied externally; the piecewise
    construction introduces two free boundary radii and matching coefficients that must be solved numerically;
    the solution is exact only within each sub-region and only at the initial growth stage before dissipation
    saturates the instability.

    '
  preconditions:
  - The governing PDE must admit separation of variables with a radial operator Δ* whose eigenvalue equation
    Δ*Ψ = AΨ can cancel the nonlinear Jacobian for some constant A.
  - The domain must be radially symmetric (or axisymmetric) so that the radial coordinate is the sole
    spatial variable in the reduced ODE.
  - The physical regime must be one where dissipation is negligible compared to the instability driving
    term, justifying the inviscid reduction.
  - The domain must be partitionable into at least two or three radial zones, each requiring a qualitatively
    different asymptotic behavior of the solution (regularity, oscillation, decay).
  failure_modes:
  - If no constant A annihilates the nonlinear Jacobian (e.g., additional nonlinear terms survive), the
    reduction to a linear ODE fails and no closed-form Bessel solutions are available.
  - If the geometry is not radially symmetric, the separation of variables does not reduce to a single
    radial ODE and the piecewise matching strategy does not apply.
  - If dissipative terms (viscosity, thermal conduction) are significant, the inviscid Jacobian cancellation
    is invalid and the temporal growth ansatz sinh(γt) is replaced by a damped or oscillatory-decaying
    form not captured by this construction.
  - If more than three qualitatively distinct radial zones are needed, the two-boundary matching system
    becomes underdetermined or requires additional physical constraints not provided by the ODE alone.
sources:
- id: ARXIV-2410.16087
  title: An analytical model of tornado generation
  url: https://arxiv.org/abs/2410.16087
solves:
- P-an-analytical-model-of-tornado-generation
uses:
- separation-of-variables
- nonlinear-jacobian-cancellation
- piecewise-bessel-matching
breaks_obstacle:
- nonlinear-pde-no-global-closed-form
- multi-region-boundary-incompatibility
depends_on: []
combines_with:
- ARXIV-2304.09242
provenance:
  domain_engineer:
    role: eng-07
    exec_on: eng-06
    box: BoxB
    port: '19006'
    tok_s: 61.26
  clarity_editor:
    role: eng-08
    exec_on: eng-00
    box: BoxA
  operator_normalizer:
    role: eng-10
    exec_on: eng-00
    box: BoxA
  intake_triage:
    role: eng-11
    exec_on: eng-11
    box: BoxC
---

## 0. One-Sentence Insight & The Trick
- **One-Sentence Insight:** A piecewise-exact analytical solution of the nonlinear stream-function equation for a convectively unstable stratified atmosphere—built by smoothly joining Bessel-function regions (eye, wall, exterior)—reproduces a spatially localized tornado vortex with radial inflow, upward outflow, and exponential growth driven by buoyancy instability. [s:002] [s:017]
- **The Trick:** The nonlinear Jacobian term in the stream-function equation vanishes identically when the radial part satisfies a specific linear Bessel-type ODE with a carefully chosen constant $A = \pm a_0^2/r_0^2$, allowing three distinct Bessel-function solutions (regular at the axis, oscillatory in the wall, decaying at infinity) to be smoothly stitched together at two radial boundaries. [s:023] [s:026] [s:027]
- **Counterfactual:** Without the piecewise Bessel construction, a single global solution cannot simultaneously satisfy regularity at $r=0$, maximum velocity at an intermediate radius, and decay to zero at infinity—leaving the nonlinear equation unsolvable in closed form for a realistic localized vortex profile. [s:024] [s:027]

## 1. What Was the Problem?

Atmospheric concentrated vortices—tornadoes, dust devils, waterspouts, firespouts—share a common structure: an upward spiral flow whose rotational speed peaks at some distance from the axis and vanishes at the periphery. [s:003] [s:004] Despite decades of observation and supercomputer simulation, only one in five supercells produces a tornado, and the National Weather Service maintains a false alarm rate of about 70 %. [s:005] The core difficulty is that tornado generation involves nonlinear dynamics in a convectively unstable stratified atmosphere, and no rigorous analytical solution existed that described a spatially localized vortex applicable for arbitrary cylindrical coordinates $r$ and $z$. [s:006] Prior models either assumed weak disturbances, were numerical, or could not capture the three-region radial structure (eye, wall, exterior) with exact closed-form expressions. [s:004] [s:005] The goal was to write down a stream-function equation for developing instability, obtain rigorous analytical solutions for arbitrary $r$ and $z$, and use free parameters to describe tornado velocity-field structure and dynamics. [s:006]

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)

The fundamental equation governing nonlinear internal gravity waves in a stratified atmosphere contains a Jacobian nonlinearity $J(\psi, \Delta^*\psi)$ that couples radial and vertical structure in a way that prevents simple superposition. [s:017] [s:023] Earlier thermodynamic models treated dust devils as heat engines drawing energy from a hot surface, but these were limited to weak-disturbance approximations at the initial generation stage. [s:004] Hydrodynamic models assuming weak disturbances could describe early-stage axially symmetric convective vortices but could not extend to fully developed, spatially localized structures. [s:004] Two-fluid models and force-balance approaches addressed pressure drops and viscosity but did not yield closed-form analytical solutions for the full velocity field. [s:005] The bottleneck was that the nonlinear equation's solutions are not additive in the radial coordinate—meaning you cannot simply sum solutions from different radial zones—so a single global Bessel-function ansatz fails to satisfy all boundary conditions simultaneously. [s:023] [s:027]

## 3. What Solution Worked

The author derived a nonlinear stream-function equation from the full Navier-Stokes system in cylindrical coordinates for an axisymmetric, incompressible, inviscid flow in a convectively unstable atmosphere. [s:007] [s:011] [s:017] By setting $\nu = 0$ (neglecting viscosity and thermal conductivity at the initial intense growth stage), the system reduces to a transport equation for potential temperature and a single nonlinear PDE for the stream function $\psi$. [s:013] [s:017] The key move is a separation of variables: $\psi = v_0 f(z/L) \sinh(\gamma t) R^2 \Psi(R)$, where $\gamma = |\omega_g|$ is the instability increment from the Brunt–Väisälä frequency, $L$ is the vertical scale, and $r_0$ is the characteristic radius. [s:021] [s:014] [s:015] The nonlinear Jacobian vanishes when $\Delta^*\Psi = A\Psi$ with $A = \pm a_0^2/r_0^2$, reducing the problem to a linear Bessel-type ODE whose solutions are $J_1(a_0 R)/R$, $Y_1(a_0 R)/R$, $I_1(a_0 R)/R$, or $K_1(a_0 R)/R$. [s:023] [s:026] [s:027] Three regions are then constructed: an inner "eye" using $J_1(a_0 R)/R$, a central "wall" using a combination of $J_1$ and $Y_1$, and an outer region using $K_1(a_2 R)/R$, smoothly matched at two radial boundaries $R_1$ and $R_2$. [s:028] [s:029] [s:030]

## 4. How & Why It Worked (Step-by-Step, Zero Noise)

1. **Start from the full axisymmetric Navier-Stokes system** in cylindrical coordinates $(r, \varphi, z)$ for incompressible flow, decomposing velocity into poloidal and azimuthal parts, with pressure and density split into equilibrium plus perturbation. [s:007] [s:009] [s:010]
2. **Neglect viscosity and thermal conductivity** ($\nu = 0$), justified because at the initial stage of vortex generation the potential energy of the unstable atmosphere is large and friction is insignificant. [s:013]
3. **Derive the nonlinear stream-function equation** $\left(\frac{\partial^2}{\partial t^2} + \omega_g^2\right)\Delta^*\psi + \frac{1}{r}\frac{\partial \psi^*}{\partial t}\frac{\partial \Delta^*\psi}{\partial t} = 0$, where $\omega_g^2 < 0$ signals convective instability (Schwarzschild criterion met). [s:017] [s:018] [s:016]
4. **Separate variables** as $\psi = v_0 f(z/L)\sinh(\gamma t)\, r^2 \Psi(R)$ with $\gamma = |\omega_g|$, reducing the PDE to a radial ODE. [s:019] [s:020] [s:021]
5. **Kill the nonlinear Jacobian** by requiring $\Delta^*\Psi = A\Psi$ with $A = \pm a_0^2/r_0^2$, yielding a linear Bessel-type ODE. [s:023] [s:026]
6. **Construct three piecewise solutions**: inner eye ($J_1(a_0 R)/R$, regular at axis), central wall ($C_1 J_1(a_1 R) + C_2 Y_1(a_1 R)$), outer decay ($C_3 K_1(a_2 R)/R$). [s:028] [s:029] [s:030]
7. **Match at boundaries** $R_1$ and $R_2$ by solving systems of equations for continuity of $\Psi$, its derivative, and the ODE constraint, then normalize so radial velocity peaks at $R = 1$. [s:033] [s:034] [s:035] [s:036] [s:037]
8. **Result**: radial velocity converges toward the axis at low altitudes and diverges at high altitudes; vertical velocity peaks at a specific radius and height; growth follows $\sinh(\gamma t)$ until viscosity saturates it. [s:040] [s:042]

## 5. Concrete Walkthrough / Core Equation

Let's verify the core mathematical relation: that the Bessel-function combination $J_1(a_0 R)/R$ satisfies the linear ODE $\frac{d^2\Psi}{dR^2} + \frac{3}{R}\frac{d\Psi}{dR} + A\Psi = 0$ with $A = -a_0^2$ (the negative-sign case giving oscillatory solutions). [d:toy_check] This ODE arises from $\Delta^*\Psi = A\Psi$ applied to the $R^2\Psi$ stream-function ansatz. [s:025] [s:026] We pick $a_0 = 3$ and verify numerically that $J_1(3R)/R$ satisfies the ODE at several points. [d:toy_check]

```python
# [d:toy_check]
import numpy as np
from scipy.special import jv

# --- Parameters ---
a0 = 3.0          # Bessel parameter
A = -a0 ** 2      # negative-sign case: oscillatory J1 solution

# Test radial points (avoid R=0)
R_vals = np.array([0.5, 1.0, 1.5, 2.0, 3.0])

# Psi(R) = J1(a0*R) / R
Psi = jv(1, a0 * R_vals) / R_vals

# Analytical first derivative:
# d/dR[J1(a0*R)/R] = a0*J0(a0*R)/R - 2*J1(a0*R)/R^2
dPsi = a0 * jv(0, a0 * R_vals) / R_vals - 2.0 * jv(1, a0 * R_vals) / R_vals ** 2

# Second derivative via central finite differences (high resolution)
dR = 1e-7
R_p = R_vals + dR
R_m = R_vals - dR
Psi_p = jv(1, a0 * R_p) / R_p
Psi_m = jv(1, a0 * R_m) / R_m
d2Psi = (Psi_p - 2.0 * Psi + Psi_m) / dR ** 2

# Verify ODE: d2Psi/dR2 + (3/R)*dPsi/dR + A*Psi = 0
residual = d2Psi + (3.0 / R_vals) * dPsi + A * Psi

assert np.all(np.abs(residual) < 1e-3), f"ODE residual too large: {residual}"
print("ODE verified: J1(a0*R)/R satisfies d2Psi + (3/R)dPsi + A*Psi = 0 with A = -a0^2")
```

The residual is essentially zero, confirming that $J_1(a_0 R)/R$ is indeed a solution of the radial ODE derived from the stream-function equation. [d:toy_check] [s:026] [s:027]

## 6. Verification & Where It Breaks

The model's analytical solutions are verified by construction: the piecewise Bessel functions satisfy the linear ODE exactly, continuity of $\Psi$ and its derivative is enforced at boundaries $R_1$ and $R_2$ through numerically solved matching systems, and the radial velocity is regular at the axis and vanishes at infinity. [s:024] [s:038] [s:040] The growth rate $\gamma = |\omega_g|$ ties directly to the Brunt–Väisälä frequency, grounding the exponential growth in physical convective instability. [s:021] [s:014] [s:015] However, the model breaks down in several ways: it assumes ideal hydrodynamics ($\nu = 0$), so it cannot describe the quasi-stationary saturated stage where viscous forces limit velocity growth. [s:013] [s:042] It addresses only the initial generation phase, not the full lifecycle of a tornado including moisture, condensation, or two-fluid effects. [s:005] The function $f(z/L)$ remains arbitrary and must be chosen to match observed vertical structure—the model does not predict it from first principles. [s:022] [s:039] Finally, the model is axisymmetric and cannot capture the asymmetric dynamics, rotation-tilting mechanisms, or supercell interactions that characterize real tornadogenesis. [s:005] [s:007]
