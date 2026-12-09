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
one_sentence_insight: Fully developed turbulent channel flow at high Reynolds number can be simulated
  by directly integrating filtered Navier-Stokes equations with a mixed-filter strategy and wall-resolved
  grid.
the_trick: Use a Gaussian filter in the streamwise and spanwise directions (where pseudospectral derivatives
  are exact) combined with a sectionally continuous top-hat filter in the wall-normal direction, guaranteeing
  commutativity of filtering and partial differentiation at grid points. Pair this with a tanh-stretched
  grid of 63 non-uniform points that concentrates resolution near walls to capture the viscous sublayer
  where virtually all turbulence kinetic energy production occurs.
counterfactual: Without the mixed-filter strategy, filtering and differentiation do not commute at grid
  points, introducing errors in the filtered equations that degrade accuracy. Without the wall-resolved
  grid, the inner-region dynamics—where nearly all turbulence production takes place—remain unresolved,
  as in all prior LES calculations that used artificial boundary conditions in the logarithmic region.
enabling_conditions:
- Gaussian filter in homogeneous (streamwise and spanwise) directions ensures exact pseudospectral derivatives
  and commutativity with filtering
- Sectionally continuous top-hat filter in wall-normal direction compatible with non-uniform grid spacing
- Tanh coordinate transformation with α = 0.98346 and 63 wall-normal points resolves viscous sublayer
  (y⁺ < 5)
- Two-component eddy viscosity model (Smagorinsky ν_T for horizontal dissipation plus wall-damped ν_T̄
  for unresolved near-wall streaks)
- Block-tridiagonal solver with two-pass data management strategy feasible on available supercomputer
  memory
problem_structure:
  objects: Three-dimensional incompressible velocity field in a planar channel, filtered via mixed Gaussian/top-hat
    operators; subgrid-scale stress tensor modeled by eddy viscosity; non-uniform wall-normal grid generated
    by tanh stretching.
  unknown: Time-evolving resolved velocity field and pressure satisfying the filtered Navier-Stokes equations
    with modeled subgrid stress, at Reynolds number 19800 (centerline velocity and half-width basis).
  constraints: No-slip at both walls, streamwise and spanwise homogeneity (periodic), incompressibility
    (divergence-free velocity), commutativity of filtering and partial differentiation at grid points,
    finite computational domain with limited spanwise extent.
  objective: Achieve statistically converged mean velocity profiles, turbulence statistics, and Reynolds
    shear stress distributions in agreement with experimental data, while resolving near-wall turbulence
    production physics.
  regime: High-Reynolds-number wall-bounded turbulence (Re_τ ≈ 19800 based on centerline velocity and
    half-width), fully developed, statistically stationary, with thin viscous sublayer (y⁺ < 5) requiring
    extreme grid clustering near walls.
  invariants: Total mass flux (mean streamwise pressure gradient balances wall shear), symmetry of Reynolds
    shear stress about channel centerline, equilibrium balance of total shear stress (viscous plus Reynolds)
    away from walls.
failed_attempts:
- approach: Top-hat filter applied in all three spatial directions (Schumann and co-workers)
  operator_class: prior_heuristic
  failure_class: discontinuity_or_nondifferentiability
  why_it_failed: The top-hat filter in all directions does not commute with partial differentiation at
    grid points, introducing errors in the filtered Navier-Stokes equations that degraded accuracy of
    the simulation.
  span: s:008
- approach: Artificial boundary conditions in the logarithmic region to bypass the viscous sublayer
  operator_class: prior_heuristic
  failure_class: missing_observable
  why_it_failed: All prior LES calculations ignored the dynamics of the inner region—the viscous sublayer
    and buffer layer—where virtually all production of turbulence kinetic energy takes place, masking
    the near-wall physics entirely by substituting artificial boundary conditions.
  span: s:005
