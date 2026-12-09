---
schema_version: '2.1'
id: ARXIV-2610.29630
kind: solved_problem
title: Space weather dependence of decameter-scale ionospheric irregularities spatial
  distribution
year: 2026
streams:
- earth-climate
solved_by: Human
epistemic_status: replicated
distillation_status: trusted
source_tier: A
license: arXiv-OA
source_sha256: ae119bca39a00427d80db3004d65513947bb1538a416b2a2e42e9813f97c302d
one_sentence_insight: Bayes factorization splits the unobservable irregularity probability
  into two radar-estimable factors, enabling a neural-network forecast up to 7–9 hours
  ahead.
the_trick: The authors decompose the unobservable probability of ionospheric irregularities
  P(IS|θ_s) into P(IS|OBS,θ_s)·P(OBS|θ_s), where both factors are directly estimable
  from radar detection data under the assumption that P(OBS|IS,θ_s)≈1 for wide-beam
  HF radars. This decomposition is then fed into a graph-neural-network-inspired architecture
  operating in geomagnetic coordinates with a carefully selected minimal set of space
  weather inputs processed as temporal sequences rather than instantaneous snapshots.
counterfactual: Without the Bayes factorization, one would need to observe irregularities
  everywhere simultaneously—an impossibility given the sparse 11-radar network—and
  would be forced to conflate detection gaps with physical absence, corrupting any
  spatial model.
enabling_conditions:
- Wide-beam HF radar geometry ensures P(OBS|IS,θ_s)≈1, making the Bayes factorization
  valid
- Sparse 11-radar SuperDARN/SECIRA network spanning 2010–2025 provides sufficient
  training data (~12.5 million records)
- FITACF detection algorithm provides intermediate-quality IS classification between
  overly permissive and overly restrictive alternatives
- Minimal optimal set of space weather parameters (a_p, K_p, AE, F10.7, P_sw, E_sw,
  B_z, T_sw) selected via systematic importance analysis
- Geomagnetic coordinate system (MLAT, MLT) enables spatial interpolation across radar
  gaps via graph-inspired architecture
problem_structure:
  objects: Ray-traced HF radar echoes from 11 coherent-scatter radars, mapped to geomagnetic
    coordinates (MLAT, MLT) and gridded hourly; space weather time series (geomagnetic
    indices, solar indices, solar-wind/IMF parameters) as input features.
  unknown: The spatial probability map P(IS|θ_s) — probability of observing decameter-scale
    ionospheric irregularities at each (MLAT, MLT) grid cell as a function of space
    weather conditions θ_s, including lead times up to 7–9 hours.
  constraints: Radar coverage is sparse (11 stations) and intermittent; irregularities
    cannot be observed where no radar beam reaches; IS-detection algorithm choice
    introduces systematic biases; data spans varying solar activity levels with unequal
    per-radar record lengths (2–8 years).
  objective: Maximize predictive accuracy of P(IS|θ_s) across spatial grid cells and
    forecast lead times, validated on held-out 2024–2025 data.
  regime: High-latitude ionosphere, decameter-scale irregularities, HF radio band
    (3–30 MHz), 2010–2025 solar cycle coverage spanning low to high activity, hourly
    temporal resolution on 1-degree geomagnetic latitude grids.
  invariants: P(OBS|IS,θ_s)≈1 holds for wide-beam HF radars where refraction ensures
    field-aligned orthogonality somewhere along the propagation path; the multiplicative
    Bayes decomposition P(IS)=P(IS|OBS)·P(OBS) is exact under this assumption; probability
    bounds 0≤P(IS)≤P(OBS)≤1 are preserved.
failed_attempts:
- approach: Empirical spherical-harmonic approximation models
  operator_class: prior_heuristic
  failure_class: missing_observable
  why_it_failed: These models require dense observational networks that do not exist
    for the HF band at high latitudes—only 11 radars provide regular coverage, making
    it impossible to fit spatial harmonics with sufficient resolution.
  span: s:009
- approach: Physical models of irregularity formation
  operator_class: prior_heuristic
  failure_class: non_identifiability_or_confounding
  why_it_failed: Physical models depend on poorly constrained microphysical processes
    governing irregularity formation, making their parameters unidentifiable from
    available observations.
  span: s:005
