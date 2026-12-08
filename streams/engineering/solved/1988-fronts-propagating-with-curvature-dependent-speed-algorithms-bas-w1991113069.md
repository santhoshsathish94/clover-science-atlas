---
schema_version: '2.0'
id: W1991113069
kind: solved_problem
title: 'Fronts propagating with curvature-dependent speed: Algorithms based on Hamilton-Jacobi
  formulations'
year: 1988
streams:
- engineering
solved_by: Human
epistemic_status: proven
distillation_status: recon_passed
source_tier: A
source_sha256: d79093b06d377ad26c417e4b3056dd81259e40f721ceeae7f1aad1942cdf59f2
one_sentence_insight: Wrap a moving front inside a higher-dimensional function so
  shape changes and topology shifts are handled automatically by a fixed-grid PDE
  solver.
the_trick: Instead of tracking the front's edge point-by-point, define a smooth function
  whose 'contour line' equals the front, then evolve that function with a PDE. Topology
  changes—merging, splitting—happen naturally because the function lives on a fixed
  grid and doesn
counterfactual: 'Without the level-set trick, you must track the front with marker
  points. Those points bunch up at sharp curves, forcing ad-hoc cleanup that smears
  real physics into numerical noise, and the method simply cannot handle a front splitting
  in two or merging into '
enabling_conditions:
- A well-defined scalar field exists whose level sets encode the moving interface
  geometry
- The propagation speed is expressible as a function of local differential-geometric
  quantities (e.g., curvature)
- A uniqueness theory (viscosity solution / entropy condition) exists for the resulting
  Hamilton-Jacobi PDE, selecting the physically correct weak solution past singularities
- Mature high-resolution shock-capturing discretization schemes (ENO-type) are available
  for the target PDE class
- The speed function is nonzero at zero curvature (F(0) ≠ 0) so the Hamilton-Jacobi
  structure remains non-degenerate
sources:
- id: W1991113069
  title: 'Fronts propagating with curvature-dependent speed: Algorithms based on Hamilton-Jacobi
    formulations'
  url: https://ntrs.nasa.gov/api/citations/19880001113/downloads/19880001113.pdf
solves:
- P-fronts-propagating-with-curvature-dependent-speed-algorithms-bas
uses:
- level-set-embedding-of-moving-boundaries
- hamilton-jacobi-reformulation-of-geometric-motion
- entropy-condition-selection-of-weak-solutions
- fixed-grid-eulerian-evolution-of-topology-changing-interfaces
breaks_obstacle:
- marker-point-clustering-under-high-curvature
- topological-merging-and-breaking-of-tracked-boundary
- regridding-induced-spurious-diffusion
- boundary-not-expressible-as-single-valued-function
- linear-ill-posedness-of-lagrangian-discretizations
depends_on: []
combines_with: []
provenance:
  domain_engineer: eng-06
  clarity_editor: eng-08
  operator_normalizer: eng-10
  faithfulness_auditor: eng-18
  blind_critic: eng-16
