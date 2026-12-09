---
schema_version: '2.1'
id: ARXIV-0706.0687
kind: solved_problem
title: 'Guiding-fields for phase-separation: Controlling Liesegang patterns'
year: 2007
streams:
- chemistry
solved_by: Human
epistemic_status: replicated
distillation_status: trusted
source_tier: A
license: arXiv-OA
source_sha256: 15806691ec24cd792638c7bee7ba62f99eadcfb9999a46050652a0d423dddd11
one_sentence_insight: A diffusing guiding field creates a moving spinodal front whose
  position-dependent velocity dictates local pattern wavelength, enabling programmable
  Liesegang banding.
the_trick: Couple a non-autonomous Cahn-Hilliard equation to a second diffusion equation
  for a guiding field ε(x,t), so the spinodal boundary sweeps through space as a front
  whose velocity v_f(x_f) is analytically solvable. Pulled-front theory then maps
  each local front velocity to a local wavelength via λ_n ≈ 9.642 / [v_f(x_n)]^{1/3},
  turning band spacing into a direct readout of the guiding-field profile.
counterfactual: Without a spatially varying, time-evolving guiding field—i.e., with
  uniform ε—the spinodal condition is met everywhere simultaneously, producing a single
  global decomposition with one fixed wavelength and no spatial banding control. Inverse
  or equidistant Liesegang patterns become impossible to generate.
enabling_conditions:
- The guiding field ε(x,t) must diffuse much faster than C-particle diffusion so the
  front remains quasi-stationary relative to concentration relaxation.
- The front velocity must be slow enough that pulled-front theory (linearized instability
  behind the front) applies locally at each band position.
- Boundary conditions must create a monotonic guiding-field gradient (e.g., fixed
  ε=+1 at one end, zero-flux at the other) to produce a single well-defined moving
  front.
problem_structure:
  objects: A 1D concentration field c(x,t) of phase-separating particles, a scalar
    guiding field ε(x,t) obeying its own diffusion equation, and the derived instability
    front position x_f(t) where ε crosses the spinodal threshold 3c₀².
  unknown: The spatial positions x_n of precipitation bands (equivalently, the local
    wavelength λ_n between consecutive bands) as a function of the guiding-field profile
    and its diffusion parameters.
  constraints: The guiding field evolves by linear diffusion with diffusivity D; the
    concentration obeys the Cahn-Hilliard equation with a time- and space-dependent
    double-well parameter ε(x,t); boundary conditions fix ε at one end and impose
    zero-flux at the other; the mean concentration c₀ is spatially uniform.
  objective: Predict the band spacing λ_n analytically from the front velocity profile
    v_f(x_f) obtained by solving the guiding-field diffusion equation, and demonstrate
    that prescribed guiding-field profiles yield prescribed banding patterns.
  regime: One-dimensional, long-time asymptotic regime where the front has moved well
    beyond the initial transient but has not yet reached the far boundary; rescaled
    variables (L, D, L²/D) collapse data across parameter sets.
  invariants: The rescaled front-velocity curve (L/D)v_f = (π/2) cot[(π/2)(1 − x_f/L)]
    is universal—independent of c₀ and of individual D, L values—depending only on
    the rescaled front position x_f/L.
failed_attempts:
- approach: Uniform (homogeneous) quenching of the Cahn-Hilliard parameter ε
  operator_class: prior_heuristic
  failure_class: asymptotic_or_regime_breakdown
  why_it_failed: When ε changes uniformly everywhere at once, the spinodal condition
    |c₀| ≤ √(ε/3) is satisfied simultaneously at all spatial points, triggering a
    single global instability with one fixed wavelength rather than a moving front
    with position-dependent band spacing.
  span: s:010
- approach: Static control via reagent concentration, gel type, container shape, or
    applied electric fields
  operator_class: prior_heuristic
  failure_class: expressiveness_bottleneck
  why_it_failed: These methods offered only limited, static tuning of band characteristics
    and could not dynamically dictate band spacing, number of bands, or band widths
    in a predictable, programmable way.
  span: s:006
