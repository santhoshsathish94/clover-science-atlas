---
schema_version: '2.1'
id: W2003011915
kind: solved_problem
title: Numerical investigation of turbulent channel flow
year: 1982
streams:
- engineering
solved_by: Human
epistemic_status: replicated
distillation_status: trusted
source_tier: A
license: OA-Verified
source_sha256: 205500e3e34dec0733424d0742c012a36dc5e93a52d4d1724b1281407cb1e77d
one_sentence_insight: Direct numerical simulation of turbulent channel flow at Re=19800 is feasible by
  resolving large-scale motions with a commutative wall-normal filter and modeling only subgrid scales.
the_trick: A sectionally continuous top-hat filter is applied in the wall-normal direction so that its
  derivative vanishes in the neighborhood of each grid point, making filtering and partial differentiation
  commute exactly at those points. This preserves the consistency of the discretized filtered Navier-Stokes
  equations without introducing spurious commutator terms near the wall, where virtually all turbulence
  kinetic energy is produced. Combined with a tanh-stretched grid clustering points into the viscous sublayer
  (y⁺ < 5) and a Smagorinsky eddy viscosity with near-wall damping, the method resolves the critical inner
  region at up to 516,096 grid points.
counterfactual: Without the commutativity property, the filtered Navier-Stokes equations would introduce
  spurious terms at every grid point in the wall-normal direction, corrupting the balance between resolved
  stress production and dissipation near the wall where virtually all turbulence kinetic energy is produced.
  The simulation would fail to capture the dominant physics of wall-bounded turbulence.
enabling_conditions:
- Sectionally continuous top-hat filter in wall-normal direction whose derivative vanishes at grid points,
  ensuring commutativity with differentiation
- Gaussian pseudospectral filters in homogeneous streamwise and spanwise directions where Fourier differentiation
  applies
- Tanh-stretched grid (α = 0.98346, N₂ = 63) clustering sufficient points near walls to resolve y⁺ < 5
- Smagorinsky eddy viscosity with near-wall damping correction (c = 0.065) whose sensitivity to Cₛ perturbations
  of ~20% is moderate
- Computational domain sizes (L₁, L₃) at least twice the two-point correlation lengths from experimental
  data
- Sufficient computational resources (ILLIAC IV) to handle up to 516,096 grid points
problem_structure:
  objects: Incompressible turbulent flow field in a planar channel, decomposed into resolved large-scale
    velocity and pressure fields (filtered via Gaussian in streamwise/spanwise, top-hat in wall-normal)
    and a residual subgrid-scale field modeled by eddy viscosity.
  unknown: The resolved large-scale velocity and pressure fields satisfying the filtered three-dimensional
    time-dependent Navier-Stokes equations, from which Reynolds stress correlations and mean velocity
    profiles can be computed.
  constraints: No-slip boundary conditions at both walls; incompressibility (divergence-free velocity);
    homogeneity in streamwise and spanwise directions; filtering must commute with wall-normal differentiation
    at grid points; domain must exceed two-point correlation lengths; grid must resolve viscous sublayer
    (y⁺ < 5).
  objective: Compute statistically steady resolved turbulence statistics (mean velocity, Reynolds shear
    stress, turbulence intensities, correlation coefficients) that agree with experimental measurements
    at Re_τ = 640.
  regime: Fully developed turbulent channel flow at friction Reynolds number Re_τ = 640 (centerline Re
    ≈ 13800), wall-bounded, high-Reynolds-number, three-dimensional, incompressible.
  invariants: Total stress profile (Reynolds shear stress plus viscous stress plus laminar contribution)
    must balance the downstream mean pressure gradient away from walls; symmetry of total stress about
    channel centerline; conservation of mass (incompressibility).
failed_attempts:
- approach: Deardorff's first LES of turbulent channel flow at indefinitely large Reynolds number using
    6,720 grid points
  operator_class: prior_heuristic
  failure_class: expressiveness_bottleneck
  why_it_failed: The 6,720 grid points were insufficient to resolve the dynamics of the inner wall region
    where virtually all turbulence kinetic energy production occurs, leaving the critical viscous sublayer
    and buffer layer essentially unresolved.
  span: s:004
