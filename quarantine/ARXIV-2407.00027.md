---
schema_version: '2.1'
id: ARXIV-2407.00027
kind: solved_problem
title: A mathematical model for droplet separation by surface tension using contact cantilevers -- applications
  to {\it{in situ}} diagnosis and treatment
year: 2024
streams:
- engineering
solved_by: Human
epistemic_status: theoretical
distillation_status: staged
source_tier: A
license: arXiv-OA
source_sha256: 54629fe56664a97c343817491b9c6ddb8ca23c4360228b2b70d92b34a89342cf
one_sentence_insight: A single algebraic first integral of the nonlinear meniscus ODE converts break-off
  height and droplet area into closed-form functions of wetting angle and capillary length, enabling exact
  inversion.
the_trick: Because z² enters the Young–Laplace ODE linearly, one integration yields an algebraic relation
  z²(ẋ) instead of a second-order differential equation, collapsing the nonlinear boundary-value problem
  to quadrature. The pinch-off condition W₀ = 0 then reduces the remaining integral to a ₃F₂ hypergeometric
  function of cos²ϑ, giving an explicit invertible map from the measurable ratio H/W to the wetting angle
  ϑ.
counterfactual: Without the first-integral reduction, one must numerically integrate the full nonlinear
  ODE for every candidate (ϑ, σ/ρ) pair, making real-time in-situ diagnosis and treatment computationally
  impractical. Additionally, any formula requiring the unmeasurable internal height D = H − H₀ as input
  would be useless for a minimally-invasive cantilever device.
enabling_conditions:
- Rectangular slab cross-section so only one principal curvature is nonzero (vertical curvature dominates)
- z² enters the Young–Laplace curvature balance linearly, permitting exact first integration
- Pinch-off condition W₀ = 0 provides a second algebraic constraint closing the two-unknown system
- The ratio 2A/H² is a monotone function of ϑ on [0, π/2], guaranteeing unique inversion
problem_structure:
  objects: A rectangular cantilever slab of half-width W and length L partially immersed in a liquid;
    the meniscus profile x(z) governed by hydrostatic pressure ρgz balanced against Laplace curvature
    κᵥ; the break-off height H, droplet cross-sectional area A, and capillary length √(2σ/ρg).
  unknown: The material parameters σ/ρ (surface tension over density) and ϑ (maximum wetting angle), to
    be determined from the two measurable observables H (break-off height) and A (droplet area) without
    access to the internal height D.
  constraints: Only vertical curvature is nonzero (rectangular slab, one principal curvature); the meniscus
    must satisfy hydrostatic equilibrium at every point; pinch-off requires the minimum meniscus width
    W₀ to vanish; ϑ ∈ [0, π/2] and σ/ρg ∈ [H²/4, H²/2].
  objective: Derive exact closed-form algebraic expressions mapping (H, A) → (ϑ, σ/ρg) so that both parameters
    are identified from two measurable quantities in a single procedure.
  regime: Static capillary equilibrium of a Newtonian liquid under gravity; meniscus height H is on the
    order of the capillary length √(2σ/ρg); no dynamic or inertial effects; slab width W is finite and
    comparable to H.
  invariants: The capillary length √(2σ/ρg) is a material constant; the algebraic first integral z²(ẋ)
    = (2σ/ρg)[cosθ + ẋ/√(1+ẋ²)] is conserved along the meniscus profile; the ratio 2A/H² = 2(1−sinϑ)/(1+cosϑ)
    is a monotone invariant of ϑ alone.
failed_attempts:
- approach: Direct numerical integration of the full second-order nonlinear Young–Laplace ODE for each
    candidate parameter set
  operator_class: prior_heuristic
  failure_class: asymptotic_or_regime_breakdown
  why_it_failed: The nonlinear curvature expression κᵥ = ẍ/[1+ẋ²]^(3/2) couples slope to height, so no
    closed-form solution exists and numerical integration must be repeated for every (ϑ, σ/ρ) pair, which
    is too slow for real-time clinical diagnosis.
  span: s:006
- approach: Formulating the solution in terms of the internal height D = H − H₀ (the height at which the
    meniscus reaches its minimum width)
  operator_class: prior_heuristic
  failure_class: missing_observable
  why_it_failed: The quantity D is not directly measurable with a minimally-invasive cantilever device,
    so any formula requiring D as input is useless for the diagnostic application, rendering the approach
    practically infeasible.
  span: s:019