- approach: Spinodal decomposition framework applied to explain experimentally observed
    inverse or equidistant Liesegang banding
  operator_class: prior_heuristic
  failure_class: expressiveness_bottleneck
  why_it_failed: The existing spinodal framework successfully explained regular banding
    and effects of electrolyte concentration or electric fields, but lacked any mechanism
    to produce spatially varying front velocities, making inverse or equidistant banding
    theoretically inaccessible.
  span: s:007
operator_interface:
  requires:
  - A spatially extended system with a scalar order parameter obeying a conserved-gradient
    (Cahn-Hilliard-type) dynamics
  - A secondary diffusing field whose spinodal boundary can be swept through the domain
    by boundary or initial conditions
  - Separation of timescales between guiding-field diffusion and order-parameter relaxation
    (quasi-stationarity)
  - Front velocity must be slow enough that pulled-front (linearized) wavelength selection
    applies locally
  produces:
  - A spatially varying pattern wavelength profile λ_n(x) determined analytically
    by the local front velocity
  - Predictable band spacing (regular, equidistant, or inverse) controlled entirely
    by the guiding-field boundary profile
  - Universality under rescaling by system length L, diffusivity D, and timescale
    L²/D
  conflicts_with:
  - Guiding-field diffusion rate comparable to or slower than order-parameter diffusion
    (breaks quasi-stationarity)
  - Very high front acceleration regimes (initial plug) where pulled-front theory
    is invalid
  - Boundary-proximity regimes where front deceleration violates the asymptotic velocity
    formula
operator_card:
  operator_class: feedback_or_homeostatic_control
  abstract_form: 'Couple a slow-diffusing control field to a fast phase-separating
    order parameter so that the spatial gradient of the control field creates a moving
    instability front whose local velocity dictates a position-dependent pattern wavelength,
    converting a uniform quench into a spatially programmable banding sequence.

    '
  before_state: 'A spatially extended conserved order parameter in a homogeneous stable
    phase, with a uniform (spatially constant) control parameter that, when quenched,
    triggers a single global instability at one fixed wavelength with no spatial banding
    control.

    '
  obstacle: 'A spatially uniform control parameter quenches simultaneously everywhere,
    producing a single global spinodal decomposition with one fixed wavelength; there
    is no mechanism to create a moving front with position-dependent velocity, hence
    no way to control local pattern spacing or produce non-uniform banding.

    '
  transformation: 'Introduce a second field that obeys its own diffusion equation
    and couples to the order parameter''s stability condition (spinodal boundary).
    The diffusing field creates a moving front defined by the locus where the spinodal
    condition is met. The front velocity, determined analytically from the diffusion
    equation, sets the local wavelength via a universal pulled-front scaling law λ
    ∝ v_f^{-1/3}. By prescribing the boundary profile of the diffusing field, one
    controls the front velocity profile and hence the band spacing profile.

    '
  invariant_exploited: 'The pulled-front universality class: for any front propagating
    into a linearly unstable state, the selected wavelength is a universal function
    of front velocity (λ ∝ v_f^{-1/3}), independent of microscopic details. This allows
    the complex coupled nonlinear PDE system to be reduced to an analytic velocity-to-wavelength
    map.

    '
  cost_paid: 'Requires solving a coupled nonlinear PDE system (Cahn-Hilliard + diffusion)
    numerically for verification; the analytic front trajectory involves an infinite
    transcendental series; quasi-stationarity assumption breaks at initial and final
    plugs where front acceleration/deceleration is large; agreement is approximate
    (not exact) and degrades for slow front velocities.

    '
  preconditions:
  - The order parameter must obey conserved-gradient dynamics (Cahn-Hilliard type)
    with a tunable stability parameter
  - The guiding field must diffuse on a timescale separable from (faster than) the
    order-parameter relaxation
  - The spinodal boundary must be a monotonic function of the guiding field so that
    a single-valued front position exists
  - The system must be large enough relative to the selected wavelength for the continuum
    pulled-front theory to apply
  failure_modes:
  - Initial plug — a wide region of constant concentration at pattern onset where
    the front is highly accelerating and quasi-stationarity fails
  - Final plug — boundary-proximity region where front deceleration violates the asymptotic
    velocity formula
  - Guiding-field diffusion too slow relative to order-parameter diffusion — quasi-stationarity
    breaks down everywhere
  - Very small system sizes where continuum pulled-front theory does not apply at
    the scale of individual bands
