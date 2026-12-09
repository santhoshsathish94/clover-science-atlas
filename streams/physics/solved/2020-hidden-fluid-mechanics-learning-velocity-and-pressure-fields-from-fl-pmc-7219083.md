---
schema_version: '2.1'
id: PMC-7219083
kind: solved_problem
title: 'Hidden fluid mechanics: Learning velocity and pressure fields from flow visualizations'
year: 2020
streams:
- physics
solved_by: Human
epistemic_status: replicated
distillation_status: trusted
source_tier: A
license: OA-Verified
source_sha256: e8cca7d8fdb3073b3183c2a11ccff87d283014a5f11eda702b8489bc9c6513ba
one_sentence_insight: Encoding the incompressible Navier-Stokes equations into a neural network's loss
  lets it recover hidden velocity and pressure fields from only noisy passive-scalar concentration data.
the_trick: HFM uses automatic differentiation on a single neural network that simultaneously outputs concentration,
  velocity, and pressure, then adds the scalar transport equation and Navier-Stokes residuals as soft
  loss penalties alongside the data-mismatch term. This makes the physics itself the regulariser, allowing
  the network to interpolate into unobserved regions and enforce conservation laws without any explicit
  boundary, initial, or geometric conditions.
counterfactual: Without the physics-informed loss, a purely data-driven network has no mechanism to enforce
  the governing equations that couple concentration to velocity and pressure, so it cannot reliably recover
  the hidden fields from sparse, noisy scalar observations alone.
enabling_conditions:
- The training domain must contain sufficient passive-scalar concentration gradients normal to its boundaries
  (∂c/∂n ≠ 0) so that velocity boundary conditions are implicitly determined.
- At least five time snapshots per vortex shedding cycle and at least 250 spatial training points are
  needed to avoid breakdown.
- The passive scalar must be advected by the same velocity field that is to be recovered, providing a
  direct physical coupling through the transport equation.
problem_structure:
  objects: A passive-scalar concentration field c(t, x, y, z) advected by an incompressible velocity field
    u = (u, v, w) and coupled to a pressure field p through the incompressible Navier-Stokes equations.
  unknown: The three velocity components (u, v, w) and the pressure field p at every point in space and
    time, given only scattered noisy concentration observations.
  constraints: Incompressibility (∇ · u = 0), the scalar transport equation (∂c/∂t + u · ∇c = D∇²c), and
    the full Navier-Stokes momentum equations must hold as soft constraints enforced via automatic differentiation.
  objective: Minimise a composite loss comprising data-mismatch on observed concentration points plus
    residuals of the transport equation, Navier-Stokes momentum equations, and incompressibility condition
    evaluated at collocation points.
  regime: Moderate Reynolds number flows (e.g., Re = 100) in 2D and 3D domains of arbitrary shape, with
    sparse and noisy spatiotemporal scalar observations.
  invariants: Mass conservation (divergence-free velocity) and the advection-diffusion coupling between
    the passive scalar and the velocity field are exact structural invariants of the problem.
failed_attempts:
- approach: Point-measurement techniques (hot-wire anemometers, pitot tubes)
  operator_class: prior_heuristic
  failure_class: missing_observable
  why_it_failed: Point measurements provide high accuracy at a single probe location but cannot reconstruct
    a full spatial velocity or pressure field, leaving the majority of the domain unobserved.
  span: s:003
- approach: Smoke and dye flow visualisation
  operator_class: prior_heuristic
  failure_class: missing_observable
  why_it_failed: Smoke and dye visualisation is purely qualitative—it reveals flow patterns but does not
    yield quantitative velocity or pressure values, so the hidden fields remain inaccessible.
  span: s:003
- approach: Particle image velocimetry and magnetic resonance imaging
  operator_class: prior_heuristic
  failure_class: asymptotic_or_regime_breakdown
  why_it_failed: These whole-field quantitative techniques are restricted to small domains and controlled
    laboratory settings, making them impractical for internal flows such as blood flow inside vasculature
    or patient-specific geometries.
  span: s:003
- approach: Purely data-driven neural network (physics-uninformed baseline)
  operator_class: prior_heuristic
  failure_class: non_identifiability_or_confounding
  why_it_failed: A network trained without physics constraints has no mechanism to enforce the conservation
    laws linking concentration to velocity and pressure, so it cannot reliably interpolate between sparse
    observations or recover the hidden fields.
  span: s:012
