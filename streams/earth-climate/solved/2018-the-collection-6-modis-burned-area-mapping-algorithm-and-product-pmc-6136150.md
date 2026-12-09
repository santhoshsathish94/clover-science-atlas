---
schema_version: '2.1'
id: PMC-6136150
kind: solved_problem
title: The Collection 6 MODIS burned area mapping algorithm and product
year: 2018
streams:
- earth-climate
solved_by: Human
epistemic_status: replicated
distillation_status: trusted
source_tier: A
license: cc-by-nc-nd
source_sha256: 21ac7b7dcbcf9bd43b9182bfad19afadf9f111301db907589a5bb9c88dc20b2f
one_sentence_insight: Lowering the Bayesian posterior threshold from 0.6 to 0.5 and
  shrinking the change-detection window from 10 to 8 days recovers 26% more burned
  area globally, especially small burns.
the_trick: A burn-sensitive vegetation index VI = (ρ₅ − ρ₇)/(ρ₅ + ρ₇) is computed
  daily from surface reflectance, and a sliding-window separability analysis pinpoints
  the day of maximum spectral change. Active fire detections then guide supervised
  training-sample selection for a per-land-cover Bayesian classifier whose posterior
  threshold is relaxed to 0.5, while the sliding window is reduced to W = 8 to tolerate
  persistent cloud cover.
counterfactual: Without the relaxed posterior threshold and the reduced sliding window,
  the algorithm would continue to miss small burns at a rate comparable to C5.1, which
  already under-reported burned area by approximately 10× in croplands. The strict
  Hellinger separability test would also cause entire land-cover classes to be classified
  as unburned even when burning occurred.
enabling_conditions:
- Daily 500-m surface reflectance from Terra and Aqua providing bands 1, 5, and 7
  for burn-sensitive index computation
- Active fire detections available to guide supervised training-sample selection for
  the Bayesian classifier
- Cloud-mask override reclassifying observations with ρ₁ ≤ 0.12 as clear, recovering
  data in low-reflectance wet-soil scenarios
- Dilation radius Rd coupled to spatial prior parameter σₚ (Rd = 2.5σₚ) for training-classification
  consistency
- Relaxed median-based separability test (ΔQₗ ≥ −0.05) replacing strict Hellinger
  distance criterion
problem_structure:
  objects: Daily 500-m grid-cell time series of surface reflectance (bands 1, 5, 7)
    from Terra and Aqua satellites, a derived burn-sensitive vegetation index VI,
    active fire detection masks, and per-land-cover class labels.
  unknown: A binary burned/unburned map at 500 m resolution for each 3-month quarter,
    including burn date assignment for each burned grid cell.
  constraints: Observations are contaminated by clouds, aerosols, and bidirectional
    reflectance effects; only cloud-free, fire-free, land, and physically valid observations
    are usable; persistent cloud cover can prevent enough valid observations from
    filling both pre- and post-burn windows; small burns (≲100 ha) produce weak or
    spatially fragmented spectral signals.
  objective: Maximize detection of true burned area while minimizing omission errors
    (missed burns) and commission errors (false alarms), validated against high-resolution
    Landsat reference maps.
  regime: Global, multi-year (2000–present), 500 m spatial resolution, 3-month temporal
    composites, with land-cover heterogeneity spanning croplands, savannas, and boreal
    forests.
  invariants: The burn-sensitive VI decreases significantly after burning; the spatial
    prior probability of burning follows a Gaussian distance-weighting function centered
    on active fire detections; burned and unburned ΔVI* distributions are estimable
    per land-cover class via Gaussian kernel density estimation.
failed_attempts:
- approach: Sliding window of W = 10 days for change detection in C5.1
  operator_class: prior_heuristic
  failure_class: asymptotic_or_regime_breakdown
  why_it_failed: The 10-day window required too many valid observations in both pre-
    and post-burn sub-windows, so persistent cloud cover prevented enough data from
    accumulating, leaving grid cells unclassified and compounding omission errors
    in cloudy regions.
  span: s:019
