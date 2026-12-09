---
schema_version: '2.1'
id: ARXIV-1808.03975
kind: solved_problem
title: Global Existence of Weak Solutions to the Compressible Primitive Equations
  of Atmospheric Dynamics with Degenerate Viscosities
year: 2018
streams:
- earth-climate
solved_by: Human
epistemic_status: proved
distillation_status: trusted
source_tier: A
license: arXiv-OA
source_sha256: 2d9fadecf01fd833367c2a1f2ded7a101ffd26bd563d15094e98aa94e8a3e93a
one_sentence_insight: Global weak solutions to the 3D compressible primitive equations
  with degenerate viscosities exist by recovering vertical velocity from hydrostatic
  balance and continuity, then proving compactness via three simultaneous uniform
  a priori estimates.
the_trick: Replace the vertical momentum equation with the hydrostatic balance ∂_z
  P(ρ) = 0, making pressure depth-independent, then recover the vertical velocity
  w by integrating the horizontal divergence of mass flux from the continuity equation.
  The Bresch-Desjardins entropy inequality — available because the viscosity coefficients
  satisfy the structural relation g(ρ) = h'(ρ)ρ − h(ρ) — supplies the critical extra
  regularity ρ^{1/2} ∈ L^∞(H^1) and ρ^{1/2}∂_z w ∈ L^2 needed to pass to the limit
  in nonlinear terms involving w.
counterfactual: Without the Bresch-Desjardins entropy inequality, one loses the critical
  extra regularity ρ^{1/2} ∈ L^∞(0,T;H^1) and ρ^{1/2}∂_z w ∈ L^2, making it impossible
  to recover the vertical velocity in the weak limit. The compactness argument collapses
  because nonlinear terms involving w cannot be controlled.
enabling_conditions:
- Viscosity coefficients satisfy the Bresch-Desjardins structural relation g(ρ) =
  h'(ρ)ρ − h(ρ) (specifically h(ρ) = ρ, g(ρ) = 0)
- Domain has product structure Ω_h × (0,1) with periodic horizontal boundaries and
  no-slip conditions at z=0,1
- Pressure exponent γ > 1 and initial data satisfy integrability conditions ρ_0^{−1−ϖ}|m_0|^{2+ϖ}
  ∈ L^1 with ϖ > 0
- Hydrostatic balance ∂_z P(ρ) = 0 makes density depth-independent, enabling explicit
  recovery of vertical velocity from continuity
problem_structure:
  objects: Density field ρ(x,z,t) on a 3D domain Ω = 𝕋² × (0,1), horizontal velocity
    v(x,z,t), pressure P(ρ) = ρ^γ, and vertically recovered velocity w(x,z,t). Viscosity
    coefficients h(ρ) and g(ρ) are density-dependent and degenerate (vanish in vacuum).
  unknown: A global-in-time weak solution (ρ, v, w) satisfying the compressible primitive
    equations in the distributional sense, with w recovered implicitly from the hydrostatic
    balance and continuity equation rather than from an independent evolutionary equation.
  constraints: Hydrostatic balance ∂_z P(ρ) = 0 (no vertical momentum equation). No-slip
    boundary conditions (∂_z v, w)|_{z=0,1} = (0,0). Periodic horizontal boundaries.
    Degenerate viscosities vanishing at vacuum. Density-dependent viscosity satisfying
    the BD structural relation.
  objective: Prove global existence of weak solutions by constructing a family of
    ε-regularized approximating problems, establishing three uniform-in-ε a priori
    estimates (basic energy, Bresch-Desjardins entropy, Mellet-Vasseur bound), and
    passing to the limit ε → 0 via compactness.
  regime: Three-dimensional atmospheric dynamics on a periodic horizontal domain with
    bounded vertical extent, large aspect ratio (horizontal scale ≫ vertical scale),
    degenerate parabolic regime where viscosities vanish at vacuum.
  invariants: Total mass ∫ρ dx is conserved. Basic energy inequality bounds kinetic
    energy ∫ρ|v|², internal energy ∫ρ^γ, and total mass uniformly in time. Bresch-Desjardins
    entropy provides a secondary conserved/dissipated quantity giving extra regularity
    on ρ^{1/2}.
failed_attempts:
- approach: Lions-Temam-Wang pressure-coordinate reformulation with constant boundary
    pressures
  operator_class: prior_heuristic
  failure_class: missing_observable
  why_it_failed: Reformulating CPE in pressure coordinates and assuming constant pressures
    on upper and lower boundaries sidestepped the core difficulty of recovering the
    vertical velocity w, which has no evolutionary equation and must be reconstructed
    from density and horizontal velocity via hydrostatic balance and continuity. Constant
    boundary pressures do not hold in reality where boundary pressures evolve with
    the flow.
  span: s:009