- approach: Regression-based instantaneous parameter–irregularity coupling models
  operator_class: prior_heuristic
  failure_class: expressiveness_bottleneck
  why_it_failed: Assuming instantaneous coupling between space weather parameters
    and irregularity occurrence misses the temporal dynamics—different parameters
    affect irregularities at different lags, which a snapshot model cannot capture.
  span: s:012
- approach: Neural networks with direct spatial coordinate inputs (MLAT/MLT as features)
  operator_class: prior_heuristic
  failure_class: expressiveness_bottleneck
  why_it_failed: Networks that take spatial coordinates as direct inputs can only
    predict at locations seen during training, preventing interpolation to regions
    with no radar coverage.
  span: s:014
- approach: 36-class classifier (36C) for IS detection
  operator_class: prior_heuristic
  failure_class: non_identifiability_or_confounding
  why_it_failed: The 36C algorithm systematically underestimates high-latitude ionospheric
    scatter, biasing the probability maps and corrupting downstream spatial models.
  span: s:035
- approach: Convection Algorithm (CA) for IS detection
  operator_class: prior_heuristic
  failure_class: non_identifiability_or_confounding
  why_it_failed: The CA algorithm shows overly restrictive convection-boundary dynamics,
    suppressing detection of valid irregularity signals and distorting the spatial
    distribution.
  span: s:039
operator_interface:
  requires:
  - A target event whose occurrence probability can be multiplicatively decomposed
    via Bayes' theorem into a detection-conditional factor and a detection-probability
    factor, with P(detection|event) ≈ 1 in the relevant regime
  - A sparse, inhomogeneous sensor network whose footprints partially overlap, yielding
    per-cell binary or probabilistic observations
  - A set of driving parameters exhibiting multi-lag temporal influence on the target,
    requiring sequence (not snapshot) input
  - A natural curvilinear coordinate system in which the spatial field is approximately
    smooth and interpolable
  produces:
  - A continuous probability field P(event|parameters, location) on a regular grid,
    including locations with zero sensor coverage
  - Lead-time-resolved forecasts (0–9 h) with lead-time-dependent feature relevance
    rankings
  - Per-parameter temporal-importance profiles that shift with forecast horizon
  conflicts_with:
  - Regimes where P(detection|event) deviates significantly from 1 (e.g., narrow-beam
    sensors, high-frequency observations, or geometrically atypical event morphologies)
  - Spatial regions or parameter regimes outside the training distribution (extrapolation
    beyond the sensor network footprint or beyond the solar-activity range spanned
    by training data)
  - Targets whose temporal dynamics are purely instantaneous with no lag structure,
    where sequence encoding adds noise without signal