- approach: Posterior probability threshold of 0.6 for burned classification in C5.1
  operator_class: prior_heuristic
  failure_class: ill_conditioning
  why_it_failed: The 0.6 threshold was overly conservative and systematically discarded
    small burns whose spectral signal was weaker or spatially fragmented, leading
    to approximately 70% global omission errors.
  span: s:041
- approach: Hellinger distance separability test for land-cover classes in C5.1
  operator_class: prior_heuristic
  failure_class: discontinuity_or_nondifferentiability
  why_it_failed: The Hellinger distance criterion was too strict, especially when
    training samples were small, causing entire land-cover classes to be summarily
    classified as unburned even when some burning had occurred.
  span: s:034
- approach: Fixed dilation radius Rd = 5 km for unburned training-sample selection
    in C5.1
  operator_class: prior_heuristic
  failure_class: non_identifiability_or_confounding
  why_it_failed: The fixed 5 km dilation radius was not coupled to the spatial prior
    probability parameter σₚ, creating an internal inconsistency between training-sample
    selection and the Bayesian classification phase that degraded classifier calibration.
  span: s:032
- approach: MCD45A1 reflectance-only algorithm without active fire data
  operator_class: prior_heuristic
  failure_class: missing_observable
  why_it_failed: Without active fire detections to guide training-sample selection,
    the algorithm was considerably more sensitive to cloud and aerosol contamination
    than the hybrid MCD64A1, leaving large areas unmapped and compounding omission
    errors.
  span: s:010
operator_interface:
  requires:
  - A noisy scalar signal observable daily over a sliding temporal window with sufficient
    valid (non-missing) observations per window
  - A sparse binary indicator signal (e.g., active detections) usable to seed supervised
    training samples
  - A categorical partition of the spatial domain into discrete classes with per-class
    conditional distributions estimable from training samples
  - A spatial prior probability field computable from a distance-weighting kernel
    with tunable bandwidth
  produces:
  - A per-cell binary label (burned/unburned) with posterior probability calibrated
    to a tunable decision threshold
  - A burn-date estimate with temporal uncertainty bounded by the sliding-window width
  - Per-class conditional PDFs enabling future re-classification under updated priors
  conflicts_with:
  - Regions where the spectral index change is smaller than within-class variance
    (separability S below detection floor)
  - Regions where the cloud-mask override threshold misclassifies genuinely dark surfaces
    as clear, injecting false observations
  - Spatial classes with too few training samples for stable kernel-density estimation
    even under relaxed separability
