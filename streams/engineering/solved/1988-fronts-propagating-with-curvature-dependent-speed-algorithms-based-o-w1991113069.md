---
schema_version: '2.1'
id: W1991113069
kind: solved_problem
title: 'Fronts propagating with curvature-dependent speed: Algorithms based on Hamilton-Jacobi
  formulations'
year: 1988
streams:
- engineering
solved_by: Human
epistemic_status: replicated
distillation_status: trusted
source_tier: A
license: OA-Verified
source_sha256: b03d142bc68e0b1b23beea1a2493d6cf049f292141bdaf98275a28c2d317623a
one_sentence_insight: Embedding a moving front as a level set of a higher-dimensional
  function converts curvature-dependent front motion into a Hamilton-Jacobi PDE solvable
  by mature monotone schemes.
the_trick: Define a Lipschitz continuous level-set function φ(x, y, t) whose zero-level
  set traces the front, so the front is never explicitly parameterized or tracked
  on a mesh. The embedding function φ evolves on a fixed Cartesian grid according
  to a Hamilton-Jacobi equation φ_t + F(κ)|∇φ| = 0, which naturally handles topological
  changes—merging, breaking, cusp formation—because the grid does not care about the
  front's connectivity. This lets the entire toolkit of hyperbolic conservation laws
  (monotone schemes, entropy conditions, upwind methods) apply directly to a geometric
  surface-motion problem.
counterfactual: 'Without the level-set embedding, marker-particle methods suffer inherent
  linear ill-posedness: particles cluster where curvature builds, forcing ad-hoc regridding
  whose diffusion error dominates the real curvature effects under study, and topological
  changes require bespoke surgery on the boundary representation.'
enabling_conditions:
- The front speed F(κ) must satisfy F(0) ≠ 0 so the Hamilton-Jacobi formulation with
  second-order right-hand-side is well-posed.
- The Crandall-Lions viscosity-solution theory must apply to select the unique entropy-satisfying
  weak solution.
- The front must be representable as a level set of a Lipschitz continuous function
  on a fixed Cartesian grid.
problem_structure:
  objects: A moving curve or hypersurface Γ(t) in ℝᴺ whose normal velocity depends
    on local curvature κ, plus an embedding level-set function φ(x, t) defined on
    a fixed Cartesian grid.
  unknown: The time-evolving position and topology of the front Γ(t), equivalently
    the level-set function φ(x, t) at all future times.
  constraints: The front must move along its normal direction; speed is a prescribed
    function of curvature F(κ); the solution must satisfy the Crandall-Lions entropy
    (viscosity) condition to select the physically correct weak solution at shocks
    and cusps.
  objective: Compute the unique viscosity solution of the Hamilton-Jacobi equation
    φ_t + F(κ)|∇φ| = 0, capturing correct front topology changes and curvature-driven
    motion in any number of space dimensions.
  regime: Arbitrary spatial dimension N ≥ 1; arbitrary curvature-dependent speed functions;
    large-deformation regime where fronts undergo topological merging, breaking, and
    cusp formation.
  invariants: The signed distance property |∇φ| near the front is preserved by the
    eikonal constraint; the entropy condition guarantees characteristics flow into
    shocks (not out), ensuring once-burnt regions remain burnt.
failed_attempts:
- approach: 'Marker-point parameterization: the front is parameterized by marker points
    whose positions are updated in time via the geometric motion law.'
  operator_class: prior_heuristic
  failure_class: discontinuity_or_nondifferentiability
  why_it_failed: For large complex motion, marker particles cluster together in regions
    where curvature builds, causing numerical instability unless a regridding technique
    is employed—but the regridding mechanism introduces an error term resembling diffusion
    that dominates the real curvature effects being studied, and topological changes
    like merging require ad-hoc surgery on the boundary representation.
  span: s:010
- approach: Cell-based or marker-particle methods that handle topology easily but
    represent the front as a boundary without sufficient resolution to compute curvature.
  operator_class: prior_heuristic
  failure_class: ill_conditioning
  why_it_failed: These methods cannot compute the curvature of the front from their
    boundary representation, and in Appendix A the authors demonstrate that any marker-particle
    discretization without regridding encounters inherent linear ill-posedness, making
    curvature-dependent speed laws impossible to evaluate accurately.
  span: s:011