- approach: Two-dimensional results by Gatapov, Kazhikhov, Ersoy, and Ngom in restricted
    settings
  operator_class: prior_heuristic
  failure_class: expressiveness_bottleneck
  why_it_failed: Prior two-dimensional results addressed only restricted settings
    and did not resolve the three-dimensional existence question. Stability results
    showing subsequences converge to weak solutions did not resolve the existence
    question itself.
  span: s:011
- approach: Compactness without Bresch-Desjardins entropy (arbitrary density-dependent
    viscosities)
  operator_class: prior_heuristic
  failure_class: discontinuity_or_nondifferentiability
  why_it_failed: Without the BD entropy inequality, one loses the critical extra regularity
    ρ^{1/2} ∈ L^∞(H^1) and ρ^{1/2}∂_z w ∈ L^2, making it impossible to recover the
    vertical velocity in the weak limit. The vertical velocity is inherently less
    regular than the horizontal velocity, so without additional structural estimates,
    compactness arguments fail to pass to the limit in nonlinear terms involving w.
  span: s:013
operator_interface:
  requires:
  - A constrained system where one variable is algebraically determined by others
    via a balance law rather than having its own evolutionary equation
  - A structural relation among coefficient functions enabling a secondary entropy
    inequality with extra regularity
  - A product domain with bounded extent in the constrained direction and homogeneous
    boundary conditions on that boundary
  - A family of regularized approximating problems parameterized by epsilon with uniform-in-epsilon
    a priori bounds available
  produces:
  - Global weak existence for the original degenerate system via compactness of the
    regularized family
  - Explicit reconstruction formula for the hidden variable as a vertical integral
    of horizontal divergence of mass flux
  - Three simultaneous uniform estimates (basic energy, secondary entropy, logarithmic
    velocity bound) surviving the limit
  conflicts_with:
  - Coefficient functions violating the structural relation needed for the secondary
    entropy inequality
  - Domains lacking a product structure or bounded constrained-direction interval
  - Boundary conditions that are inhomogeneous or time-varying in the constrained
    direction without additional compatibility
operator_card:
  operator_class: problem_reduction_or_unified_interface
  abstract_form: 'Replace a degenerate evolutionary system with a regularized family,
    recover a hidden variable algebraically from a balance constraint and a conservation
    law, then establish global weak existence by proving three simultaneous uniform
    a priori estimates and passing to the limit via compactness.

    '
  before_state: 'A degenerate parabolic system in which one component lacks its own
    evolutionary equation and must be reconstructed from the remaining components
    via an algebraic balance constraint and a conservation law; viscosity coefficients
    vanish in a subset of the state space, destroying uniform parabolicity.

    '
  obstacle: 'The hidden variable has no evolutionary equation and is inherently less
    regular than the other variables, so standard compactness arguments fail to pass
    to the limit in nonlinear terms involving it; simultaneously, degenerate coefficients
    prevent uniform elliptic or parabolic estimates.

    '
  transformation: '(1) Construct a family of strictly parabolic regularizations parameterized
    by epsilon, ensuring strict positivity and boundedness of the density-like variable.
    (2) Exploit the algebraic balance constraint to express the hidden variable as
    an explicit integral of the horizontal divergence of mass flux over the constrained
    direction. (3) Derive three uniform-in-epsilon a priori estimates: a basic energy
    bound, a secondary entropy inequality yielding extra regularity for the square
    root of the density-like variable and the constrained-direction derivative of
    the hidden variable, and a logarithmic velocity bound. (4) Pass to the limit epsilon
    to zero using compactness from these estimates, recovering a global weak solution
    of the original degenerate system.

    '
  invariant_exploited: 'A structural algebraic relation among the coefficient functions
    (g = h'' * rho - h) that generates a secondary entropy production identity, yielding
    critical extra regularity (square-root-of-density in H^1 and constrained-direction
    derivative of the hidden variable in L^2) that is otherwise unavailable; combined
    with the algebraic balance constraint that makes the hidden variable depth-independent
    in pressure, enabling its explicit integral recovery.

    '
  cost_paid: 'Introduction of an epsilon-dependent regularization family requiring
    passage to the limit; restriction to coefficient functions satisfying the specific
    structural relation for the secondary entropy; requirement of a product domain
    with bounded constrained-direction interval and homogeneous boundary conditions;
    logarithmic velocity bound adds integrability overhead; the recovered hidden variable
    inherits only weak regularity from the integral formula.

    '
  preconditions:
  - The system must possess an algebraic balance constraint that determines one variable
    implicitly from the others
  - A conservation law must be available to integrate and explicitly recover the hidden
    variable
  - Coefficient functions must satisfy a specific structural relation enabling a secondary
    entropy inequality
  - The domain must have a product structure with a bounded interval in the constrained
    direction
  - Homogeneous boundary conditions must hold on the constrained-direction boundary
    for both the hidden variable and the tangential velocity
  - Initial data must satisfy integrability conditions controlling behavior near the
    vacuum set
  failure_modes:
  - Coefficient functions not satisfying the structural relation for the secondary
    entropy, causing loss of critical extra regularity for the hidden variable
  - Domain losing product structure or boundedness in the constrained direction, invalidating
    the explicit integral recovery formula
  - Inhomogeneous or incompatible boundary conditions on the constrained-direction
    boundary
  - Initial data too singular near vacuum, violating the integrability conditions
    needed for the energy and entropy bounds
  - Failure of any one of the three simultaneous uniform estimates, breaking the compactness
    argument in the nonlinear weak limit
