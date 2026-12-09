---
schema_version: '2.1'
id: W1584244501
kind: solved_problem
title: Wideband Millimeter-Wave Propagation Measurements and Channel Models for Future
  Wireless Communication System Design
year: 2015
streams:
- engineering
solved_by: Human
epistemic_status: replicated
distillation_status: trusted
source_tier: A
license: other-oa
source_sha256: 831d09ac48334541d28b02f3bd7d79c8e271366f7e475eb2f29cc2a1e48691bd
one_sentence_insight: Subtracting the frequency-dependent free space path loss at
  1 meter from all measured data before fitting a single path loss exponent lets one
  model accurately describe propagation across 28–73 GHz bands.
the_trick: Compute the close-in free space path loss at a reference distance of 1
  meter using Friis' equation, which is a pure function of wavelength, then subtract
  it from every measured path loss value before fitting. This leaves only the environment-dependent
  attenuation for the path loss exponent to capture, so a single PLE works across
  all four frequency bands without conflating frequency-dependent free space loss
  with scattering and absorption effects.
counterfactual: Without separating the 1-meter free space loss, engineers would average
  PLE values across frequencies, ignoring that the first meter alone can induce 32
  to 72 dB of loss from 1 to 100 GHz, producing coverage predictions that are grossly
  wrong at mmWave frequencies where close-in loss dominates.
enabling_conditions:
- More than 15,000 wideband power delay profile measurements collected across 28,
  38, 60, and 73 GHz in real urban microcell and macrocell environments
- Steerable directional horn antennas at both transmitter and receiver enabling 3-D
  azimuth and elevation sweeps
- Wideband sliding correlator channel sounder with up to 181 dB dynamic range and
  800 MHz RF bandwidth
- Consistent 5 dB SNR thresholding relative to mean thermal noise floor rather than
  relative to maximum multipath peak
- Friis free space equation providing a closed-form, wavelength-only reference loss
  at d₀ = 1 m
problem_structure:
  objects: Wideband power delay profiles (PDPs) measured at discrete transmitter-receiver
    separations across four mmWave carrier frequencies (28, 38, 60, 73 GHz), each
    characterized by multipath component powers, arrival angles, and excess delays
    in 3-D urban microcell and macrocell geometries.
  unknown: A path loss model PL(d) = PL(d₀) + 10n log₁₀(d/d₀) + Xσ parameterized by
    the close-in free space reference loss PL(d₀), the path loss exponent n, and the
    shadow fading standard deviation σ, fitted separately for LOS/NLOS, directional/omnidirectional,
    and access/backhaul scenarios.
  constraints: PL(d₀) is fixed by Friis' equation at d₀ = 1 m and depends only on
    wavelength; PDPs must be thresholded at a consistent 5 dB SNR above mean thermal
    noise; antenna sweeps are limited to 10 azimuth positions per TX-RX pair with
    fixed −10° TX downtilt; measurements are bounded to specific maximum T-R separations
    (e.g., 425 m at 28 GHz, 216 m at 73 GHz).
  objective: Minimize mean square error between the fitted log-distance path loss
    model and measured path loss across all distances and frequencies simultaneously,
    yielding a single PLE n and shadow fading σ per scenario class.
  regime: Urban microcell and macrocell outdoor propagation at 28–73 GHz carrier frequencies,
    with T-R separations from 1 m up to ~425 m, in dense urban environments with both
    line-of-sight and non-line-of-sight obstructed paths.
  invariants: The close-in free space path loss at 1 m is invariant to environment
    and depends only on carrier frequency; the 5 dB SNR threshold relative to mean
    thermal noise floor is consistent across all measurements; the multipath delay
    spread decreases with increasing T-R separation distance.
failed_attempts:
- approach: Averaging path loss exponent values across frequency bands without separating
    close-in free space loss
  operator_class: prior_heuristic
  failure_class: non_identifiability_or_confounding
  why_it_failed: Averaging PLEs across frequencies conflates the frequency-dependent
    free space path loss (which varies by 32–72 dB from 1 to 100 GHz at 1 m) with
    environment-dependent attenuation, making it impossible to identify a physically
    meaningful PLE that generalizes across bands.
  span: s:014
- approach: Legacy quasi-omnidirectional antenna measurement campaigns at lower frequencies
    applied to mmWave system design
  operator_class: prior_heuristic
  failure_class: missing_observable
  why_it_failed: No measurement campaigns had characterized the highly directional
    propagation needed for mmWave beamforming system design, leaving a critical observable—directional
    gain patterns and angular spreads at mmWave frequencies—entirely unmeasured in
    real urban environments.
  span: s:012