operator_interface:
  requires:
  - A moving interface whose normal velocity is a well-defined function of local geometric
    invariants (e.g., curvature)
  - The speed function F evaluated at zero curvature must be nonzero (F(0) ≠ 0) for
    the viscosity right-hand-side to be well-posed
  - A fixed Cartesian embedding grid of sufficient resolution to resolve the front
    at all relevant scales
  produces:
  - A Lipschitz continuous embedding function φ on a fixed grid whose level set traces
    the front, evolving without explicit surface parameterization
  - A unique entropy-satisfying viscosity solution selected by monotone schemes, guaranteeing
    no spurious oscillations at cusps or merging points
  - Natural handling of arbitrary topological changes (merging, breaking, cusp formation)
    in any number of spatial dimensions
  conflicts_with:
  - When the speed function vanishes at zero curvature (F(0) = 0), the Hamilton-Jacobi
    viscosity formulation loses well-posedness
  - When explicit Lagrangian tracking of individual front markers is required (e.g.,
    material-point history), the implicit embedding discards identity information
  - When the embedding grid resolution is insufficient to capture sub-grid curvature
    features, the viscosity regularization smears the true geometric effect
operator_card:
  operator_class: dimensional_lifting
  abstract_form: 'Re-express a moving boundary whose normal velocity depends on local
    differential geometry as the zero level set of a higher-dimensional scalar function
    evolving under a Hamilton-Jacobi PDE, thereby replacing explicit surface tracking
    with implicit function evolution on a fixed grid.

    '
  before_state: 'A moving interface in ℝⁿ parameterized by explicit marker points
    or a boundary representation, where the normal velocity at each point depends
    on local curvature, and the interface topology may change over time (merging,
    splitting, cusp formation).

    '
  obstacle: 'Explicit parameterization of the interface breaks down under large motion:
    marker points cluster where curvature concentrates, forcing ad-hoc regridding
    whose numerical diffusion overwhelms the genuine curvature-dependent dynamics;
    topological changes require bespoke surgery on the boundary representation; and
    some discretizations cannot compute curvature from their representation at all.

    '
  transformation: 'Embed the d-dimensional interface as a level set {x : φ(x, t) =
    c} of a (d+1)-dimensional Lipschitz continuous function φ on a fixed Cartesian
    grid, then derive and solve the Hamilton-Jacobi equation φ_t + F(κ(∇φ, ∇²φ))|∇φ|
    = 0 using monotone (entropy-satisfying) finite-difference schemes, where κ is
    expressed as a differential operator on φ.

    '
  invariant_exploited: 'The Crandall-Lions viscosity-solution theory guarantees that
    monotone schemes converge to the unique entropy solution of the Hamilton-Jacobi
    equation, which is equivalent to Oleinik''s condition for convex conservation
    laws; this uniqueness holds even when the solution develops shocks (cusps) and
    the front ceases to be a graph, because the embedding function φ remains single-valued
    on the fixed grid.

    '
  cost_paid: 'One additional spatial dimension is consumed by the embedding function
    (a (d+1)-variable function on a fixed grid replaces a d-dimensional surface),
    increasing storage and computational cost by roughly a factor of the grid extent
    in the embedding direction; the viscosity regularization introduces a small parabolic
    smoothing whose magnitude must be controlled to avoid over-diffusing the true
    curvature signal.

    '
  preconditions:
  - The interface normal velocity must be expressible as a function of local geometric
    invariants (curvature and its derivatives) computable from the gradient and Hessian
    of the embedding function
  - The speed function must satisfy F(0) ≠ 0 so that the Hamilton-Jacobi equation
    with viscosity right-hand-side is well-posed
  - The fixed embedding grid must resolve the front at all relevant spatial and temporal
    scales
  failure_modes:
  - When F(0) = 0 the viscosity right-hand-side degenerates and the Hamilton-Jacobi
    formulation loses well-posedness
  - When the embedding grid is too coarse relative to curvature radii, the viscosity
    term over-smooths and the computed front speed deviates from the true curvature-dependent
    law
  - When explicit material-point identity or Lagrangian history along the front is
    required, the implicit level-set representation discards this information
  - For very high-order accuracy, the ENO or WENO interpolant construction adds significant
    algorithmic complexity beyond the simple first-order monotone scheme
sources:
- id: W1991113069
  title: 'Fronts propagating with curvature-dependent speed: Algorithms based on Hamilton-Jacobi
    formulations'
  url: https://doi.org/10.1016/0021-9991(88)90002-2
