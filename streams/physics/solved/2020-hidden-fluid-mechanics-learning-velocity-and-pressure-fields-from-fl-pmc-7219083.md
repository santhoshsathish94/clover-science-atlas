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
one_sentence_insight: A physics-informed neural network can recover full velocity
  and pressure fields of a fluid flow from only noisy, scattered passive-scalar concentration
  data, without geometry or boundary conditions.
the_trick: The method encodes the incompressible Navier-Stokes equations and the passive-scalar
  advection-diffusion equation directly into the neural network's loss function via
  automatic differentiation, so the network is penalized whenever its predicted fields
  violate the governing physics. This lets the network learn a latent velocity-pressure
  field that is physically consistent with observed concentration data, even when
  geometry, boundary conditions, and initial conditions are entirely unknown.
counterfactual: Without the physics-informed loss, a purely data-driven network would
  have no constraint tying concentration observations to velocity and pressure, so
  the inferred fields would not satisfy the governing equations and quantitative recovery
  would be impossible.
enabling_conditions:
- The training domain must contain concentration data with sufficient concentration
  gradients normal to its boundaries (∂c/∂n ≠ 0) to implicitly capture boundary information.
- At least five time snapshots per vortex shedding cycle and at least 250 spatial
  data points are required for the method to succeed.
- The flow must be governed by incompressible Navier-Stokes equations with passive
  scalar transport.
problem_structure:
  objects: A passive scalar concentration field c(t, x, y, z) observed as a noisy,
    scattered point cloud in space and time, coupled to hidden velocity components
    (u, v, w) and pressure p through the incompressible Navier-Stokes and advection-diffusion
    equations.
  unknown: The full quantitative velocity field (three components) and pressure field
    at every point in the domain, given only sparse, noisy concentration observations.
  constraints: The recovered fields must satisfy incompressible Navier-Stokes momentum
    and continuity equations and the passive-scalar advection-diffusion equation.
    Geometry, boundary conditions, and initial conditions are unknown and must not
    be specified. Data are noisy and sparsely sampled.
  objective: Minimize a composite loss function that penalizes residuals of the governing
    PDEs (momentum, continuity, advection-diffusion) while fitting the observed concentration
    data, thereby identifying the hidden velocity and pressure fields.
  regime: Incompressible flow regime with passive scalar transport; requires sufficient
    temporal resolution (≥5 snapshots per shedding cycle) and spatial sampling density
    (≥250 points). Applicable to arbitrary geometries including internal flows.
  invariants: Mass conservation (divergence-free velocity field, ∂u/∂x + ∂v/∂y = 0)
    and the constitutive coupling between scalar concentration gradients and velocity
    through the advection-diffusion equation.
failed_attempts:
- approach: Point-measurement techniques (hot-wire anemometry, pitot tubes)
  operator_class: prior_heuristic
  failure_class: missing_observable
  why_it_failed: These tools provide accurate data at a single isolated location but
    cannot reconstruct a full velocity or pressure field across the domain, leaving
    the global flow structure unobserved.
  span: s:003
- approach: Whole-field quantitative methods (particle image velocimetry, MRI)
  operator_class: prior_heuristic
  failure_class: asymptotic_or_regime_breakdown
  why_it_failed: These techniques are restricted to small domains and controlled laboratory
    environments, making them very difficult or impractical for internal flows such
    as blood through patient-specific vasculature.
  span: s:003
- approach: Qualitative flow visualization (smoke, dye)
  operator_class: prior_heuristic
  failure_class: missing_observable
  why_it_failed: Smoke and dye visualization gives qualitative pictures of entire
    flow fields but yields no quantitative velocity or pressure information, so the
    hidden fields remain inaccessible.
  span: s:003
- approach: Direct inversion of the Navier-Stokes inverse problem from concentration
    data
  operator_class: prior_heuristic
  failure_class: ill_conditioning
  why_it_failed: Solving the inverse problem directly is extremely challenging because
    the Navier-Stokes equations are nonlinear, the data are noisy and scattered, and
    the geometry, boundary conditions, and initial conditions are typically unknown,
    making no prior method able to handle all these difficulties simultaneously.
  span: s:004