operator_interface:
  requires:
  - Measured signal power as a function of distance at a known carrier wavelength
    (or frequency)
  - A physically computable reference-distance free-space path loss value (pure function
    of wavelength and d₀)
  - Sufficient measurement density across multiple distances to fit a log-distance
    slope reliably
  produces:
  - A single-environment path loss exponent n decoupled from frequency-dependent close-in
    loss, valid across all measured frequencies and distances
  - Shadow fading standard deviation σ characterizing residual scatter around the
    fitted model
  - Beam-combining distance extension factors derivable from the fitted PLE
  conflicts_with:
  - Environments where the close-in reference distance d₀ = 1 m falls inside the radiative
    near-field (Fraunhofer distance exceeds d₀)
  - Scenarios requiring sub-meter resolution where the reference-distance approximation
    breaks down
  - Frequency bands where atmospheric absorption (e.g., oxygen, precipitation) introduces
    distance-dependent loss not captured by free-space FSPL
operator_card:
  operator_class: orthogonalization_or_nuisance_cancellation
  abstract_form: 'Subtract a known, analytically computable component (a function
    of a controllable parameter) from observed data before fitting the remaining free
    parameter, thereby orthogonalizing the nuisance variation from the environmental
    signal of interest.

    '
  before_state: 'A set of observed attenuation values collected across multiple parameter
    settings (frequencies) and spatial separations, where each observation conflates
    a parameter-dependent deterministic baseline with an environment-dependent stochastic
    attenuation exponent.

    '
  obstacle: 'The parameter-dependent baseline (free-space loss scaling with wavelength)
    varies by tens of dB across the parameter range, so jointly fitting a single attenuation
    exponent across all settings conflates the deterministic baseline with the stochastic
    environmental exponent, producing a biased average that is invalid at any individual
    setting.

    '
  transformation: 'Compute the deterministic baseline at a fixed reference distance
    as a closed-form function of the controllable parameter (wavelength), subtract
    it from every observation, then fit a single minimum-mean-square-error slope to
    the residual data, recovering the environment-only exponent.

    '
  invariant_exploited: 'The free-space path loss at a fixed reference distance is
    an exact, parameter-only function (Friis equation) that is orthogonal to the environment-dependent
    attenuation exponent in the log-distance model; subtracting it cleanly separates
    the two additive components in the logarithmic domain.

    '
  cost_paid: 'Requires accurate knowledge of the antenna gain pattern and wavelength
    at the reference distance; assumes free-space propagation holds exactly at d₀
    (no near-field or clutter effects within the first meter); the single-exponent
    fit assumes environmental attenuation is frequency-independent beyond the reference
    distance, which may not hold in highly dispersive media.

    '
  preconditions:
  - The deterministic baseline component must be analytically computable from a single
    controllable parameter (e.g., wavelength) at a fixed reference distance
  - The total observed attenuation must be additively separable in the logarithmic
    domain into a parameter-dependent baseline and a parameter-independent environmental
    exponent
  - Measurements must span a sufficient range of distances relative to d₀ to resolve
    the slope with low variance
  failure_modes:
  - If the reference distance d₀ falls within the radiative near-field, the free-space
    formula underestimates true close-in loss, biasing the fitted exponent upward
  - If the environmental attenuation itself is frequency-dependent (e.g., due to material
    absorption varying with wavelength), the single-exponent assumption breaks and
    the residual fit absorbs frequency-dependent environmental effects into a biased
    average
  - If measurement distances are too clustered near d₀, the log-distance lever arm
    is too short and the fitted exponent has high variance, negating the benefit of
    baseline subtraction
sources:
- id: W1584244501
  title: Wideband Millimeter-Wave Propagation Measurements and Channel Models for
    Future Wireless Communication System Design
  url: https://doi.org/10.1109/tcomm.2015.2434384