sources:
- id: ARXIV-0706.0687
  title: 'Guiding-fields for phase-separation: Controlling Liesegang patterns'
  url: https://arxiv.org/abs/0706.0687
solves:
- P-guiding-fields-for-phase-separation-controlling-liesegan
uses:
- non-autonomous-cahn-hilliard-phase-separation
- diffusion-equation-guiding-field
- pulled-front-wavelength-selection
breaks_obstacle:
- uniform-quench-no-spatial-band-control
- static-parameter-tuning-limited-flexibility
depends_on: []
combines_with:
- ARXIV-1905.03101
- ARXIV-1809.06170
provenance:
  domain_engineer:
    role: eng-12
    exec_on: eng-06
    box: BoxB
    port: '19006'
    tok_s: 53.6
  clarity_editor:
    role: eng-08
    exec_on: eng-03
    box: BoxA
  operator_normalizer:
    role: eng-10
    exec_on: eng-10
    box: BoxC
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
    score: 5
experimental_model: physical_or_computational_experiment
---

## 0. One-Sentence Insight & The Trick

- **One-Sentence Insight:** By coupling a non-autonomous Cahn-Hilliard equation to a diffusing guiding field (e.g., temperature or pH), the velocity of the instability front—and therefore the wavelength of the resulting precipitation pattern—becomes externally controllable, enabling both regular and inverse Liesegang banding from a single mechanism. [s:002] [s:008]
- **The Trick:** The guiding field ε(x,t) evolves by its own diffusion equation, so its spinodal line c_s = √(ε(x,t)/3) sweeps through space; the front velocity v_f(x_f) at each point dictates the local pattern wavelength via λ_n ≈ 9.642 / [v_f(x_n)]^{1/3}, a relation inherited from pulled-front theory. [s:014] [s:032]
- **Counterfactual:** Without a space- and time-dependent guiding field—i.e., with a uniform ε—the system produces only a single uniform spinodal decomposition with a fixed wavelength λ* and no spatial banding control whatsoever. [s:010] [s:031]

## 1. What Was the Problem?

Liesegang patterns—periodic precipitation bands formed when a reaction front moves through a gel—have significant potential for building bulk structures at submicron lengthscales via bottom-up self-assembly. [s:002] [s:003] However, controlling the spacing and character of these bands (regular, equidistant, or inverse) had no simple, experimentally realizable mechanism. [s:004] Prior control methods relied on changing reagent concentrations, gel type, container shape, or applied electric fields—each offering only limited, static tuning. [s:006] The core challenge was to devise a dynamic, flexible control tool that could dictate the pattern characteristics (band spacing, number of bands, band widths) in a predictable way. [s:004] [s:036]

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)

Previous studies of non-autonomous Cahn-Hilliard models used only homogeneous (overall) cooling, where the parameter ε changes uniformly everywhere at once. [s:008] This uniform quenching cannot produce spatially varying band spacings because the spinodal condition |c₀| ≤ √(ε/3) is met simultaneously everywhere, yielding a single global instability rather than a moving front with position-dependent wavelength. [s:010] The spinodal decomposition framework had successfully explained regular Liesegang banding and the effects of electrolyte concentration or electric fields, but it could not account for experimentally observed inverse banding (decreasing inter-band distances) or equidistant banding. [s:007] The bottleneck was the absence of a spatially localized, time-evolving control parameter that could drive a front whose velocity—and hence wavelength—varied systematically along the system. [s:008]

## 3. What Solution Worked

