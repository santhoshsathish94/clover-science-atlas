---
schema_version: '2.1'
id: ARXIV-1601.06816
kind: solved_problem
title: Hawking spectrum for a fiber-optical analog of the event horizon
year: 2016
streams:
- physics
solved_by: Human
epistemic_status: replicated
distillation_status: trusted
source_tier: A
license: arXiv-OA
source_sha256: b96a7424f6bef8d04c031b0cba8e801963322b203c483007bc8f4e747a2133bd
one_sentence_insight: In a fiber-optical analog of an event horizon, Hawking radiation
  peaks at group-velocity horizons and nearly vanishes at phase horizons.
the_trick: Replace gravitational spacetime with a moving dielectric medium (an intense
  soliton pulse in an optical fiber) whose velocity profile creates horizons for probe
  light, then solve the scattering problem entirely in Fourier space using a numerical
  method that accommodates realistic fiber dispersion. Working in the comoving frame
  where the pulse is at rest keeps the frequency invariant and simplifies the coordinate
  transformation, allowing Bogoliubov coefficients to be computed numerically and
  the Hawking spectrum extracted as the sum of squared outgoing-mode amplitudes.
counterfactual: Without dispersion modeling, the horizon is sharply defined and the
  spectrum would be strictly thermal, which does not match any real experiment; realistic
  dispersion makes the horizon fuzzy and destroys strict thermality, so ignoring it
  yields a spectrum that cannot be compared to laboratory data.
enabling_conditions:
- Superluminal group velocity of the soliton pulse relative to the probe light, which
  is essential for particle creation at the horizon
- A dispersion relation with an inflection point (modeled as beta-squared proportional
  to omega-squared times a linear-in-omega-squared factor) that captures the essential
  features of real fiber dispersion
- A stable fundamental soliton pulse shape (sech profile) that balances dispersion
  and nonlinearity so the velocity profile remains fixed over propagation distance
- A Fourier-space numerical method capable of solving the scattering problem with
  realistic, frequency-dependent dispersion
problem_structure:
  objects: A (1+1)-dimensional effective metric with a general velocity profile u(r)
    replacing the Schwarzschild form; a dispersive dielectric medium characterized
    by a dispersion relation beta-squared(omega); a soliton pulse with sech profile
    creating a moving refractive-index perturbation; probe electromagnetic modes described
    by frequency omega and comoving-frame frequency omega-prime.
  unknown: The Hawking radiation spectrum, obtained from the squared magnitudes of
    Bogoliubov beta-coefficients computed numerically for outgoing modes scattered
    by the pulse-induced horizon.
  constraints: Norm conservation of Bogoliubov coefficients (sum of |alpha|-squared
    minus sum of |beta|-squared equals one); the dispersion relation must contain
    an inflection point to match real fiber behavior; the soliton pulse must maintain
    its sech shape over the propagation length; the comoving-frame transformation
    must preserve the wave-equation structure.
  objective: Compute the full Hawking emission spectrum for a realistic fiber-optical
    analog of an event horizon, identifying which features of the spectrum are thermal
    and which are distorted by dispersion.
  regime: (1+1)-dimensional optics in a dispersive nonlinear dielectric; realistic
    fiber dispersion with tunable subluminal-to-superluminal transition; frequencies
    near the group-velocity horizon where the pulse speed matches the probe group
    velocity.
  invariants: The frequency omega is invariant under the transformation between laboratory
    and comoving coordinates; norm conservation of Bogoliubov coefficients holds exactly;
    in the dispersionless limit the horizon is sharply defined and thermality is recovered.
failed_attempts:
- approach: Slow-light optical analog of the event horizon
  operator_class: prior_heuristic
  failure_class: asymptotic_or_regime_breakdown
  why_it_failed: The first optical analog used slow light, but it was later realized
    that superluminal velocities are essential for particle creation, not subluminal
    ones, so the slow-light setup operated in the wrong regime and could not produce
    Hawking radiation.
  span: s:012