operator_card:
  operator_class: problem_reduction_or_unified_interface
  abstract_form: 'A multi-stage pipeline reduces a noisy spatiotemporal change-detection
    problem to a sequence of (1) scalar-index extraction, (2) sliding-window separability
    maximization, (3) supervised training-sample selection guided by a sparse indicator
    signal, and (4) per-class Bayesian classification with a tunable posterior threshold,
    unifying heterogeneous land-cover regimes under a single decision rule.

    '
  before_state: 'A spatiotemporal signal (daily scalar index per grid cell) contaminated
    by missing observations (clouds), with a sparse binary indicator signal available
    at a coarser or independent detection rate, and a categorical spatial partition
    requiring per-class conditional distributions.

    '
  obstacle: 'A conservative posterior threshold (0.6) systematically discards weak
    or fragmented signals (small burns); a strict distributional separability test
    (Hellinger distance) rejects entire classes when training samples are small; a
    fixed spatial dilation radius decoupled from the prior bandwidth creates internal
    inconsistency between training and classification; and persistent missing data
    (clouds) prevents enough valid observations from accumulating in a wide sliding
    window.

    '
  transformation: '(1) Reduce the sliding window from W=10 to W=8 to tolerate more
    missing-data gaps. (2) Override the missing-data mask for observations below a
    low-signal threshold (ρ₁ ≤ 0.12), recovering valid data in dark-surface scenarios.
    (3) Replace the strict distributional separability test with a relaxed median-based
    criterion (ΔQₗ ≥ −0.05). (4) Couple the training dilation radius to the prior
    bandwidth (Rd = 2.5σₚ). (5) Lower the posterior decision threshold from 0.6 to
    0.5. (6) Suppress spatial expansion (region growing) for one specific class to
    reduce false positives.

    '
  invariant_exploited: 'The burn-sensitive spectral index VI = (ρ₅ − ρ₇)/(ρ₅ + ρ₇)
    exhibits a consistent directional shift (decrease) after the event of interest
    across all land-cover classes, providing a class-invariant signal direction that
    survives the change of representation from multi-band reflectance to a single
    scalar.

    '
  cost_paid: 'Lowering the posterior threshold from 0.6 to 0.5 trades increased omission-error
    reduction for higher commission-error risk; the relaxed separability test admits
    classes with marginal discriminability, potentially degrading per-class precision;
    the cloud-mask override may misclassify genuinely dark surfaces as clear; the
    reduced window W=8 sacrifices some temporal context for robustness to missing
    data.

    '
  preconditions:
  - A scalar index exists whose post-event distribution is stochastically separable
    from its pre-event distribution in at least a majority of spatial classes
  - A sparse binary indicator signal is available to seed training samples with acceptable
    precision
  - The spatial prior bandwidth σₚ is chosen to match the typical spatial extent of
    the event of interest
  - The sliding window W is long enough to accumulate sufficient valid observations
    even under persistent missing-data conditions
  failure_modes:
  - Events whose spectral signal magnitude is below the within-class variance floor
    remain undetected regardless of threshold relaxation
  - The cloud-mask override threshold (ρ₁ ≤ 0.12) may admit genuinely dark contaminated
    surfaces, injecting false observations into the change-detection pipeline
  - Regions with extremely persistent missing data (e.g., prolonged cloud cover exceeding
    8 consecutive days) still yield unclassified cells even with the reduced window
  - Classes with very few training samples may produce unstable kernel-density estimates
    even under the relaxed separability criterion
sources:
- id: PMC-6136150
  title: The Collection 6 MODIS burned area mapping algorithm and product
  url: https://doi.org/10.1016/j.rse.2018.08.005
solves:
- P-the-collection-6-modis-burned-area-mapping-algorithm-and
uses:
- burn_sensitive_spectral_index
- sliding_window_change_detection
- bayesian_classification_with_spatial_prior
- active_fire_guided_supervised_training
- relaxed_median_separability_test
breaks_obstacle:
- small_signal_omission_at_conservative_threshold
- persistent_cloud_cover_blocks_change_detection
- strict_separability_criterion_rejects_valid_classes
- training_classification_spatial_inconsistency
depends_on: []
combines_with: []
provenance:
  memory_snapshot_sha: eae981812348
  domain_engineer:
    role: eng-07
    exec_on: eng-15
    box: BoxD
    port: '19015'
    tok_s: 60.98
  clarity_editor:
    role: eng-08
    exec_on: eng-19
    box: BoxE
  operator_normalizer:
    role: eng-10
    exec_on: eng-07
    box: BoxB
  intake_triage:
    role: eng-11
    exec_on: eng-11
    box: BoxC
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

- **One-Sentence Insight:** The C6 MODIS burned-area algorithm detects 26% more burned area globally than C5.1 by combining a burn-sensitive vegetation index with active-fire-guided Bayesian classification and a relaxed posterior probability threshold of 0.5 (down from 0.6) to reduce omission errors, especially for small burns [s:002][s:041].
- **The Trick:** A burn-sensitive vegetation index VI = (ρ₅ − ρ₇)/(ρ₅ + ρ₇) is computed from daily surface reflectance, and sliding-window separability analysis identifies the day of maximum spectral change; active fire detections then guide supervised training-sample selection for a per-land-cover Bayesian classifier [s:017][s:013].
- **Counterfactual:** Without the relaxed posterior threshold (0.5 instead of 0.6) and the reduced sliding window (W = 8 instead of W = 10), the algorithm would continue to miss small burns at a rate comparable to C5.1, which already under-reported burned area by approximately 10× in croplands [s:041][s:019][s:010].

## 1. What Was the Problem?

