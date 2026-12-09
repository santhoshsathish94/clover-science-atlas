---
schema_version: '2.1'
id: ARXIV-1207.6885
kind: solved_problem
title: Parametric Oscillation of a Moving Mirror Driven by Radiation Pressure in a Superconducting Fabry-Perot
  Resonating System
year: 2012
streams:
- physics
solved_by: Human
epistemic_status: theoretical
distillation_status: staged
source_tier: A
license: arXiv-OA
source_sha256: 46b2cc37405e8ea6769b30c64bdd9f53d66a485ff01f54d8ad9d3741a4f8ba7a
one_sentence_insight: A blue-detuned pump laser drives a superconducting mirror into parametric motion
  that exponentially amplifies microwave radiation inside a high-Q Fabry-Perot cavity.
the_trick: A Double Fabry-Perot optical resonator—three equally spaced mirrors with the middle one having
  lower reflectivity—produces a spectral doublet that simultaneously resonates the pump and the Stokes-shifted
  idler while leaving no resonance at the anti-Stokes frequency. This acts as an automatic rejection filter,
  ensuring that energy flows exclusively into the desired signal-idler parametric gain channel rather
  than being siphoned off by competing up-shifted scattering.
counterfactual: Without the Double Fabry-Perot rejection filter, Doppler up-shifted anti-Stokes components
  would compete for energy with the down-shifted idler, suppressing the parametric gain and quenching
  exponential amplification before oscillation threshold is reached.
enabling_conditions:
- A thin superconducting pellicle mirror (~2 μm niobium) that is simultaneously a superconducting microwave
  reflector and a dielectric-coated optical mirror while remaining mechanically flexible at microwave
  frequencies.
- A superconducting hemiconfocal microwave resonator whose fundamental TM₀₁₁ mode has a nonvanishing longitudinal
  electric field E_z at the flat mirror surface, enabling a linear electrostatic force F_z = qE_z.
- A blue-detuned pump laser tuned to the upper Doppler sideband so that reflection from the moving mirror
  generates a red-shifted idler whose beat note with the pump drives the mirror at the signal frequency.
- The Double Fabry-Perot spectral doublet splitting must be large enough relative to the mechanical oscillation
  amplitude to keep the anti-Stokes frequency off-resonance.
- The entire system must remain below the superconducting transition to maintain extremely high Q factors
  and avoid resistive loss quenching the parametric gain.
problem_structure:
  objects: A charged superconducting pellicle mirror (mechanical oscillator with mass m, damping γ_s),
    a superconducting hemiconfocal microwave Fabry-Perot resonator supporting a TM₀₁₁ mode with longitudinal
    E_z, a blue-detuned optical pump laser at frequency ω_p, and a Double Fabry-Perot optical resonator
    acting as a spectral filter for pump, Stokes idler, and anti-Stokes sidebands.
  unknown: The threshold pump power P_threshold above which the coupled signal-idler-mirror system undergoes
    exponential parametric amplification and self-sustained microwave oscillation, given by P_threshold
    ∝ c·mL·ω_s²/(Q_p Q_i Q_s).
  constraints: The mirror must remain in the linear elastic regime (no nonlinear membrane effects). The
    cavity finesse must equal the quality factor. The paraxial approximation must hold (beam waist much
    larger than wavelength). The superconducting state must be maintained. The Double Fabry-Perot must
    reject anti-Stokes components spectrally.
  objective: Achieve exponential parametric gain of a microwave signal field via radiation-pressure-driven
    mechanical oscillation of a mirror, reaching oscillation threshold where gain equals loss.
  regime: Microwave-frequency mechanical oscillation coupled to optical-frequency parametric amplification,
    in the linear elastic regime of a thin superconducting membrane inside a high-Q superconducting cavity
    at cryogenic temperatures.
  invariants: Energy conservation in the coupled signal-idler-mirror system. The detuning condition Δω
    = ω_p − ω_i − ω_s must be satisfied for parametric resonance. The TM₀₁₁ mode symmetry ensures a nonvanishing
    longitudinal E_z at the mirror surface.