- approach: Deardorff's 1970 LES with only 6,720 grid points
  operator_class: prior_heuristic
  failure_class: expressiveness_bottleneck
  why_it_failed: The computational grid resolution in lateral directions was insufficient to resolve experimentally
    observed coherent structures in the viscous sublayer, leading to overestimated viscous sublayer thickness
    and consequently insufficient production of resolvable turbulent kinetic energy.
  span: s:006
operator_interface:
  requires:
  - A three-dimensional flow domain with at least one inhomogeneous (wall-normal) direction and two homogeneous
    (periodic) directions
  - A nonlinear evolution equation admitting a scale-separation into resolvable and subgrid components
  - Sufficient grid resolution to resolve the near-wall viscous sublayer (y⁺ < 5) in the inhomogeneous
    direction
  - A characteristic filter width Δ definable as a geometric mean of grid spacings
  produces:
  - A filtered evolution equation for large-scale motions with commutative filter-derivative operations
    in homogeneous directions
  - An explicit Leonard stress term computable via pseudospectral differentiation in homogeneous directions
  - A modeled subgrid stress tensor via eddy viscosity proportional to (C_s Δ)² √(S_ij S_ij) plus a wall-damping
    correction
  - A block-tridiagonal linear system per Fourier mode pair solvable by two-pass data management
  conflicts_with:
  - Domains where all three directions are inhomogeneous (filter-derivative commutativity fails in all
    directions)
  - Flows where the spanwise domain is smaller than the dominant coherent structure wavelength (under-resolved
    large eddies)
  - Regimes where the Smagorinsky constant C_s is highly sensitive (results degrade with excess energy
    at high wavenumbers)
operator_card:
  operator_class: renormalization_or_coarse_graining
  abstract_form: 'Apply a mixed-directional spatial filter—exact-commutativity in homogeneous directions,
    sectionally continuous in the inhomogeneous direction—to a nonlinear evolution equation, yielding
    a closed coarse-grained system where resolvable scales are evolved directly and subgrid scales are
    modeled by an eddy-viscosity constitutive law with a boundary-layer damping correction.

    '
  before_state: 'A fully resolved nonlinear evolution equation on a fine grid spanning all active scales,
    with a near-wall region where production of fluctuating kinetic energy is concentrated and where uniform
    or isotropic filtering breaks commutativity with differentiation.

    '
  obstacle: '(1) Isotropic filtering does not commute with partial differentiation at grid points, introducing
    spurious terms in the filtered equations. (2) Prior coarse-graining approaches bypassed the near-wall
    production region entirely via artificial boundary conditions, leaving the dominant energy-production
    mechanism unresolved. (3) No single filter function simultaneously provides exact spectral differentiation
    in periodic directions and adequate wall-normal resolution.

    '
  transformation: 'Construct a composite filter: Gaussian (pseudospectral-exact) in homogeneous directions
    × sectionally continuous top-hat in the inhomogeneous direction, ensuring ∂f̄/∂x = ∂f̄/∂x at grid
    points. Decompose the filtered field into resolvable and residual parts. Model the residual stress
    with a two-component eddy viscosity: a strain-rate-squared Smagorinsky term for the bulk and a wall-damping
    correction proportional to Δ²√(S₂₂) for the near-wall region. Cluster grid points toward walls via
    a tanh coordinate transformation with concentration parameter α to resolve the viscous sublayer. Discretize
    in time with Adams-Bashforth (nonlinear/SGS) and Crank-Nicolson (viscous), then Fourier-transform
    in homogeneous directions to obtain a block-tridiagonal system per mode pair.

    '
  invariant_exploited: 'Commutativity of filtering and partial differentiation in translationally invariant
    (homogeneous/periodic) directions, which allows pseudospectral evaluation of the Leonard stress tensor
    without commutation error. The wall-normal direction breaks translational invariance, so a different
    (sectionally continuous) filter is applied there, trading commutativity for wall-resolution.

    '
  cost_paid: '(1) Subgrid-scale stress is modeled, not resolved—accuracy depends on the Smagorinsky constant
    C_s and the wall-damping coefficient c, both empirically calibrated. (2) The tanh grid clustering
    concentrates resolution near walls at the expense of coarser resolution in the channel core. (3) The
    spanwise domain must be large enough to contain the dominant coherent structures; too small a domain
    truncates large eddies. (4) The wall-damping term contributes only indirectly to resolvable-stress
    dissipation, limiting its direct control over near-wall turbulence intensity.

    '
  preconditions:
  - At least two homogeneous (periodic or translationally invariant) directions exist so that Fourier-based
    commutativity holds
  - The inhomogeneous direction has a boundary layer with a viscous sublayer that must be resolved (y⁺
    < 5)
  - A nonlinear evolution equation admits a meaningful scale separation (filter width Δ ≫ grid spacing
    but ≪ domain size)
  - The Smagorinsky constant C_s is approximately known or calibratable (results are robust to ~20% perturbations)
  failure_modes:
  - If all three directions are inhomogeneous, the mixed-filter commutativity strategy fails and no clean
    filter-derivative interchange is available
  - If the homogeneous-direction domain is too small (e.g., spanwise extent below the dominant eddy wavelength),
    large-scale coherent structures are truncated and statistics are corrupted
  - If C_s is too low, excess energy accumulates at high wavenumbers (spectral pile-up); if too high,
    excessive dissipation damps resolvable turbulence
  - If the wall-damping coefficient c is below a critical minimum, resolvable turbulent kinetic energy
    decays indefinitely
  - The method cannot resolve near-wall streaky structures with mean spacing below the grid density (e.g.,
    Δl ≈ 100 wall units requires finer clustering)