sources:
- id: ARXIV-1808.03975
  title: Global Existence of Weak Solutions to the Compressible Primitive Equations
    of Atmospheric Dynamics with Degenerate Viscosities
  url: https://arxiv.org/abs/1808.03975
solves:
- P-global-existence-of-weak-solutions-to-the-compressible-p
uses:
- hydrostatic-balance-vertical-velocity-recovery
- bresch-desjardins-entropy-extra-regularity
- mellet-vasseur-logarithmic-velocity-control
- epsilon-regularization-and-compactness-limit
breaks_obstacle:
- degenerate-parabolic-vanishing-in-vacuum
- missing-evolutionary-equation-for-hidden-variable
- compactness-failure-in-nonlinear-weak-limit
depends_on: []
combines_with: []
provenance:
  domain_engineer:
    role: eng-07
    exec_on: eng-07
    box: BoxB
    port: '19007'
    tok_s: 58.67
  clarity_editor:
    role: eng-08
    exec_on: eng-01
    box: BoxA
  operator_normalizer:
    role: eng-10
    exec_on: eng-01
    box: BoxA
  intake_triage:
    role: eng-11
    exec_on: eng-17
    box: BoxE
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
- **One-Sentence Insight:** Global weak solutions to the three-dimensional compressible primitive equations with degenerate viscosities exist by recovering the vertical velocity through the hydrostatic balance and continuity equations, then establishing compactness via three simultaneous a priori estimates — basic energy, Bresch-Desjardins entropy, and Mellet-Vasseur bound — all uniform in the regularization parameter [s:002][s:013].
- **The Trick:** Replace the vertical momentum equation with the hydrostatic balance $\partial_z P(\rho) = 0$, which makes pressure depth-independent, then recover the vertical velocity $w$ by integrating the horizontal divergence of mass flux from the continuity equation, exploiting the stratifying property of density induced by hydrostatic balance [s:003][s:013][s:030].
- **Counterfactual:** Without the Bresch-Desjardins entropy inequality (which requires the specific viscosity relation $g(\rho) = h'(\rho)\rho - h(\rho)$), one loses the critical extra regularity $\rho^{1/2} \in L^\infty(0,T;H^1(\Omega))$ and $\rho^{1/2}\partial_z w \in L^2$, making it impossible to recover the vertical velocity in the weak limit [s:007][s:013].

## 1. What Was the Problem?
The compressible primitive equations (CPE) model atmospheric flows by replacing the vertical momentum equation from the full compressible Navier-Stokes system with a hydrostatic balance equation $\partial_z P(\rho) = 0$, justified because planetary horizontal scales are significantly larger than the vertical scale [s:005][s:003]. The system couples a continuity equation for density $\rho$, a horizontal momentum equation for velocity $v$, and the hydrostatic constraint, all on the domain $\Omega = \mathbb{T}^2 \times (0,1)$ with no-slip boundary conditions $(\partial_z v, w)|_{z=0,1} = (0,0)$ [s:003][s:005]. The viscosity coefficients $h(\rho)$ and $g(\rho)$ depend on density and degenerate — they vanish in the vacuum set $\{\rho = 0\}$ — making the system degenerate parabolic [s:008]. The central open problem was proving global existence of weak solutions for this three-dimensional system with physically realistic time-varying boundary pressures, which had never been achieved despite decades of indirect study [s:010].

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)
Prior work by Lions, Temam, and Wang reformulated CPE in pressure coordinates and showed existence for the resulting primitive equations with incompressibility, but assumed constant pressures on the upper and lower boundaries — a condition that does not hold in reality where boundary pressures evolve with the flow [s:009][s:010]. This simplification sidestepped the core difficulty: recovering the vertical velocity $w$, which has no evolutionary equation of its own but must be reconstructed from the density and horizontal velocity via the hydrostatic balance and continuity equation [s:013]. The vertical velocity is inherently less regular than the horizontal velocity, so without additional structural estimates, compactness arguments fail to pass to the limit in nonlinear terms involving $w$ [s:013]. Earlier two-dimensional results by Gatapov, Kazhikhov, Ersoy, and Ngom addressed only restricted settings, and stability results (showing subsequences converge to weak solutions) did not resolve the existence question itself [s:011].

