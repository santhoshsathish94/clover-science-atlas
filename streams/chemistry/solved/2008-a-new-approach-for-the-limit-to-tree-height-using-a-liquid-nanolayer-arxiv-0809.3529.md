---
schema_version: '2.1'
id: ARXIV-0809.3529
kind: solved_problem
title: A new approach for the limit to tree height using a liquid nanolayer model
year: 2008
streams:
- chemistry
solved_by: Human
epistemic_status: theoretical
distillation_status: trusted
source_tier: A
license: arXiv-OA
source_sha256: dd68b3899a743a032d6dae2c4cb57ec82b3c9ba79b34b7f5974309a8d238924c
one_sentence_insight: A nanometer-thin liquid film wetting a vertical wall rises far
  higher than bulk capillarity predicts because van der Waals disjoining pressure
  supports it against gravity.
the_trick: 'Replace the bulk xylem tube with a flat-wall thin-film model: once a tube
  embolizes, the remaining sap climbs as a nanometric film whose equilibrium thickness
  is set by the disjoining pressure Π(h) balancing gravitational head. The film thickness
  at each height is found by integrating a density-functional free energy across the
  film, and the maximum height occurs where Π drops to zero at the pancake thickness.'
counterfactual: Without the disjoining-pressure framework, the cohesion-tension theory
  must explain sap ascent above a few tens of meters using metastable bulk tension
  states that are prone to cavitation and embolism in xylem tubes made of dead cells.
  The classical van der Waals square-gradient functional also cannot capture repulsive
  contributions or the damped oscillatory packing structure of liquid layers near
  a wall.
enabling_conditions:
- Tube diameter is much larger than the nanometric film thickness, so the curved wall
  can be approximated as a flat plane surface.
- Long-range molecular (van der Waals) forces stratify the liquid at the nanoscale,
  producing a measurable disjoining pressure.
- A density-functional free energy with surface energy terms at both the solid wall
  and the liquid-vapor interface is available to compute Π(h).
- The pancake thickness can be identified geometrically via a tangent construction
  on the grand potential G(h) curve.
problem_structure:
  objects: A thin liquid film of variable thickness h(x) wetting a vertical planar
    wall, characterized by a density-functional free energy F with volume, solid-surface,
    and liquid-vapor-surface contributions; the disjoining pressure Π(h) derived from
    the film's equilibrium equation.
  unknown: The maximum height h_max that the liquid film can reach against gravity,
    determined by the balance between disjoining pressure and gravitational head,
    and the equilibrium film thickness profile h(x).
  constraints: The film thickness is on the order of nanometers (much smaller than
    tube diameter), the wall is treated as planar, the liquid is incompressible with
    fixed bulk density, and the system is in static mechanical equilibrium (no dynamic
    transpiration flow).
  objective: Find the maximum altitude at which Π(h_p) = ρ_l · g · h_max, i.e., the
    height where the disjoining pressure can no longer support the film against gravity.
  regime: Nanometric film thickness on a macroscopic vertical wall; far from the liquid-vapor
    critical point where damped oscillatory layering dominates; tube diameter ≫ film
    thickness so planar approximation holds.
  invariants: Bulk liquid density ρ_l is constant; the disjoining pressure Π(h) is
    a state function of film thickness derived from the free-energy functional; the
    pancake thickness h_p is a material property fixed by the tangent construction
    on G(h).
failed_attempts:
- approach: 'Cohesion-tension theory (Dixon & Joly 1894, van der Honert 1948): bulk
    liquid sustained under negative pressure (tension) to counteract gravity over
    tree height.'
  operator_class: prior_heuristic
  failure_class: asymptotic_or_regime_breakdown
  why_it_failed: The cohesion-tension theory requires bulk liquid to sustain negative
    pressures over enormous heights, but such metastable tension states are strongly
    prone to cavitation, which generates embolisms in xylem tubes made of dead cells
    and breaks the liquid column, destroying the theory's predictive power beyond
    a few tens of meters.
  span: s:004