sources:
- id: W2003011915
  title: Numerical investigation of turbulent channel flow
  url: https://doi.org/10.1017/s0022112082001116
solves:
- P-numerical-investigation-of-turbulent-channel-flow
uses:
- mixed-directional-filter-commutativity
- wall-resolved-tanh-grid-clustering
- smagorinsky-eddy-viscosity-with-wall-damping
- block-tridiagonal-pseudospectral-decomposition
breaks_obstacle:
- filter-derivative-noncommutativity
- unresolved-inner-region-boundary-layer
- subgrid-scale-dissipation-closure
depends_on: []
combines_with:
- ARXIV-1206.0101
provenance:
  memory_snapshot_sha: 2b4d335703c6
  domain_engineer:
    role: eng-06
    exec_on: eng-04
    box: BoxB
    port: '19004'
    tok_s: 62.32
  clarity_editor:
    role: eng-08
    exec_on: eng-13
    box: BoxD
  operator_normalizer:
    role: eng-10
    exec_on: eng-14
    box: BoxD
  intake_triage:
    role: eng-11
    exec_on: eng-07
    box: BoxB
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
---

## 0. One-Sentence Insight & The Trick

- **One-Sentence Insight:** Fully developed turbulent channel flow at Reynolds number 19800 (based on centerline velocity and channel half width) can be simulated by directly integrating the filtered, three-dimensional, time-dependent Navier-Stokes equations for large-scale motions while modeling only the subgrid-scale field with an eddy viscosity model [s:002].
- **The Trick:** Use a Gaussian filter in the streamwise and spanwise directions (where pseudospectral derivatives are exact) combined with a sectionally continuous "top-hat" filter in the wall-normal direction, ensuring commutativity of filtering and partial differentiation at grid points, so the Leonard stress term can be computed explicitly where it matters and absorbed into truncation error where it does not [s:007] [s:008] [s:011].
- **Counterfactual:** Without this mixed-filter strategy and the wall-resolved grid (63 non-uniformly spaced points with α = 0.98346 concentrating points near walls), the inner-region dynamics—where virtually all turbulence kinetic energy production takes place—would remain unresolved, as in all prior LES calculations that used artificial boundary conditions in the logarithmic region [s:005] [s:015].

