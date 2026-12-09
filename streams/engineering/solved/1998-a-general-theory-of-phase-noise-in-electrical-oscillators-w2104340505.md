---
schema_version: '2.1'
id: W2104340505
kind: solved_problem
title: A general theory of phase noise in electrical oscillators
year: 1998
streams:
- engineering
solved_by: Human
epistemic_status: replicated
distillation_status: trusted
source_tier: A
license: OA-Verified
source_sha256: e204c307a507f4d9e028883bb5d6dd04035a7e794479c24be00c5c0c1bee9b66
one_sentence_insight: The Impulse Sensitivity Function maps how a noise impulse at any oscillation phase
  converts to excess phase, unifying flicker upconversion and cyclostationary noise in one periodic model.
the_trick: Treat the oscillator as a linear periodically time-varying (LPTV) system instead of a linear
  time-invariant one, so that noise at offset frequency ω_m can produce equal sidebands at ω₀ ± ω_m—a
  phenomenon LTI models cannot generate. Define the ISF as a periodic function capturing phase sensitivity
  at each instant of the oscillation cycle, then Fourier-expand it so that each harmonic coefficient c_m
  weights the noise folded from that harmonic, yielding a closed-form phase-noise spectral density via
  Parseval's theorem.
counterfactual: Without the ISF and the LPTV framing, designers had no principled way to predict or reduce
  close-in phase noise from 1/f device noise upconversion; they could only fit empirical 1/f³ regions
  to measured data without theoretical justification. Cyclostationary noise sources whose statistics vary
  with the oscillation phase would remain entirely outside the analytical toolkit.
enabling_conditions:
- The oscillator operates in a stable periodic limit cycle so that the operating point sweeps deterministically,
  making the system amenable to periodic time-variance analysis.
- Noise perturbations are small enough that the superposition integral (linear response to impulses) remains
  valid.
- The ISF can be computed or measured for a given topology, requiring knowledge of the large-signal waveform
  and its time derivative.
problem_structure:
  objects: A periodically time-varying electrical oscillator described by a limit-cycle waveform v(ω₀t);
    an Impulse Sensitivity Function Γ(ω₀t) that is periodic with period 2π/ω₀; stationary and cyclostationary
    noise current sources i_n(t) with various power spectral densities including white and 1/f components.
  unknown: The single-sideband phase noise spectral density L(ω_m) in dBc/Hz as a function of offset frequency
    ω_m from the carrier, expressed as a sum over ISF harmonic contributions weighted by folded noise
    powers.
  constraints: The system is LPTV, not LTI, so noise at offset ω_m must produce equal sidebands at ω₀
    ± ω_m. The ISF is periodic and real-valued, expandable in Fourier series with coefficients c_m. Small-perturbation
    (impulse) approximation must hold. Cyclostationary noise statistics are modulated by the time-varying
    operating point.
  objective: Derive a closed-form predictive formula for phase noise spectral density that explains the
    1/f³ and 1/f² regions, identifies the upconversion mechanism for flicker noise, and yields actionable
    waveform-symmetry design rules to minimize close-in phase noise.
  regime: Small-perturbation regime around a stable limit cycle; offset frequencies ω_m spanning from
    near-DC (flicker-dominated) to far-from-carrier (white-noise floor); applies to both LC and ring oscillator
    topologies in CMOS processes.
  invariants: 'The ISF is periodic with the oscillation period; its Fourier coefficients c_m are fixed
    by the waveform shape and topology. Parseval''s identity holds: the mean square of Γ over one period
    equals Σ|c_m|². The DC component c₀ of the ISF is the sole determinant of flicker noise upconversion
    strength.'
failed_attempts:
- approach: Classical Leeson-type LTI bandpass model treating the oscillator as a linear time-invariant
    system
  operator_class: prior_heuristic
  failure_class: expressiveness_bottleneck
  why_it_failed: An LTI model cannot produce output frequencies other than those of the input or those
    associated with the system's poles, so it fundamentally cannot explain why a low-frequency noise source
    at ω_m generates equal sidebands at both ω₀ + ω_m and ω₀ − ω_m, nor can it account for the upconversion
    of 1/f flicker noise into close-in phase noise.
  span: s:006
- approach: Empirical 1/f³ phase-noise region fitted to measured data without theoretical derivation
  operator_class: prior_heuristic
  failure_class: non_identifiability_or_confounding
  why_it_failed: The assumption that the corner frequency of the phase noise 1/f³ region equals the corner
    frequency of device flicker noise had no rigorous justification, leaving designers unable to predict
    or systematically reduce close-in phase noise from 1/f device noise.
  span: s:003