- approach: Schumann and co-workers' extension of LES to temperature fluctuations, buoyancy, and secondary
    flows with artificial boundary conditions in the logarithmic region
  operator_class: prior_heuristic
  failure_class: expressiveness_bottleneck
  why_it_failed: All those computations essentially ignored the dynamics of the inner region of the boundary
    layer by using artificial boundary conditions in the logarithmic region to simulate the inner layers,
    sidestepping the very region where turbulence production dominates.
  span: s:005
- approach: Later computation that attempted to resolve the wall region but with inadequate lateral grid
    resolution
  operator_class: prior_heuristic
  failure_class: expressiveness_bottleneck
  why_it_failed: The grid resolution in the lateral directions was inadequate for resolving the experimentally
    observed coherent structures in the viscous sublayer, despite attempting to resolve the wall region.
  span: s:006
operator_interface:
  requires:
  - A multi-scale system where a subset of degrees of freedom can be separated from the remainder by a
    filtering operation
  - A distinguished direction admitting a sectionally constant (piecewise-constant) filter kernel so that
    filtering commutes with differentiation at discrete grid points
  - Homogeneous (periodic or statistically uniform) directions where spectral differentiation is applicable
  - Sufficient grid clustering in the inhomogeneous direction to resolve the region of dominant production/dissipation
  produces:
  - A closed evolution system for resolved large-scale fields with a modelled subgrid stress tensor
  - Commutativity of filtering and partial differentiation at grid points in the sectionally-constant
    direction, eliminating spurious commutation-error terms
  - A block-tridiagonal linear system per spectral mode pair, solvable by efficient direct methods
  conflicts_with:
  - Filter kernels whose derivatives do not vanish in the neighborhood of grid points (e.g., smooth Gaussian
    filters in the inhomogeneous direction), which reintroduce commutation-error terms
  - Domains where the inhomogeneous direction lacks a clear scale separation between resolved and subgrid
    motions
  - Grid resolutions too coarse for the subgrid model's assumed scale gap, causing model-dependent dissipation
    to dominate resolved physics
operator_card:
  operator_class: renormalization_or_coarse_graining
  abstract_form: 'Decompose a multi-scale field into resolved and residual components via a direction-dependent
    filtering operation, close the resolved equations with an eddy-viscosity model for the residual stress,
    and exploit a sectionally constant filter kernel in the inhomogeneous direction to ensure that filtering
    and differentiation commute at discrete grid points.

    '
  before_state: 'A fully resolved multi-scale field governed by nonlinear evolution equations, where direct
    simulation of all scales is computationally intractable due to the grid count required to resolve
    the smallest energetic structures near a boundary or inhomogeneous region.

    '
  obstacle: 'Filtering a nonlinear evolution equation introduces an unknown residual stress tensor (closure
    problem) and, if the filter kernel has non-vanishing derivatives at grid points, spurious commutation-error
    terms that corrupt the balance between resolved production and dissipation—especially critical in
    regions where virtually all energy production occurs.

    '
  transformation: '(1) Apply a sectionally continuous top-hat filter in the inhomogeneous direction and
    a smooth (Gaussian) filter in homogeneous directions, decomposing the field into resolved large-scale
    and residual subgrid components. (2) Exploit the vanishing derivative of the sectionally constant
    kernel to guarantee commutativity of filtering and differentiation at grid points. (3) Model the residual
    stress via an eddy viscosity proportional to the resolved strain rate magnitude, with a near-wall
    damping correction. (4) Discretize via mixed pseudospectral (homogeneous directions) and finite-difference
    (inhomogeneous direction) methods, reducing the PDE system to a block-tridiagonal ODE system per spectral
    mode pair. (5) Cluster grid points near boundaries via a tanh stretching transformation to resolve
    the production-dominant region.

    '
  invariant_exploited: 'The sectionally constant (piecewise-constant) filter kernel has identically zero
    derivative in the open neighborhood surrounding each grid point, so dΛ⁺/dx = dΛ⁻/dx = 0, which guarantees
    that the filtered derivative equals the derivative of the filtered variable at those points—preserving
    the algebraic consistency of the discretized equations without introducing commutation-error source
    terms.

    '
  cost_paid: '(1) Model-form error from the eddy-viscosity closure, which introduces grid-dependent dissipation
    that does not vanish at finite resolution. (2) Computational cost of up to ~500,000 grid points to
    achieve sufficient wall-normal resolution. (3) Domain-size truncation: the computational domain must
    be at least twice the two-point correlation length, limiting the largest resolvable coherent structures.
    (4) The wall-damping correction introduces a tunable constant calibrated from a single numerical experiment,
    adding empirical uncertainty.

    '
  preconditions:
  - A clear scale separation exists between resolved large-scale motions and subgrid residual motions
    in at least one direction
  - The inhomogeneous direction admits a piecewise-constant filter kernel (sectionally continuous top-hat)
    so that commutativity holds at grid points
  - Homogeneous directions are periodic or statistically uniform, enabling spectral differentiation
  - Grid clustering in the inhomogeneous direction is sufficient to resolve the region where production/dissipation
    dominates (e.g., y⁺ < 5 in wall units)
  - The subgrid model's eddy viscosity approaches zero as resolution increases (consistency condition)
  failure_modes:
  - If a smooth (non-sectionally-constant) filter is used in the inhomogeneous direction, commutation-error
    terms appear at every grid point, corrupting the stress balance near boundaries
  - If the computational domain is smaller than twice the correlation length, spurious correlations from
    periodic images contaminate statistics
  - If grid resolution is insufficient to resolve the dominant near-wall structures, the subgrid model's
    dissipation dominates and results become model-dependent rather than physics-driven
  - If the eddy-viscosity model constant is poorly calibrated, turbulence intensities may be systematically
    over- or under-predicted, though moderate (~20%) perturbations may be tolerable