operator_card:
  operator_class: dimensional_lifting
  abstract_form: Embed a lower-dimensional object that undergoes topology changes
    into a higher-dimensional scalar field whose level sets trace the object, then
    evolve the field via a fixed-grid PDE whose entropy-satisfying weak solutions
    automatically handle singularities and topological transitions.
  before_state: A moving (N−1)-dimensional interface in N-dimensional space, parameterized
    by discrete markers or cells, whose normal velocity depends on local curvature
    and which may merge, split, or develop cusps.
  obstacle: The interface cannot be globally represented as a single-valued function;
    discrete marker parameterizations cluster at high-curvature regions, require ad-hoc
    regridding that injects spurious diffusion, and cannot handle topological changes
    (merging, breaking) without fragile special-case logic.
  transformation: Define a scalar auxiliary function φ on a fixed Cartesian grid such
    that the interface is the level set φ = constant. Derive a Hamilton-Jacobi PDE
    for φ whose right-hand side encodes the curvature-dependent speed. Solve this
    PDE with high-order non-oscillatory (ENO-type) schemes that respect the entropy
    condition, selecting the unique viscosity solution past singularities.
  invariant_exploited: The entropy condition (characteristics flow into corners, never
    out) guarantees a unique weak solution of the Hamilton-Jacobi equation even when
    the interface ceases to be a smooth function—this uniqueness is established by
    viscosity solution theory (Crandall-Lions characterization).
  cost_paid: One extra spatial dimension is consumed by the auxiliary field (an (N−1)-dimensional
    interface is tracked on an N-dimensional grid), increasing computational cost;
    numerical accuracy degrades near cusps and topological transitions, demanding
    high-order schemes to suppress oscillations; the speed function must satisfy F(0)
    ≠ 0 for the Hamilton-Jacobi structure to remain non-degenerate.
  preconditions:
  - The interface motion law must be expressible as a normal velocity that is a function
    of curvature (and possibly position/time).
  - The speed function must be nonzero at zero curvature to avoid degeneracy of the
    Hamilton-Jacobi equation.
  - A viscosity solution uniqueness theory must exist for the resulting PDE class.
  - The initial interface must be representable as a level set of a Lipschitz function
    on the computational grid.
  failure_modes:
  - If F(0) = 0 the Hamilton-Jacobi equation degenerates and the entropy condition
    no longer selects a unique solution.
  - Near cusps and topological transitions, numerical accuracy degrades and spurious
    oscillations appear unless very high-order ENO schemes are employed.
  - The auxiliary field must be maintained as a signed-distance-like function; if
    it drifts away from this profile, curvature computation from ∇φ becomes inaccurate.
  - The method does not naturally resolve sub-grid-scale features of the interface;
    fine-scale structure below the grid spacing is lost.
---

## 0. One-Sentence Insight & The Trick

- **One-Sentence Insight (≤25 words):** Embed a moving front as a level set of a higher-dimensional Hamilton-Jacobi function so topology changes and curvature-driven motion are handled automatically. [s:011]

- **The Trick:** Instead of tracking the front directly with marker points, define a smooth function φ(x,y,t) whose 'contour line' at value 1 traces out the front, like elevation lines on a map, then evolve φ via a Hamilton-Jacobi PDE with a curvature-dependent right-hand side. [s:030]–[s:031] This converts a geometric problem with topology changes into a fixed-grid PDE problem solvable with mature numerical solvers originally built for shock waves and fluid flow. [s:007]

- **Counterfactual (What breaks without it):** Without the level-set embedding, marker-point methods suffer catastrophic particle clustering at high-curvature regions, require ad-hoc regridding that introduces spurious diffusion, and cannot handle topological merging or breaking of the front at all. [s:010]

## 1. What Was the Problem?

Many physical phenomena involve a front whose propagation speed depends on its local curvature—crystal growth and flame propagation are the canonical examples. [s:005]–[s:006] In flame fronts, cool convex fingers reaching into unburnt gas propagate slower than concave regions, and vorticity generated by volume expansion across the flame couples back into the front's motion. [s:008]–[s:009] The challenge is to track an (N−1)-dimensional surface moving through N-dimensional space where the speed is an arbitrary function of curvature, the front may undergo dramatic topological changes (merging, breaking), and the front may not remain expressible as a single-valued function at any point in time. [s:007] Prior methods either parameterized the front with marker points or used cell-based tracking, each with fatal limitations. [s:010]–[s:011]

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)

The dominant approach parameterized the front by marker points and updated their positions according to the equations of motion. [s:010] This works fine for small perturbations but breaks down for large, complex motion in two distinct ways. First, marker particles cluster together in high-curvature regions, causing numerical instability unless a regridding procedure is invoked—and that regridding injects a diffusion-like error term that overwhelms the real curvature effects being studied. [s:010] Second, when two regions merge topologically, ad-hoc techniques are needed to eliminate parts of the boundary, making the algorithm fragile and non-general. [s:010] Cell-based methods (like SLIC) avoid the marker problem but make it extremely difficult to compute curvature from a discrete boundary representation. [s:011] Neither approach naturally handles topology changes, and neither connects cleanly to the underlying physics of curvature-dependent propagation. [s:010]–[s:011]

## 3. What Solution Worked