- approach: Classical van der Waals square-gradient functional for liquid-vapor interfaces
    applied to nanometric films near solid walls.
  operator_class: prior_heuristic
  failure_class: expressiveness_bottleneck
  why_it_failed: The classical square-gradient functional cannot capture repulsive
    force contributions and misses the dominant damped oscillatory packing structure
    of liquid layers near a substrate wall; its decay lengths are only correct close
    to the liquid-vapor critical point where the oscillatory structure is subdominant.
  span: s:006
operator_interface:
  requires:
  - A quasi-planar bounding surface whose curvature radius is much larger than the
    film thickness (planar-wall approximation valid)
  - A free-energy functional that includes both attractive and repulsive surface/interfacial
    contributions (not pure attractive van der Waals)
  - An external body force (e.g., gravity) acting on the confined layer to set a competing
    pressure scale
  produces:
  - Equilibrium film thickness profile h(x) as a function of position along the confining
    surface
  - Maximum supportable height at which the disjoining pressure can no longer balance
    the body force
  - Pancake (minimum stable) film thickness identified via tangent construction on
    the excess free-energy curve
  conflicts_with:
  - When the confining geometry radius is comparable to the film thickness, the planar-wall
    approximation breaks down and curvature corrections are needed
  - When the free-energy functional lacks repulsive terms, the disjoining pressure
    is purely attractive and no stable finite-thickness film exists
  - When dynamic transport (e.g., flow driven by a pressure gradient or phase change)
    dominates over static equilibrium, the quasi-static balance is insufficient
operator_card:
  operator_class: variational_or_energy_minimization
  abstract_form: 'Minimize a free-energy functional that includes bulk, surface, and
    interfacial contributions over a thin confined layer to find the equilibrium thickness
    profile where a short-range interfacial pressure balances an external body force,
    yielding a maximum supportable extent.

    '
  before_state: 'A bulk transport model (e.g., capillary tube or channel) that can
    only sustain a column up to a height set by bulk pressure limits, beyond which
    the column breaks (cavitation, fracture, or instability).

    '
  obstacle: 'The bulk-phase free-energy functional is either metastable or unstable
    at the required extreme conditions (e.g., negative pressure), and classical interfacial
    functionals lack repulsive contributions needed to stabilize a thin film near
    a wall.

    '
  transformation: 'Replace the bulk-domain problem with a thin-film problem on a planar
    wall: write a density-functional free energy including solid-wall and liquid-vapor
    surface integrals, derive the Euler-Lagrange equilibrium equation, integrate across
    the film to obtain a disjoining pressure Π(h), and solve the force-balance Π(h)
    = ρg·h for the equilibrium thickness profile and maximum height.

    '
  invariant_exploited: 'Stationarity of the total free energy (variational principle)
    guarantees that the equilibrium film thickness corresponds to an extremum of the
    excess free energy; the tangent construction G(0) = G(h_p) + h_p·Π(h_p) identifies
    the global minimum separating wetting from drying.

    '
  cost_paid: 'Planar-wall approximation (valid only when curvature radius ≫ film thickness);
    simplified density functional that captures surface and repulsive effects but
    misses full damped-oscillatory molecular layering; static equilibrium assumption
    that neglects dynamic transport.

    '
  preconditions:
  - The confining surface can be approximated as planar over the relevant film-thickness
    scale
  - The free-energy functional includes both attractive and repulsive interfacial
    contributions (e.g., modified density functional with surface energy terms)
  - An external body force provides a competing pressure that sets a finite equilibrium
    height
  failure_modes:
  - When the confining geometry radius approaches the film thickness, curvature corrections
    invalidate the planar approximation
  - When the free-energy functional is purely attractive (classical van der Waals),
    no stable finite-thickness film exists and the model predicts complete dewetting
  - The static equilibrium solution does not capture dynamic flow, transpiration-driven
    transport, or time-dependent film rupture
sources:
- id: ARXIV-0809.3529
  title: A new approach for the limit to tree height using a liquid nanolayer model
  url: https://arxiv.org/abs/0809.3529