operator_interface:
  requires:
  - A governing PDE system whose residuals can be evaluated via automatic differentiation on network outputs
  - At least one observable scalar field coupled to the hidden fields through the PDE (e.g., a passive
    scalar advected by the hidden velocity)
  - Sufficient gradient of the observable normal to domain boundaries (∂observable/∂n ≠ 0) to avoid explicit
    boundary-condition specification
  - Spatiotemporal sampling density above a critical threshold (≥5 snapshots per dominant dynamical timescale,
    ≥250 spatial points)
  produces:
  - Simultaneous regression of all hidden field components (velocity vector and scalar pressure) from
    a single observable, without explicit boundary or initial conditions
  - A smooth, differentiable surrogate valid in unobserved regions of the domain
  conflicts_with:
  - Domains where the observable scalar is uniform at all boundaries (∂observable/∂n = 0), making boundary
    conditions underdetermined
  - Systems where the coupling between observable and hidden fields is not mediated by a differentiable
    PDE expressible as a residual loss
operator_card:
  operator_class: amortized_neural_inference
  abstract_form: 'A neural network simultaneously regresses all hidden field variables from a single noisy
    observable by encoding a known governing PDE system as soft residual constraints via automatic differentiation,
    amortizing the inverse problem into a single forward-pass surrogate.

    '
  before_state: 'A set of hidden field variables governed by a known PDE system, coupled to an observable
    scalar field, with only sparse, noisy, arbitrarily scattered observations of that scalar available;
    no boundary conditions, initial conditions, or geometry information provided.

    '
  obstacle: 'The hidden fields are coupled to the observable only through the PDE, and existing measurement
    techniques either resolve only point values (no spatial field), are restricted to small controlled
    domains, or are qualitative (no quantitative recovery). A purely data-driven learner lacks the structural
    constraints to interpolate between sparse observations or enforce conservation laws linking observable
    to hidden fields.

    '
  transformation: 'Construct a neural network mapping spatiotemporal coordinates to all hidden field components
    plus the observable; apply automatic differentiation to compute PDE residuals; minimize a composite
    loss combining data-mismatch on the observable and PDE residual penalties, thereby amortizing the
    constrained inverse problem into a single differentiable surrogate.

    '
  invariant_exploited: 'The governing PDE system (e.g., incompressibility constraint ∇·u = 0, transport
    equation, momentum balance) provides exact algebraic and differential identities that the network
    must satisfy, acting as a physics-based regularizer that fills in unobserved regions and enforces
    conservation laws without explicit boundary data.

    '
  cost_paid: 'Training cost of a multi-output neural network with automatic-differentiation overhead for
    PDE residual evaluation; accuracy degrades below critical spatiotemporal sampling thresholds (fewer
    than ~5 snapshots per dominant cycle or ~250 spatial points); requires the observable to have sufficient
    boundary-normal gradients.

    '
  preconditions:
  - A known, differentiable PDE system governing the hidden fields exists and can be expressed as residual
    loss terms
  - At least one observable scalar field is coupled to the hidden fields through that PDE
  - The observable has non-zero gradients normal to domain boundaries (∂observable/∂n ≠ 0)
  - Spatiotemporal sampling density exceeds a critical resolution threshold relative to the dominant dynamical
    timescale and spatial scale
  failure_modes:
  - Observable scalar is uniform at all domain boundaries, leaving boundary conditions for hidden fields
    underdetermined
  - Spatiotemporal sampling falls below critical density (too few snapshots per dynamical cycle or too
    few spatial points), causing reconstruction to break down
  - The governing PDE is unknown, misspecified, or not expressible as a differentiable residual, invalidating
    the physics-based regularization
  - The coupling between observable and hidden fields is too weak or degenerate, making the inverse problem
    ill-posed even with PDE constraints
sources:
- id: PMC-7219083
  title: 'Hidden fluid mechanics: Learning velocity and pressure fields from flow visualizations'
  url: https://doi.org/10.1126/science.aaw4741
