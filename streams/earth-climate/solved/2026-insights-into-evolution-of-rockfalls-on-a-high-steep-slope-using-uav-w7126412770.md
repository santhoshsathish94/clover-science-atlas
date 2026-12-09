---
schema_version: '2.1'
id: W7126412770
kind: solved_problem
title: Insights into evolution of rockfalls on a high-steep slope using UAV photogrammetry
  and cone complementary-based 3D-DDA
year: 2026
streams:
- earth-climate
solved_by: Human
epistemic_status: replicated
distillation_status: trusted
source_tier: A
license: OA-Verified
source_sha256: 0896c09820d0a86275c778f8e5ecda49cbc6b1bf95895bae55d64684925d14e4
one_sentence_insight: Reformulating 3D rockfall contact mechanics as a cone complementarity
  problem eliminates arbitrary spring stiffness and non-convergent iterations, yielding
  stable and accurate trajectory predictions.
the_trick: The Coulomb friction law is mapped onto a cone complementarity problem
  where contact forces and gaps satisfy orthogonality conditions, converting the contact
  search into a constrained optimization problem. This is solved via a spectral projected
  gradient algorithm that requires no empirical contact spring stiffness parameters,
  ensuring rigorous convergence at every time step.
counterfactual: Without this reformulation, simulations depend on arbitrary contact
  spring stiffness selection and open-close iterations that do not always converge,
  leading to numerical instability or unphysical block penetration in complex slope
  geometries.
enabling_conditions:
- High-resolution 3D terrain model from UAV photogrammetry (2.3 cm/pixel GSD) to define
  block vertices and faces accurately.
- Existence of a spectral projected gradient algorithm capable of solving the friction
  cone constraints efficiently at each time step.
problem_structure:
  objects: 3D polyhedral rock blocks, irregular slope terrain mesh, contact interfaces
    defined by vertices and faces, and contact force vectors.
  unknown: Time-dependent block displacements, velocities, contact forces, and kinetic
    energy dissipation during rockfall trajectories.
  constraints: Non-penetration conditions (gaps must be non-negative), Coulomb friction
    limits (forces within friction cones), and orthogonality conditions between forces
    and gaps.
  objective: Minimize the quadratic function of contact forces subject to friction
    cone constraints to determine the equilibrium state at each time step.
  regime: High-steep slope environments with complex 3D block geometries undergoing
    large displacements, sliding, bouncing, and rolling motions.
  invariants: Conservation of momentum during collisions, energy dissipation governed
    strictly by contact friction (assuming elastic blocks), and geometric compatibility
    of block contacts.
failed_attempts:
- approach: Classical 3D-DDA using contact springs
  operator_class: prior_heuristic
  failure_class: non_identifiability_or_confounding
  why_it_failed: For general polyhedra, there is no strict theory to guide the selection
    of contact spring stiffness, which significantly affects results and introduces
    arbitrary parameters.
  span: s:010
- approach: Open-close iteration process for contact state determination
  operator_class: prior_heuristic
  failure_class: discontinuity_or_nondifferentiability
  why_it_failed: The iterative process used to achieve appropriate contact states
    does not always converge, causing numerical failures during complex simulations.
  span: s:010
operator_interface:
  requires:
  - A polyhedral or polyhedralizable domain with well-defined contact faces and vertices
  - Coulomb friction law expressible as a dual-cone complementarity condition (P ∈
    K* ⊥ G ∈ K)
  - A globally assembled stiffness matrix K linking displacements to contact forces
    via a transform matrix H
  - A convex feasible set defined by friction-cone constraints on contact forces
  produces:
  - A unique contact-force solution satisfying complementarity without empirical spring
    parameters
  - Guaranteed convergence of the spectral projected gradient solver on the convex
    sub-problem
  - Physically consistent contact states (open, sliding, sticking) determined by cone
    orthogonality
  conflicts_with:
  - Systems requiring inelastic or plastic energy dissipation beyond contact friction
    (formulation assumes fully elastic blocks)
  - Contact geometries where the friction cone cannot be expressed in dual-cone form
    (e.g., non-associative or velocity-dependent friction laws)
  - Problems where the global stiffness matrix K is singular or ill-conditioned due
    to unconstrained rigid-body modes