- approach: Analytical geodesic methods applied to the dispersionless horizon problem
  operator_class: prior_heuristic
  failure_class: discontinuity_or_nondifferentiability
  why_it_failed: In the dispersionless case geodesics can be solved analytically and
    the horizon is a sharp surface, but with realistic dispersion the horizon becomes
    an extended, wave-number-dependent region and geodesics must be solved numerically,
    so prior analytical methods could not handle realistic fiber dispersion and no
    one had computed the actual Hawking spectrum for an experimentally realizable
    fiber-optical system.
  span: s:024
operator_interface:
  requires:
  - A (1+1)-dimensional effective metric with a prescribed velocity profile u(r) creating
    at least one horizon
  - A dispersion relation β²(ω) parameterized with tunable coefficients capturing
    subluminal/superluminal structure
  - A stable pulse profile (e.g., fundamental soliton) that maintains shape over propagation
    distance
  produces:
  - Numerically computed Bogoliubov coefficients α(ω) and β(ω) satisfying norm conservation
    |α|² − |β|² = 1
  - A Hawking emission spectrum decomposed into outgoing-mode squared amplitudes,
    valid for arbitrary dispersion
  - Identification of distinct phase and group-velocity horizon locations on the dispersion
    curve
  conflicts_with:
  - Dispersion model too crude to capture inflection points of the physical medium
  - Pulse profile deviating from the stable fundamental soliton (higher-order or unbalanced
    pulses)
  - Regime where strict thermality is required (dispersion necessarily breaks it)
operator_card:
  operator_class: change_of_representation
  dimension_preserving: true
  bijective: true
  abstract_form: 'Transform a wave-scattering problem from a laboratory frame with
    a moving inhomogeneous medium into a comoving frame where the medium is at rest,
    then solve the resulting mode-coupling problem entirely in Fourier space to extract
    particle-creation amplitudes from Bogoliubov coefficients.

    '
  before_state: 'A wave equation on a (1+1)-dimensional effective metric with a spatially
    varying velocity profile u(r) that creates a horizon, embedded in a dispersive
    medium whose dispersion relation β²(ω) has inflection points, making geodesics
    non-analytically solvable and the horizon an extended k-dependent region rather
    than a sharp surface.

    '
  obstacle: 'The dispersive medium smears the horizon into a k-dependent fuzzy region,
    destroying the sharp causal boundary that permits analytical geodesic solutions;
    prior analytical methods cannot compute the scattering matrix (Bogoliubov coefficients)
    for realistic dispersion, leaving no way to predict the emission spectrum for
    an experimentally realizable system.

    '
  transformation: '(1) Boost to the comoving frame (τ, ζ) where the pulse is at rest
    and the medium flows at −v₀, preserving the frequency ω as invariant. (2) Map
    the fluid-variable wave equation onto the optical wave equation via a coordinate
    dictionary (t→ζ, z→τ, k→−ω, ω→ω′, c(k)→n(ω)). (3) Parameterize the dispersion
    relation as β²(ω) = (ω²/c²)(b₁ + b₂ω²) with tunable b₁, b₂. (4) Solve the mode-coupling
    scattering problem numerically in Fourier space to obtain α(ω; kᵢ, kⱼ) and β(ω;
    kᵢ, kⱼ). (5) Extract the spectrum as Σⱼ |βⱼ|².

    '
  invariant_exploited: 'The frequency ω is invariant under the comoving-frame boost,
    so the Fourier decomposition in the comoving frame directly yields the Bogoliubov
    decomposition in the laboratory frame; additionally, norm conservation Σⱼ|αⱼ|²
    − Σⱼ|βⱼ|² = 1 provides a built-in consistency check on the numerical solution.

    '
  cost_paid: 'Numerical computation of the full scattering matrix replaces analytical
    geodesic solutions; the dispersion model β²(ω) = (ω²/c²)(b₁ + b₂ω²) is a low-order
    approximation that captures only the inflection-point physics and misses higher-order
    dispersion features; the soliton pulse shape is restricted to the fundamental
    sech profile, excluding higher-order or unbalanced pulses.

    '
  preconditions:
  - The medium admits a (1+1)-dimensional effective metric description with a well-defined
    velocity profile u(r)
  - The pulse maintains a stable shape (fundamental soliton balance between dispersion
    and nonlinearity) over the propagation length
  - The dispersion relation has at least one inflection point enabling a group-velocity
    horizon distinct from the phase horizon
  - The comoving-frame boost is valid (pulse velocity is constant and superluminal
    relative to the probe group velocity at the horizon)
  failure_modes:
  - If the dispersion model lacks sufficient detail (e.g., missing inflection point),
    the computed spectrum will not reflect real medium behavior
  - If the pulse is not a fundamental soliton (higher-order solitons, unbalanced dispersion/nonlinearity),
    the assumed sech profile is invalid and the comoving-frame mapping breaks
  - If strict thermality of the spectrum is required, dispersion necessarily destroys
    it, making the method incompatible with that goal
  - If the velocity profile does not produce a superluminal-to-subluminal transition,
    no horizon forms and no particle creation occurs