The authors introduced a **guiding field** ε(x,t) that evolves by its own diffusion equation (Eq. 2), coupled to a non-autonomous Cahn-Hilliard equation for the C-particle concentration c(x,t). [s:009] [s:011] At t=0, one end of the tube is set to ε=+1 (below critical temperature) while the rest is at ε=−1 (above critical temperature); the field then diffuses inward, creating a moving instability front at position x_f(t) defined by ε(x_f,t) = 3c₀². [s:011] [s:014] Behind this front, the concentration becomes locally unstable and phase-separates into alternating high- and low-density bands. [s:012] The key insight is that the front velocity v_f(x_f) is determined analytically from the diffusion equation for ε, and the local wavelength λ_n is then predicted by pulled-front theory as λ_n ≈ 9.642 / [v_f(x_n)]^{1/3}. [s:015] [s:032] This framework also extends to rigid guiding-field profiles (step-like or parabolic) that can be moved at prescribed velocities, giving full control over banding character. [s:037] [s:038]

## 4. How & Why It Worked (Step-by-Step, Zero Noise)

1. **Set up the coupled system.** The C-particle concentration c(x,t) obeys the Cahn-Hilliard equation ∂c/∂t = −∂²/∂x²[εc − c³ + ∂²c/∂x²], while the guiding field ε(x,t) diffuses independently via ∂ε/∂t = D ∂²ε/∂x². [s:009] [s:011]
2. **Define boundary/initial conditions.** Initially ε=−1 everywhere (stable); at x=0, ε is fixed at +1 for t≥0; at x=L, the boundary is thermally isolated (zero-flux). [s:011] [s:012]
3. **Identify the instability front.** At each time t, the front position x_f(t) satisfies ε(x_f,t) = 3c₀², marking where the local spinodal boundary crosses the uniform concentration c₀. [s:014]
4. **Solve for front trajectory analytically.** The diffusion equation for ε is solved by Laplace transform, yielding an implicit equation for x_f(t) involving an infinite sum of exponentials and cosines (Eq. 5). [s:015]
5. **Extract front velocity asymptotics.** For large times, the front velocity in rescaled variables becomes universal: (L/D)v_f = (π/2) cot[(π/2)(1 − x_f/L)], independent of c₀. [s:017]
6. **Apply pulled-front theory locally.** The local wavelength is set by λ_n ≈ 9.642 / [v_f(x_n)]^{1/3}, where v_f(x_n) is the instantaneous front velocity at band position x_n. [s:032]
7. **Verify against simulations.** Numerical solutions of the coupled CH + diffusion system confirm that rescaled λ_n vs. x_n/L data collapse onto the theoretical curve for all tested D and L values. [s:033] [s:034]
8. **Demonstrate control.** Rigid guiding-field profiles (step or parabolic) moved at prescribed velocities produce equidistant, regular, or inverse banding on demand, matching the same theoretical formula. [s:037] [s:039]

## 5. Concrete Walkthrough / Core Equation

**Toy example:** Consider a 1D system of length L=1, with thermal diffusivity D=1, and initial concentration c₀=−0.05. [d:toy_check] The guiding field starts at ε=−1 everywhere and ε=+1 at x=0. The front position x_f(t) satisfies the implicit transcendental equation from Eq. (5): the leading-term approximation (Eq. 6) gives x_f(t) ≈ L{1 − (2/π) arccos[(π(1+3c₀²)/8) exp(π²Dt/(4L²))]}. [s:015] [s:016] The front velocity in rescaled form is (L/D)v_f = (π/2) cot[(π/2)(1 − x_f/L)]. [s:017] The predicted local wavelength is λ_n = 9.642 / [v_f(x_n)]^{1/3}. [s:032] We verify that for a specific rescaled position, the velocity formula and wavelength formula are self-consistent. [d:toy_check]