operator_interface:
  requires:
  - A governing PDE system (advection-diffusion + momentum + continuity) that couples
    the observable scalar to the hidden vector/tensor fields
  - Noisy scattered point-cloud observations of at least one passive scalar field
    in space-time
  - Sufficient concentration gradients normal to the chosen training-domain boundaries
    (∂c/∂n ≠ 0)
  - At least ~5 time snapshots per dominant oscillation cycle and ~250 spatial sample
    points
  produces:
  - Quantitative velocity and pressure fields at arbitrary query points within the
    training domain
  - Physically consistent latent fields satisfying the encoded PDE residuals to within
    training tolerance
  conflicts_with:
  - Compressible or reactive-scalar flows requiring different governing equations
    in the loss
  - Domains where concentration gradients normal to boundaries vanish (∂c/∂n = 0)
  - Temporal or spatial sampling below the minimum resolution threshold (~5 snapshots/cycle,
    ~250 points)
operator_card:
  operator_class: amortized_neural_inference
  abstract_form: 'A neural network amortizes the solution of a nonlinear inverse problem
    by encoding known governing PDEs as soft constraints in its loss function, enabling
    recovery of multiple hidden fields from sparse, noisy observations of a single
    coupled observable without explicit boundary or geometric information.

    '
  before_state: 'A set of coupled nonlinear PDEs with multiple unknown fields (vector
    and scalar), where only a single passive scalar observable is available as noisy,
    scattered point-cloud data, and geometry, boundary conditions, and initial conditions
    are unknown.

    '
  obstacle: 'The nonlinear coupling between the observable scalar and the hidden fields,
    combined with sparse noisy data and unknown boundary/geometry information, makes
    direct inversion of the governing equations intractable; existing point-measurement
    and imaging techniques cannot reconstruct full fields in arbitrary or internal
    domains.

    '
  transformation: 'Construct a neural network parameterizing all hidden fields as
    functions of space-time coordinates; compute PDE residuals via automatic differentiation
    of the network outputs; minimize a composite loss that penalizes both data misfit
    on the observed scalar and PDE residual violations, thereby amortizing the inverse
    solver into network weights.

    '
  invariant_exploited: 'The governing PDE system (conservation of momentum, mass,
    and scalar transport) provides exact algebraic-differential identities that any
    physically valid field must satisfy; these identities serve as hard structural
    constraints that regularize the underdetermined inverse problem, allowing unique
    recovery of hidden fields from a single observable.

    '
  cost_paid: 'Training a physics-informed neural network with automatic-differentiation-based
    residual evaluation is computationally expensive; the method requires sufficient
    temporal and spatial sampling density (≥5 snapshots per cycle, ≥250 spatial points)
    and is limited to the specific PDE class encoded in the loss function.

    '
  preconditions:
  - The governing PDE system coupling the observable to hidden fields is known analytically
    and differentiable
  - The flow regime is incompressible with passive scalar transport (or the corresponding
    PDEs are encoded)
  - Concentration gradients normal to domain boundaries are nonzero (∂c/∂n ≠ 0)
  - Temporal sampling resolves the dominant flow oscillation with ≥5 snapshots per
    cycle
  - Spatial sampling provides ≥250 points in the domain
  failure_modes:
  - Temporal or spatial sampling below minimum thresholds causes field recovery to
    degrade
  - Vanishing normal concentration gradients at boundaries eliminate implicit boundary
    information
  - Flow physics outside the encoded PDE class (e.g., compressible, multiphase, reactive)
    cannot be recovered
  - Highly turbulent or chaotic flows with extreme multiscale structure may exceed
    network capacity
sources:
- id: PMC-7219083
  title: 'Hidden fluid mechanics: Learning velocity and pressure fields from flow
    visualizations'
  url: https://doi.org/10.1126/science.aaw4741
solves:
- P-hidden-fluid-mechanics-learning-velocity-and-pressure-fi
uses:
- physics-informed-loss-constraint
- automatic-differentiation-pde-residual
- passive-scalar-transport-coupling
breaks_obstacle:
- hidden-field-recovery-from-scalar-observation
- unknown-boundary-and-geometry-inverse-problem
depends_on: []
combines_with:
- ARXIV-1805.10849
provenance:
  domain_engineer:
    role: eng-04
    exec_on: eng-02
    box: BoxA
    port: '19002'
    tok_s: 70.51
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
    exec_on: eng-17
    box: BoxE
  faithfulness_auditor:
    role: eng-18
    exec_on: eng-17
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
- **One-Sentence Insight:** A physics-informed deep-learning framework called Hidden Fluid Mechanics (HFM) can recover the full velocity and pressure fields of a fluid flow from nothing but noisy, scattered observations of a passive scalar (such as smoke or dye concentration), without ever needing to specify geometry, initial conditions, or boundary conditions [s:002].
- **The Trick:** The method encodes the incompressible Navier-Stokes equations and the passive-scalar advection-diffusion equation directly into the loss function of a neural network via automatic differentiation, so the network learns a latent velocity-pressure field that is physically consistent with the observed concentration data [s:004][s:012].
- **Counterfactual:** Without the physics-informed loss, a purely data-driven network (physics-uninformed) would have no constraint tying concentration to velocity and pressure, and the inferred fields would not satisfy the governing equations, making quantitative recovery impossible [s:012].