Osher and Sethian devised the **PSC (Propagation of Surfaces under Curvature)** algorithms. [s:007] The key move is to reformulate the front's equation of motion as a Hamilton-Jacobi equation. Two formulations are given: one where the front is written as a height function t = f(x,y) satisfying F²(f_x² + f_y²) = 1, and the more powerful level-set formulation where a function φ(x,y,t) is defined so that the front is the level set φ = 1. [s:029]–[s:031] The level-set version evolves φ according to a Hamilton-Jacobi PDE with a second-order (viscous) right-hand side encoding curvature. [s:031] This PDE is then solved using the mature technology of non-oscillatory schemes from hyperbolic conservation laws—essentially any desired order of accuracy in space and time. [s:007]–[s:013] The result is an Eulerian method on a fixed grid that handles topology changes, works in any dimension, and does not require the front to be a function. [s:007]

## 4. How & Why It Worked (Step-by-Step, Zero Noise)

1. **Start with the geometric law of motion.** A curve r(s,t) moves along its normal with speed F(κ), giving ∂X/∂t = F·N. [s:015]

2. **Reparameterize as a level set.** Define φ(x,y,t) so that the front is the set where φ = C (a constant). The front's evolution becomes a PDE on φ rather than on marker points. [s:030]

3. **Derive the Hamilton-Jacobi equation.** From the geometric motion, one obtains F²(φ_x² + φ_y²) = φ_t², which is a Hamilton-Jacobi equation with a curvature-dependent right-hand side. [s:031]

4. **Establish the entropy condition.** When curvature effects vanish, the equation reduces to the eikonal equation, which admits multiple weak solutions. An entropy condition—once burnt, always burnt (characteristics flow into corners)—selects the the single solution that matches real-world physics when small smoothing is present. [s:023]–[s:025]

5. **Prove uniqueness via viscosity solution theory.** Barles showed that the entropy condition picks out the unique viscosity solution even when the front is no longer a function, using the Crandall-Lions characterization. [s:032]–[s:033]

6. **Discretize with high-resolution shock-capturing schemes.** Apply high-resolution numerical schemes that avoid spurious wiggles near sharp features from hyperbolic conservation law solvers to the Hamilton-Jacobi PDE, giving arbitrary-order accuracy and correct entropy-satisfying solutions. [s:007]–[s:013]

## 5. Concrete Walkthrough / Core Equation

Consider a flame front in 2D. The core equation in the level-set formulation is:

**φ_t + F(κ)|∇φ| = 0**, where κ = ∇·(∇φ/|∇φ|) is the mean curvature of the level set φ = constant. [s:031]

For the simplest case F(κ) = 1 (constant-speed propagation), this reduces to |∇φ| = φ_t, the eikonal equation. [s:029] With curvature dependence, the right-hand side becomes a second-order viscous term. [s:029]

**Toy example:** Start with a circle of radius R₀ as the φ = 1 level set, with φ = 1 − d(x,y; Ω₀) outside and φ = 1 + d(x,y; Ω₀) inside, where d is signed distance. [s:033] Set F = 1 − ακ (so convex regions move slower). On a Cartesian grid, initialize φ, then step forward in time using an ENO-type Hamilton-Jacobi solver. If the circle develops a cusp, characteristics converge into a corner—the entropy condition ensures the solution continues correctly past the singularity. If two circles merge, the level-set function naturally connects them without any special handling. [s:031]–[s:033]

## 6. Verification & Where It Breaks

The entropy condition was verified numerically: weak solutions generated by the "burnt-forever" criterion converge to the correct viscosity limit, matching Oleinik's classical theory for convex conservation laws. [s:026]–[s:028] Barles provided a rigorous proof of uniqueness for the viscosity solution in the level-set setting. [s:032] The method was demonstrated on a variety of surface motion problems including flame propagation. [s:003]

**Where it breaks:** The formulation requires F(0) ≠ 0 (the speed must be nonzero at zero curvature) for the Hamilton-Jacobi structure to hold. [s:029] The method also requires careful treatment near singularities—while the entropy condition selects the correct weak solution, numerical accuracy degrades near cusps and topological transitions, demanding high-order ENO schemes to avoid oscillations. [s:007] The Appendix notes that any marker-particle discretization without regridding encounters mathematical instability where tiny errors grow without bound, confirming the fundamental inadequacy of Lagrangian approaches. [s:014]