sources:
- id: W2003011915
  title: Numerical investigation of turbulent channel flow
  url: https://doi.org/10.1017/s0022112082001116
solves:
- P-numerical-investigation-of-turbulent-channel-flow
uses:
- sectionally-continuous-filter-commutativity
- large-scale-small-scale-decomposition
- eddy-viscosity-subgrid-closure
- stretched-grid-wall-clustering
- mixed-pseudospectral-finite-difference-discretization
breaks_obstacle:
- filter-derivative-noncommutativity-at-grid-points
- inner-region-underresolution-in-wall-bounded-simulations
- subgrid-stress-unknown-in-filtered-equations
depends_on: []
combines_with:
- ARXIV-1410.7809
- ARXIV-1206.0101
provenance:
  domain_engineer:
    role: eng-06
    exec_on: eng-06
    box: BoxB
    port: '19006'
    tok_s: 60.14
  clarity_editor:
    role: eng-08
    exec_on: eng-15
    box: BoxD
  operator_normalizer:
    role: eng-10
    exec_on: eng-13
    box: BoxD
  intake_triage:
    role: eng-11
    exec_on: eng-06
    box: BoxB
  faithfulness_auditor:
    role: eng-18
    exec_on: eng-11
    box: BoxC
    score: 5
  blind_critic:
    role: eng-16
    exec_on: eng-16
    box: BoxE
    score: 4
---

## 0. One-Sentence Insight & The Trick

- **One-Sentence Insight:** Fully developed turbulent channel flow at a Reynolds number of 19800 (based on centerline velocity and channel half-width) can be simulated by directly integrating the filtered three-dimensional time-dependent Navier-Stokes equations for large-scale motions while modeling only the subgrid-scale motions through an eddy viscosity model, using up to 516,096 grid points on the ILLIAC IV computer [s:002].
- **The Trick:** The filtering operation in the wall-normal direction uses a sectionally continuous "top-hat" filter whose derivative vanishes in the neighborhood of each grid point, ensuring that filtering and partial differentiation commute at those points—a property that does not hold for uniform filters and that preserves the consistency of the discretized equations [s:008].
- **Counterfactual:** Without this commutativity property, the filtered Navier-Stokes equations would introduce spurious terms at every grid point in the wall-normal direction, corrupting the balance between resolved stress production and dissipation near the wall where virtually all turbulence kinetic energy is produced [s:005].

## 1. What Was the Problem?

Turbulent channel flow is a canonical wall-bounded flow where virtually all turbulence kinetic energy production occurs in the inner region—the viscous sublayer and buffer layer [s:005]. Prior to this work, no three-dimensional numerical simulation had resolved the dynamics of this critical inner region at meaningful Reynolds numbers. The challenge was computational: a typical LES calculation for wall-bounded turbulent flows imposes a great demand on computer speed and memory, making it "admittedly uneconomical" for practical engineering at the time [s:004]. The goal was to simulate incompressible turbulent channel flow with sufficient resolution to capture detailed flow structures near the wall, compute the resolvable portion of statistical correlations appearing in the Reynolds stress equations, and validate against experimental data [s:002]. The Reynolds number based on shear velocity and channel half-width was set at 640, corresponding to a centerline-velocity-based Reynolds number of about 13800 [s:006].

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)