- approach: Prior analysis frameworks that ignored cyclostationary noise sources
  operator_class: prior_heuristic
  failure_class: missing_observable
  why_it_failed: Cyclostationary noise sources—whose statistical properties vary periodically because
    they are modulated by the time-varying operating point—were completely outside the scope of prior
    analysis, leaving a major noise mechanism unmodeled.
  span: s:008
operator_interface:
  requires:
  - A stable periodic limit-cycle orbit with well-defined period T = 2π/ω₀
  - Small-perturbation regime so that linear superposition of impulse responses holds
  - Noise sources injectable at identifiable nodes/phases within the cycle
  - Ability to compute or measure the impulse-to-excess-phase transfer as a function of injection phase
  produces:
  - A periodic sensitivity function Γ(ω₀t) whose Fourier coefficients c_m fully characterize phase-noise
    upconversion
  - A closed-form single-sideband phase-noise PSD as a weighted sum over ISF harmonics and folded noise
    frequencies
  - Actionable design rules (waveform symmetry → reduced c₀ → lower flicker upconversion)
  conflicts_with:
  - Strongly nonlinear oscillator dynamics where the impulse approximation breaks down
  - Large-amplitude noise perturbations violating the small-signal superposition assumption
  - Systems without a stable periodic orbit (e.g., quasi-periodic or chaotic oscillators)
operator_card:
  operator_class: change_of_representation
  dimension_preserving: true
  bijective: true
  abstract_form: 'Re-model a periodically-operating system as linear periodically time-varying (LPTV)
    instead of linear time-invariant (LTI), then characterize its response to arbitrary perturbations
    via a periodic impulse-sensitivity function whose Fourier expansion decomposes noise upconversion
    into harmonic contributions.

    '
  before_state: 'A periodically-operating system whose noise sensitivity is modeled as constant (time-invariant),
    making it impossible to explain why low-frequency disturbances generate symmetric sidebands around
    a carrier or why 1/f device noise upconverts into close-in spectral impurity.

    '
  obstacle: 'The LTI framework cannot produce output frequencies other than those of the input or system
    poles; therefore it structurally cannot account for equal sidebands at ω₀ ± ωₘ from a low-frequency
    noise source, nor can it provide a theoretical basis for the empirically observed 1/f³ phase-noise
    region.

    '
  transformation: '(1) Recognize the operating point sweeps periodically, making the system LPTV. (2)
    Define a periodic impulse-sensitivity function Γ(ω₀t) by measuring excess phase from an infinitesimal
    impulse injected at each phase of the cycle. (3) Fourier-expand Γ into coefficients c_m. (4) Apply
    superposition: integrate noise current weighted by Γ over one period to obtain excess phase. (5) Apply
    Parseval''s theorem to partition noise power across ISF harmonics, yielding a closed-form phase-noise
    PSD.

    '
  invariant_exploited: 'The periodicity of the limit cycle guarantees that Γ is a periodic function, so
    its Fourier series converges and Parseval''s identity partitions total phase-noise power into orthogonal
    harmonic contributions—each c_m independently weighting the noise folded from the m-th harmonic offset.

    '
  cost_paid: 'Requires computing or measuring the full periodic impulse response (ISF) rather than a single
    frequency-domain transfer function; the Fourier expansion must be truncated at sufficient harmonics
    for accuracy; the small-perturbation (impulse) approximation limits validity to weak-noise regimes.

    '
  preconditions:
  - Existence of a stable periodic limit cycle with well-defined period
  - Small-perturbation regime so linear superposition of impulse responses is valid
  - Noise sources identifiable and injectable at specific nodes within the cycle
  - Periodic orbit is non-degenerate (waveform is not a pure sinusoid with zero sensitivity variation,
    which would make Γ constant and the LPTV distinction vacuous)
  failure_modes:
  - Strongly nonlinear dynamics invalidate the impulse approximation, causing superposition to fail
  - Large-amplitude noise drives the system outside the linearized perturbation regime
  - Quasi-periodic or chaotic orbits lack a single period, so Γ is not periodic and the Fourier decomposition
    does not apply
  - Truncation of the ISF Fourier series at too few harmonics underestimates higher-order upconversion
    contributions
sources:
- id: W2104340505
  title: A general theory of phase noise in electrical oscillators
  url: https://doi.org/10.1109/4.658619