solves:
- P-hidden-fluid-mechanics-learning-velocity-and-pressure-fi
uses:
- automatic-differentiation-on-network-outputs
- physics-residual-as-soft-constraint-loss
- passive-scalar-concentration-as-sole-observable
breaks_obstacle:
- hidden-field-inversion-from-sparse-noisy-scalar-observations
- boundary-condition-requires-explicit-specification
depends_on: []
combines_with:
- ARXIV-1805.10849
provenance:
  domain_engineer:
    role: eng-04
    exec_on: eng-04
    box: BoxB
    port: '19004'
    tok_s: 68.01
  clarity_editor:
    role: eng-08
    exec_on: eng-13
    box: BoxD
  operator_normalizer:
    role: eng-10
    exec_on: eng-16
    box: BoxE
  intake_triage:
    role: eng-11
    exec_on: eng-14
    box: BoxD
  faithfulness_auditor:
    role: eng-18
    exec_on: eng-17
    box: BoxE
    score: 5
  blind_critic:
    role: eng-16
    exec_on: eng-17
    box: BoxE
    score: 5
---

## 0. One-Sentence Insight & The Trick
- **One-Sentence Insight:** Hidden Fluid Mechanics (HFM) encodes the incompressible Navier-Stokes equations directly into a neural network's loss function so that, given only noisy passive-scalar concentration data scattered in space and time, the network simultaneously regresses the hidden velocity components and pressure field without ever being told the geometry, boundary conditions, or initial conditions [s:002].
- **The Trick:** Instead of training separate models or requiring explicit boundary data, HFM uses automatic differentiation on the network outputs to enforce the transport equation and the Navier-Stokes residuals as soft constraints, making the physics itself the regulariser that fills in unobserved regions [s:006][s:012].
- **Counterfactual:** Without the physics-informed loss, a purely data-driven network (the "physics-uninformed" baseline shown in Fig. 2C, left) maps inputs to outputs with no constraint tying them to fluid mechanics, and therefore cannot recover accurate velocity or pressure from sparse, noisy scalar observations alone [s:012].

## 1. What Was the Problem?
For centuries, flow visualization has been the art of making fluid motion visible through smoke, dye, or other passive scalars, yet extracting quantitative velocity and pressure fields from those images remains extremely difficult [s:002]. Point-measurement tools such as hot-wire anemometers or pitot tubes give precise data at a single location but cannot map entire fields [s:003]. Whole-field techniques like particle image velocimetry and magnetic resonance imaging are limited to small domains and laboratory settings [s:003]. For internal flows—such as blood flow inside vasculature—quantitative velocity measurement is described as "very difficult or impractical" [s:003]. The core challenge is that the observable (a passive scalar concentration field) is coupled to the hidden quantities (velocity and pressure) only through the Navier-Stokes equations, and inverting that coupling from noisy, sparse, scattered data is non-trivial [s:004].

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)
Existing experimental techniques each carry a fundamental limitation. Point measurements give high accuracy at a single probe but cannot reconstruct a spatial field [s:003]. Smoke and dye visualisation are qualitative—they show flow patterns but do not yield velocity or pressure numbers [s:003]. Particle image velocimetry and MRI are quantitative but restricted to small domains and controlled laboratory environments [s:003]. Even when external-flow measurements are relatively easy to obtain in small subdomains, extending them to internal flows (e.g., intracranial aneurysms) is impractical [s:003]. A purely data-driven neural network that ignores the governing physics has no mechanism to interpolate between sparse observations or to enforce the conservation laws that link concentration to velocity and pressure, so it cannot reliably recover the hidden fields [s:012].