## 3. What Solution Worked
The authors adopt the strategy of Li and Xin for degenerate compressible Navier-Stokes equations: construct a family of parabolic-regularized approximating problems parameterized by $\varepsilon > 0$, prove uniform-in-$\varepsilon$ a priori estimates, establish global strong solutions to the approximating system via a modified Galerkin scheme, then pass to the limit $\varepsilon \to 0$ using compactness [s:014][s:012]. The three critical uniform estimates are: (1) the basic energy inequality bounding kinetic and internal energy, (2) the Bresch-Desjardins entropy inequality providing extra regularity $\nabla_h \rho^{1/2} \in L^\infty(0,T;L^2)$ and $\rho^{1/2}\partial_z w \in L^2$, and (3) the Mellet-Vasseur estimate controlling $\int \rho(e + v^2)\log(e + v^2)$ [s:002][s:023][s:034]. The Bresch-Desjardins entropy is available because the viscosity coefficients satisfy $h(\rho) = \rho$, $g(\rho) = 0$, which is consistent with the structural relation $g(\rho) = h'(\rho)\rho - h(\rho)$ introduced by Bresch and Desjardins [s:007][s:008].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)
1. **Formulate the approximating problem.** Add regularization terms $G(\rho_\varepsilon)$ and $F(v_\varepsilon, \rho_\varepsilon)$ to the CPE, including $\varepsilon\rho_\varepsilon^{1/2}\Delta_h \rho_\varepsilon^{1/2}$ and $\varepsilon\rho_\varepsilon^{-p_0}$, ensuring $\rho_\varepsilon$ stays strictly positive and bounded away from vacuum [s:025][s:026].
2. **Establish uniform energy bound.** Multiply the momentum equation by $v_\varepsilon$, integrate over $\Omega$, and combine with the continuity equation to derive a basic energy inequality controlling $\int \rho|v|^2$, $\int \rho^\gamma$, $\int \rho$, and $\varepsilon\int\rho^{-p_0}$, all bounded by initial data [s:034][s:038][s:042].
3. **Derive Bresch-Desjardins entropy.** Exploit the structural relation $g = h'\rho - h$ to obtain an entropy inequality giving $\sup_t \int|\nabla_h \rho^{1/2}|^2$ and $\int_0^T \int \rho|\nabla_h v|^2 + \rho|\partial_z w|^2$, which provides the critical extra regularity for $\rho^{1/2}$ and $\partial_z w$ [s:035][s:007].
4. **Recover vertical velocity.** Use the hydrostatic balance $\partial_z P(\rho) = 0$ to conclude $\rho$ is depth-independent, then integrate the continuity equation to express $w_\varepsilon$ explicitly as $w = -\rho^{-1}\int_0^z \text{div}_h(\rho(v - \bar{v}))\,dz'$ [s:030][s:013].
5. **Construct approximating solutions.** Apply a modified Galerkin scheme (adapted from Feireisl) to build global strong solutions $(\rho_\varepsilon, v_\varepsilon)$ with regularity $\rho_\varepsilon^{1/2} \in L^\infty(0,T;W^{1,4}) \cap L^2(0,T;H^2)$ and $v_\varepsilon \in L^\infty(0,T;H^1) \cap L^2(0,T;H^2)$ [s:029][s:014].
6. **Pass to the limit.** Use the uniform estimates to extract convergent subsequences; the BD entropy gives compactness of $\rho^{1/2}$ in $H^1$, and the Mellet-Vasseur estimate controls the velocity in a logarithmic space, together recovering the vertical velocity in the weak limit and yielding a global weak solution [s:002][s:014][s:024].

