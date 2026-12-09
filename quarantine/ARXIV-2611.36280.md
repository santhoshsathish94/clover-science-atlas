---
schema_version: '2.1'
id: ARXIV-2611.36280
kind: solved_problem
title: Distributed Acoustic Sensing Links Millisecond Lightning-Pulse Charge Transfer to Thunder-Induced
  Ground Motion
year: 2026
streams:
- earth-climate
solved_by: Human
epistemic_status: replicated
distillation_status: staged
source_tier: A
license: arXiv-OA
source_sha256: b81fb675036ffefdcc803253cccfd6d5ba194477d88db813d6c73eef89da47df
one_sentence_insight: A dense fiber-optic DAS cable resolves overlapping thunder arrivals into individually
  locatable sources, enabling event-level pairing of millisecond lightning charge transfer with ground-motion
  response.
the_trick: A 506-channel distributed acoustic sensing cable filters and backprojects Hilbert-envelope
  energy across all channels to locate 47 low-altitude acoustic sources with 2.7 m horizontal bootstrap
  stability, separating arrivals that single-receiver records cannot distinguish. This spatial resolution
  allows each located source to be matched with a synchronized current measurement, yielding per-event
  charge-transfer values that correlate with distance-corrected ground responses at Spearman ρ ≈ 0.70.
counterfactual: Without dense DAS spatial sampling, overlapping acoustic arrivals from multiple channel
  segments and closely spaced electrical processes remain inseparable, making it impossible to associate
  individual charge-transfer values with specific ground-motion responses or to calibrate site-specific
  acoustic-to-seismic transfer functions.
enabling_conditions:
- 506-channel DAS fiber-optic cable providing dense spatial sampling at 5 kHz to resolve overlapping acoustic
  arrivals
- Synchronized current, optical, nodal-seismometer, and infrasound measurements co-located with the DAS
  cable
- Rocket-triggered lightning providing controlled, repeatable flash sequences with known channel-base
  current records
- Coarse-to-fine envelope backprojection with strongest-moveout suppression to isolate multi-source windows
- Within-flash mean-centering of log-transformed values to remove flash-level offsets and isolate event-level
  variation
problem_structure:
  objects: Extended lightning channel segments radiating acoustic energy; distributed acoustic sensing
    strain-rate records along a 506-channel fiber-optic cable; channel-base current time series; nodal-seismometer
    vertical-velocity records; infrasound pressure records.
  unknown: The event-level relationship between first-millisecond charge transfer (Q_1ms) from lightning
    and distance-corrected ground-motion response (DAS strain-rate and seismometer vertical velocity),
    plus site-specific acoustic-to-seismic transfer functions.
  constraints: Acoustic arrivals from multiple channel segments at similar source-receiver distances overlap
    nearly simultaneously; electrical processes in rapid succession within the same flash compound this
    overlap; flash-level offsets confound within-flash variation; current records can saturate; M-component
    acoustic contributions overlap temporally with return strokes.
  objective: Establish a statistically significant positive correlation between Q_1ms and ground-motion
    response at the individual-event level, and demonstrate that site-specific transfer functions calibrated
    on a subset of flashes can reconstruct held-out flash pressure from ground velocity.
  regime: Millisecond-scale transient acoustic and electrical phenomena from rocket-triggered lightning;
    narrow-band (28–34 Hz) acoustic-to-seismic coupling; within-flash event-level statistics with moderate
    sample sizes (35 matched sources from 5 flashes).
  invariants: Speed of sound in air (343 m/s) governs travel-time geometry; within-flash mean-centering
    removes flash-specific offsets; distance correction via sqrt(Energy) × r normalizes geometric spreading;
    log-log slope (power-law exponent) is the invariant within-flash relationship parameter.
failed_attempts:
- approach: Sparse microphone and acoustic-array networks for thunder source location
  operator_class: prior_heuristic
  failure_class: non_identifiability_or_confounding
  why_it_failed: Sparse receiver networks could not resolve overlapping acoustic arrivals from multiple
    segments of an extended lightning channel, and signals from segments at similar source-receiver distances
    arrived nearly simultaneously, making individual waveform features unresolvable.
  span: s:007