operator_interface:
  requires:
  - A second-order nonlinear ODE whose first integral admits a linear appearance of the dependent variable
    squared (z² enters linearly), enabling direct algebraic integration
  - A rectangular (single-principal-curvature) geometry so that only one curvature term is nonzero
  - At least two independently measurable scalar observables that map to the two unknowns via distinct
    closed-form relations
  - A boundary or pinch-off condition expressible as a vanishing-width constraint that reduces to a single
    definite integral
  produces:
  - Closed-form algebraic inversion from two measured observables to two unknown material/geometric parameters
    without numerical ODE integration
  - Exact parameter-recovery formula valid over the full admissible parameter range with provable bounds
  conflicts_with:
  - Geometries with two finite principal curvatures (e.g., cylindrical slabs) where the single-curvature
    reduction fails
  - Parameter regimes where the hypergeometric integral diverges (e.g., perfect-wetting limit θ→0⁺)
  - Systems where the first integral does not admit a linear z² term, preventing algebraic reduction
operator_card:
  operator_class: variational_or_energy_minimization
  abstract_form: 'A second-order nonlinear ODE arising from balancing a linear driving term against a
    nonlinear curvature expression is reduced to an algebraic relation by exploiting the linear appearance
    of the squared dependent variable in the first integral, then a boundary-constrained definite integral
    evaluated in closed form via hypergeometric functions yields an exact two-equation inversion from
    observables to unknowns.

    '
  before_state: 'A second-order nonlinear ODE coupling a squared dependent variable to a nonlinear curvature
    function, with two unknown parameters to identify from measurements, and one internal parameter that
    is not directly observable.

    '
  obstacle: 'The nonlinear curvature expression couples slope and height such that no general closed-form
    solution exists; additionally, a key internal parameter (the height at minimum width) is experimentally
    inaccessible, rendering any formula requiring it as input useless for real-time diagnosis.

    '
  transformation: 'Integrate the ODE once to obtain an algebraic (non-differential) relation between z²
    and the slope; extract the total-height formula by taking the asymptotic slope limit; impose the pinch-off
    boundary condition (vanishing minimum width) to reduce the problem to a single definite integral;
    evaluate that integral as a ₃F₂ hypergeometric function of the unknown angle; invert to express the
    angle in terms of the measurable height-to-width ratio; combine with a second closed-form area integral
    to eliminate the unmeasurable internal parameter and obtain an exact two-equation algebraic solution
    for both unknowns.

    '
  invariant_exploited: 'The squared dependent variable z² enters the first integral linearly, making direct
    integration possible without quadrature; this linearity is a consequence of the hydrostatic pressure
    being linear in height while the curvature enters through a single principal curvature of a rectangular
    cross-section.

    '
  cost_paid: 'The hypergeometric function ₃F₂ must be precomputed or tabulated for the inversion step;
    the closed-form area integral requires a specific substitution that is geometry-dependent; the method
    is restricted to single-curvature (rectangular slab) geometries and cannot be extended to doubly-curved
    interfaces without a fundamentally different treatment.

    '
  preconditions:
  - The governing ODE must have a first integral in which the squared dependent variable appears linearly
    (enabling direct algebraic integration)
  - The geometry must have exactly one nonzero principal curvature (rectangular or planar cross-section)
  - At least two independently measurable scalar observables must exist that map to the two unknowns through
    distinct closed-form expressions
  - A boundary or pinch-off condition must be expressible as a vanishing-width or vanishing-extent constraint
    reducible to a single definite integral
  failure_modes:
  - When both principal curvatures are finite and nonzero (e.g., cylindrical or spherical geometry), the
    single-curvature reduction fails and a coupled two-curvature system must be solved
  - In the perfect-wetting limit (contact angle → 0), the hypergeometric integral diverges logarithmically,
    making the inversion undefined
  - If the first integral does not admit a linear z² term (e.g., nonlinear hydrostatics or additional
    body forces), the algebraic reduction step is unavailable
  - If only one observable is available, the two-equation system is underdetermined and the unmeasurable
    internal parameter cannot be eliminated
sources:
- id: ARXIV-2407.00027
  title: A mathematical model for droplet separation by surface tension using contact cantilevers -- applications
    to {\it{in situ}} diagnosis and treatment
  url: https://arxiv.org/abs/2407.00027