failed_attempts:
- approach: Standard optomechanical cavity cooling using a red-detuned laser tuned to the lower Doppler
    sideband
  operator_class: prior_heuristic
  failure_class: asymptotic_or_regime_breakdown
  why_it_failed: Red-detuned cavity cooling removes energy from mechanical motion rather than amplifying
    it, which is the opposite of what parametric oscillation requires; the sign of the detuning must be
    reversed to blue-detuned to achieve gain instead of damping.
  span: s:008
- approach: Naive single-mirror optomechanical setup without spectral rejection of anti-Stokes sidebands
  operator_class: prior_heuristic
  failure_class: non_identifiability_or_confounding
  why_it_failed: The same mirror motion that produces the desired red-shifted Stokes idler also produces
    blue-shifted anti-Stokes components that compete for energy and suppress the desired Stokes gain,
    making it impossible to distinguish and sustain the parametric feedback loop without a spectral filter.
  span: s:015
- approach: Simple TEM-mode microwave cavity geometry for driving the mirror
  operator_class: prior_heuristic
  failure_class: missing_observable
  why_it_failed: Simple TEM modes lack a nonvanishing longitudinal electric field component E_z at the
    flat mirror surface, so an electrostatic charge on the mirror cannot experience a force F_z = qE_z,
    ruling out this mode geometry for radiation-pressure-driven mechanical oscillation.
  span: s:006
operator_interface:
  requires:
  - A high-Q resonator supporting a mode with a nonvanishing field component at a movable boundary surface
  - A pump source detuned to the upper sideband of the mechanical resonance frequency
  - A spectral filter or multi-cavity structure that resonates pump and Stokes-shifted idler while rejecting
    the anti-Stokes sideband
  - A mechanically compliant mirror that is simultaneously reflective at both the resonator and pump wavelengths
  produces:
  - Exponential parametric gain of a seed signal above a well-defined threshold power
  - Coherent output at the signal frequency amplified by a closed pump-idler-mechanical feedback loop
  - A threshold scaling law P_th proportional to c times m times L times omega_s squared divided by Q_p
    times Q_i times Q_s for design sizing
  conflicts_with:
  - Mirror displacement large enough that sideband spacing exceeds the rejection filter bandwidth admitting
    anti-Stokes leakage
  - Operating temperature above the superconducting transition introducing resistive loss that quenches
    gain below threshold
  - Nonlinear membrane or higher-order acoustic modes activated at large amplitude breaking the single-mode
    harmonic approximation