- approach: Joint acoustic-electromagnetic and infrasound observations of triggered lightning
  operator_class: prior_heuristic
  failure_class: non_identifiability_or_confounding
  why_it_failed: Electrical processes occurring in rapid succession within the same flash produced acoustic
    arrivals that could not be separated, so individual waveform features in single-receiver records could
    not be reliably associated with specific electrical processes like ICV, ICC pulses, or return strokes.
  span: s:006
- approach: Statistical reconstruction of storm discharges and acoustic spectra from lightning mapping
    and acoustic arrays
  operator_class: prior_heuristic
  failure_class: missing_observable
  why_it_failed: These approaches estimated aggregate acoustic spectra, energy, and vertical distribution
    of sound power across many flashes but could not link millisecond-scale charge transfer to measurable
    ground motion at the individual-event level, leaving the charge-ground-motion relationship inaccessible
    per event.
  span: s:003
operator_interface:
  requires:
  - A dense spatial array of sensors with sufficient channel count to resolve overlapping arrivals from
    an extended source via travel-time moveout discrimination
  - A synchronized secondary measurement channel (e.g., current, charge) temporally aligned to each resolvable
    source event
  - Group-level (e.g., flash-level) offsets in both predictor and response variables that would bias pooled
    regression if uncorrected
  - Known or estimable propagation speed for travel-time backprojection
  produces:
  - Event-level pairing of localized source positions with synchronized secondary-measurement values,
    enabling within-group statistical inference
  - Group-centered log-transformed predictor-response pairs whose regression slope recovers the true within-group
    scaling exponent free of group-level confounds
  - Site-specific transfer functions calibrated on a subset of events that generalize to held-out events
    within the same site
  conflicts_with:
  - Sparse receiver geometries where channel count is insufficient to resolve overlapping arrivals, collapsing
    the source-localization step
  - Scenarios where group-level offsets are absent or where between-group variation carries the signal
    of interest (centering would destroy it)
  - Non-point-source radiation patterns that violate the travel-time model assumed by backprojection
operator_card:
  operator_class: problem_reduction_or_unified_interface
  abstract_form: 'A dense spatial array resolves overlapping signals from an extended source into individually
    locatable events via travel-time backprojection, then within-group mean-centering of log-transformed
    paired measurements isolates event-level covariation from group-level offsets, reducing a coupled
    localization-and-correlation problem to a tractable within-group regression interface.

    '
  before_state: 'A single electrical or impulsive process generates signals from multiple spatially distributed
    segments of an extended source; these signals arrive at a sparse set of receivers with near-simultaneous
    timing, making individual waveform features inseparable from specific sub-events. Group-level offsets
    (e.g., flash-to-flash variation in total energy) confound any pooled regression between the secondary
    measurement and the ground response.

    '
  obstacle: 'Overlapping arrivals from multiple segments of an extended source at similar source-receiver
    distances cannot be separated by sparse receivers, and group-level offsets in both predictor and response
    variables bias pooled regression, preventing event-level causal or correlational inference.

    '
  transformation: '(1) Dense-array envelope backprojection with coarse-to-fine grid search and strongest-moveout
    suppression resolves overlapping arrivals into individually located point-source events with quantified
    spatial stability. (2) For each resolved event, a synchronized secondary measurement is paired with
    the ground response after distance correction. (3) Within-group mean-centering of log-transformed
    predictor and response removes group-level offsets, reducing the problem to a within-group log-log
    regression whose slope estimates the true scaling exponent.

    '
  invariant_exploited: 'The travel-time moveout curve (hyperbolic in source-receiver geometry) provides
    a deterministic, geometry-dependent signature that distinguishes overlapping arrivals from different
    source positions; within-group mean-centering exploits the additive structure of log-transformed group
    offsets to cancel them without requiring explicit modeling of the offset-generating process.

    '
  cost_paid: 'Requires a dense sensor array (hundreds of channels) and high-temporal-resolution sampling;
    backprojection is O(N_channels × N_grid_points) per source window; within-group centering discards
    between-group variance, which may carry signal in other contexts; transfer functions are site-specific
    and calibrated on limited events, limiting generalizability.

    '
  preconditions:
  - Sensor array density sufficient to resolve travel-time differences across the source extent at the
    target frequency band
  - Propagation speed known or estimable to within the timing resolution of the array
  - Secondary measurement channel synchronized in time with the acoustic/seismic array
  - Multiple events per group (e.g., multiple sub-events per flash) to enable within-group statistical
    inference
  - Group-level offsets are additive in log-space (or approximately so) for mean-centering to be effective
  failure_modes:
  - Sparse array geometry collapses source localization, making event-level pairing impossible
  - Non-point-source radiation or extended source geometry violates the travel-time model, degrading localization
    accuracy below the spatial scale of interest
  - Between-group variation carries the primary signal (e.g., comparing across fundamentally different
    source types), in which case within-group centering destroys the signal
  - Site-specific transfer functions fail to generalize across different ground conditions, frequency
    bands, or source geometries
  - Temporal overlap of closely spaced sub-events within the same group prevents individual event resolution
    even with dense arrays