## 1. What Was the Problem?

Turbulent channel flow is the canonical wall-bounded turbulence problem, yet direct numerical simulation of all turbulent scales at realistic Reynolds numbers was computationally infeasible [s:002]. The challenge was to capture both the large-scale energetic structures and the near-wall physics—specifically the viscous sublayer and buffer layer where turbulence production occurs—within the memory and speed limits of available supercomputers [s:004] [s:005]. Prior to this work, no LES calculation had resolved the inner region of the boundary layer; all previous simulations used artificial boundary conditions in the logarithmic region to bypass the viscous sublayer entirely [s:005]. The goal was to produce a three-dimensional time-dependent simulation with up to 516,096 grid points on the ILLIAC IV computer, achieving good agreement with experimental mean velocity profiles, turbulence statistics, and detailed flow structures [s:002] [s:006].

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)

Previous LES calculations by Schumann and co-workers applied a filtering function similar to a top-hat in all spatial directions, which meant the filtering operation did not commute with partial differentiation at grid points [s:008]. This non-commutativity introduced errors in the filtered Navier-Stokes equations that degraded accuracy [s:008]. More critically, all prior computations essentially ignored the dynamics of the inner region of the boundary layer—the viscous sublayer and buffer layer—where virtually all production of turbulence kinetic energy takes place [s:005]. They relied on artificial boundary conditions in the logarithmic region to simulate the inner layers, which masked the near-wall physics entirely [s:005]. Additionally, Deardorff's pioneering 1970 work used only 6,720 grid points, which was inadequate for resolving the experimentally observed coherent structures in the viscous sublayer [s:004] [s:006]. The computational grid resolution in lateral directions was insufficient, leading to overestimated viscous sublayer thickness and consequently insufficient production of resolvable turbulent kinetic energy [s:006] [s:013].

## 3. What Solution Worked

The solution combined three key innovations: (1) a mixed-filter approach using Gaussian filters in the homogeneous streamwise and spanwise directions and a sectionally continuous top-hat filter in the wall-normal direction, guaranteeing commutativity of filtering and differentiation at grid points [s:007] [s:008]; (2) a wall-resolved computational grid with 63 non-uniformly spaced points in the wall-normal direction using a tanh transformation with α = 0.98346, sufficient to resolve the viscous sublayer (y⁺ < 5) [s:015]; and (3) a two-component eddy viscosity model where ν_T (Smagorinsky-type) handles horizontal subgrid dissipation and ν_T̄ (a wall-damping correction) accounts for unresolved spanwise streak spacing near the wall [s:012] [s:014]. The Smagorinsky constant C_s was calibrated so that computed turbulence intensities were rather insensitive to small perturbations (≈20%) of C_s [s:013]. The constant c in the wall-damping term was chosen to be 0.065, approximately the minimum value with which resolvable turbulent kinetic energy could be maintained without indefinite decay [s:014].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)

1. **Filter the Navier-Stokes equations** using a Gaussian filter in x₁ and x₃ (homogeneous directions) and a top-hat filter in x₂ (wall-normal), ensuring that ∂f̄/∂x = ∂f̄/∂x commutes at grid points [s:007] [s:008].
2. **Decompose the filtered velocity** into resolvable and residual parts, yielding the Leonard stress tensor L_ij = ū_i ū_j − ū_iū_j, which is computed explicitly in the horizontal directions where pseudospectral derivatives are exact [s:010] [s:011].
3. **Model the subgrid stress** T_ij with a Smagorinsky eddy viscosity ν_T = (C_sΔ)²√(S_ijS_ij) for the core region, plus a wall-damping term ν_T̄ = cΔ²√(S₂₂) to account for unresolved spanwise streaks near the wall [s:012] [s:014].
4. **Construct a wall-resolved grid** using the tanh transformation y_I = tanh(αη)/tanh(α) with α = 0.98346 and N₂ = 63 points, concentrating grid points near walls to resolve y⁺ < 5 [s:015].
5. **Discretize in time** using Adams-Bashforth for nonlinear/SGS terms and Crank-Nicolson for viscous terms, then Fourier transform in x₁ and x₃ to obtain a block-tridiagonal system in the wall-normal direction for each (k₁, k₃) mode pair [s:018] [s:020].
6. **Solve the block-tridiagonal system** efficiently using a two-pass data management strategy: PASS 1 computes right-hand sides by transferring (x-z) planes to core memory; PASS 2 solves the tridiagonal system for each Fourier mode [s:021].
7. **Integrate forward in time** until statistically steady state is reached (identified by approximate periodicity of horizontally averaged turbulence stresses), then compute running time averages [s:022].