The MODIS MCD45A1 and MCD64A1 burned-area products, available since 2008–2009, provided the first near-global, multi-year record of fire disturbance at 500 m resolution [s:003]. However, validation studies across southern Africa, Siberia, boreal Eurasia, Alaska, and the western United States consistently revealed that both products failed to map small burns (≲100 ha), with omission errors reaching approximately 70% globally and commission errors around 44% [s:009][s:010]. The MCD45A1 product, which relied solely on surface reflectance time series, was particularly sensitive to cloud and aerosol contamination, leaving large unmapped areas [s:010]. The MCD64A1 hybrid algorithm, which supplemented reflectance with active fire data, performed better but still under-reported burned area substantially in croplands, where small agricultural burns were systematically lost [s:010][s:008]. These omissions propagated into downstream products like the Global Fire Emissions Database, degrading estimates of biomass burning emissions worldwide [s:003].

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)

The C5.1 algorithm used a sliding window of W = 10 days for change detection, which meant persistent cloud cover could prevent enough valid observations from accumulating to fill both pre- and post-burn windows, leaving grid cells unclassified [s:019][s:021]. The posterior probability threshold for classifying a grid cell as burned was set at 0.6, which was overly conservative and systematically discarded small burns whose spectral signal was weaker or spatially fragmented [s:041]. The separability criterion for land-cover classes relied on a Hellinger distance test that was too strict, especially when training samples were small, causing entire land-cover classes to be summarily classified as unburned even when some burning had occurred [s:034][s:035]. Additionally, the dilation radius Rd for unburned training-sample selection was fixed at 5 km without coupling to the spatial prior probability parameter, creating an internal inconsistency between the training and classification phases [s:032]. The MCD45A1 product, which lacked active fire data entirely, was considerably more sensitive to cloud and aerosol contamination than MCD64A1, compounding omission errors [s:010].

## 3. What Solution Worked

The C6 algorithm retained the core hybrid architecture—daily surface reflectance plus active fire data—but introduced several targeted refinements [s:012][s:013]. The sliding window was reduced from W = 10 to W = 8 days, allowing change detection in persistently cloudy regions and reducing temporal uncertainty in burn-date estimates [s:019]. An additional cloud-mask override was added: observations flagged as cloudy with red reflectance ρ₁ ≤ 0.12 were reclassified as clear, recovering valid data in low-reflectance situations such as wet soil after rainfall or snow melt [s:017]. The separability test was relaxed from a Hellinger distance criterion to a median-based test on ΔVI* distributions, permitting slightly negative median differences (ΔQₗ ≥ −0.05) to capture ill-behaved cropland burns while still rejecting truly indistinguishable classes [s:034][s:035]. The posterior probability threshold was lowered from 0.6 to 0.5 to reduce omission errors [s:041]. The dilation radius Rd was coupled to the spatial prior parameter σₚ such that Rd = 2.5σₚ, maintaining consistency between training-sample selection and the Bayesian prior [s:032]. Region growing was suppressed for cropland grid cells to reduce commission errors during harvest [s:029].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)