solves:
- P-wideband-millimeter-wave-propagation-measurements-and-ch
uses:
- close-in-free-space-reference-subtraction
- mmse-log-distance-regression
breaks_obstacle:
- frequency-dependent-close-in-loss-conflation
- missing-empirical-directional-channel-models
depends_on: []
combines_with: []
provenance:
  memory_snapshot_sha: 0dc2602d7c01
  domain_engineer:
    role: eng-06
    exec_on: eng-12
    box: BoxD
    port: '19012'
    tok_s: 63.47
  clarity_editor:
    role: eng-08
    exec_on: eng-13
    box: BoxD
  operator_normalizer:
    role: eng-10
    exec_on: eng-07
    box: BoxB
  intake_triage:
    role: eng-11
    exec_on: eng-12
    box: BoxD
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
- **One-Sentence Insight:** The relatively unused millimeter-wave spectrum offers excellent opportunities to increase mobile capacity due to the enormous amount of available raw bandwidth, but only if accurate empirical propagation channel models are built from real wideband measurements across 28, 38, 60, and 73 GHz bands [s:001].
- **The Trick:** Subtract the first-meter free space path loss (computed at `d₀ = 1 m` via Friis' equation) from all measured path loss data before fitting a single path loss exponent (PLE) `n`, so that frequency-dependent close-in loss is handled physically and the PLE captures only environmental attenuation effects [s:009][s:014].
- **Counterfactual:** Without this separation, engineers would average PLE values across frequencies, ignoring that the first meter of propagation alone can induce 32 to 72 dB of loss from 1 to 100 GHz, leading to grossly inaccurate coverage predictions for mmWave system design [s:014].

## 1. What Was the Problem?
Little was known about the channel propagation characteristics for mobile access networks in dense urban environments at mmWave carrier frequencies (28–73 GHz), despite the enormous raw bandwidth available at these bands [s:002]. MmWave frequencies have much smaller wavelengths, ranging from 1 mm to 10 mm, about the size of a human fingernail, whereas 4G frequencies have wavelengths that are tens of centimeters [s:002]. Smaller wavelengths at mmWave frequencies were often thought to result in higher attenuation through air due to oxygen absorption and precipitation, and it is true that mmWave frequencies undergo greater free space attenuation in the first meter of propagation [s:002]. No empirically validated directional or omnidirectional path loss models, outage probability models, or multipath delay spread characterizations existed for these bands in real urban microcell and macrocell environments [s:001][s:004].

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)
Prior measurements at lower frequencies (e.g., 1.7 GHz to 60 GHz) showed that the most significant difference in path loss between bands is the initial close-in free space path loss induced by the increase in carrier frequency due to Friis' free space equation [s:003]. However, practitioners were tempted to simply average PLE values across frequencies, which ignores the fact that the first meter of propagation can induce 32 to 72 dB of loss from 1 to 100 GHz [s:014]. This averaging conflates frequency-dependent free space loss with environment-dependent attenuation, producing models that fail at mmWave frequencies where the close-in loss dominates [s:014]. Additionally, legacy wireless systems used quasi-omnidirectional antennas at user equipment, and no measurement campaigns had characterized the highly directional propagation needed for mmWave beamforming system design [s:012][s:016].

## 3. What Solution Worked
The authors conducted more than 15,000 power delay profile measurements across 28, 38, 60, and 73 GHz bands using a wideband sliding correlator channel sounder with steerable directional horn antennas at both transmitter and receiver from 2011 to 2013 [s:001]. They developed a close-in free space reference distance path loss model: `PL(d) = PL(d₀) + 10n log₁₀(d/d₀) + Xσ`, where `PL(d₀)` is computed at `d₀ = 1 m` as a function of wavelength, `n` is the best-fit MMSE path loss exponent, and `Xσ` is a zero-mean Gaussian shadow fading term [s:009]. This model was fitted separately for directional and omnidirectional cases, LOS and NLOS environments, and across access and backhaul scenarios [s:010][s:012]. The approach also yielded beam combining path loss models showing reduced PLEs when coherently combining multiple beams, with a distance extension factor (DEF) of 2.25 when coherently combining the four single strongest measured beams at 28 GHz [s:015].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)
1. **Build a wideband sliding correlator channel sounder** operating at 28, 38, 60, and 73 GHz with steerable directional horn antennas, achieving up to 181 dB dynamic range at 73 GHz with 800 MHz first null-to-null RF bandwidth and 14.6 dBm maximum RF transmit power [s:005][s:008].
2. **Sweep TX and RX antennas over azimuth and elevation** to capture multipath power in 3-D without exhaustively measuring every spherical pointing direction, using 10 total azimuth sweeps per TX-RX combination with fixed TX downtilt elevation of −10° [s:007].
3. **Threshold raw PDPs at a 5 dB SNR** relative to the mean thermal noise floor (not relative to the maximum multipath peak), keeping a consistent noise floor threshold across all measurements [s:006].
4. **Compute close-in free space path loss at `d₀ = 1 m`** using `PL(d₀) = 10 log₁₀(4πd₀/λ)²`, which is a pure function of wavelength [s:009].
5. **Subtract the 1 m FSPL from all measured path loss data**, then fit a minimum mean square error (MMSE) line to extract the PLE `n` and shadow fading standard deviation `σ` over all frequencies and distances simultaneously [s:014].
6. **Synthesize omnidirectional models** by combining received power from unique pointing angle combinations between TX and RX antennas for each TX-RX location, enabling standards bodies to use omnidirectional models for NLOS channel analysis [s:012].
7. **Derive beam combining models** showing that coherent combination of multiple beams reduces the effective PLE, extending coverage distance by a distance extension exponent (DEE) and distance extension factor (DEF) of 2.25 for four coherently combined beams at 28 GHz [s:015].
8. **Characterize outage probability** using randomly placed transmitters and receivers in UMi environments, fitting maximum likelihood MSE curves for three observable outage states in bins of 25 m [s:017].
9. **Quantify multipath delay spread** showing that RMS delay spreads are mostly below 25 ns at 73 GHz for unique pointing angle measurements, and that RMS delay spread decreases as T-R separation distance increases [s:020].
10. **Map 3-D spatial lobe statistics** using a −10 dB lobe threshold, revealing that 28 GHz azimuth spreads are larger than at 73 GHz, indicating that 28 GHz propagation is more spatially prominent [s:022].