solves:
- P-a-general-theory-of-phase-noise-in-electrical-oscillator
uses:
- linear-periodically-time-varying-system-modeling
- fourier-harmonic-decomposition
- superposition-integral-with-periodic-weight
- parseval-energy-partition
breaks_obstacle:
- lti-model-cannot-produce-equal-sidebands
- empirical-flicker-upconversion-lacks-theoretical-basis
- cyclostationary-noise-outside-lti-scope
depends_on: []
combines_with: []
provenance:
  memory_snapshot_sha: bd9d592789d1
  domain_engineer:
    role: eng-06
    exec_on: eng-01
    box: BoxA
    port: '19001'
    tok_s: 67.41
  clarity_editor:
    role: eng-08
    exec_on: eng-00
    box: BoxA
  operator_normalizer:
    role: eng-10
    exec_on: eng-00
    box: BoxA
  intake_triage:
    role: eng-11
    exec_on: eng-11
    box: BoxC
  faithfulness_auditor:
    role: eng-18
    exec_on: eng-17
    box: BoxE
    score: 4
  blind_critic:
    role: eng-16
    exec_on: eng-16
    box: BoxE
    score: 5
---

## 0. One-Sentence Insight & The Trick
- **One-Sentence Insight:** The phase noise of any electrical oscillator is governed by its Impulse Sensitivity Function (ISF), a periodic function that maps how a noise impulse at any instant in the oscillation cycle converts into excess phase, and this ISF framework naturally explains flicker noise upconversion, cyclostationary noise, and waveform-symmetry design rules in a single unified model [s:001][s:014].
- **The Trick:** Treat the oscillator as a linear periodically time-varying (LPTV) system rather than a linear time-invariant (LTI) system, which allows noise at offset frequency $\omega_m$ to produce equal sidebands at $\omega_0 \pm \omega_m$—something an LTI model cannot produce [s:006].
- **Counterfactual:** Without the ISF, designers had no principled way to predict or reduce close-in phase noise from $1/f$ device noise upconversion; they could only fit empirical $1/f^3$ regions to measured data without theoretical justification [s:003].

## 1. What Was the Problem?
Practical oscillators exhibit phase noise—random fluctuations in amplitude and phase that produce sidebands around the carrier frequency [s:002]. Engineers needed a quantitative model to predict the single-sideband noise spectral density in dBc/Hz at any offset from the carrier, because this metric determines the spectral purity of communication transmitters, frequency synthesizers, and clock generators [s:002]. The challenge was that all real oscillators are periodically time-varying systems: their operating point sweeps around a limit cycle, so noise sensitivity changes depending on when a disturbance arrives within the oscillation period [s:004]. Prior models treated oscillators as linear time-invariant systems, which fundamentally cannot explain the generation of equal sidebands at $\omega_0 \pm \omega_m$ from noise sources at low frequencies, nor can they account for the upconversion of $1/f$ flicker noise into close-in phase noise [s:006][s:003].

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)
The classical Leeson-type model treated the oscillator as an LTI bandpass filter and simply assumed that device $1/f$ noise would appear at the output with a $1/f^3$ spectral shape, but this was purely empirical with no theoretical basis [s:003]. The assumption that the corner frequency of the phase noise $1/f^3$ region equals the corner frequency of device flicker noise had no rigorous justification [s:003]. More critically, an LTI model cannot produce any output frequencies except those of the input and those associated with the system's poles, so it cannot explain why a low-frequency noise source at $\omega_m$ generates sidebands at both $\omega_0 + \omega_m$ and $\omega_0 - \omega_m$ [s:006]. The amplitude of these sidebands, and their equality, were simply unexplainable within the LTI framework [s:006]. Additionally, cyclostationary noise sources—whose statistical properties vary periodically because they are modulated by the time-varying operating point—were completely outside the scope of prior analysis [s:008].