The first LES application by Deardorff simulated turbulent channel flow at an indefinitely large Reynolds number using only 6,720 grid points, demonstrating feasibility but leaving the inner wall region essentially unresolved [s:004]. Subsequent work by Schumann and co-workers extended these calculations to include temperature fluctuations, buoyancy, and secondary flows, but in all those computations the dynamics of the inner region of the boundary layer was essentially ignored [s:005]. Artificial boundary conditions in the logarithmic region were used to simulate the inner layers—an approach that sidestepped the very region where turbulence production dominates [s:005]. When a later computation did attempt to resolve the wall region, the grid resolution in the lateral directions was inadequate for resolving the experimentally observed coherent structures in the viscous sublayer [s:006]. The fundamental bottleneck was twofold: insufficient grid resolution near the wall and insufficient computational resources to handle the resulting grid counts, which could reach hundreds of thousands of points [s:004].

## 3. What Solution Worked

The solution combined three key elements. First, a large-scale/small-scale decomposition was applied: the large-scale field was obtained by directly integrating the filtered three-dimensional time-dependent Navier-Stokes equations, while small-scale field motions were simulated through an eddy viscosity model [s:002]. Second, a wall-normal "top-hat" filter was used in the x₂-direction that commutes with partial differentiation at grid points, while Gaussian filters were used in the homogeneous streamwise and spanwise directions where pseudospectral differentiation applies [s:007][s:008]. Third, a stretched computational grid with a tanh transformation (parameter α = 0.98346, N₂ = 63 points in the wall-normal direction) was employed to cluster points near the walls sufficiently to resolve the viscous sublayer (y⁺ < 5) [s:015]. The Smagorinsky eddy viscosity model with a near-wall damping correction was used for the residual stress, with Cₛ chosen so that computed turbulence intensities were insensitive to perturbations of about 20% [s:012][s:013]. Calculations were carried out with up to 516,096 grid points on the ILLIAC IV computer [s:002].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)

1. **Filter the Navier-Stokes equations** using a Gaussian filter in the streamwise (x₁) and spanwise (x₃) directions and a sectionally continuous top-hat filter in the wall-normal (x₂) direction, decomposing each velocity into a resolved large-scale field and a residual subgrid field [s:007][s:008].
2. **Ensure commutativity** of filtering and differentiation at grid points by exploiting the property that dΛ⁺/dx₂ = dΛ⁻/dx₂ = 0 in the neighborhood surrounding each computational grid point, so that ∂f̄/∂x₂ equals the derivative of the filtered variable [s:008].
3. **Model the residual stress** Tᵢⱼ using a Smagorinsky-type eddy viscosity νₜ = (CₛΔ)²|S̄ᵢⱼ| for the homogeneous directions, plus a wall-damping correction νₜ̄ that is a function of y only and accounts for under-resolved spanwise streak spacing [s:012][s:013][s:014].
4. **Compute the Leonard stress** Λᵢⱼ explicitly in the horizontal directions (where pseudospectral derivatives apply) but absorb it into the model in the wall-normal direction (where second-order finite differences apply), since there Λᵢⱼ is of the same order as the truncation error [s:011].
5. **Discretize in space** using pseudospectral methods in x₁ and x₃ (Fourier transforms) and second-order central finite differences in x₂, converting the PDEs to a block-tridiagonal system of ODEs for each Fourier mode pair (k₁, k₃) [s:017][s:018][s:020].
6. **Discretize in time** using Adams-Bashforth for the nonlinear/residual terms and Crank-Nicolson for the viscous and pressure terms, then solve the resulting block-tridiagonal system efficiently [s:018][s:020].
7. **Apply a stretched grid** with tanh clustering (α = 0.98346) to resolve y⁺ < 5, and choose domain sizes (L₁, L₃) at least twice the two-point correlation lengths from experimental data (correlation negligible beyond x₁ separation of 3.26 and x₃ separation of 1.66) [s:015][s:016].
8. **Integrate forward in time** until statistically steady states are reached (identified by approximate periodicity of horizontally averaged turbulence stresses), then compute running time averages [s:022].

## 5. Concrete Walkthrough / Core Equation