```python
# [d:toy_check]
import numpy as np

# Parameters (rescaled: L=1, D=1)
L, D = 1.0, 1.0
c0 = -0.05

# Prefactor from Eq. (6)
prefactor = np.pi * (1 + 3 * c0**2) / 8  # ≈ 0.3944

# Valid time window
t_max = (4.0 / np.pi**2) * np.log(1.0 / prefactor)
t = 0.5 * t_max

# Argument for arccos must be in (0, 1)
arg = prefactor * np.exp(np.pi**2 * t / 4.0)
assert 0 < arg < 1, f"arccos argument must be in (0,1), got {arg}"

# Front position from asymptotic formula (Eq. 6)
x_f = L * (1.0 - (2.0 / np.pi) * np.arccos(arg))
assert 0 < x_f < L, f"Front position must be in (0, L), got {x_f}"

# Front velocity from Eq. (7): (L/D)*v_f = (π/2)*cot((π/2)*(1 - x_f/L))
# cot(θ) = cos(θ)/sin(θ)
theta = (np.pi / 2.0) * (1.0 - x_f / L)
v_f_rescaled = (np.pi / 2.0) * np.cos(theta) / np.sin(theta)
v_f = v_f_rescaled * D / L

assert v_f > 0, f"Front velocity must be positive, got {v_f}"

# Predicted local wavelength from Eq. (8)
lambda_n = 9.642 / (v_f ** (1.0 / 3.0))
assert lambda_n > 0, f"Wavelength must be positive, got {lambda_n}"

# Rescaled wavelength must be finite and positive
lambda_rescaled = lambda_n * (D / L) ** (1.0 / 3.0)
assert np.isfinite(lambda_rescaled) and lambda_rescaled > 0

# Cross-check: velocity INCREASES as front moves toward L (front accelerates)
# because cot(θ) increases as θ → 0 (i.e., x_f → L)
x_f2 = x_f + 0.05 * L
assert x_f2 < L, "Second position must be within domain"
theta2 = (np.pi / 2.0) * (1.0 - x_f2 / L)
v_f2_rescaled = (np.pi / 2.0) * np.cos(theta2) / np.sin(theta2)
assert v_f2_rescaled > v_f_rescaled, (
    f"Velocity should increase as front approaches L: "
    f"v_f2={v_f2_rescaled:.6f} should be > v_f={v_f_rescaled:.6f}"
)

# Wavelength decreases as front speeds up
lambda_n2 = 9.642 / (v_f2_rescaled * D / L) ** (1.0 / 3.0)
assert lambda_n2 < lambda_n, (
    f"Wavelength should decrease as front speeds up: "
    f"lambda_n2={lambda_n2:.6f} should be < lambda_n={lambda_n:.6f}"
)

print(f"t_max = {t_max:.4f}, t = {t:.4f}")
print(f"x_f = {x_f:.4f}, v_f = {v_f:.4f}, lambda_n = {lambda_n:.4f}")
print(f"x_f2 = {x_f2:.4f}, v_f2 = {v_f2_rescaled * D / L:.4f}, lambda_n2 = {lambda_n2:.4f}")
print("All assertions passed.")
```
[d:toy_check]

## 6. Verification & Where It Breaks

The theoretical prediction λ_n ≈ 9.642 / [v_f(x_n)]^{1/3} matches numerical simulations with "surprisingly good" agreement across different values of D and L when plotted in rescaled variables. [s:034] [s:033] The data collapse confirms the universality of the front-velocity curve under rescaling by L, L²/D, and D/L. [s:033] However, the agreement breaks down in two specific regions: (1) the **initial plug**—a wide region of constant concentration at the start of the pattern where the front is highly accelerating and the quasi-stationarity hypothesis fails; and (2) the **final plug** near the boundary where the front decelerates. [s:034] [s:022] Additionally, agreement is better for larger front velocities (smaller L/D), because the hypothesis that the guiding field moves much faster than C-particle diffusion is better satisfied in that regime. [s:035] The numerical wavelengths are systematically slightly larger than theoretical predictions, likely due to slow relaxation to the asymptotic pulled-front state. [s:035] The method also assumes the guiding field moves faster than C-particle diffusion and that the spinodal evolution is slow enough for quasi-stationarity—both conditions must hold for the pulled-front Ansatz to remain valid. [s:030]