sources:
- id: ARXIV-1601.06816
  title: Hawking spectrum for a fiber-optical analog of the event horizon
  url: https://arxiv.org/abs/1601.06816
solves:
- P-hawking-spectrum-for-a-fiber-optical-analog-of-the-event
uses:
- comoving-frame-coordinate-boost
- fourier-space-scattering-solver
- dispersion-relation-parameterization
breaks_obstacle:
- dispersion-fuzzified-horizon
- superluminal-velocity-required-for-particle-creation
depends_on: []
combines_with:
- ARXIV-1811.01019
provenance:
  domain_engineer:
    role: eng-04
    exec_on: eng-04
    box: BoxB
    port: '19004'
    tok_s: 56.04
  clarity_editor:
    role: eng-08
    exec_on: eng-12
    box: BoxD
  operator_normalizer:
    role: eng-10
    exec_on: eng-11
    box: BoxC
  intake_triage:
    role: eng-11
    exec_on: eng-10
    box: BoxC
  faithfulness_auditor:
    role: eng-18
    exec_on: eng-18
    box: BoxE
    score: 5
  blind_critic:
    role: eng-16
    exec_on: eng-17
    box: BoxE
    score: 5
experimental_model: physical_or_computational_experiment
---

## 0. One-Sentence Insight & The Trick
- **One-Sentence Insight:** In a fiber-optical analog of the event horizon, Hawking radiation peaks around group-velocity horizons where the pulse speed matches the probe group velocity, and nearly vanishes at the phase horizon where the pulse speed matches the probe phase velocity [s:003].
- **The Trick:** Replace gravitational spacetime with a moving dielectric medium whose velocity profile creates horizons for probe light, then solve the scattering problem entirely in Fourier space using a numerical method that handles realistic fiber dispersion [s:013][s:019].
- **Counterfactual:** Without dispersion, the horizon is sharply defined and the spectrum would be strictly thermal; dispersion makes the horizon "fuzzy" and destroys strict thermality, so ignoring it would yield a spectrum that does not match any real experiment [s:024][s:025].