sources:
- id: ARXIV-2611.36280
  title: Distributed Acoustic Sensing Links Millisecond Lightning-Pulse Charge Transfer to Thunder-Induced
    Ground Motion
  url: https://arxiv.org/abs/2611.36280
solves:
- P-distributed-acoustic-sensing-links-millisecond-lightning
uses:
- envelope-backprojection-source-localization
- within-flash-mean-centering
- distance-corrected-energy-response
- site-specific-transfer-function-calibration
breaks_obstacle:
- overlapping-arrivals-from-extended-source
- flash-level-offset-confounds-within-flash-variation
- event-level-charge-ground-motion-linking
depends_on: []
combines_with:
- ARXIV-2311.17836
provenance:
  domain_engineer:
    role: eng-07
    exec_on: eng-17
    box: BoxE
    port: '19017'
    tok_s: 55.3
  clarity_editor:
    role: eng-08
    exec_on: eng-08
    box: BoxC
  operator_normalizer:
    role: eng-10
    exec_on: eng-09
    box: BoxC
  intake_triage:
    role: eng-11
    exec_on: eng-17
    box: BoxE
---

## 0. One-Sentence Insight & The Trick

- **One-Sentence Insight:** First-millisecond charge transfer ($Q_{1\text{ms}}$) from lightning channel-base current correlates positively with distance-corrected DAS strain-rate and nodal-seismometer vertical-velocity responses, establishing that thunder-induced ground motion retains event-specific information about relative electrical activity within individual flashes [s:003][s:014].
- **The Trick:** A 506-channel distributed acoustic sensing cable resolves overlapping acoustic arrivals from extended lightning channels into 47 individually locatable low-altitude sources with 2.7 m horizontal bootstrap stability, enabling event-level pairing of electrical and ground-motion measurements that single-receiver records cannot provide [s:003][s:009].
- **Counterfactual:** Without dense DAS spatial sampling, overlapping arrivals from multiple channel segments and closely spaced electrical processes would remain inseparable, making it impossible to associate individual $Q_{1\text{ms}}$ values with specific ground-motion responses or to calibrate site-specific acoustic-to-seismic transfer functions [s:006][s:007].

## 1. What Was the Problem?

Thunder originates from rapid heating and expansion of geometrically complex lightning channels, but a single electrical process generates acoustic radiation from multiple channel segments whose signals arrive nearly simultaneously at individual receivers [s:005]. Signals from segments at similar source–receiver distances overlap, and electrical processes occurring in rapid succession within the same flash further compound this overlap, making individual waveform features in single-receiver records difficult to associate with specific electrical processes [s:006]. The fundamental bottleneck was linking millisecond-scale lightning charge transfer to measurable ground motion at the event level rather than only statistically across many flashes [s:003]. Prior acoustic arrays could constrain source location through arrival-time differences, but source overlap and receiver geometry continued to limit thunder-based channel reconstruction, particularly when closely spaced electrical processes produced acoustic arrivals that could not be separated [s:007]. Relating resolvable thunder events to electrical activity required both spatial constraints on acoustic sources and synchronized measurements of associated electrical processes [s:007].

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)