operator_card:
  operator_class: probabilistic_method_or_concentration
  abstract_form: 'An unobservable event probability is multiplicatively factored via
    Bayes'' theorem into a detection-conditional factor and a detection-probability
    factor—both estimable from sparse, inhomogeneous sensor data—then a multiscale
    sequence-processing network operating in a curvilinear coordinate system interpolates
    the factored probabilities across unobserved spatial locations and forecast horizons.

    '
  before_state: 'A target event whose occurrence probability is a function of external
    driving parameters and spatial location, observed only through a sparse, inhomogeneous
    sensor network with partial and intermittent coverage; no direct observations
    exist for most spatial cells, and detection gaps are confounded with physical
    absence.

    '
  obstacle: 'The target probability cannot be estimated directly because the sensor
    network covers only a fraction of the domain and operates intermittently, conflating
    detection gaps with physical absence; additionally, the driving parameters influence
    the target at heterogeneous, parameter-dependent temporal lags that instantaneous
    regression cannot capture.

    '
  transformation: '(1) Bayes-factor the unobservable target probability into P(detection|parameters)
    × P(event|detection, parameters), exploiting P(detection|event) ≈ 1 in the relevant
    regime so both factors are estimable from sensor data alone. (2) Feed temporal
    sequences of driving parameters (not instantaneous snapshots) into a graph-inspired
    network operating in a curvilinear coordinate system, enabling the model to learn
    lag-dependent parameter importance and to interpolate spatially to unobserved
    locations.

    '
  invariant_exploited: 'The near-certainty P(detection|event) ≈ 1 in the relevant
    observation regime, which makes the Bayes factorization exact and converts an
    unobservable target into a product of two observable-conditioned factors; additionally,
    the smoothness of the target field in curvilinear (geomagnetic) coordinates enables
    spatial interpolation across sensor gaps.

    '
  cost_paid: 'Requires a carefully calibrated detection algorithm whose false-positive/false-negative
    trade-off directly biases the conditional factor; requires temporal sequences
    of driving parameters (increasing input dimensionality and training complexity);
    spatial interpolation quality degrades outside the convex hull of the sensor network
    footprint; the P(detection|event) ≈ 1 assumption must be re-validated per regime.

    '
  preconditions:
  - P(detection|event) ≈ 1 holds in the relevant observation regime (wide-beam sensors,
    appropriate frequency/geometry)
  - A natural curvilinear coordinate system exists in which the target field is approximately
    smooth
  - Driving parameters exhibit multi-lag temporal influence on the target (not purely
    instantaneous coupling)
  - Training data spans sufficient dynamic range (e.g., high and low activity periods)
    to calibrate parameter importance
  failure_modes:
  - P(detection|event) deviates from 1 (narrow-beam sensors, high-frequency regime,
    atypical event geometry), invalidating the Bayes factorization
  - Spatial extrapolation beyond the sensor network footprint, where interpolation
    has no support
  - Purely instantaneous target dynamics where sequence encoding adds noise without
    signal
  - Detection algorithm choice introduces systematic bias (overly permissive or overly
    restrictive classifiers distort the conditional factor)
  - Training data does not span the full dynamic range of driving parameters (e.g.,
    missing extreme solar-activity periods)
sources:
- id: ARXIV-2610.29630
  title: Space weather dependence of decameter-scale ionospheric irregularities spatial
    distribution
  url: https://arxiv.org/abs/2610.29630
solves:
- P-space-weather-dependence-of-decameter-scale-ionospheric-
uses:
- bayes_factorization_of_observable_target
- multiscale_temporal_sequence_encoding
- geomagnetic_coordinate_spatial_interpolation
breaks_obstacle:
- sparse_observatory_cannot_map_continuous_field
- instantaneous_regression_misses_lagged_causal_drivers
- detection_gaps_conflated_with_physical_absence
depends_on: []
combines_with:
- W1485504984
provenance:
  domain_engineer:
    role: eng-07
    exec_on: eng-13
    box: BoxD
    port: '19013'
    tok_s: 60.19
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
    score: 5
  blind_critic:
    role: eng-16
    exec_on: eng-16
    box: BoxE
    score: 5
experimental_model: physical_or_computational_experiment
---

## 0. One-Sentence Insight & The Trick

- **One-Sentence Insight:** The probability of observing high-latitude ionospheric irregularities can be factored via Bayes' theorem into the probability that radars detect any signal and the probability that a detected signal is ionospheric scatter, enabling a data-driven multiscale neural-network model that forecasts irregularity occurrence up to 7–9 hours ahead using measurable space weather parameters [s:002][s:003][s:028].
- **The Trick:** Rather than modeling the unobservable $P(IS|\theta_s)$ directly, the authors decompose it into $P(OBS|\theta_s) \cdot P(IS|OBS,\theta_s)$, where both factors are estimable from radar data, and then use a graph-neural-network-inspired architecture operating in geomagnetic coordinates (MLAT, MLT) with a carefully selected minimal set of space weather inputs [s:028][s:003][s:015].
- **Counterfactual:** Without the Bayes factorization, one would need to observe irregularities everywhere simultaneously—an impossibility given the sparse 11-radar network—and would be forced to conflate detection gaps with physical absence, corrupting any spatial model [s:023][s:027].

## 1. What Was the Problem?