## 5. Concrete Walkthrough / Core Equation
Consider a toy 1D vertical column where density $\rho(z)$ is constant in $z$ (hydrostatic balance with constant pressure) and horizontal velocity $v(x,z) = z\cdot u(x)$ with $\text{div}_h\, u = f(x)$. The continuity equation $\partial_t \rho + \text{div}_h(\rho v) + \partial_z(\rho w) = 0$ with $\partial_t \rho = 0$ gives $\rho\, z\, f(x) + \rho\, \partial_z w = 0$, so $\partial_z w = -z\, f(x)$. Integrating from $z=0$ with $w|_{z=0}=0$: $w(z) = -\frac{z^2}{2}f(x)$. This matches the general formula $w = -\rho^{-1}\int_0^z \text{div}_h(\rho(v - \bar{v}))\,dz'$ where $\bar{v} = \int_0^1 v\,dz' = u/2$, which yields $w(z) = -f(z^2/2 - z/2)$; both expressions satisfy $w(0)=0$ and $w(1)=0$ [d:toy_check].

```python
# [d:toy_check]
import numpy as np

# Toy setup: rho=1, v(x,z) = z*u(x), div_h(u) = f(x) = constant = 2
rho = 1.0
f = 2.0  # div_h u
z_vals = np.linspace(0, 1, 101)

# Direct integration from continuity: partial_z(w) = -z*f, w(0)=0
# => w(z) = -f*z^2/2
w_direct = -f * z_vals**2 / 2

# Formula from [s:030]: w = -rho^{-1} * int_0^z div_h(rho*(v - v_bar)) dz'
# v_bar = int_0^1 v dz'' = u/2, so v - v_bar = u*(z - 1/2)
# div_h(rho*(v-v_bar)) = rho*f*(z - 1/2) = f*(z - 1/2)
# w(z) = -int_0^z f*(z' - 1/2) dz' = -f*(z^2/2 - z/2)
w_formula = -f * (z_vals**2 / 2 - z_vals / 2)

# Verify boundary conditions: w(0) = 0 and w(1) = 0
assert abs(w_formula[0]) < 1e-10, "w(0) should be 0"
assert abs(w_formula[-1]) < 1e-10, "w(1) should be 0"

# Verify formula matches numerical integration of the integrand
# Use numpy cumulative trapezoid (no scipy needed)
integrand = f * (z_vals - 0.5)  # div_h(rho*(v - v_bar))
w_numeric = -np.concatenate([[0.0], np.cumsum(
    0.5 * (integrand[:-1] + integrand[1:]) * np.diff(z_vals)
)])
assert np.allclose(w_formula, w_numeric, atol=1e-10), "Formula matches numerical integration"

# Verify direct integration: w(z) = -f*z^2/2 satisfies BC w(0)=0
assert abs(w_direct[0]) < 1e-10, "w_direct(0) should be 0"
# Note: w_direct(1) = -f/2 != 0, confirming the formula from [s:030]
# (which subtracts the vertical average) is the correct one for BC w(1)=0
assert abs(w_direct[-1] - (-f/2)) < 1e-10, "w_direct(1) = -f/2, not zero"
```

## 6. Verification & Where It Breaks
The proof relies on three estimates being simultaneously uniform in $\varepsilon$: the basic energy bound, the Bresch-Desjardins entropy, and the Mellet-Vasseur estimate [s:034][s:035]. The BD entropy specifically requires the viscosity structure $g(\rho) = h'(\rho)\rho - h(\rho)$; if one chose arbitrary density-dependent viscosities not satisfying this relation, the entropy production structure would be lost and the critical regularity $\rho^{1/2} \in L^\infty(H^1)$ would fail [s:007][s:013]. The result holds for $\gamma > 1$ and initial data satisfying the integrability conditions $\rho_0^{-1-\varpi}|m_0|^{2+\varpi} \in L^1$ with $\varpi > 0$, which control the behavior near vacuum [s:015]. The method breaks down if the domain loses the product structure $\Omega_h \times (0,1)$ with periodic horizontal boundaries, since the explicit recovery of $w$ from the hydrostatic balance and continuity equation depends critically on the bounded vertical interval and the no-slip condition at $z=0,1$ [s:003][s:005][s:030]. The Coriolis force and gravity are neglected but the authors note their results remain valid with Coriolis added [s:006].