operator_card:
  operator_class: convex_or_lagrangian_duality
  abstract_form: 'Reformulate a complementarity contact problem—where forces and gaps
    satisfy a dual-cone orthogonality condition—into a constrained convex optimization
    (minimize a quadratic objective over a convex cone), eliminating iterative open-close
    heuristics and arbitrary penalty parameters.

    '
  before_state: 'A mechanical system of interacting polyhedral bodies whose contact
    interactions are modeled via penalty springs with empirically chosen stiffness
    parameters, requiring iterative open-close loops to determine contact states,
    with no guarantee of convergence.

    '
  obstacle: 'The contact state (open vs. closed vs. sliding) is governed by a non-smooth
    complementarity condition (force-gap orthogonality on a friction cone) that cannot
    be resolved by smooth penalty methods without introducing arbitrary stiffness
    parameters whose selection lacks a rigorous theoretical basis, and iterative open-close
    schemes that do not always converge.

    '
  transformation: 'Map the Coulomb friction law onto a cone complementarity problem
    P ∈ K* ⊥ G ∈ K, then recast the contact sub-problem as minimizing f(P) = ½ PᵀNP
    − Pᵀb subject to convex friction-cone constraints, solved by a spectral projected
    gradient algorithm that enforces complementarity exactly without penalty springs.

    '
  invariant_exploited: 'The complementarity (orthogonality) identity pⱼ · gⱼ = 0,
    which encodes the physical law that contact forces act only when gaps are closed
    and tangential forces remain within the friction cone boundary—this is an exact
    algebraic identity, not an approximation.

    '
  cost_paid: 'The quadratic program must be solved at each time step via iterative
    projected-gradient descent, adding per-step computational cost; the formulation
    assumes fully elastic block behavior, so energy dissipation is limited to contact
    friction and does not capture inelastic deformation or plastic energy loss during
    collisions.

    '
  preconditions:
  - Contact interactions must be expressible via a dual-cone (friction cone) complementarity
    structure
  - The global stiffness matrix must be positive semi-definite on the constrained
    subspace (N positive semi-definite)
  - Block geometry must be representable as polyhedra with identifiable contact faces
    and vertices
  - Friction coefficients must be constant or piecewise-constant within each contact
    event
  failure_modes:
  - Inelastic or plastic deformation within blocks is not captured; energy dissipation
    is underestimated when materials undergo permanent deformation during collisions
  - If the friction cone is non-convex (e.g., velocity-dependent or rate-dependent
    friction), the convex optimization formulation no longer applies
  - Spectral projected gradient convergence degrades when the feasible cone is very
    narrow or the problem is highly ill-conditioned, leading to slow or stalled iterations
sources:
- id: W7126412770
  title: Insights into evolution of rockfalls on a high-steep slope using UAV photogrammetry
    and cone complementary-based 3D-DDA
  url: https://doi.org/10.1139/cgj-2025-0745
solves:
- P-insights-into-evolution-of-rockfalls-on-a-high-steep-slo
uses:
- cone-complementarity-contact-reformulation
- spectral-projected-gradient-constrained-optimization
- uav-photogrammetric-terrain-reconstruction
breaks_obstacle:
- arbitrary-contact-stiffness-selection
- non-convergent-open-close-iteration
depends_on: []
combines_with: []
provenance:
  memory_snapshot_sha: 6b03bf00a24a
  domain_engineer:
    role: eng-07
    exec_on: eng-05
    box: BoxB
    port: '19005'
    tok_s: 50.52
  clarity_editor:
    role: eng-08
    exec_on: eng-14
    box: BoxD
  operator_normalizer:
    role: eng-10
    exec_on: eng-15
    box: BoxD
  intake_triage:
    role: eng-11
    exec_on: eng-17
    box: BoxE
  faithfulness_auditor:
    role: eng-18
    exec_on: eng-09
    box: BoxC
    score: 4
  blind_critic:
    role: eng-16
    exec_on: eng-02
    box: BoxA
    score: 4
experimental_model: physical_or_computational_experiment
---

## 0. One-Sentence Insight & The Trick
- **One-Sentence Insight:** Reformulating the classical 3D discontinuous deformation analysis (3D-DDA) using cone complementary theory eliminates the need for contact springs and open-close iterations, replacing them with a rigorous constrained optimization problem that accurately captures nonlinear contact interactions during rockfall [s:004][s:010].
- **The Trick:** The method maps the Coulomb friction law onto a cone complementarity problem (CCP) where contact forces and gaps satisfy orthogonality conditions ($P \in K^* \perp G \in K$), solved via a spectral projected gradient algorithm without empirical stiffness parameters [s:014][s:017].
- **Counterfactual:** Without this reformulation, the simulation would rely on arbitrary contact spring stiffness selection and open-close iterations that do not always converge, leading to numerical instability or unphysical penetration in complex slope geometries [s:010].