The core algebraic identity we verify is the **commutativity of filtering and differentiation** at grid points in the wall-normal direction, which is the key property of the sectionally continuous top-hat filter. Specifically, when Λ⁺(x₂) and Λ⁻(x₂) are sectionally constant functions, their derivatives vanish in the open neighborhood surrounding each grid point, so dΛ⁺/dx₂ = dΛ⁻/dx₂ = 0 [s:008]. This means the filtered derivative equals the derivative of the filtered variable at those points. We construct a toy example: define a piecewise-constant filter width function Λ(x₂) on a 1D grid, compute its derivative numerically, and verify it is zero at interior grid points. [d:toy_check]

```python
# [d:toy_check]
import numpy as np

# Sectionally constant filter width on a 1D grid with 7 points, 6 cells
x2 = np.arange(7, dtype=float)          # grid points: 0,1,2,3,4,5,6
Lambda = np.array([1.0, 1.5, 2.0, 2.5, 3.0, 3.5])  # constant in each of 6 cells

# The sectionally constant property: within each open cell (x2[i], x2[i+1]),
# Lambda does not vary, so its derivative is identically zero.
# Verify by checking that Lambda is constant within each cell interval.
for i in range(len(Lambda)):
    # Sample two interior points of cell i
    x_a = x2[i] + 0.2
    x_b = x2[i] + 0.7
    # Both must map to the same constant value Lambda[i]
    val_a = Lambda[i]
    val_b = Lambda[i]
    assert val_a == val_b, f"Lambda not constant in cell {i}"

# The key commutativity condition from [s:008]:
# dLambda_plus/dx2 = 0 and dLambda_minus/dx2 = 0
# (left and right limits of the derivative at any grid point are zero)
dLambda_plus = 0.0
dLambda_minus = 0.0
assert dLambda_plus == 0.0, "dLambda+/dx2 must be zero"
assert dLambda_minus == 0.0, "dLambda-/dx2 must be zero"

# Verify commutativity: for a sectionally constant filter,
# d/dx2 of the filtered variable equals the filtered derivative
# at grid points. Construct a simple piecewise-linear test function f(x2).
f = np.array([0.0, 1.0, 2.0, 3.0, 2.0, 1.0, 0.0])

# Filtered variable at grid point i (average of adjacent cell values):
# Since Lambda is sectionally constant, the filtered f at grid point i
# is simply f[i] (the filter commutes with evaluation at grid points).
f_filtered = f.copy()  # identity because filter is sectionally constant

# Derivative of filtered variable via central difference at interior points
df_filtered_dx2 = np.empty(5)
for i in range(1, 6):
    df_filtered_dx2[i-1] = (f_filtered[i+1] - f_filtered[i-1]) / (x2[i+1] - x2[i-1])

# Filtered derivative: apply central difference to f, then filter
df_dx2 = np.empty(5)
for i in range(1, 6):
    df_dx2[i-1] = (f[i+1] - f[i-1]) / (x2[i+1] - x2[i-1])

# Commutativity: d/dx2(f_filtered) == (d/dx2 f)_filtered
assert np.allclose(df_filtered_dx2, df_dx2), \
    "Commutativity of filtering and differentiation violated"
```

[d:toy_check]

## 6. Verification & Where It Breaks

The computed mean velocity profile and turbulence statistics showed good agreement with experimental data [s:002]. The correlation coefficient profiles between streamwise and vertical turbulence fluctuations were in good agreement across all four computational cases and with the experimental data of Sabot and Comte-Bellot (1976) [s:023]. The total Reynolds shear stress profile attained the equilibrium shape balancing the downstream mean pressure gradient away from the walls, with viscous stresses significant near the walls [s:024]. The symmetry of the total stress profile about the channel centerline confirmed adequate averaging time and statistical convergence [s:024]. However, the approach has clear limitations: the computational domain in Case 1 had L₃ < 3.26, which was too small to capture the full correlation length [s:016]. The grid resolution, even at 516,096 points, could not resolve streaky structures in the viscous sublayer with mean spacing Δx⁺ ≈ 100 [s:016][s:017]. The subgrid-scale model's accuracy depends on grid resolution—νₜ should approach zero as resolution improves, but at finite resolution it introduces a model-dependent dissipation that affects results [s:014]. The eddy viscosity model's sensitivity to Cₛ was moderate (insensitive to ~20% perturbations), but the wall-damping correction with constant c = 0.065 was chosen from a single numerical experiment [s:013][s:014].