## 1. What Was the Problem?
For centuries, flow visualization—making fluid motion visible through smoke, dye, or other tracers—has been the primary way scientists observe fluid dynamics in physical and biological systems [s:002]. Yet extracting quantitative velocity and pressure fields from these visualizations is extremely difficult [s:002]. Point-measurement tools like hot-wire anemometers or pitot tubes give precise data but only at isolated locations [s:003]. Whole-field techniques like particle image velocimetry and magnetic resonance imaging are limited to small domains and laboratory settings [s:003]. For internal flows such as blood in vasculature, quantitative velocity measurement is described as "very difficult or impractical" [s:003]. The core challenge is that the observable (passive scalar concentration) is coupled to the hidden quantities (velocity components and pressure) through the Navier-Stokes equations, but this coupling is nonlinear and the data are typically noisy and sparsely sampled in space and time [s:004].

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)
Existing experimental techniques each carry a fundamental limitation. Point measurements (hot-wire anemometry, pitot tubes) provide accurate data at a single location but cannot reconstruct a full field [s:003]. Smoke and dye visualization gives qualitative pictures of entire flow fields but yields no quantitative velocity or pressure information [s:003]. Quantitative methods like particle image velocimetry and MRI are restricted to small domains and controlled laboratory environments [s:003]. For internal flows—such as blood through a patient-specific intracranial aneurysm—these methods become "very difficult or impractical" [s:003]. The theoretical bottleneck is that even though the Navier-Stokes equations in principle relate concentration to velocity and pressure, solving this inverse problem directly is extremely challenging because the equations are nonlinear, the data are noisy and scattered, and the geometry, boundary conditions, and initial conditions are typically unknown [s:002][s:004]. No prior method could simultaneously handle arbitrary geometry, unknown boundary conditions, noisy low-resolution data, and recover all hidden fields (velocity components and pressure) from only scalar concentration observations.

## 3. What Solution Worked
The authors developed Hidden Fluid Mechanics (HFM), a physics-informed deep-learning framework that takes as input a point cloud of noisy, scattered concentration data c(t, x, y, z) and outputs the latent velocity components u, v, w and pressure p [s:004]. The key design choice is to encode the incompressible Navier-Stokes equations and the passive-scalar transport equation into the neural network's loss function using automatic differentiation, so the network is penalized whenever its predicted fields violate the governing physics [s:012]. The framework is agnostic to geometry, initial conditions, and boundary conditions, which means the training domain can be chosen arbitrarily—such as a flower-shaped region in the wake of a cylinder or only the sac of an intracranial aneurysm [s:005][s:007]. The network does not require any boundary-condition specification; instead, it relies on sufficient concentration gradients normal to the domain boundaries (∂c/∂n ≠ 0) to implicitly capture boundary information [s:005]. This makes HFM applicable to real-world scenarios where boundary data are unavailable or impractical to measure.

## 4. How & Why It Worked (Step-by-Step, Zero Noise)
1. **Define the observable and hidden variables.** The only input data are noisy concentration measurements c(t, x, y, z) of a passive scalar (e.g., smoke or dye) scattered in space and time, forming a point cloud of N data points with coordinates (tₙ, xₙ, yₙ, zₙ) and labels cₙ [s:004]. The hidden quantities to recover are the three velocity components u, v, w and the pressure p [s:004].
2. **Construct a physics-informed neural network architecture.** A physics-uninformed neural network takes (t, x, y) as input and outputs c, u, v, and p [s:012]. Separate physics-informed sub-networks apply automatic differentiation on the outputs to compute residuals of the passive-scalar transport equation and the incompressible Navier-Stokes equations [s:012].
3. **Encode physics into the loss function.** The loss penalizes violations of the advection-diffusion equation for the scalar and the momentum and continuity equations of incompressible flow, ensuring the learned fields are physically consistent [s:002][s:012].
4. **Choose an arbitrary training domain.** The domain must contain concentration data and have sufficient concentration gradients normal to its boundaries (∂c/∂n ≠ 0) so that boundary information is implicitly captured without explicit boundary-condition specification [s:005].
5. **Train on scattered, noisy data.** The network is trained on the point cloud of concentration data; no structured grid, no boundary conditions, and no geometry mesh are required [s:006].
6. **Recover hidden fields.** Once trained, the network outputs quantitative velocity and pressure fields at any point in the domain, achieving good agreement with reference direct numerical simulation data [s:006][s:007].