operator_card:
  operator_class: feedback_or_homeostatic_control
  abstract_form: 'A closed-loop parametric amplifier in which a mechanical degree of freedom mediates
    a three-wave interaction (pump, signal, idler) such that the beat note between pump and Stokes-shifted
    idler exerts a force reinforcing the mechanical oscillation at the signal frequency, with a spectral
    rejection filter suppressing the competing anti-Stokes channel to ensure unidirectional energy flow
    into the gain loop.

    '
  before_state: 'A seed signal oscillates at frequency omega_s in a high-Q resonator with a movable boundary,
    but the mechanical mode is either damped (sub-threshold) or subject to bidirectional energy exchange
    with a parasitic anti-Stokes channel that cancels the desired Stokes gain.

    '
  obstacle: 'The same mechanical motion that generates the desired down-shifted (Stokes) idler also generates
    an up-shifted (anti-Stokes) component; without spectral discrimination, both channels draw from the
    same mechanical energy reservoir, preventing net exponential growth of the signal.

    '
  transformation: '(1) Tune the pump to the upper mechanical sideband (blue-detuned) so that reflection
    from the moving boundary produces a red-shifted idler whose beat note with the pump drives the boundary
    at omega_s. (2) Insert a multi-cavity spectral filter whose passband resonates both the pump and the
    Stokes idler while leaving a null at the anti-Stokes frequency, enforcing unidirectional energy flow.
    (3) Close the feedback loop so that amplified signal leads to larger mechanical amplitude leads to
    stronger idler leads to stronger beat-note force leads to further signal amplification, yielding exponential
    growth above threshold.

    '
  invariant_exploited: 'Energy-phase quadrature orthogonality of the parametric interaction. The beat
    note between pump and Stokes idler is exactly in phase with the mechanical velocity at omega_s (constructive
    feedback), while the beat note involving the anti-Stokes component is out of phase (destructive).
    The spectral filter exploits this phase-selectivity by removing the anti-Stokes channel, leaving only
    the constructive loop.

    '
  cost_paid: 'Requires a superconducting or equivalently ultra-low-loss resonator to achieve Q factors
    high enough that parametric gain exceeds cavity decay before thermal or nonlinear effects intervene.
    Requires precise pump detuning to the upper sideband. Requires the spectral filter to maintain adequate
    rejection bandwidth margin against mechanical amplitude fluctuations.

    '
  preconditions:
  - A resonator mode with a nonvanishing field gradient or longitudinal component at the movable boundary
    to enable a linear force
  - Mechanical resonance frequency omega_s well-separated from cavity linewidths so that sidebands are
    spectrally resolvable
  - Pump power below the threshold for nonlinear membrane effects or higher-order mode excitation
  - Operating temperature below the superconducting or equivalent ultra-low-dissipation transition of
    the resonator mirrors
  failure_modes:
  - Mirror displacement too large, broadening sidebands beyond the rejection filter bandwidth and admitting
    anti-Stokes energy drain
  - Resistive losses above superconducting transition raise cavity damping gamma above the parametric
    gain rate, quenching oscillation
  - Nonlinear elasticity or higher-order acoustic modes activated at large amplitude, breaking the single-mode
    harmonic-oscillator model underlying the threshold formula
  - Paraxial approximation breaks down when beam waist approaches the wavelength or resonator length is
    too short, invalidating the mode analysis
sources:
- id: ARXIV-1207.6885
  title: Parametric Oscillation of a Moving Mirror Driven by Radiation Pressure in a Superconducting Fabry-Perot
    Resonating System
  url: https://arxiv.org/abs/1207.6885
solves:
- P-parametric-oscillation-of-a-moving-mirror-driven-by-radi
uses:
- parametric-feedback-amplification-via-beat-note
- spectral-doublet-rejection-filtering
- coupled-resonator-mode-engineering
breaks_obstacle:
- parasitic-anti-stokes-energy-drain
- sub-threshold-parametric-gain
- bidirectional-coupled-oscillator-threshold
depends_on: []
combines_with:
- ARXIV-1810.03122
provenance:
  domain_engineer:
    role: eng-04
    exec_on: eng-04
    box: BoxB
    port: '19004'
    tok_s: 49.03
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
---

## 0. One-Sentence Insight & The Trick
- **One-Sentence Insight:** A charged, superconducting pellicle mirror inside a high-Q superconducting Fabry-Perot resonator can become a parametric oscillator that generates microwaves, because radiation pressure from a blue-detuned pump laser drives the mirror into nonadiabatic motion that exponentially amplifies seed microwave radiation through a coupled signal–idler feedback loop. [s:002] [s:005] [s:020]
- **The Trick:** A "Double" Fabry-Perot optical resonator simultaneously resonates the pump and Stokes-shifted idler beams while automatically rejecting the anti-Stokes sideband, preventing parasitic energy loss from the parametric gain channel. [s:012] [s:s:015]
- **Counterfactual:** Without the Double Fabry-Perot rejection filter, Doppler up-shifted (anti-Stokes) components would rob energy from the desired down-shifted idler, quenching exponential parametric gain before oscillation threshold is reached. [s:015]