Triggered lightning experiments had used microphones, joint acoustic–electromagnetic observations, infrasound, and acoustic imaging to locate thunder and identify spatially distinct channel activity [s:007]. Lightning mapping and acoustic arrays enabled statistical reconstruction of storm discharges and estimates of acoustic spectra, energy, and vertical distribution of sound power [s:007]. However, these approaches relied on sparse receiver networks whose geometry could not resolve overlapping arrivals from extended channels [s:007]. A single electrical process generates acoustic radiation from multiple segments of an extended lightning channel, and signals from segments at similar distances arrive nearly simultaneously [s:006]. Electrical processes in rapid succession within the same flash further compound this overlap [s:006]. The result was that individual waveform features in single-receiver records could not be reliably associated with specific electrical processes like initial current variation (ICV), individual initial continuous current (ICC) pulses, or return strokes [s:006][s:012]. Without spatial resolution at the meter scale, the charge–ground-motion relationship remained inaccessible at the event level [s:003].

## 3. What Solution Worked

The authors combined distributed acoustic sensing (DAS) with synchronized current, optical, nodal-seismometer, and infrasound measurements of rocket-triggered lightning [s:003][s:008]. DAS backprojection on a 506-channel fiber-optic cable located 47 low-altitude acoustic sources across seven flashes, each representing a resolvable thunder event with coherent moveouts across the array [s:009][s:011]. For each matched event with synchronized current records, they computed $Q_{1\text{ms}}$—the charge transferred at the channel base over a fixed 1-ms window following current-pulse onset [s:010]. Distance-corrected DAS strain-rate responses and nodal-seismometer (Node-Z) vertical-velocity responses were computed for 35 sources from five flashes [s:011]. Within-flash mean-centering of log-transformed values removed flash-level offsets, revealing that greater $Q_{1\text{ms}}$ correlates with stronger ground responses at Spearman $\rho = 0.70$ (DAS) and $\rho = 0.71$ (Node-Z) [s:013][s:014]. Site-specific transfer functions calibrated on three flashes reconstructed principal pressure oscillations in a held-out flash from vertical ground velocity in the 28–34 Hz band [s:003][s:013].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)

1. **DAS source location via envelope backprojection:** The 506-channel cable was filtered at 40–450 Hz, common-mode energy removed per segment, and a Hilbert-envelope feature computed at native 5 kHz sampling [s:030][s:031]. For each trial source position $\mathbf{r}_s$ and origin time $t_0$, predicted arrival at channel $i$ was $\hat{t}_i = t_0 + |\mathbf{r}_i - \mathbf{r}_s|/c$ with $c = 343$ m/s [s:030][s:031]. A coarse-to-fine backprojection scored candidates by how consistently the predicted travel-time curve intersected enhanced envelope energy across usable receivers, with strongest-moveout suppression for multi-source windows [s:031][s:033]. This yielded 47 sources with 2.7 m horizontal bootstrap stability radius [s:003][s:035].

2. **Event-level charge–response pairing:** For 35 sources with valid unsaturated current records, $Q_{1\text{ms}}$ was computed by integrating baseline-corrected unidirectional current over 1 ms following pulse onset [s:010]. Distance-corrected DAS response used $\sqrt{\text{Energy}} \times r$ from 5–500 Hz strain-rate records; Node-Z response used response-removed 5–120 Hz vertical velocity [s:011][s:024].

3. **Within-flash statistical inference:** Flash-specific means were removed from log$_{10}$-transformed charge and response values to isolate within-flash variation [s:011]. Slope uncertainty came from 20,000 stratified bootstrap resamples; significance used 50,000 within-flash permutations [s:011].

4. **Narrow-band acoustic–ground coupling:** Colocated infrasound and Node-Z at sites 203 and 204 yielded 32 source–station pairs [s:013]. The 28–34 Hz band showed the clearest common response coinciding with dominant spectral energy of N-wave-like thunder arrivals [s:013]. Station-specific complex transfer functions estimated from Flashes 4, 5, and 7 reconstructed held-out Flash 6 pressure from vertical ground velocity without refitting [s:013][s:025].

## 5. Concrete Walkthrough / Core Equation