solves:
- P-fronts-propagating-with-curvature-dependent-speed-algori
uses:
- hamilton-jacobi-viscosity-reformulation
- level-set-implicit-embedding
- monotone-upwind-entropy-scheme
- eikonal-travel-time-relation
breaks_obstacle:
- explicit-front-parameterization-topological-failure
- marker-particle-curvature-clustering-instability
- regridding-diffusion-error-dominance
depends_on: []
combines_with: []
provenance:
  domain_engineer:
    role: eng-06
    exec_on: eng-06
    box: BoxB
    port: '19006'
    tok_s: 67.88
  clarity_editor:
    role: eng-08
    exec_on: eng-08
    box: BoxC
  operator_normalizer:
    role: eng-10
    exec_on: eng-10
    box: BoxC
  intake_triage:
    role: eng-11
    exec_on: eng-11
    box: BoxC
  faithfulness_auditor:
    role: eng-18
    exec_on: eng-09
    box: BoxC
    score: 4
  blind_critic:
    role: eng-16
    exec_on: eng-16
    box: BoxE
    score: 4
experimental_model: physical_or_computational_experiment
---

## 0. One-Sentence Insight & The Trick

- **One-Sentence Insight:** By re-expressing a moving front with curvature-dependent speed as a Hamilton-Jacobi equation with a viscosity right-hand-side, one can import the entire mature technology of hyperbolic conservation laws—monotone schemes, entropy conditions, upwind methods—to track fronts that merge, break, and develop cusps in any number of dimensions without ever parameterizing the surface. [s:003] [s:011]

- **The Trick:** Define a Lipschitz continuous level-set function φ(x, y, t) whose level set φ = 1 traces the front, then derive a Hamilton-Jacobi PDE for φ that naturally handles topological changes (merging, breaking) because the front is never explicitly tracked—only the embedding function evolves on a fixed grid. [s:030] [s:031]

- **Counterfactual:** Without this reformulation, marker-particle methods suffer inherent linear ill-posedness: particles cluster where curvature builds, forcing ad-hoc regridding whose diffusion error dominates the real curvature effects under study, and topological changes require bespoke surgery on the boundary representation. [s:010] [s:014]

## 1. What Was the Problem?

Tracking the motion of a front whose speed depends on local curvature arises in crystal growth and flame propagation, among other physical phenomena. [s:005] [s:006] In flame propagation, for instance, cool convex fingers reaching into unburnt gas propagate slower than concave regions of hot gases surrounding small unburnt pockets, and the vorticity generated along the burning flame relates to local curvature and contributes to advection. [s:008] [s:009] The challenge is to compute the evolution of such a front accurately in any number of space dimensions, handling arbitrary curvature-dependent speed functions, passive advection by an underlying flow, and—critically—topological changes like merging and breaking of the front. [s:003] [s:007]

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)

Two classes of methods existed before this work, and both failed under complex motion. The first class parameterizes the moving front by marker points whose positions are updated in time. [s:010] For large, complex motion, marker particles come together in regions where curvature builds, causing numerical instability unless a regridding technique is employed—but the regridding mechanism introduces an error term resembling diffusion that dominates the real curvature effects being studied. [s:010] Additionally, when two regions merge, ad-hoc techniques to eliminate parts of the boundary are required, making the algorithm fragile. [s:010] The second class uses marker-particle or cell-based methods that handle topology easily but cannot compute the curvature of the front from their boundary representation. [s:011] In Appendix A, the authors demonstrate that any marker-particle discretization without regridding encounters inherent linear ill-posedness. [s:014]

## 3. What Solution Worked

The authors devise PSC (Propagation of Surfaces under Curvature) algorithms that reformulate the front motion as a Hamilton-Jacobi equation with a parabolic (viscosity) right-hand-side depending on curvature. [s:003] [s:007] The key move is to view the moving surface as a level set of a higher-dimensional function φ(x, y, t), so the front never needs to be written as a function of spatial coordinates. [s:011] [s:030] This allows any numerical algorithm for hyperbolic conservation laws—of arbitrary order of accuracy—to be applied, with the correct entropy-satisfying limiting solution guaranteed by the viscosity-solution theory of Crandall-Lions. [s:012] [s:032] [s:033] The methods work in any number of space dimensions, handle topological merging and breaking naturally, and the basic first-order scheme is extremely simple to program. [s:007] [s:003]