solves:
- P-a-mathematical-model-for-droplet-separation-by-surface-t
uses:
- hydrostatic-curvature-equilibrium
- first-integral-reduction-of-nonlinear-ode
- boundary-condition-constrained-integration
- hypergeometric-closed-form-evaluation
- two-equation-algebraic-inversion
breaks_obstacle:
- nonlinear-ode-no-closed-form
- unmeasurable-internal-parameter
- real-time-parameter-identification
depends_on: []
combines_with:
- ARXIV-1503.04365
provenance:
  domain_engineer:
    role: eng-06
    exec_on: eng-06
    box: BoxB
    port: '19006'
    tok_s: 65.08
  clarity_editor:
    role: eng-08
    exec_on: eng-09
    box: BoxC
  operator_normalizer:
    role: eng-10
    exec_on: eng-04
    box: BoxB
  intake_triage:
    role: eng-11
    exec_on: eng-02
    box: BoxA
---

## 0. One-Sentence Insight & The Trick
- **One-Sentence Insight:** The exact shape of a meniscus pulled up by a rectangular cantilever slab is governed by a second-order ODE whose first integral reduces to an algebraic relation between height, slope, and the capillary length $\sqrt{2\sigma/\rho g}$, making the break-off height $\mathcal{H}$ and droplet area $\mathcal{A}$ closed-form functions of the wetting angle $\vartheta$ and material parameters $\sigma/\rho$ [s:005][s:013].
- **The Trick:** Instead of solving the full nonlinear ODE numerically, integrate once to get $z^2(\dot{x})$ in closed form, then impose the pinch-off condition $W_0 = 0$ to convert the problem into a single definite integral expressible as a ${}_3F_2$ hypergeometric function, yielding an explicit inversion $\vartheta = \mathcal{F}^{-1}(\mathcal{H}/W)$ [s:022][s:024][s:027].
- **Counterfactual:** Without the first-integral reduction, one would be stuck numerically integrating the nonlinear ODE for each candidate $(\vartheta, \sigma/\rho)$ pair, making real-time in-situ diagnosis and treatment impractical [s:019].

## 1. What Was the Problem?
A cantilever probe is lowered onto a liquid surface (e.g., tumor tissue) and raised vertically, pulling up a meniscus whose shape depends on surface tension $\sigma$, density $\rho$, gravity $g$, and the maximum wetting angle $\vartheta$ [s:002][s:003]. The goal is to determine, from measurable quantities alone—the maximum meniscus height $\mathcal{H}$ at break-off and the pinch-off droplet volume $\mathcal{V}$—the material parameters $\sigma/\rho$ and $\vartheta$, so that diagnosis (identifying the liquid type) and treatment (separating a droplet) can occur in a single procedure [s:002][s:036]. The slab has known half-width $W$ and length $L$, with rectangular cross-section, so only one principal curvature is nonzero [s:009][s:011]. The challenge is to find exact, closed-form relationships between the observables $(\mathcal{H}, \mathcal{A})$ and the unknowns $(\vartheta, \sigma/\rho)$ without requiring direct measurement of the inaccessible sub-height $\mathcal{D} = \mathcal{H} - \mathcal{H}_0$ [s:019].

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)
The governing equation is a second-order nonlinear ODE arising from the Young–Laplace condition balancing hydrostatic pressure against surface curvature [s:005][s:006]. In general, such ODEs describing capillary surfaces lack closed-form solutions because the curvature expression $\kappa_v = \ddot{x}/[1+(\dot{x})^2]^{3/2}$ couples the slope nonlinearly to the height [s:006]. Prior approaches would need to solve this ODE numerically for each parameter set, which is too slow for real-time clinical diagnosis [s:019]. Furthermore, the key internal quantity $\mathcal{D} \equiv \mathcal{H} - \mathcal{H}_0$—the height at which the meniscus reaches its minimum width—is not directly measurable with a minimally-invasive cantilever device, so any formula requiring $\mathcal{D}$ as input is useless for the diagnostic application [s:019]. The bottleneck was therefore both computational (nonlinear ODE) and practical (unmeasurable internal parameter).

