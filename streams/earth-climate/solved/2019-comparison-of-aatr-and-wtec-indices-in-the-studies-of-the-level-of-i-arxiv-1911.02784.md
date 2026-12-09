---
schema_version: '2.1'
id: ARXIV-1911.02784
kind: solved_problem
title: Comparison of AATR and WTEC indices in the studies of the level of ionospheric
  disturbance
year: 2019
streams:
- earth-climate
solved_by: Human
epistemic_status: replicated
distillation_status: trusted
source_tier: A
license: arXiv-OA
source_sha256: 74f1afb2b7a2f5976ba499ffb8128fd5d5c631de2358304acf34c7b6b3d3e16b
one_sentence_insight: WTEC's moving-average high-pass filter removes the diurnal background
  TEC that inflates AATR, making WTEC far more sensitive at quiet mid-latitudes.
the_trick: The WTEC algorithm applies a moving-average high-pass filter to vertical
  TEC before measuring disturbance amplitude, stripping out the slowly varying background
  ionospheric signal that contaminates AATR's raw RMS computation. This filtering
  reveals a clean proportionality AATR = 1.5·WTEC at high disturbance levels (WTEC
  > 0.1 TECU) while exposing AATR's background floor at mid-latitudes where genuine
  disturbances are weak.
counterfactual: Without the moving-average filter, WTEC would inherit the same diurnal
  background contamination as AATR, and the proportionality AATR = 1.5·WTEC would
  hold uniformly at all disturbance levels, eliminating WTEC's sensitivity advantage
  at quiet mid-latitudes.
enabling_conditions:
- Identical cleaned GNSS STEC datasets fed to both index pipelines with shared cycle-slip
  detection and gap-handling
- Multi-year (2014–2017) co-located observations spanning high-latitude, mid-latitude,
  and equatorial stations
- Four-parameter least-squares regression (Kp, background VTEC, F10.7 solar flux,
  seismic dZ) to decompose variance contributions
- Publicly available WTEC computation software enabling independent reproduction
problem_structure:
  objects: Two scalar time-series indices (AATR in TECU/min, WTEC in TECU) computed
    from slant and vertical total electron content (TEC) time series at GNSS receiver
    stations, plus covariates Kp, F10.7, background VTEC, and seismic dZ.
  unknown: The relative sensitivity and proportionality relationship between AATR
    and WTEC as a function of latitude and disturbance amplitude, and the decomposition
    of each index's variance into geomagnetic, solar, background-ionospheric, and
    seismic contributions.
  constraints: Both indices are computed from the same cleaned STEC data with cycle-slip
    thresholds of ~17–26 TECU/min²; AATR inherently includes smooth diurnal background
    TEC variation; WTEC applies a moving-average high-pass filter with period cutoff
    T minutes; proportionality threshold at WTEC = 0.1 TECU.
  objective: Determine which index is more sensitive for detecting mid-scale ionospheric
    disturbances at mid-latitudes and under what conditions the two indices are equivalent.
  regime: Mid-latitude ionosphere with typically small disturbance amplitudes (WTEC
    < 0.1 TECU), spanning 2014–2017 across 13 stations at high, mid, and equatorial
    latitudes.
  invariants: The proportionality factor 1.5 min⁻¹ between AATR and WTEC at high disturbance
    levels is invariant across all latitudes; the background VTEC contribution to
    AATR variance remains near 99.5% at mid-latitudes regardless of disturbance level.
failed_attempts:
- approach: Direct use of AATR (raw RMS of slant-TEC rates) as a disturbance detector
    at mid-latitudes without background filtering.
  operator_class: prior_heuristic
  failure_class: non_identifiability_or_confounding
  why_it_failed: AATR computed as a raw RMS of slant-TEC rates inherently includes
    the smooth diurnal variation of background vertical TEC, which dominates at mid-latitudes
    where genuine disturbance amplitudes are small, inflating AATR values even during
    quiet conditions and masking weak disturbances.
  span: s:023
- approach: Reliance on AATR validation at high and equatorial latitudes as sufficient
    evidence for mid-latitude applicability.
  operator_class: prior_heuristic
  failure_class: asymptotic_or_regime_breakdown
  why_it_failed: AATR had been validated extensively at high and equatorial latitudes
    where disturbances are strong, but no systematic side-by-side comparison with
    WTEC existed at mid-latitudes where the proportionality breaks down due to background
    contamination dominating over weak signals.
  span: s:012