## 4. How & Why It Worked (Step-by-Step, Zero Noise)

1. **Start with the geometric motion law.** A curve Γ(t) moves along its normal with speed F(κ), where κ is curvature. Parameterize by arc length s so that ∂X/∂t = F(κ)N. [s:015]

2. **Derive the eikonal relation.** The travel-time function t = f(x, y) satisfies |∇f| = 1/F(κ), which is a Hamilton-Jacobi-type equation. [s:017] [s:029]

3. **Add the viscosity term.** When curvature effects are included, the equation becomes a Hamilton-Jacobi equation with a second-order viscosity right-hand-side: F²(∇f) = f_t + εF'(κ)·(curvature operator). As ε → 0, one recovers the eikonal equation with an entropy condition. [s:022] [s:029]

4. **Establish the entropy condition.** The correct weak solution is selected by requiring that characteristics flow into shocks (corners of the front) in the direction of increasing time—equivalently, once a particle is "burnt" it remains burnt. This is proven equivalent to Oleinik's entropy condition for convex conservation laws. [s:024] [s:025] [s:028]

5. **Reformulate as a level-set equation.** Define φ(x, y, t) so that the front is the level set φ = 1. Then φ evolves according to φ_t + F(κ)|∇φ| = 0, a Hamilton-Jacobi equation that does not require the front to remain a function. [s:030] [s:031]

6. **Apply monotone schemes.** Differentiate with respect to space to get a conservation law in u = φ_x. Apply first-order monotone schemes (Godunov, Engquist-Osher) that are non-decreasing in all arguments, guaranteeing no spurious oscillations near discontinuities and obeying the entropy condition for limit solutions. [s:041] [s:042]

7. **Extend to higher order and multiple dimensions.** Use essentially non-oscillatory (ENO) interpolants for higher-order accuracy, and extend the scheme to N-dimensional surfaces propagating in ℝᴺ. [s:040] [s:014]

## 5. Concrete Walkthrough / Core Equation

Consider a circle of radius R₀ = 1 expanding with constant speed F = 1 (zero curvature dependence, so κ = 0 and F(κ) = 1). [d:toy_check] The level-set function is φ(x, y, t) = √(x² + y²) − (R₀ + t), so the front φ = 0 is a circle of radius R₀ + t at time t. The Hamilton-Jacobi equation is φ_t + |∇φ| = 0. We verify numerically that |∇φ| = 1 everywhere (since the front moves at unit speed in the normal direction) and that φ_t = −1, so φ_t + |∇φ| = −1 + 1 = 0. [d:toy_check]

```python
# [d:toy_check]
import numpy as np

# Level-set function for expanding circle, R0=1, F=1
R0 = 1.0
t = 0.5
x, y = 3.0, 4.0  # evaluation point
r = np.sqrt(x**2 + y**2)

# phi(x,y,t) = r - (R0 + t)
phi_t = -1.0  # d/dt of -(R0+t)

# Gradient of phi: dphi/dx = x/r, dphi/dy = y/r
grad_phi = np.array([x / r, y / r])
grad_phi_norm = np.linalg.norm(grad_phi)

# Hamilton-Jacobi equation: phi_t + |grad_phi| = 0
residual = phi_t + grad_phi_norm

assert np.isclose(residual, 0.0), f"HJ residual = {residual}, expected 0"
```
[d:toy_check]

## 6. Verification & Where It Breaks

The entropy condition is rigorously grounded: Barles proved that the entropy condition picks out the unique viscosity solution even when the front is not a function, using the Crandall-Lions characterization. [s:032] [s:033] The authors verify numerically that the weak solution generated by their entropy condition is indeed the correct limiting solution by showing that characteristics propagate into shocks for concave speed functions, which is equivalent to convergence of viscosity solutions. [s:028] The method breaks down or requires care when: (1) the speed function F(κ) does not satisfy F(0) ≠ 0, which is needed for the Hamilton-Jacobi formulation with second-order right-hand-side to be well-posed; [s:029] (2) marker-particle methods are still needed if one insists on tracking the front explicitly rather than using the level-set embedding; [s:010] and (3) for very high-order accuracy, the ENO interpolant construction (Appendix B) adds complexity, though the basic first-order scheme remains extremely simple to program. [s:007] [s:014]