1. **Input preparation:** Daily 500-m surface reflectance from Terra and Aqua (bands 1, 5, 7) is extracted, filtered for cloud-free, fire-free, land, and physically valid observations; when multiple daytime observations exist, the one with the smallest view zenith angle is selected to minimize bidirectional reflectance effects [s:015].
2. **Cloud-mask override:** Observations flagged as cloudy but with ρ₁ ≤ 0.12 are reclassified as clear, recovering data in low-reflectance wet-soil scenarios [s:017].
3. **VI computation:** The burn-sensitive index VI = (ρ₅ − ρ₇)/(ρ₅ + ρ₇) is computed daily; this index shows a significant decrease after burning, providing good burned-unburned discrimination [s:017].
4. **Sliding-window change detection:** Two non-overlapping adjacent windows of W = 8 observations slide through the time series; at each position, 10% trimmed means and standard deviations of VI are computed for pre- and post-burn windows, and a separability measure S is evaluated [s:019][s:020][s:021].
5. **Maximum separability identification:** The position k* yielding maximum S is recorded, along with ΔVI*, VIpost*, and the temporal texture σt* computed as a 25th-percentile-filtered local standard deviation of burn dates within a 500-m radius kernel [s:022][s:025][s:026].
6. **Training-sample selection:** A priori unburned cells (S* < 2 or σt* > 8 days) and a cleaned active-fire mask define burned and unburned training samples; region growing (max 10 km) expands the burned mask except in cropland [s:028][s:029].
7. **Conditional PDF estimation:** Gaussian kernel density estimators (σₖ = 0.02) produce burned and unburned ΔVI* distributions per land-cover class; a relaxed median-based separability test (ΔQₗ ≥ −0.05) replaces the Hellinger criterion [s:033][s:034][s:035].
8. **Bayesian classification:** Spatial prior probabilities PB(x,y) are computed via a Gaussian distance-weighting function (Pmax = 0.5, Pmin = 0.01, σₚ = 5 km for Africa, 2 km elsewhere), and Bayes' rule yields posterior probabilities; cells with Pₗ(B|ΔVI*) ≥ 0.5 are tentatively classified as burned [s:037][s:039][s:040][s:041].
9. **Final contextual relabeling:** A constrained majority filter with a modification to preserve small burns updates tentative labels [s:042].

## 5. Concrete Walkthrough / Core Equation

Consider a single 500-m grid cell where the burn-sensitive vegetation index drops sharply after a fire event [d:toy_check]. The core equation verified here is the Bayesian posterior probability from Bayes' rule, which combines the likelihood of observing ΔVI* given burned or unburned conditions with the spatial prior probability [s:039]. We construct a toy example with fixed values for the burned and unburned likelihoods and the prior, then verify that the posterior probability exceeds the C6 threshold of 0.5, confirming classification as burned [d:toy_check].

```python
# [d:toy_check]
import numpy as np

# Toy likelihoods and prior for a single grid cell
P_dVI_given_B = np.array([0.72])   # likelihood of observed dVI* if burned
P_dVI_given_U = np.array([0.18])   # likelihood of observed dVI* if unburned
P_B_prior     = np.array([0.30])   # spatial prior probability of burning
P_U_prior     = np.array([0.70])   # 1 - P_B_prior

# Bayes' rule: P(B|dVI) = P(dVI|B)*P(B) / [P(dVI|B)*P(B) + P(dVI|U)*P(U)]
numerator = P_dVI_given_B * P_B_prior
denominator = P_dVI_given_B * P_B_prior + P_dVI_given_U * P_U_prior
P_B_posterior = numerator / denominator

# Exact expected value: (0.72*0.30) / (0.72*0.30 + 0.18*0.70) = 0.216 / 0.342 = 36/57 = 12/19
expected_posterior = np.array([12.0 / 19.0])

assert np.allclose(P_B_posterior, expected_posterior, rtol=1e-12)
assert P_B_posterior >= 0.5  # classified as burned under C6 threshold
```

## 6. Verification & Where It Breaks

The C6 product was validated against high-resolution Landsat burned-area reference maps and MODIS active fire data across multiple regions [s:006]. Comparison over 2002–2016 showed that C6 detects 26% more burned area globally than C5.1, with increases in almost every region except Boreal North America, where mean annual area burned was 6% lower due to a large increase in mapped small lakes at high latitudes [s:002]. The reduction in sliding window from W = 10 to W = 8 days reduced the number of unclassified grid cells due to persistent cloud cover and lowered temporal uncertainty in burn-date estimates [s:019]. The relaxed posterior threshold from 0.6 to 0.5 specifically targeted omission errors for small burns [s:041]. However, the algorithm still operates at 500 m resolution, which inherently limits detection of burns smaller than approximately 100 ha [s:010]. The cloud-mask override (ρ₁ ≤ 0.12) could potentially misclassify genuinely dark surfaces as clear, though the authors note no visual evidence of cloud cover in these problem cases [s:017]. The region-growing suppression for cropland reduces commission errors but may also suppress genuine small agricultural burns in certain configurations [s:029]. Global validation remains limited to a single year (2008) with caveats about temporal sampling strategies [s:009].