## 3. What Solution Worked
The authors developed Hidden Fluid Mechanics (HFM), a physics-informed deep-learning framework that encodes the incompressible Navier-Stokes equations into the neural network while remaining agnostic to geometry, initial conditions, and boundary conditions [s:002]. The sole input is a point cloud of noisy passive-scalar concentration data $(t_n, x_n, y_n, z_n, c_n)$ scattered arbitrarily in space and time [s:004]. The network simultaneously outputs concentration, all three velocity components, and pressure; automatic differentiation on these outputs enforces the scalar transport equation and the Navier-Stokes residuals as additional loss terms [s:012]. This design lets HFM work in completely arbitrary training domains—such as a flower-shaped region in the wake of a cylinder—without specifying any boundary conditions for velocity [s:006][s:011]. The framework was demonstrated on external flow past a circular cylinder at $Re = 100$, $Pe = 100$, a 2D channel with stenosis, and 3D physiologic blood flow in a patient-specific intracranial aneurysm [s:005][s:007].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)
1. **Define the observable.** The only data are noisy concentration values $c(t, x, y, z)$ of a passive scalar (e.g., smoke or dye) scattered in space and time; no velocity or pressure measurements are used [s:004].
2. **Build a neural network** that takes $(t, x, y, z)$ as input and outputs $c$, $u$, $v$, $w$, and $p$ simultaneously [s:012].
3. **Apply automatic differentiation** to the network outputs to compute partial derivatives needed for the transport equation and the Navier-Stokes equations [s:012].
4. **Encode physics as loss terms.** The transport equation and the Navier-Stokes residuals are added to the data-mismatch loss, so the network is penalised whenever its outputs violate the governing equations [s:012].
5. **Choose an arbitrary training domain.** The domain must contain enough passive-scalar concentration and sufficient gradients normal to its boundaries ($\partial c / \partial n \neq 0$) so that boundary conditions for velocity are not needed [s:005].
6. **Train on the scattered point cloud.** The network learns a smooth, differentiable surrogate for all fields, even in regions with no data [s:006].
7. **Validate robustness.** The algorithm remains accurate even at low spatiotemporal resolution and under substantial noise, breaking down only when there are fewer than five time snapshots per vortex shedding cycle or fewer than 250 spatial points [s:006][s:009].
8. **Apply to internal flows.** For the 3D intracranial aneurysm, only the aneurysm sac was cropped and used for training; no boundary-condition information was supplied, yet the regressed velocity and pressure fields matched reference data [s:007].

## 5. Concrete Walkthrough / Core Equation
We verify one exact algebraic identity from the incompressible Navier-Stokes framework used in HFM: the incompressibility (divergence-free) condition $\nabla \cdot \mathbf{u} = 0$. [d:toy_check] Consider a 2D velocity field $\mathbf{u} = (u, v)$ where $u = x^2 y$ and $v = -x y^2$. We compute $\partial u / \partial x = 2xy$ and $\partial v / \partial y = -2xy$, so $\nabla \cdot \mathbf{u} = 2xy + (-2xy) = 0$, confirming incompressibility. This is precisely the constraint that HFM's physics loss enforces via automatic differentiation on the network outputs [s:012].

```python
# [d:toy_check]
import numpy as np

# Velocity field: u = x^2 * y,  v = -x * y^2
# Analytic divergence: du/dx + dv/dy = 2xy + (-2xy) = 0

# Build a grid of test points
xs = np.linspace(-2, 2, 50)
ys = np.linspace(-2, 2, 50)
X, Y = np.meshgrid(xs, ys)

# Compute velocity components
u = X**2 * Y
v = -X * Y**2

# Analytic partial derivatives
du_dx = 2 * X * Y
dv_dy = -2 * X * Y

# Divergence
divergence = du_dx + dv_dy

# Verify incompressibility at every grid point
assert np.allclose(divergence, 0.0), "Incompressibility violated!"
print("Incompressibility condition verified: div(u) = 0 everywhere.")
```

## 6. Verification & Where It Breaks
The authors validated HFM against direct numerical simulations (spectral element method) for flow past a circular cylinder at $Re = 100$, $Pe = 100$, showing good quantitative agreement between predicted and reference velocity and pressure fields within a completely arbitrary training domain [s:005][s:006]. A systematic study of spatiotemporal resolution confirmed robustness: the algorithm breaks down only when training data drops below five time snapshots per vortex shedding cycle or fewer than 250 spatial points [s:006]. The method was also verified to be robust to low resolution and substantial noise in the observed concentration fields [s:009]. For the 3D intracranial aneurysm application, regressed fields on two perpendicular planes matched reference contours of concentration, velocity magnitude, and pressure [s:014]. The framework is noted to be extensible beyond fluid mechanics—for example, to electromagnetics, where given electric-field data and Maxwell's equations one could infer the magnetic field [s:009]. However, the requirement of sufficient concentration gradients normal to domain boundaries ($\partial c / \partial n \neq 0$) means that domains where the passive scalar is uniform at the boundary will not work without additional information [s:005].