solves:
- P-a-new-approach-for-the-limit-to-tree-height-using-a-liqu
uses:
- density-functional-free-energy
- disjoining-pressure-force-balance
- thin-film-planar-approximation
- tangent-construction-stability-criterion
breaks_obstacle:
- bulk-tension-metastability-cavitation
- classical-vdw-functional-missing-repulsion
depends_on: []
combines_with:
- ARXIV-1503.04365
provenance:
  domain_engineer:
    role: eng-12
    exec_on: eng-02
    box: BoxA
    port: '19002'
    tok_s: 56.8
  clarity_editor:
    role: eng-08
    exec_on: eng-08
    box: BoxC
  operator_normalizer:
    role: eng-10
    exec_on: eng-02
    box: BoxA
  intake_triage:
    role: eng-11
    exec_on: eng-10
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
- **One-Sentence Insight:** A nanometer-thin liquid film wetting a vertical wall can rise far higher than bulk capillarity predicts because van der Waals forces create a disjoining pressure that supports the film against gravity [s:002].
- **The Trick:** Replace the bulk xylem tube with a flat-wall thin-film model: once a tube embolizes, the remaining sap climbs as a nanometric film whose equilibrium thickness is set by the disjoining pressure $\Pi(h)$ balancing gravitational head [s:005].
- **Counterfactual:** Without the disjoining-pressure framework, the cohesion-tension theory must explain sap ascent above a few tens of meters, but metastable tension states risk cavitation and embolism in xylem tubes made of dead cells [s:004].

## 1. What Was the Problem?
Very tall trees—eucalyptus up to 128 meters and giant sequoia up to 135 meters—raise a biophysical puzzle: why does sap reach such heights? [s:004] Xylem tube diameters range between 50 and 400 $\mu m$, and crude sap behaves roughly like water with diluted salts. [s:004] Standard hydrodynamic, capillary, and osmotic pressure effects can only drive sap ascent of a few tens of meters, far short of the observed tree heights. [s:004] The cohesion-tension model, proposed by Dixon and Joly in 1894 and quantified by van der Honert in 1948, invokes negative pressures to compensate gravity, but these thermodynamic states are strongly metastable and can generate cavitation causing embolisms in xylem tubes made of dead cells. [s:004] The core problem is therefore to find a mechanism that sustains sap transport well above the capillary limit without relying on metastable bulk tension. [s:005]

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)
The cohesion-tension theory requires bulk liquid to sustain negative pressures (tensions) over enormous heights, but such states are strongly metastable and prone to cavitation. [s:004] Once a xylem tube embolizes, the bulk column is broken and the theory loses predictive power for heights beyond a few tens of meters. [s:005] On the modeling side, the classical van der Waals square-gradient functional for liquid-vapor interfaces cannot capture repulsive force contributions and misses the dominant damped oscillatory packing structure of liquid layers near a substrate wall. [s:006] Its decay lengths are only correct close to the liquid-vapor critical point where the damped oscillatory structure is subdominant. [s:006] The bottleneck was thus twofold: a physical one (bulk tension is fragile) and a theoretical one (existing free-energy functionals were inadequate for nanometric films near walls). [s:006]

## 3. What Solution Worked
The author assumes that above the capillary limit, xylem tubes are embolized and a thin liquid film—of a few nanometers thickness—wets the tube walls up to the top of the tree. [s:005] At this nanoscale, long-range molecular forces stratify the liquid, and because the tube diameter is much larger than the film thickness, the tube wall can be treated as a plane surface. [s:005] The problem reduces to computing the rise of a liquid film on a vertical plane wall using the disjoining pressure $\Pi(h)$ derived from a density-functional free energy that includes surface energy contributions at the solid wall and the liquid-vapor interface. [s:013][s:014] The equilibrium film thickness at any height $x$ is found by balancing $\Pi$ against the gravitational head, and the maximum height is reached when $\Pi$ drops to zero at the pancake thickness $h_p$. [s:029]