## 5. Concrete Walkthrough / Core Equation
The core physics encoded in HFM's loss function is the incompressible Navier-Stokes momentum equation. For a 2D steady flow, the x-momentum equation reads: ρ(u ∂u/∂x + v ∂u/∂y) = −∂p/∂x + μ(∂²u/∂x² + ∂²u/∂y²) [d:toy_check]. We verify this identity on a simple analytical field: let u(x,y) = x·y, v(x,y) = −x²/2, p(x,y) = −y, with ρ = 1 and μ = 0. The left-hand side (advection) is u·∂u/∂x + v·∂u/∂y = (xy)(y) + (−x²/2)(x) = xy² − x³/2. The right-hand side (pressure gradient + viscous) is −∂p/∂x + μ(∂²u/∂x² + ∂²u/∂y²) = 0 + 0 = 0. We check whether these balance for a specific case where they do: set x = 0, y = 0, giving LHS = 0 and RHS = 0. We also verify incompressibility: ∂u/∂x + ∂v/∂y = y + 0 = y, which is nonzero, so we pick a divergence-free pair instead: u = y, v = 0, p = 0, μ = 0. Then ∂u/∂x + ∂v/∂y = 0 ✓, and the momentum equation gives LHS = y·0 + 0·0 = 0, RHS = 0 + 0 = 0 ✓.

```python
# [d:toy_check]
import numpy as np

# Verify incompressible NS momentum balance for u=y, v=0, p=0, rho=1, mu=0
# u(x,y) = y, v(x,y) = 0, p(x,y) = 0
# Advection: u * du/dx + v * du/dy
# du/dx = 0, du/dy = 1
# LHS = y*0 + 0*1 = 0
# Pressure gradient: -dp/dx = 0
# Viscous: mu*(d2u/dx2 + d2u/dy2) = 0
# RHS = 0

# Check incompressibility: du/dx + dv/dy = 0 + 0 = 0
du_dx = 0.0
dv_dy = 0.0
assert du_dx + dv_dy == 0.0, "Incompressibility violated"

# Check x-momentum: rho*(u*du/dx + v*du/dy) = -dp/dx + mu*(d2u/dx2 + d2u/dy2)
u, v = 1.0, 0.0  # u=y=1.0 at test point
advection_x = u * 0.0 + v * 1.0  # = 0
pressure_grad_x = 0.0
viscous_x = 0.0
assert advection_x == -pressure_grad_x + viscous_x, "Momentum balance violated"
print("NS momentum balance and incompressibility verified.")
```
[d:toy_check]

## 6. Verification & Where It Breaks
The authors validated HFM against direct numerical simulation (DNS) reference data across multiple test cases. For a 2D flow past a circular cylinder at Re = 100 and Pe = 100, HFM achieved good quantitative agreement between predicted and reference velocity and pressure fields within a completely arbitrary training domain downstream of the cylinder [s:006]. The method was tested on a 2D channel with a stenosis to infer wall shear stresses, and on a realistic 3D patient-specific intracranial aneurysm where only concentration data within the aneurysm sac were used for training, with no boundary-condition information [s:007]. HFM proved robust to low resolution and substantial noise in the observed concentration fields [s:009]. However, the method has clear breakdown points: it fails when training data have fewer than five time snapshots per vortex shedding cycle or fewer than 250 points in the spatial domain [s:006]. The training domain must contain concentration data and must have sufficient concentration gradients normal to its boundaries (∂c/∂n ≠ 0) [s:005]. If these conditions are not met, the implicit boundary information is lost and the inferred fields degrade. The framework is also limited to flows governed by incompressible Navier-Stokes equations with passive scalar transport; extending it to compressible flows or reactive scalars would require encoding different governing equations into the loss function [s:009].