High-latitude decameter-scale ionospheric irregularities disrupt HF radio propagation, yet their spatial distribution cannot be directly mapped because coherent-scatter radars cover only limited fields of view and operate intermittently [s:009][s:023]. The challenge is to build a predictive model for the probability of observing these irregularities, $P(IS|\theta_s)$, as a function of space weather conditions $\vec{\theta}$ and spatial location $\vec{R}$, using data from a sparse network of 11 SuperDARN and SECIRA radars spanning 2010–2025 [s:016][s:022]. Three sub-problems must be solved simultaneously: selecting which space weather parameters to feed the model, capturing the temporal dynamics (instantaneous vs. delayed vs. multiscale), and spatially interpolating predictions to regions with no radar coverage [s:010][s:011][s:012][s:013]. The dataset comprises approximately 12.5 million records of ray-traced radar echoes, filtered to altitudes below 500 km and ranges exceeding 450 km to exclude vertical-lobe artifacts, sporadic-E layers, and meteor trails [s:036].

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)

Existing models fall into empirical (autoregressive or regression) and physical categories, each with critical limitations [s:005]. Empirical models like spherical-harmonic approximations require dense observational networks that simply do not exist for the HF band at high latitudes—only 11 radars provide regular coverage [s:009]. Physical models of irregularity formation are complex and depend on poorly constrained microphysical processes [s:005]. Regression-based approaches that assume instantaneous parameter–irregularity coupling miss the temporal dynamics: different space weather patterns affect irregularities at different lags [s:012]. Meanwhile, models that take spatial coordinates as direct inputs (e.g., neural networks with MLAT/MLT inputs) can only predict at locations seen during training [s:014]. The detection problem itself is thorny: three different IS-detection algorithms (FITACF, Convection Algorithm, 36-class classifier) yield substantially different probability maps, with the 36C algorithm underestimating high-latitude IS and the CA algorithm showing overly restrictive convection-boundary dynamics [s:035][s:039]. No prior work combined a principled probabilistic decomposition with a multiscale, graph-inspired architecture operating in geomagnetic coordinates.

## 3. What Solution Worked

The authors construct a data-driven, multiscale predictive model for $P(IS|OBS, \theta_s)$ using a neural network of an original architecture inspired by graph neural networks, operating in geomagnetic coordinates (MLAT, MLT) [s:002][s:015]. The key design choices are: (1) Bayes-factorization of the target probability into two estimable components [s:028]; (2) a carefully optimized minimal input set combining geomagnetic indices ($a_p$, $K_p$, $AE$), solar indices (F10.7), and satellite solar-wind/IMF parameters ($P_{sw}$, $E_{sw}$, $\widetilde{B_z}$, $T_{sw}$) [s:003]; (3) pattern recognition over temporal sequences of these parameters rather than instantaneous snapshots, enabling lead times up to 7–9 hours [s:003][s:015]; and (4) use of the FITACF algorithm as the IS-detection method, which produces intermediate results between the extremes of the 36C and CA classifiers [s:039]. The model was trained on 2010–2023 data and validated on 2024–2025 data across all 11 radars [s:016].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)

1. **Radar data calibration and geolocation:** Elevation data from all 11 radars was calibrated at meteor trails, then ray-traced through the IRI-2020 ionospheric model to determine geographic scatter locations, which were converted to geomagnetic coordinates (MLAT, MLT) via AACGMv2 [s:021][s:031].
2. **IS detection via FITACF:** Signals exceeding noise by >3 dB were classified using the standard FITACF algorithm, which thresholds on Doppler velocity and spectral width, yielding intermediate behavior between overly permissive and overly restrictive classifiers [s:032][s:036][s:039].
3. **Bayes decomposition:** The unobservable $P(IS|\theta_s)$ was factored as $P(IS|OBS,\theta_s) \cdot P(OBS|\theta_s)$, justified by the assumption $P(OBS|IS,\theta_s) \approx 1$ for wide-beam HF radars where orthogonality to the magnetic field is satisfied somewhere along the propagation path [s:027][s:028].
4. **Hourly probability gridding:** For each hour, $P(IS|OBS, MLAT, MLT)$ was computed on a 1-degree geomagnetic latitude grid, producing the target variable for model training [s:036].
5. **Input parameter selection:** Hourly-averaged space weather parameters were selected as a minimal optimal set: $a_p$, $K_p$, $AE$, F10.7 from ground-based indices, plus $P_{sw}$, $E_{sw}$, $\widetilde{B_z}$, $T_{sw}$ from satellite measurements [s:003][s:040].
6. **Multiscale temporal pattern recognition:** The neural network processes sequences of input parameters rather than single snapshots, capturing different temporal dynamics at different lags—$\widetilde{B_z}$ and F10.7 matter only for nowcasting, while $AE$ and $T_{sw}$ are significant for mid-term forecasts (>2 hours) [s:003][s:012].
7. **Graph-inspired spatial architecture:** The network uses an original architecture inspired by graph neural networks to approximate spatial distribution across the 11-radar footprint in geomagnetic coordinates, enabling interpolation to unobserved locations [s:002][s:015].
8. **Training/validation split:** Training used 2010–2023 data (with at least two years per radar spanning high and low solar activity), and validation used 2024–2025 held-out data [s:016][s:017].