## 3. What Solution Worked
The author performed an exact analytical integration of the ODE by exploiting the fact that $z^2$ appears linearly in the first integral, yielding the algebraic relation $z^2(\dot{x}) = \frac{2\sigma}{\rho g}\left[\cos\theta + \frac{\dot{x}}{\sqrt{1+\dot{x}^2}}\right]$ [s:013]. From this, the total meniscus height satisfies $H^2 = \frac{2\sigma}{\rho g}[1+\cos\theta]$, and the extremal height at break-off is $\mathcal{H} = \sqrt{\frac{2\sigma}{\rho g}[1+\cos\vartheta]}$ [s:017][s:018]. The pinch-off condition $W_0 = 0$ was then imposed by solving for $x(z)$ and requiring the minimum width to vanish, which produced a single definite integral expressible as a ${}_3F_2$ hypergeometric function of $\cos^2\vartheta$ [s:022][s:024]. This gave $\mathcal{H} = \mathcal{F}(\vartheta)\,W$, an explicit formula invertible to find $\vartheta$ from the measured ratio $\mathcal{H}/W$ [s:026][s:027]. Finally, computing the droplet cross-sectional area $\mathcal{A} = \frac{2\sigma}{\rho g}(1-\sin\vartheta)$ provided a second equation, and the pair $(\mathcal{H}, \mathcal{A})$ was solved exactly to yield $\sigma/\rho g$ without needing $\mathcal{D}$ [s:033][s:035].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)
1. **Set up hydrostatic equilibrium:** Balance hydrostatic pressure $\rho g z$ against the Laplace pressure from meniscus curvature $\kappa_v$, giving a second-order ODE in $x(z)$ for a rectangular slab where only vertical curvature matters [s:005][s:006][s:011].
2. **Integrate once to get $z^2(\dot{x})$:** Because $z^2$ enters linearly, integrate directly to obtain $z^2 = \frac{2\sigma}{\rho g}\left[\cos\theta + \frac{\dot{x}}{\sqrt{1+\dot{x}^2}}\right]$, an algebraic (not differential) relation [s:013].
3. **Extract total height formula:** Set $\dot{x}\to\infty$ (free surface) to get $H^2 = \frac{2\sigma}{\rho g}[1+\cos\theta]$, linking meniscus height to wetting angle [s:015][s:017].
4. **Impose pinch-off condition $W_0=0$:** Solve for $x(z)$ by substituting $\lambda = (z^2-\mathcal{D}^2)/\mathcal{D}^2$, requiring the minimum width to vanish, which yields a definite integral equal to $W/H$ times a known factor [s:021][s:022][s:023].
5. **Evaluate integral as ${}_3F_2$:** The integral $\int_0^1 \frac{\lambda\cos\vartheta}{\sqrt{(1-\lambda)(1-\lambda^2\cos^2\vartheta)}}d\lambda$ evaluates to $\frac{4\cos\vartheta}{3}\,{}_3F_2\!\left(\frac{1}{2},1,\frac{3}{2};\frac{5}{4},\frac{7}{4};\cos^2\vartheta\right)$, giving $\mathcal{H}=\mathcal{F}(\vartheta)\,W$ [s:024][s:026].
6. **Invert to find $\vartheta$:** From measured $\mathcal{H}/W$, invert $\mathcal{F}$ to get $\cos\vartheta$, then use $\sigma/\rho g = g\mathcal{H}^2/[2(1+\cos\vartheta)]$ [s:027][s:030].
7. **Compute droplet area $\mathcal{A}$:** Integrate $z\,dx$ over the droplet cross-section using the substitution $\nu = \frac{\rho g}{2\sigma}(\mathcal{D}^2 - z^2)$ to get $\mathcal{A} = \frac{2\sigma}{\rho g}(1-\sin\vartheta)$ [s:031][s:032][s:033].
8. **Solve the two-equation system:** Combine $\mathcal{A} = \frac{2\sigma}{\rho g}(1-\sin\vartheta)$ and $\mathcal{H}^2 = \frac{2\sigma}{\rho g}[1+\cos\vartheta]$ to get the exact closed-form $\frac{\sigma}{\rho g} = \frac{\mathcal{H}^2}{4}\left[1+\left(1-\sqrt{2\mathcal{A}/\mathcal{H}^2}\right)^2\right]$ [s:034][s:035].

## 5. Concrete Walkthrough / Core Equation
Let us verify the exact formula $\frac{\sigma}{\rho g} = \frac{\mathcal{H}^2}{4}\left[1+\left(1-\sqrt{2\mathcal{A}/\mathcal{H}^2}\right)^2\right]$ by choosing a concrete wetting angle and computing $\mathcal{H}$ and $\mathcal{A}$ from the closed-form expressions, then inverting to recover $\sigma/\rho g$ [d:toy_check].