## 5. Concrete Walkthrough / Core Equation
Let us verify the close-in free space path loss formula `PL(d₀) = 10 log₁₀(4πd₀/λ)²` at `d₀ = 1 m` for a specific frequency, and then verify the full path loss model `PL(d) = PL(d₀) + 10n log₁₀(d/d₀) + Xσ` for a concrete numerical example [d:toy_check].

```python
# [d:toy_check]
import numpy as np

# Free space path loss at d0 = 1 m for 28 GHz
c = 3e8          # speed of light (m/s)
f = 28e9         # 28 GHz carrier frequency
lam = c / f      # wavelength in meters
d0 = 1.0         # close-in reference distance (1 meter)

# Friis FSPL at d0 = 1 m: PL(d0) = 10 * log10((4*pi*d0/lam)^2)
PL_d0 = 10 * np.log10((4 * np.pi * d0 / lam)**2)

# Verify: at 28 GHz, lambda ~ 0.01071 m, so 4*pi/lambda ~ 1172.6
# PL(d0) = 10*log10(1172.6^2) = 10*log10(1374990) ~ 61.38 dB
assert abs(PL_d0 - 10 * np.log10((4 * np.pi / lam)**2)) < 1e-10

# Now verify full path loss model: PL(d) = PL(d0) + 10*n*log10(d/d0) + X_sigma
n = 2.2          # example PLE (LOS-like)
d = 100.0        # 100 m T-R separation
X_sigma = 0.0    # zero-mean shadow fading for deterministic check

PL_d = PL_d0 + 10 * n * np.log10(d / d0) + X_sigma

# Manual check: 10*2.2*log10(100) = 22*2 = 44 dB added to PL(d0)
PL_d_manual = PL_d0 + 44.0
assert abs(PL_d - PL_d_manual) < 1e-10, "Path loss model identity failed"
print(f"PL(d0=1m) at 28 GHz = {PL_d0:.2f} dB")
print(f"PL(d=100m) with n={n} = {PL_d:.2f} dB")
```
[d:toy_check]

## 6. Verification & Where It Breaks
The path loss models were validated across more than 15,000 power delay profiles measured in real urban environments at 28, 38, 60, and 73 GHz in Manhattan, Brooklyn, and Austin, Texas [s:001][s:007][s:008]. The 5 dB SNR thresholding relative to mean thermal noise floor was found to provide consistent noise floor treatment across all measurements, unlike approaches in the literature that threshold relative to the maximum multipath peak [s:006]. The model breaks down or requires caution in several regimes: at 73 GHz, the smaller wavelength leads to a higher possibility of getting caught in tiny building cracks and rough surfaces, leading to diffusion and fewer resolvable multipath components compared to 28 GHz [s:019]. The reduced PLEs for the 38 GHz campaign were less significant than at 28 GHz and 73 GHz because fewer measurements were made [s:015]. Outage probability models were fitted only up to measured T-R separation distances (e.g., 425 m at 28 GHz, 216 m at 73 GHz), and extrapolation beyond these ranges is not validated [s:017][s:018]. The spatial lobe statistics at 73 GHz may be affected by the narrower TX antenna and increased environmental scattering that dampens energy over a wider field of view, potentially underestimating angular spread [s:022].