## 4. How & Why It Worked (Step-by-Step, Zero Noise)
1. **Define the free energy.** The total free energy of the liquid-vapor layer is written as a volume integral of a density functional $\varepsilon$ over the liquid, plus surface integrals at the solid wall ($\phi$) and at the liquid-vapor interface ($\psi$), giving $F = \iiint_{(L)} \varepsilon\,dv + \iint_{(S)} \phi\,ds + \iint_{(\Sigma)} \psi\,ds$. [s:014]
2. **Derive the equilibrium equation.** Stationarity of $F$ yields $\text{div}\,\boldsymbol{\sigma} + \rho\,g\,\mathbf{i} = 0$, where the stress tensor is $\boldsymbol{\sigma} = -p\,\mathbf{1} - \lambda\,\text{grad}\,\rho \otimes \text{grad}\,\rho$. [s:016]
3. **Obtain the disjoining pressure.** Integrating the equilibrium equation across the film gives $\frac{\lambda}{2}\!\left(\frac{d\rho}{dz}\right)^2 = g_{b_x}(\rho) + \Pi(\rho_{b_x})$, where $\Pi$ is the disjoining pressure at level $x$. [s:017]
4. **Compute $\Pi(h_x)$ numerically.** Using experimental water parameters ($\rho_l = 0.998$, $c_l = 1.478\times10^5$, $c_{ll} = 1.4\times10^{-58}$, $\sigma_l = 2.8\times10^{-8}$ cm), the disjoining pressure is plotted as a function of film thickness $h_x$ for two wall materials. [s:023][s:028]
5. **Find the pancake thickness.** The pancake thickness $h_p$ is located by drawing a tangent from point $W$ (dry-wall surface energy $G(0) = S$) to the $G(h_x)$ curve; this tangent condition $G(0) = G(h_p) + h_p\,\Pi(h_p)$ identifies the minimum stable film thickness. [s:009][s:031]
6. **Calculate maximum height.** The maximum altitude is obtained from the balance $\Pi(h_p) = \rho_l\,g\,h_{\max}$, yielding the height at which the disjoining pressure can no longer support the film against gravity. [s:029]

## 5. Concrete Walkthrough / Core Equation
We verify the pancake-thickness tangent condition $G(0) = G(h_p) + h_p\,\Pi(h_p)$ using a simplified quadratic disjoining pressure $\Pi(h) = A/h^3 - B/h^6$ (attractive minus repulsive), which gives $G(h) = -A/(2h^2) + B/(3h^3) + C$ with $G(0) = C$. [d:toy_check] We solve for $h_p$ numerically and confirm the tangent construction.

```python
# [d:toy_check]
import numpy as np

# Simplified disjoining pressure: Pi(h) = A/h^3 - B/h^6
A, B = 1.0, 0.5

def Pi(h):
    return A / h**3 - B / h**6

def G(h):
    # G(h) = -A/(2h^2) + B/(3h^3) + C, with G(0) = C = 0
    return -A / (2 * h**2) + B / (3 * h**3)

def tangent_residual(h_p):
    return G(h_p) + h_p * Pi(h_p)

# Pure-numpy bisection (no scipy needed)
lo, hi = 0.5, 5.0
for _ in range(200):
    mid = (lo + hi) / 2.0
    if tangent_residual(mid) < 0:
        lo = mid
    else:
        hi = mid
h_p = (lo + hi) / 2.0

# Verify: tangent condition G(0) = G(h_p) + h_p * Pi(h_p)
assert abs(tangent_residual(h_p)) < 1e-10, "Tangent condition failed"
# Verify: disjoining pressure is positive at pancake thickness (stable film)
assert Pi(h_p) > 0, "Disjoining pressure should be positive at pancake thickness"
print(f"Pancake thickness h_p = {h_p:.6f}, Pi(h_p) = {Pi(h_p):.6f}")
```
[d:toy_check]

## 6. Verification & Where It Breaks
The model produces pancake thicknesses $e_p = h_p + 2\sigma_l$ of approximately one nanometer for both wall materials tested, which is consistent with expected thickness values for a high-energy surface. [s:031] The disjoining pressure curves show clear inflexion points (points Ia and Ib) that correspond to the pancake thickness, providing a graphical verification of the tangent construction. [s:030] However, the study is static—it does not model the dynamic sap motion driven by transpiration through leaf micropores, which is treated separately via lubrication approximation. [s:032] The model also assumes plane-wall geometry, valid only when the tube diameter is much larger than the film thickness; for very narrow tubes this approximation breaks down. [s:005] The density-functional approach used here is a rough approximation that captures surface effects and repulsive forces but does not reproduce the full damped oscillatory packing structure of liquid layers near a substrate wall, which more advanced density-functional theories can address. [s:006][s:011]