Take $\vartheta = \pi/4$ (45°), $\sigma/\rho g = 1$ (dimensionless units), and $g=1$. Then:
- $\mathcal{H}^2 = 2(1+\cos\vartheta) = 2(1+\frac{\sqrt{2}}{2}) = 2+\sqrt{2}$, so $\mathcal{H} = \sqrt{2+\sqrt{2}}$ [s:018].
- $\mathcal{A} = 2(1-\sin\vartheta) = 2(1-\frac{\sqrt{2}}{2}) = 2-\sqrt{2}$ [s:033].
- Compute $2\mathcal{A}/\mathcal{H}^2 = (4-2\sqrt{2})/(2+\sqrt{2})$. Rationalizing: multiply by $(2-\sqrt{2})/(2-\sqrt{2})$ gives $(4-2\sqrt{2})(2-\sqrt{2})/(4-2) = (8-4\sqrt{2}-4\sqrt{2}+4)/2 = (12-8\sqrt{2})/2 = 6-4\sqrt{2}$. So $\sqrt{2\mathcal{A}/\mathcal{H}^2} = \sqrt{6-4\sqrt{2}}$. Note $6-4\sqrt{2} = (2-\sqrt{2})^2$, so $\sqrt{2\mathcal{A}/\mathcal{H}^2} = 2-\sqrt{2}$ [d:toy_check].
- Then $1-(2-\sqrt{2}) = \sqrt{2}-1$, and $(\sqrt{2}-1)^2 = 3-2\sqrt{2}$ [d:toy_check].
- Final: $\frac{\mathcal{H}^2}{4}[1+3-2\sqrt{2}] = \frac{2+\sqrt{2}}{4}(4-2\sqrt{2}) = \frac{(2+\sqrt{2})(4-2\sqrt{2})}{4} = \frac{8-4\sqrt{2}+4\sqrt{2}-4}{4} = \frac{4}{4} = 1$ ✓ [d:toy_check].

```python
# [d:toy_check]
import numpy as np

# Choose vartheta = pi/4, sigma/(rho*g) = 1
vartheta = np.pi / 4
sigma_over_rho_g = 1.0

# Forward: compute H^2 and A from closed-form expressions
H_squared = 2 * sigma_over_rho_g * (1 + np.cos(vartheta))
A = 2 * sigma_over_rho_g * (1 - np.sin(vartheta))

# Inverse: recover sigma/(rho*g) from H and A
ratio = 2 * A / H_squared
recovered = (H_squared / 4) * (1 + (1 - np.sqrt(ratio))**2)

# Verify round-trip
assert np.isclose(recovered, sigma_over_rho_g, rtol=1e-12), f"Round-trip failed: {recovered} != {sigma_over_rho_g}"
```

## 6. Verification & Where It Breaks
The formula $\sigma/\rho g = \frac{\mathcal{H}^2}{4}[1+(1-\sqrt{2\mathcal{A}/\mathcal{H}^2})^2]$ is exact within the model assumptions and verified algebraically above [s:035]. The theoretical bounds $\sigma/\rho g \in [\mathcal{H}^2/4,\, \mathcal{H}^2/2]$ follow because $2\mathcal{A}/\mathcal{H}^2 = 2(1-\sin\vartheta)/(1+\cos\vartheta)$ is monotonically decreasing from 1 (at $\vartheta=0$) to 0 (at $\vartheta=\pi/2$) [s:037][s:038]. The model breaks down in two regimes: (1) perfect wetting $\vartheta\to 0^+$, where the integral defining $\mathcal{F}(\vartheta)$ diverges logarithmically, meaning break-off with perfect wetting requires either $W\to\infty$ or $\mathcal{H}=0$ (no meniscus) [s:028]; (2) cylindrical slab geometry, where the horizontal curvature $R_\parallel$ is finite and the single-curvature assumption fails, requiring a two-curvature treatment not covered by this analysis [s:009][s:011]. The practical discrimination power is strong: blood and mercury differ by 3 orders of magnitude in $\sigma/\rho g$ ($5.692\times10^{-6}$ m² vs $3.594\times10^{-3}$ m² at STP), enabling clear live differentiation [s:039][s:040].