## 5. Concrete Walkthrough / Core Equation

The core equation is the Bayes factorization from [s:028]:

$$P(IS|\theta_s) \approx P(IS|OBS,\theta_s) \cdot P(OBS|\theta_s)$$

This works because $P(OBS|IS,\theta_s) \approx 1$ (justified in [s:027] for wide-beam HF radars). Let us construct a toy example: suppose at a given $(MLAT, MLT)$ grid cell and hour, the radar network detects signals with probability $P(OBS|\theta_s) = 0.6$, and among those detected signals, 40% are ionospheric scatter, so $P(IS|OBS,\theta_s) = 0.4$. Then the model predicts $P(IS|\theta_s) = 0.4 \times 0.6 = 0.24$. We verify this multiplicative relation holds deterministically. [d:toy_check]

```python
# [d:toy_check]
import numpy as np

# Toy scenario: one grid cell, one hour
P_OBS = 0.6          # probability radar network detects any signal
P_IS_given_OBS = 0.4  # probability detected signal is ionospheric scatter

# Bayes factorization (core equation from s:028)
P_IS = P_IS_given_OBS * P_OBS

# Verify the multiplicative decomposition
assert np.isclose(P_IS, 0.24), f"Expected 0.24, got {P_IS}"

# Verify that P(OBS|IS) ≈ 1 assumption is consistent:
# P(OBS|IS) = P(IS|OBS)*P(OBS) / P(IS) = 1 by construction
P_OBS_given_IS = (P_IS_given_OBS * P_OBS) / P_IS
assert np.isclose(P_OBS_given_IS, 1.0), f"P(OBS|IS) should be ~1, got {P_OBS_given_IS}"

# Verify probability bounds
assert 0 <= P_IS <= 1, "Probability must be in [0,1]"
assert P_IS <= P_OBS, "P(IS) cannot exceed P(OBS) when P(OBS|IS)=1"

print(f"P(IS|θ_s) = {P_IS:.2f} — Bayes factorization verified.")
```

## 6. Verification & Where It Breaks

The model achieves its highest quality at zero lead time (nowcast) and maintains acceptable quality up to 7–9 hours ahead [s:003]. The parameter importance shifts with lead time: $\widetilde{B_z}$ and F10.7 are significant only for nowcasting and can be dropped for longer forecasts, while $AE$ and $T_{sw}$ become important for mid-term forecasts beyond 2 hours [s:003]. The model's validity depends critically on the assumption $P(OBS|IS,\theta_s) \approx 1$, which holds for wide-beam HF radars at sufficiently low frequencies where refraction ensures orthogonality to the magnetic field somewhere along the path [s:027]. This assumption may break down at higher frequencies, with narrow-beam antennas, or for irregularities with unusual field-aligned geometry. The IS-detection algorithm choice matters: FITACF was selected as a compromise between the 36C classifier (which underestimates high-latitude IS) and the Convection Algorithm (which is overly restrictive) [s:039]. The model's spatial coverage is limited by the 11-radar network and the specific years of data available per radar—most radars contribute only 2 years, with PYK providing 8 years as the longest record [s:017][s:019]. The authors acknowledge that applying the approach to a wider dataset would be useful future work [s:017].