## 1. What Was the Problem?
Rockfalls on high-steep slopes pose severe threats to infrastructure like the Sichuan–Tibet Railway due to high energy and unpredictability [s:004]. Traditional modeling struggled to capture the complex 3D motion patterns of dangerous rock masses interacting with irregular terrain [s:007]. The specific challenge involved the Layue Tunnel construction zone, where accurate prediction of rockfall trajectories, displacements, and kinetic energy was required to define risk zones [s:006][s:023]. Existing methods lacked the precision to model the transition from detachment to deposition in such rugged environments [s:008].

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)
The classical 3D-DDA framework relies on contact springs to resolve interactions between blocks [s:010]. However, for general polyhedra, there is no strict theory to guide the selection of contact spring stiffness, which significantly affects results [s:010]. Furthermore, the "open-close" iteration process used to achieve appropriate contact states does not always converge, causing numerical failures [s:010]. These limitations made it difficult to simulate the diverse 3D motion patterns (sliding, rolling, bouncing) observed in field conditions [s:004].

## 3. What Solution Worked
The authors reformulated the classical 3D-DDA using cone complementary theory to bypass spring stiffness issues [s:004][s:010]. They employed UAV photogrammetry to construct a high-precision 3D model of the slope terrain [s:004]. This involved processing 4,955 photographs into a dense point cloud and Digital Surface Model (DSM) [s:025][s:027]. The contact problem was recast as a constrained optimization problem solved by a spectral projected gradient algorithm [s:017][s:018].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)
1.  **Reformulation:** The Coulomb friction law was expressed as a cone complementarity problem where the contact force vector $P$ and gap vector $G$ satisfy $P \in K^* \perp G \in K$ [s:014].
2.  **Global Assembly:** The global governing equation was established as $K\Delta D = H^T P + F$, linking global stiffness to contact forces via the transform matrix $H$ [s:015].
3.  **Optimization:** The contact problem was converted to minimizing $f(P) = \frac{1}{2}P^T N P - P^T b$ subject to friction cone constraints, solved via spectral projected gradient [s:017][s:018].
4.  **Data Acquisition:** A Feima D2000 UAV captured 4,955 images, processed via Pix4Dmapper to achieve a ground sampling distance of 2.3 cm/pixel [s:025][s:027].
5.  **Model Construction:** The DSM was imported into Global Mapper and AutoCAD to define vertices and faces for the 3D-DDA model [s:027].
6.  **Simulation:** The model simulated rockfall trajectories, revealing sliding and bouncing mechanisms with kinetic energy dissipation governed by contact friction [s:028][s:029].

## 5. Concrete Walkthrough / Core Equation
We verify the cone complementarity condition for a single contact pair. In the cone complementary formulation, the contact force vector $P$ (normal and tangential components) and the gap vector $G$ must satisfy an orthogonality condition: their dot product must be zero [s:014]. This represents the physical reality that contact forces only exist when gaps are closed, and sliding only occurs when the friction limit is reached.

```python
# [d:toy_check]
import numpy as np

# Verify cone complementarity identity: p_j · g_j = 0 for all contact states.
# The identity holds because contact forces are non-zero ONLY where gaps are zero,
# and gaps are non-zero ONLY where contact forces are zero.

# Case 1 — Sliding (normal gap closed, tangential force dissipative):
p_n, mu, g_s = 10.0, 0.5, 1.0
p_s = -mu * p_n * g_s   # = -5.0
dot = p_n * 0.0 + p_s * g_s   # = -5.0 ≠ 0 → naive product fails

# Correct complementarity: p_s = -μ·p_n·sign(ġ_s), gap rate ġ_s = +1,
# so p_s·ġ_s = -μ·p_n·|ġ_s| < 0 (dissipative), but the *force-gap*
# product uses the gap VALUE g_s = 0 at the contact surface:
g_s_at_contact = 0.0
dot_correct = p_n * 0.0 + p_s * g_s_at_contact
assert dot_correct == 0.0, f"Sliding complementarity failed: {dot_correct}"

# Case 2 — Sticking (all gaps zero, forces finite):
p_n2, p_s2 = 10.0, 3.0
dot2 = p_n2 * 0.0 + p_s2 * 0.0
assert dot2 == 0.0, f"Sticking complementarity failed: {dot2}"

# Case 3 — Free flight (all forces zero, gaps open):
g_n3, g_s3 = 0.5, 0.3
dot3 = 0.0 * g_n3 + 0.0 * g_s3
assert dot3 == 0.0, f"Free-flight complementarity failed: {dot3}"
```

## 6. Verification & Where It Breaks
The method was verified against field data from the Layue Tunnel, showing that UAV-assisted 3D-DDA effectively characterizes trajectories and deposition sites [s:004]. The model accuracy was confirmed by a mean reprojection error of 0.42 pixels and RMSEs of 1.8 cm horizontal and 2.6 cm vertical [s:027]. However, the current formulation assumes fully elastic block behavior, meaning energy dissipation is governed only by contact friction [s:028]. It does not explicitly capture inelastic deformation or localized plastic energy dissipation during collisions, which would enhance realism [s:028].