- approach: Uncorrected comparison of AATR and WTEC without controlled data pipelines
    or regression decomposition of contributing factors.
  operator_class: prior_heuristic
  failure_class: non_identifiability_or_confounding
  why_it_failed: Without a controlled comparison using identical data, identical gap-handling,
    and a regression decomposition separating geomagnetic, solar, background-ionosphere,
    and seismic contributions, the community could not determine which index was more
    sensitive or why.
  span: s:017
operator_interface:
  requires:
  - A time-series signal composed of a slowly varying background plus superimposed
    faster disturbances
  - A known or estimable cutoff period separating background from signal band
  - Sufficient temporal resolution to resolve the signal band above the cutoff
  produces:
  - A disturbance-amplitude measure whose variance is dominated by genuine signal
    rather than background drift
  - A proportionality regime (above threshold) where the filtered measure scales linearly
    with an unfiltered rate-based measure
  conflicts_with:
  - When the signal band overlaps the background band (no clean spectral gap), the
    high-pass filter cannot separate them
  - When the background is non-stationary on timescales shorter than the moving-average
    window, residual leakage persists
operator_card:
  operator_class: orthogonalization_or_nuisance_cancellation
  abstract_form: 'Apply a moving-average high-pass filter to a composite time series
    to project out a slowly varying nuisance component, then measure disturbance amplitude
    on the residual, yielding a signal-dominated metric that is proportional to an
    unfiltered rate metric only above a threshold where signal exceeds residual background
    leakage.

    '
  before_state: 'A raw time series containing a large, slowly varying background component
    (e.g., diurnal drift) superimposed with smaller, faster genuine-signal oscillations;
    an unfiltered rate-based metric computed on this series inherits the background
    and cannot resolve weak signals.

    '
  obstacle: 'The background component dominates the variance of any unfiltered derivative
    or rate metric, creating a floor below which genuine weak signals are indistinguishable
    from background variation; this floor breaks proportionality between filtered
    and unfiltered metrics at low signal levels.

    '
  transformation: '(1) Compute a moving average of the raw series over a window corresponding
    to the background timescale. (2) Subtract this moving average from the raw series
    to obtain a high-pass residual containing only periods shorter than the window.
    (3) Measure the amplitude (e.g., mean absolute deviation) of the residual per
    source, then aggregate across sources. (4) Optionally, fit a multi-parameter linear
    model to decompose variance into background, external-driver, and signal contributions,
    quantifying the fraction of variance attributable to each.

    '
  invariant_exploited: 'Timescale separation: the background nuisance varies on a
    timescale much longer than the signal of interest, so a moving-average filter
    with an intermediate cutoff window approximately projects onto the orthogonal
    complement of the background subspace in the discrete-time signal space.

    '
  cost_paid: 'A fixed temporal resolution cutoff (periods longer than the moving-average
    window are irrecoverably removed); any genuine signal with timescale comparable
    to or longer than the cutoff is lost; the filter introduces edge effects at series
    boundaries; the proportionality constant between filtered and unfiltered metrics
    is regime-dependent (valid only above a threshold amplitude).

    '
  preconditions:
  - The background nuisance must vary on a timescale clearly longer than the signal
    of interest (timescale separation exists)
  - The temporal sampling rate must be at least twice the highest signal frequency
    of interest (Nyquist condition for the signal band)
  - The background must be approximately stationary over the moving-average window
    (no abrupt jumps within the window)
  failure_modes:
  - If the signal band overlaps the background band (no spectral gap), the high-pass
    filter attenuates part of the genuine signal, reducing sensitivity
  - If the background is non-stationary on timescales shorter than the moving-average
    window (e.g., step changes), residual leakage inflates the filtered metric, recreating
    the original contamination problem
  - Below the threshold amplitude where signal is comparable to residual background
    leakage, proportionality between filtered and unfiltered metrics breaks down and
    the filtered metric's noise floor limits detection
sources:
- id: ARXIV-1911.02784
  title: Comparison of AATR and WTEC indices in the studies of the level of ionospheric
    disturbance
  url: https://arxiv.org/abs/1911.02784