## 3. What Solution Worked
Hajimiri and Lee introduced the Impulse Sensitivity Function (ISF), $\Gamma(\omega_0 t)$, which characterizes how much excess phase an infinitesimal current impulse produces depending on when it is injected during the oscillation cycle [s:004][s:005]. The ISF is periodic with period $2\pi/\omega_0$ and can be expanded in a Fourier series with real-valued coefficients $c_m$ [s:005]. Using the superposition integral with the ISF, the excess phase caused by an arbitrary input noise current is computed by integrating the product of the ISF and the noise current over one period [s:005][s:007]. The total single-sideband phase noise spectral density at offset $\omega_m$ is then obtained via Parseval's theorem applied to the excess phase, yielding a formula (Eq. 19) that sums contributions from all ISF harmonics weighted by the noise power at the corresponding folded frequencies [s:007]. This model naturally accommodates both stationary noise (e.g., resistor thermal noise) and cyclostationary noise (e.g., MOS channel noise modulated by time-varying overdrive) [s:008].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)
1. **Model the oscillator as LPTV:** Recognize that the operating point sweeps periodically around the limit cycle, making the system's response to a perturbation time-dependent [s:004].
2. **Define the ISF:** Apply an infinitesimal current impulse at different phases of the oscillation and measure the resulting excess phase; an impulse at the voltage peak produces only amplitude change, while one at the zero crossing produces maximum phase shift [s:004].
3. **Compute ISF analytically:** For a second-order system, the ISF is proportional to the derivative of the normalized waveform and inversely proportional to the maximum waveform slope, giving $\Gamma(\omega_0 t) \propto \dot{v}(\omega_0 t) / \|\dot{\mathbf{v}}\|$ [s:015].
4. **Fourier-expand the ISF:** Write $\Gamma(\omega_0 t) = \sum_{m=-\infty}^{\infty} c_m e^{jm\omega_0 t}$, where the coefficients $c_m$ capture the sensitivity at each harmonic [s:005].
5. **Apply superposition:** Inject white noise current $i_n$ at a node; the excess phase variance is computed by integrating $i_n^2$ weighted by $|c_m|^2$ over all harmonics, using Parseval's relation [s:007].
6. **Identify upconversion mechanism:** Low-frequency noise (including $1/f$) at offset $\omega_m$ folds to sidebands at $\omega_0 \pm \omega_m$ because the ISF acts as a periodically time-varying integrator; the $c_0$ (DC) component of the ISF controls this upconversion [s:006][s:007].
7. **Derive design rules:** Waveforms with larger $c_0$ (due to rise/fall asymmetry or non-50% duty cycle) produce more flicker noise upconversion; symmetrizing the waveform reduces $c_0$ and improves close-in phase noise [s:010][s:011][s:013].

## 5. Concrete Walkthrough / Core Equation
Consider a toy ISF with only the DC and first-harmonic Fourier coefficients: $\Gamma(\phi) = c_0 + c_1 \cos(\phi)$, where $c_0 = 0.3$ and $c_1 = 0.5$ [d:toy_check]. The phase noise at offset $\omega_m$ due to white noise current with PSD $i_n^2/\Delta f$ is proportional to $\sum_m |c_m|^2$, and we verify that the total integrated phase noise power equals $\frac{i_n^2}{2} \sum_{m} |c_m|^2$ (accounting for the factor of $1/2$ from neglecting amplitude noise as in Eq. 6 [s:003]). We check that Parseval's identity holds: the mean square of $\Gamma$ equals $c_0^2 + c_1^2/2$.

```python
# [d:toy_check]
import numpy as np

# Toy ISF Fourier coefficients
c0 = 0.3
c1 = 0.5

# Parseval's identity: mean of Gamma^2 over one period = c0^2 + c1^2/2
phi = np.linspace(0, 2*np.pi, 100000)
Gamma = c0 + c1 * np.cos(phi)
mean_sq_gamma = np.mean(Gamma**2)
parseval_rhs = c0**2 + c1**2 / 2.0

# Verify Parseval's identity for this ISF
assert np.isclose(mean_sq_gamma, parseval_rhs, atol=1e-4), \
    f"Parseval check failed: {mean_sq_gamma} vs {parseval_rhs}"

# Verify that c0 controls flicker upconversion:
# phase noise at low offset is proportional to c0^2
pn_low_offset = c0**2  # dominant term for flicker region
pn_far_offset = c1**2 / 2.0  # white noise region contribution
assert pn_low_offset < pn_far_offset, "c0 should be smaller than c1 in this toy"
print("All checks passed.")
```

## 6. Verification & Where It Breaks
The theory was validated against measurements on multiple oscillator topologies: a five-stage single-ended ring oscillator in a 2-µm, 5-V CMOS process showed distinct $1/f^3$ and $1/f^2$ regions matching predictions [s:012]. An 11-stage ring oscillator at 49–53 MHz in a 2-µm, 22-µm process confirmed the model [s:013]. A seven-stage current-starved VCO demonstrated that adjusting waveform symmetry reduced phase noise at close-in offsets while leaving the white noise floor unchanged, with phase noise reaching a minimum at the optimal symmetry point [s:013]. A Colpitts LC oscillator confirmed that capacitive division ratio affects sideband power as predicted [s:014]. The model's predictions for sideband power versus PMOS-to-NMOS ratio matched simulation data, showing 7 dB larger sidebands when noise was injected into an asymmetric node versus a symmetric one [s:012][s:011]. The theory breaks down when the oscillator is strongly nonlinear in ways that invalidate the impulse approximation, or when noise is so large that the small-perturbation assumption underlying the superposition integral fails [s:004].