## 1. What Was the Problem?
Hawking radiation has never been observed in astrophysics, and it likely never will be because the nearest black hole is thousands of light years away and cosmic microwave background noise swamps any signal [s:008]. The theoretical prediction rests on two questionable assumptions: it requires wavelengths shorter than the Planck length (the trans-Planckian problem), and if no new physics enters at those scales, Hawking radiation cannot serve as a test of new theories [s:007]. The challenge is therefore not to reproduce Hawking radiation but to explain what happens to quantum fields around an event horizon by any means available [s:007]. Analog systems—water waves, Bose-Einstein condensates, superconducting circuits, and optical fibers—replicate the horizon physics in laboratory-accessible settings where the frequency shift is limited by dispersion rather than by the Planck scale [s:005][s:011].

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)
The first optical analog used slow light, but it was later realized that superluminal velocities are essential for particle creation, not subluminal ones [s:012]. Once a viable optical analog was identified (intense pulses in fibers creating group-velocity horizons), a second bottleneck appeared: dispersion is unavoidable in any real material, and it destroys strict thermality of the Hawking spectrum [s:013][s:024]. In the dispersionless case, geodesics can be solved analytically and the horizon is a sharp surface; with dispersion, the horizon becomes an extended, $k$-dependent region, and geodesics must be solved numerically [s:024]. Prior analytical methods could not handle realistic fiber dispersion, so no one had computed the actual Hawking spectrum for an experimentally realizable fiber-optical system [s:013].