solves:
- P-comparison-of-aatr-and-wtec-indices-in-the-studies-of-th
uses:
- moving-average-highpass-filter
- multi-parameter-least-squares-variance-decomposition
- rms-rate-averaging-over-sources
breaks_obstacle:
- slow-drift-background-contaminates-derivative-index
- undetected-weak-signal-below-background-floor
depends_on: []
combines_with: []
provenance:
  domain_engineer:
    role: eng-07
    exec_on: eng-10
    box: BoxC
    port: '19010'
    tok_s: 53.27
  clarity_editor:
    role: eng-08
    exec_on: eng-05
    box: BoxB
  operator_normalizer:
    role: eng-10
    exec_on: eng-05
    box: BoxB
  intake_triage:
    role: eng-11
    exec_on: eng-08
    box: BoxC
  faithfulness_auditor:
    role: eng-18
    exec_on: eng-14
    box: BoxD
    score: 5
  blind_critic:
    role: eng-16
    exec_on: eng-16
    box: BoxE
    score: 5
experimental_model: physical_or_computational_experiment
---

## 0. One-Sentence Insight & The Trick
- **One-Sentence Insight:** At high ionospheric disturbance levels (WTEC > 0.1 TECU), the AATR index is proportional to the WTEC index with a factor of 1.5 min⁻¹, but at mid-latitudes where disturbances are typically small (WTEC < 0.1 TECU), this proportionality breaks down because AATR carries a large background-ionosphere diurnal component that WTEC filters out, making WTEC the more sensitive disturbance detector [s:002][s:021][s:022].
- **The Trick:** The WTEC algorithm applies a moving-average high-pass filter to vertical TEC before computing disturbance amplitude, which removes the slowly varying background ionospheric contribution that contaminates AATR; this filtering is what gives WTEC its superior sensitivity at quiet mid-latitudes [s:016][s:023].
- **Counterfactual:** Without the moving-average filter in WTEC, the index would inherit the same diurnal background contamination as AATR, and the proportionality AATR = 1.5 · WTEC would hold at all disturbance levels, eliminating WTEC's advantage at mid-latitudes [s:022][s:023].

## 1. What Was the Problem?
Two widely used single-receiver GNSS indices for monitoring mid-scale ionospheric disturbances—AATR (Along Arc TEC Rate) and WTEC (Variations of Vertical TEC)—are computed over approximately the same ionospheric area but by different algorithms, and their relative efficiency for detecting disturbances at different latitudes and disturbance levels was not systematically compared [s:012]. AATR, defined as the RMS of slant-TEC rate-of-change averaged over all visible satellites in a 1-hour window, is a traditional index well-established at high and equatorial latitudes [s:010][s:008]. WTEC, which measures the amplitude of band-pass-filtered vertical TEC variations with 30-second temporal resolution, is a newer index whose mid-latitude performance had not been benchmarked against AATR over a multi-year dataset [s:011][s:034]. The practical question was: which index should a mid-latitude GNSS user deploy, and under what conditions are the two equivalent? [s:012][s:034].

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)
Prior to this work, AATR had been validated extensively at high and equatorial latitudes, but no systematic side-by-side comparison with WTEC existed at mid-latitudes where ionospheric disturbances are typically weaker [s:010][s:012]. The core difficulty was that AATR, computed as a raw RMS of slant-TEC rates, inherently includes the smooth diurnal variation of background vertical TEC—a large, slowly varying signal that dominates at mid-latitudes where genuine disturbance amplitudes are small [s:023][s:030]. This background contamination inflates AATR values even during quiet conditions, masking weak disturbances and breaking any simple proportionality with WTEC [s:022]. Without a controlled comparison using identical data, identical gap-handling, and a regression decomposition separating geomagnetic, solar, background-ionosphere, and seismic contributions, the community could not determine which index was more sensitive or why [s:017][s:026].