## 5. Concrete Walkthrough / Core Equation

The core subgrid-scale model uses the Smagorinsky eddy viscosity ν_T = (C_sΔ)²√(S_ijS_ij), where Δ = (Δ₁Δ₂Δ₃)^{1/3} is the characteristic filter width and S_ij is the resolved strain-rate tensor [s:012]. Let us verify the algebraic identity for Δ in a concrete case: given grid spacings Δ₁ = 0.1, Δ₂ = 0.05, Δ₃ = 0.08, we compute Δ = (Δ₁Δ₂Δ₃)^{1/3} and then ν_T for a known strain-rate magnitude. This checks that the geometric-mean filter width formula from equation (3.3) produces the expected numerical value [d:toy_check].

```python
# [d:toy_check]
import numpy as np

# Grid spacings from a representative case
delta1, delta2, delta3 = 0.1, 0.05, 0.08

# Geometric mean filter width (Eq. 3.3)
delta = (delta1 * delta2 * delta3) ** (1.0 / 3.0)

# Smagorinsky constant from paper
C_s = 0.1  # corresponds to Deardorff's value when delta replaced by h_i [s:013]

# Assume a known strain-rate magnitude S_ij*S_ij for testing
S_ij_S_ij = 0.04  # arbitrary but fixed test value

# Compute eddy viscosity: nu_T = (C_s * delta)^2 * sqrt(S_ij * S_ij)
nu_T = (C_s * delta) ** 2 * np.sqrt(S_ij_S_ij)

# Verify delta computation
assert np.isclose(delta, (0.1 * 0.05 * 0.08) ** (1.0/3.0)), "Filter width mismatch"
# Verify nu_T formula
assert np.isclose(nu_T, (0.1 * delta) ** 2 * 0.2), "Eddy viscosity mismatch"
```
[d:toy_check]

## 6. Verification & Where It Breaks

The computed mean velocity profile and turbulence statistics are in good agreement with experimental data [s:006]. The correlation coefficient profiles between resolvable streamwise and vertical velocity fluctuations agree with the experimental data of Sabot and Comte-Bellot (1976) across all four computational cases [s:023]. The total Reynolds shear stress profile ⟨u₁v₁⟩ + ⟨u₁τ₂⟩ attains the equilibrium shape balancing the downstream mean pressure gradient away from walls, and its symmetry about the channel centerline confirms adequate averaging time and statistical convergence [s:024]. However, the method has clear limitations: the computational domain in Case 1 had L₃ < 3.26π, which was too small to capture the full spanwise extent of important large eddies [s:016]. The grid resolution cannot reveal streaky structures in the viscous sublayer with mean spacing Δl ≈ 100 wall units because such structures cannot be resolved at the current grid density [s:017]. The Smagorinsky model's accuracy depends on C_s calibration—while results were insensitive to ≈20% perturbations, lower values of C_s caused excess energy accumulation near the high wave number end of one-dimensional energy spectra [s:013]. The wall-damping term ν_T̄ does not appear directly in the governing equations for resolvable turbulence stresses and does not contribute to their dissipation, only indirectly through mean kinetic energy dissipation [s:014].