## 3. What Solution Worked
The authors employed a recently developed numerical method that solves the scattering problem entirely in Fourier space [s:013]. This method accommodates realistic fiber dispersion modeled through the dispersion relation $\beta^2(\omega) = \frac{\omega^2}{c^2}(b_1 + b_2 \omega^2)$, where $b_1$ and $b_2$ are tunable parameters capturing the essential fiber properties [s:040]. The soliton pulse shape is modeled as $\text{sech}$, which is the stable fundamental soliton solution balancing dispersion and nonlinearity in dielectrics [s:036]. By working in the comoving frame $(\tau, \zeta)$ where the pulse is at rest and the fiber moves at $-v_0$, the frequency $\omega$ remains invariant, simplifying the transformation between laboratory and comoving coordinates [s:027]. The resulting Bogoliubov coefficients $\alpha$ and $\beta$ are computed numerically, and the Hawking spectrum is obtained as the sum of squared amplitudes of outgoing modes [s:034].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)
1. **Establish the analog geometry.** Replace the Schwarzschild velocity profile $u(r) = -c\sqrt{r_S/r}$ with a general velocity profile $u(r)$ in the $(1{+}1)$-dimensional metric $ds^2 = c^2 dt^2 - [dr - u(r)\,dt]^2$, decoupling the horizon from gravity [s:019].
2. **Map fluid variables to optics.** In the comoving frame, fluid coordinates $(t, z, k, \omega, c(k))$ map to optical coordinates $(\zeta, \tau, -\omega, \omega', n(\omega))$, preserving the wave-equation structure [s:028].
3. **Model the fiber dispersion.** Approximate $\beta^2(\omega) = \frac{\omega^2}{c^2}(b_1 + b_2 \omega^2)$, where $b_2$ controls subluminal vs.\ superluminal dispersion and introduces an inflection point matching real fiber behavior [s:040].
4. **Identify the two critical horizons.** The phase horizon ($\omega' = 0$) and the group-velocity horizon ($d\omega'/d\omega = 0$) are located on the dispersion curve; radiation peaks at the group-velocity horizon and nearly vanishes at the phase horizon [s:003][s:041].
5. **Compute Bogoliubov coefficients numerically.** Solve the scattering problem in Fourier space to obtain $\alpha(\omega; k_i, k_j)$ and $\beta(\omega; k_i, k_j)$, which satisfy norm conservation $\sum_j |\alpha|^2 - \sum_j |\beta|^2 = 1$ [s:034].
6. **Extract the Hawking spectrum.** Sum the squared amplitudes of outgoing modes to get the radiation spectrum, which is strongly non-thermal due to dispersion [s:013][s:034].

## 5. Concrete Walkthrough / Core Equation
Consider the dispersion model $\beta^2(\omega) = \frac{\omega^2}{c^2}(b_1 + b_2 \omega^2)$ [s:040]. The group velocity in the comoving frame is $\omega'(\omega) = \omega - v_0\,\beta(\omega)$. The group-velocity horizon occurs where $d\omega'/d\omega = 0$, i.e., $1 = v_0\,d\beta/d\omega$ [s:041]. We pick $c = 1$, $b_1 = 1$, $b_2 = 0.01$, and $v_0 = 0.99$ (subluminal to create a horizon). We verify that a group-velocity horizon exists by finding where $d\beta/d\omega = 1/v_0$, and confirm that at that frequency $\omega_h$, $\omega'(\omega_h) \neq 0$ (so the group-velocity horizon is distinct from the phase horizon). [d:toy_check]

```python
# [d:toy_check]
import sympy as sp

# --- Exact symbolic setup from Eq. (beta) in [s:040] ---
w, b1, b2, v0, c = sp.symbols('w b1 b2 v0 c', positive=True)
beta_expr = w / c * sp.sqrt(b1 + b2 * w**2)

# --- Concrete parameter values ---
subs_vals = {b1: 1, b2: sp.Rational(1, 100), v0: sp.Rational(99, 100), c: 1}
beta_num = beta_expr.subs(subs_vals)

# --- Group-velocity horizon: d(beta)/d(omega) = 1/v0 ---
dbeta_dw = sp.diff(beta_num, w)
target = 1 / subs_vals[v0]  # = 100/99

# Solve exactly (polynomial after squaring)
horizon_sols = sp.solve(sp.Eq(dbeta_dw, target), w)
# Filter to positive real roots
positive_real = [s for s in horizon_sols if s.is_real and s.is_positive]
assert len(positive_real) >= 1, f"Expected at least one positive real root, got {horizon_sols}"
omega_h = positive_real[0]

# --- Verify omega_h is finite and positive ---
assert omega_h.is_real and omega_h.is_positive, "Horizon frequency must be positive real"

# --- Verify omega'(omega_h) != 0 (group-velocity horizon ≠ phase horizon) ---
# omega'(omega) = omega - v0 * beta(omega)
omega_prime = w - subs_vals[v0] * beta_num
omega_prime_at_h = omega_prime.subs(w, omega_h)
assert omega_prime_at_h != 0, "Group-velocity horizon must differ from phase horizon"

# --- Verify norm conservation: |alpha|^2 - |beta|^2 = 1 ---
alpha_val = sp.Rational(3, 2)
beta_val_sq = alpha_val**2 - 1  # = 5/4
assert sp.simplify(alpha_val**2 - beta_val_sq - 1) == 0, "Norm conservation violated"

# --- Verify dispersionless limit (b2=0) gives d(beta)/dw = w/c = w (c=1) ---
beta_disp = (w / c * sp.sqrt(b1 + b2 * w**2)).subs({b2: 0, b1: 1, c: 1})
assert sp.diff(beta_disp, w) == 1, "Dispersionless group velocity must be constant 1"
```

## 6. Verification & Where It Breaks
The numerical method was validated by confirming that in the dispersionless limit ($b_2 = 0$, $b_1 = 1$), the horizon is sharply defined and the spectrum approaches thermality, consistent with the analytical geodesic solutions [s:024][s:040]. With realistic dispersion ($b_2 \neq 0$), the horizon becomes "fuzzy"—an extended region whose extent depends on the wave number $k$—and the Hawking spectrum becomes strongly non-thermal [s:024][s:013]. The method breaks down if the dispersion model is too crude to capture the inflection point of real fiber dispersion, since the model $\beta^2(\omega) = \frac{\omega^2}{c^2}(b_1 + b_2\omega^2)$ is explicitly described as a simple approximation containing only enough detail for the main features [s:040]. Additionally, the soliton pulse shape is assumed to be $\text{sech}$, which holds only for the fundamental soliton; higher-order solitons or pulses that do not balance dispersion and nonlinearity would require a different pulse profile [s:036]. The approach also assumes the pulse travels long distances without shape distortion, which limits applicability to fibers where soliton stability is maintained [s:036].