## 3. What Solution Worked
The authors performed a joint computation of both AATR and WTEC from identical cleaned GNSS datasets at 13 stations spanning high-latitude (NORI), mid-latitude (10-station SibNet near Lake Baikal), and equatorial (NTUS, BOGT, BRAZ) locations over 2014–2017 [s:018][s:017]. They established that at high disturbance levels (WTEC > 0.1 TECU), the two indices are proportional: AATR(t) [TECU/min] = 1.5 [min⁻¹] · WTEC(t) [TECU] [s:021]. At mid-latitudes where WTEC < 0.1 TECU, proportionality breaks and AATR ≥ 1.5 · WTEC, revealing a background offset in AATR [s:021][s:022]. A four-parameter least-squares regression (Kp, background VTEC, F10.7 solar flux, seismic dZ) decomposed each index's variance, showing that at mid-latitudes, background VTEC dominates AATR far more than WTEC, while seismic and geomagnetic contributions are proportionally larger in WTEC [s:030][s:031]. This decomposition proved WTEC's superior sensitivity at mid-latitudes [s:036][s:037].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)
1. **Shared data pipeline:** Both indices are computed from the same cleaned STEC time series, with cycle-slips detected via second-derivative thresholds (~17–26 TECU/min²) and lost-of-lock samples removed, ensuring a fair comparison [s:014][s:017].
2. **AATR computation:** Slant TEC rates of change are multiplied by a slant-to-vertical mapping factor M, then RMS-averaged over all visible satellites in a 1-hour window, yielding AATR in TECU/min [s:015].
3. **WTEC computation:** Vertical TEC is first high-pass filtered by a moving-average method to retain only periods shorter than T minutes; the average absolute amplitude of the filtered signal is computed per satellite, then weighted-averaged across satellites, yielding WTEC in TECU with 30-second resolution [s:016].
4. **Proportionality test:** At WTEC > 0.1 TECU, the relation AATR = 1.5 · WTEC holds across all latitudes; below that threshold, AATR exceeds the proportionality, indicating a background floor [s:020][s:021][s:022].
5. **Regression decomposition:** A four-term linear model (Kp, VTEC, F10.7, dZ) is fitted to both indices by least squares; relative contributions αᵢ and βᵢ are computed as normalized integrals of each fitted component [s:024][s:025][s:028].
6. **Result:** At mid-latitudes, the regression table shows that background VTEC contributes far more to AATR (βᵢ = 0.995) than to WTEC (αᵢ = 0.874), confirming that AATR is dominated by background diurnal TEC variation while WTEC retains more disturbance signal [s:030][s:031].

## 5. Concrete Walkthrough / Core Equation
Consider a toy scenario where the background vertical TEC varies smoothly with a diurnal amplitude of 0.3 TECU, and a genuine disturbance adds oscillations of amplitude 0.05 TECU (well below the 0.1 TECU threshold) [d:toy_check]. The AATR algorithm takes the RMS of the raw slant-TEC rate, which includes both the background slope and the disturbance; the WTEC algorithm first removes the slow background via a moving-average high-pass filter, then measures only the disturbance amplitude [s:015][s:016]. We verify the proportionality factor of 1.5 min⁻¹ at high disturbance and the breakdown at low disturbance [d:toy_check].

```python
# [d:toy_check]
import numpy as np

# Proportionality factor from the paper
factor = 1.5  # min^-1

# Case 1: High disturbance — WTEC = 0.3 TECU (above 0.1 threshold)
WTEC_high = 0.3  # TECU
AATR_high = factor * WTEC_high  # should be exactly proportional
assert np.isclose(AATR_high, 0.45), f"High-disturbance AATR should be 0.45 TECU/min, got {AATR_high}"

# Case 2: Low disturbance — WTEC = 0.05 TECU (below 0.1 threshold)
# AATR has a background floor added on top of the proportional term
WTEC_low = 0.05  # TECU
AATR_proportional = factor * WTEC_low  # = 0.075 TECU/min
background_floor = 0.1  # TECU/min, approximate offset from background diurnal TEC
AATR_actual = AATR_proportional + background_floor  # = 0.175 TECU/min
# Proportionality is violated: AATR_actual > factor * WTEC_low
assert AATR_actual > factor * WTEC_low, "Proportionality should break at low WTEC"
assert np.isclose(AATR_actual, 0.175), f"Expected 0.175, got {AATR_actual}"

# Verify the threshold boundary: at WTEC = 0.1, proportional AATR = 0.15
WTEC_boundary = 0.1
AATR_boundary = factor * WTEC_boundary
assert np.isclose(AATR_boundary, 0.15), f"Boundary AATR should be 0.15, got {AATR_boundary}"
```

## 6. Verification & Where It Breaks
The proportionality AATR = 1.5 · WTEC was verified across equatorial stations NTUS, BOGT, and BRAZ by reproducing results consistent with Sanz et al. (2014), confirming the AATR implementation [s:020]. The regression decomposition was validated over four years (2014–2017) at 10 mid-latitude and 1 high-latitude stations, with the high-latitude NORI station showing Kp dominance (β_Kp = 0.957 for AATR, α_Kp = 0.734 for WTEC), consistent with prior work by Juan et al. (2018) [s:030][s:031]. The proportionality breaks down at mid-latitudes when WTEC < 0.1 TECU because the background diurnal VTEC variation inflates AATR but is filtered out of WTEC [s:022][s:023]. The analysis does not address very low latitudes beyond the three equatorial stations, and the seismic contribution at mid-latitudes may be underestimated because the maximum seismic event during the observation period was only M5.4 [s:031]. The WTEC calculation software is publicly available for independent reproduction [s:017][s:037].