Consider a simplified scenario: two lightning events within the same flash produce $Q_{1\text{ms}}$ values of 0.5 C and 1.5 C at distances of 50 m and 100 m from a DAS channel [d:toy_check]. The distance-corrected DAS response is defined as $\sqrt{E} \times r$, where $E$ is strain-rate energy and $r$ is source–receiver distance. If the ground response scales as a power law with charge transfer, $R \propto Q_{1\text{ms}}^\beta$, then within-flash centering removes the flash-level mean and the log-log slope estimates $\beta$ [d:toy_check]. The paper reports within-flash slopes of 1.19 for DAS and 0.75 for Node-Z [s:013]. Below, we verify that within-flash mean-centering of log-transformed data correctly recovers a known slope when flash-level offsets are present [d:toy_check].

```python
# [d:toy_check]
import numpy as np

# Deterministic arrays: two flashes with different mean log10(Q) offsets
# Flash 1 offset = +1.0, Flash 2 offset = +0.0
true_beta = 1.19  # DAS within-flash slope from paper [s:013]

log10_Q_f1 = np.array([1.0, 1.1, 1.2, 1.3, 1.4, 1.5, 1.6, 1.7, 1.8, 1.9])
log10_Q_f2 = np.array([0.0, 0.1, 0.2, 0.3, 0.4, 0.5, 0.6, 0.7, 0.8, 0.9])

# True within-flash relationship with small deterministic noise
noise = np.array([0.01, -0.02, 0.015, -0.01, 0.02, -0.015, 0.01, -0.02, 0.015, -0.01])
log10_R_f1 = true_beta * log10_Q_f1 + noise
log10_R_f2 = true_beta * log10_Q_f2 + noise

# Without centering: pooled OLS slope is biased by flash offsets
all_Q = np.concatenate([log10_Q_f1, log10_Q_f2])
all_R = np.concatenate([log10_R_f1, log10_R_f2])
pooled_slope = np.polyfit(all_Q, all_R, 1)[0]

# With within-flash mean-centering: recover true slope
centered_Q = np.concatenate([log10_Q_f1 - log10_Q_f1.mean(),
                             log10_Q_f2 - log10_Q_f2.mean()])
centered_R = np.concatenate([log10_R_f1 - log10_R_f1.mean(),
                             log10_R_f2 - log10_R_f2.mean()])
within_slope = np.polyfit(centered_Q, centered_R, 1)[0]

# Verify: within-flash slope recovers true beta; pooled slope is biased
assert abs(within_slope - true_beta) < 0.05, f"Within-flash slope {within_slope:.4f} deviates from true {true_beta}"
assert abs(pooled_slope - true_beta) > 0.3, f"Pooled slope {pooled_slope:.4f} should be biased away from true {true_beta}"
print(f"True beta: {true_beta:.3f}, Within-flash slope: {within_slope:.4f}, Pooled slope: {pooled_slope:.4f}")
```

## 6. Verification & Where It Breaks

The 2.7 m horizontal bootstrap stability radius quantifies internal sensitivity to DAS-channel sampling under fixed model assumptions and does not include systematic uncertainty from atmospheric sound-speed structure, cable-coordinate errors, source-time uncertainty, non-point-source radiation, or other model inadequacy [s:034]. The $Q_{1\text{ms}}$ metric measures channel-base charge transfer rather than local heating or radiated acoustic energy, and charge distribution along the channel plus nonlinear channel resistance complicate relationships among channel-base current, remote electromagnetic fields, and radiated energy [s:008][s:015]. The pooled empirical log–log fit for infrasound pressure versus Node-Z velocity has a residual standard deviation of 0.330 log units, equivalent to a multiplicative spread of approximately 2.14, indicating substantial scatter [s:013]. Transfer functions were site-specific and calibrated on only three flashes, so their generalizability across different ground conditions and frequencies remains untested [s:013][s:015]. M-components were identified in electrical records but their acoustic contributions could not be independently resolved due to temporal overlap with nearby return strokes [s:012]. The study relies on rocket-triggered lightning rather than natural flashes, and larger event samples, additional sites, and broader-band pressure measurements are needed to test these relationships more broadly [s:015].