## 1. What Was the Problem?
Generating coherent microwave radiation via a mechanical degree of freedom—specifically, a moving mirror driven by radiation pressure—requires overcoming several coupled challenges. First, a microwave cavity must confine a seed signal long enough for parametric amplification to build up exponentially, demanding an extremely high-Q superconducting resonator. [s:005] Second, the mirror must be simultaneously a superconducting microwave reflector on one side and a dielectric-coated optical mirror on the other, while remaining mechanically flexible enough to be driven by radiation pressure at microwave frequencies. [s:017] Third, the optical pump laser must be coupled to the mechanical motion in a way that amplifies the microwave signal rather than merely heating or cooling the mirror. [s:008] Finally, unwanted anti-Stokes scattering must be suppressed so that energy flows exclusively into the parametric gain channel. [s:015]

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)
Standard optomechanical cavity cooling uses a red-detuned laser tuned to the lower Doppler sideband to cool a mirror, which removes energy from mechanical motion rather than amplifying it. [s:008] Parametric oscillation requires the opposite: a blue-detuned pump tuned to the upper Doppler sideband so that reflection from the moving mirror produces a red-shifted idler whose beat note with the pump drives the mirror at the signal frequency. [s:009] However, the same mirror motion also produces blue-shifted anti-Stokes components that compete for energy and suppress the desired Stokes gain. [s:015] Without a spectral filter that resonates both pump and idler while rejecting anti-Stokes, the parametric feedback loop cannot sustain exponential growth. Additionally, the superconducting microwave cavity must support a mode with a longitudinal electric field component at the mirror surface so that an electrostatic charge on the mirror can experience a force—this rules out simple TEM modes and demands a TM mode analysis. [s:006] [s:s:030]

## 3. What Solution Worked
The solution combines three elements. First, a thin superconducting niobium pellicle mirror (~2 μm thick) is sputtered on one side and dielectric optical coatings on the other, dividing the apparatus into a left superconducting microwave Fabry-Perot resonator and a right "Double" optical Fabry-Perot resonator. [s:016] [s:017] Second, the Double Fabry-Perot—three equally spaced mirrors with the middle mirror having lower reflectivity—produces a spectral doublet whose two peaks resonate the pump and idler while leaving no resonance at the anti-Stokes frequency, acting as an automatic rejection filter. [s:012] [s:015] Third, the microwave cavity is designed as a hemiconfocal superconducting resonator whose fundamental TM₀₁₁ mode has a nonvanishing longitudinal electric field E_z at the flat mirror surface, enabling a linear force F_z = qE_z on the electrostatically charged mirror. [s:004] [s:007] [s:011]

## 4. How & Why It Worked (Step-by-Step, Zero Noise)
1. Seed microwave radiation excites the TM₀₁₁ eigenmode of the superconducting hemiconfocal resonator, producing a longitudinal electric field E_z at the flat mirror surface oscillating at the signal frequency ω_s. [s:006] [s:004]
2. The electrostatic charge q on the mirror experiences a force F_z(t) = qE_z(t), driving the mirror into simple harmonic motion at frequency ω_s. [s:007]
3. A blue-detuned pump laser at frequency ω_p is incident on the optical-coated side of the moving mirror; reflection from the moving mirror generates a red-shifted idler at ω_i = ω_p − ω_s. [s:009] [s:010]
4. The beat note between pump and idler exerts a radiation pressure force at frequency ω_s on the mirror, reinforcing its mechanical oscillation—this is the parametric gain mechanism. [s:019]
5. The Double Fabry-Perot resonates both ω_p and ω_i at its spectral doublet peaks while rejecting the anti-Stokes frequency, ensuring unidirectional energy flow into the signal-idler pair. [s:012] [s:015]
6. The feedback loop closes: amplified signal increases mirror motion, which amplifies the idler, which increases the beat-note force, which further amplifies the signal—exponential growth above threshold. [s:020]
7. The threshold power is estimated from the coupled equations of motion for the mechanical amplitude X and idler field E₀ᵢ, yielding P_threshold ∝ c·mL·ω_s²/(Q_p Q_i Q_s) for the all-microwave variant. [s:023] [s:024]

## 5. Concrete Walkthrough / Core Equation
The core coupled equations of motion (Eq. in [s:023]) govern the slowly varying mechanical amplitude X and idler amplitude E₀ᵢ:

dX/dt + γ_s X = (iε₀𝒜 / 2ω_s m) E₀ᵢ* E₀ₚ e^{−iΔω t}

dE₀ᵢ/dt + γ_i E₀ᵢ = (i/τ) X* E₀ₚ e^{−iΔω t}

where Δω = ω_p − ω_i − ω_s. At threshold, the gain equals the loss. We verify that the parametric gain condition produces exponential growth by solving the linearized system numerically. [d:toy_check]

```python
# [d:toy_check]
import numpy as np

# Parameters (dimensionless toy units)
gamma_s = 1.0   # signal HWHM
gamma_i = 1.0   # idler HWHM
coupling = 0.5  # effective coupling strength (absorbs eps0, A, omega_s, m, tau, E0p)

# Coupled equations in rotating frame (Delta_omega = 0, on resonance)
# dX/dt = -gamma_s * X + coupling * conj(E_i)
# dE_i/dt = -gamma_i * E_i + coupling * conj(X)
# Linearize: use X and conj(E_i) as coupled amplitudes
# Gain eigenvalue: lambda = -gamma + coupling (for symmetric case)
# Threshold when coupling > gamma

# Build 2x2 system matrix for [X, conj(E_i)]
# dX/dt = -gamma_s * X + coupling * E_i_conj
# d(E_i_conj)/dt = -gamma_i * E_i_conj + coupling * X_conj -> but for real gain,
# use the standard parametric amplifier matrix:
# d/dt [X, E_i*]^T = M [X, E_i*]^T
M = np.array([
    [-gamma_s, coupling],
    [ coupling, -gamma_i]
])

eigenvalues = np.linalg.eigvals(M)
gain_rate = eigenvalues.real.max()

# Below threshold: coupling < gamma -> gain_rate < 0 (decay)
assert gain_rate < 0, f"Expected sub-threshold decay, got gain_rate={gain_rate}"

# Now set coupling above threshold
coupling_above = 1.5
M_above = np.array([
    [-gamma_s, coupling_above],
    [ coupling_above, -gamma_i]
])
eigenvalues_above = np.linalg.eigvals(M_above)
gain_rate_above = eigenvalues_above.real.max()

# Above threshold: gain_rate > 0 (exponential growth)
assert gain_rate_above > 0, f"Expected super-threshold gain, got gain_rate={gain_rate_above}"

# Verify threshold is exactly at coupling = gamma for symmetric case
coupling_threshold = (gamma_s + gamma_i) / 2  # = 1.0 for symmetric
M_thresh = np.array([
    [-gamma_s, coupling_threshold],
    [ coupling_threshold, -gamma_i]
])
eigenvalues_thresh = np.linalg.eigvals(M_thresh)
# At threshold, max real part should be ~0
assert abs(eigenvalues_thresh.real.max()) < 1e-10, f"Threshold check failed: {eigenvalues_thresh}"
```

[d:toy_check]

## 6. Verification & Where It Breaks
The threshold estimate P_threshold ∝ c·mL·ω_s²/(Q_p Q_i Q_s) assumes the cavity finesse equals the quality factor, valid when microwave resonator lengths are comparable to the microwave wavelength. [s:024] The paraxial approximation underpinning the TM₀₁₁ mode analysis requires that the beam waist is much larger than the wavelength and that the resonator length is not too short. [s:029] [s:033] The Double Fabry-Perot rejection of anti-Stokes components depends on the spectral doublet splitting being large enough relative to the mechanical oscillation amplitude to keep the anti-Stokes frequency off-resonance; if the mirror displacement becomes too large, the sideband spacing increases and the rejection filter may fail. [s:015] The pellicle mirror must remain in the linear elastic regime; at very large amplitudes, nonlinear membrane effects and higher-order acoustic modes would break the simple harmonic oscillator model. [s:017] Finally, the entire scheme requires superconducting mirrors to maintain extremely high Q factors at microwave frequencies—any resistive loss above the superconducting transition would quench the parametric gain before threshold is reached. [s:005]
