---
schema_version: '2.1'
id: W2139019018
kind: solved_problem
title: 'International Geomagnetic Reference Field: the 12th generation'
year: 2015
streams:
- earth-climate
solved_by: Human
epistemic_status: replicated
distillation_status: trusted
source_tier: A
license: cc-by
source_sha256: dd52edbe34864ef3701c1eea02ac49a06e220c243780111fac7fb49fdf52d303
raw_observation:
  what_was_getting_in_the_way: The Earth's magnetic field drifts continuously, so any snapshot model becomes
    outdated, and comparing surveys taken at different epochs is unreliable unless you know exactly which
    model generation was used to remove the background field [s:005].
  what_changed: The authors assembled observatory data from over 100 magnetic stations worldwide spanning
    decades, then built a standardized spherical harmonic expansion to degree and order 13 (1900.0–2020.0)
    with definitive coefficients for 1945.0–2010.0 and a predictive secular variation model for 2015.0–2020.0
    [s:002][s:006].
  what_moved: The IGRF-12 provides a single, versioned, globally consistent reference field with Schmidt
    semi-normalized coefficients in nanotesla, enabling reproducible navigation, anomaly mapping, and
    secular variation prediction across 120 years [s:006][s:012].
one_sentence_insight: A globally standardized, epoch-stamped spherical harmonic model of the geomagnetic
  field, built from worldwide observatory data and updated every five years, solves the problem of inconsistent
  magnetic reference frames across time and geography [s:002][s:005].
the_trick: Use Schmidt semi-normalized spherical harmonic coefficients up to degree 13, with clearly separated
  definitive (DGRF) and predictive (IGRF SV) epochs, so every user knows exactly which coefficients to
  apply and whether they are historical or forecast [s:012][s:005]. The naming convention "IGRF-gg" makes
  it unambiguous which generation produced any given result, and the WGS84 datum standardizes coordinate
  conversions across all users [s:005].
counterfactual: Without versioned, epoch-labeled global models, aeromagnetic anomaly maps and navigation
  charts would drift out of sync as the field evolves, and cross-epoch comparisons would silently introduce
  errors [s:005]. Users could not recover original full-field measurements from anomaly maps if they did
  not know which generation of the IGRF was used [s:005].
enabling_conditions:
- Over 100 magnetic observatory stations worldwide providing data spanning decades [s:003][s:004]
- Standardized Schmidt semi-normalized spherical harmonic convention up to degree and order 13 [s:012]
- Mandatory "IGRF-gg" versioning naming convention for unambiguous generation tracking [s:005]
- WGS84 datum specified for all geocentric-to-geodetic coordinate conversions [s:005]
- Clear epoch separation between definitive (DGRF 1945–2010) and predictive (SV 2015–2020) coefficients
  [s:006][s:012]
- Distribution of coefficients, software, and online tools at multiple World Data Centers [s:014][s:016][s:017]
problem_structure:
  objects: Schmidt semi-normalized spherical harmonic Gauss coefficients g_n^m and h_n^m (in nanotesla)
    for degrees n = 1–13, magnetic scalar potential V(r, θ, φ), and field components B_r, B_θ, B_φ derived
    by differentiation [s:012].
  unknown: The set of definitive Gauss coefficients at five-year epochs from 1945.0 to 2010.0, plus secular
    variation rates for degrees n = 1–8 to predict the field from 2015.0 to 2020.0 [s:006][s:012].
  constraints: Coefficients must be Schmidt semi-normalized, expressed in nanotesla, and fitted from observatory
    and satellite data spanning 1900.0–2015.0; definitive and predictive epochs must be clearly separated;
    WGS84 datum is mandated for coordinate conversions [s:005][s:012].
  objective: Produce a single, globally consistent, versioned reference field model that enables reproducible
    anomaly mapping, navigation correction, and secular variation prediction across 120 years [s:002][s:006].
  regime: Global-scale main field from Earth's outer core, degree-and-order truncation at 13 (wavelengths
    ≥ ~3000 km at the surface), covering epochs 1900.0–2020.0 with definitive data through 2010.0 and
    linear secular variation forecasts through 2020.0 [s:006][s:012].
  invariants: Schmidt semi-normalization convention, nanotesla units, degree-and-order truncation at 13,
    five-year definitive epoch spacing, and the "IGRF-gg" versioning label remain fixed across all generations
    to ensure cross-generation comparability [s:005][s:012].
failed_attempts:
- approach: Overlapping IGRF generations (IGRF-1 through IGRF-11) with different validity windows, coefficient
    values, and processing choices for the same time periods
  operator_class: prior_heuristic
  failure_class: non_identifiability_or_confounding
  why_it_failed: Multiple "official" models could apply to any given year with different coefficient values,
    and users had no standardized way to declare which one they used, making cross-generation comparisons
    silently error-prone [s:002][s:005].
  span: s:002
- approach: Prior models with varying maximum degree and order, coordinate conventions, and normalization
    schemes across generations
  operator_class: prior_heuristic
  failure_class: expressiveness_bottleneck
  why_it_failed: Inconsistent conventions across IGRF generations made cross-generation comparisons error-prone,
    as users could not directly compare coefficients or anomaly maps without knowing which normalization
    and truncation scheme each model used [s:005][s:012].
  span: s:005
- approach: Reliance on static snapshot models without periodic secular variation updates
  operator_class: prior_heuristic
  failure_class: asymptotic_or_regime_breakdown
  why_it_failed: The geomagnetic field's secular variation means that even a perfect model at one epoch
    degrades over time, requiring periodic updates with new data from observatories and satellites to
    remain accurate [s:014].
  span: s:014
operator_interface:
  requires:
  - A time-varying field or signal that must be represented as a finite truncated basis expansion with
    versioned, epoch-stamped coefficients
  - Multi-source observational data spanning a long temporal baseline, with clear provenance metadata
    per station or source
  - A standardized normalization and coordinate convention agreed upon by all contributing parties
  produces:
  - A single versioned, globally consistent reference model with explicit epoch boundaries separating
    definitive (fitted) from predictive (extrapolated) coefficient sets
  - Reproducible anomaly maps or residual signals obtainable by subtracting the reference model from raw
    measurements, with full traceability to the exact coefficient generation used
  conflicts_with:
  - When users mix coefficient generations without tracking version numbers, producing silent cross-generation
    mismatches
  - When the underlying field changes faster than the linear secular-variation extrapolation can track,
    especially at high expansion degrees where predictive coefficients are absent
operator_card:
  operator_class: unclassified_novel
  proposed_operator_class: versioned_epoch_stamped_reference_modeling
  abstract_form: 'Fit a truncated basis expansion to multi-source observational data spanning a long temporal
    baseline, then stamp the resulting coefficients with explicit epoch boundaries and a mandatory version
    identifier, separating definitively fitted epochs from linearly extrapolated forecast epochs so that
    any downstream subtraction or comparison is traceable to an exact, unambiguous coefficient set.

    '
  before_state: 'Multiple overlapping model generations exist for a time-varying field, each covering
    partially different validity windows, using different normalization conventions, maximum expansion
    degrees, and data-processing choices. Users cannot determine which generation was applied to a given
    measurement, and cross-epoch comparisons silently introduce errors.

    '
  obstacle: 'The underlying field evolves continuously, so any snapshot model becomes outdated; overlapping
    model generations with inconsistent conventions make it impossible to reproduce or compare anomaly
    maps across epochs without knowing exactly which version was used, and this provenance gap is invisible
    unless explicitly tracked.

    '
  transformation: '(1) Collect multi-source observational data spanning decades. (2) Fit a standardized,
    semi-normalized basis expansion to a fixed maximum degree, producing Gauss coefficients in fixed units.
    (3) Partition the temporal domain into definitive epochs (fitted to data at regular intervals) and
    predictive epochs (linear secular-variation extrapolation for low degrees only). (4) Stamp the entire
    model with a mandatory generation identifier and epoch labels. (5) Distribute with standardized coordinate
    conventions and computation tools.

    '
  invariant_exploited: 'The field is well-approximated by a finite-degree spherical (or equivalent) harmonic
    expansion whose coefficients evolve slowly enough that linear secular-variation extrapolation over
    a short forecast window (5 years) remains accurate for low degrees (n ≤ 8), while higher degrees are
    only offered as definitive fits, never extrapolated.

    '
  cost_paid: 'Truncation at a fixed maximum degree (13) discards all higher-degree structure; linear secular-variation
    extrapolation for forecast epochs is only provided for low degrees (n ≤ 8), leaving high-degree features
    unextrapolated; the model must be periodically rebuilt (every 5 years), incurring organizational cost
    of coordinating 100+ observatory contributors; the model captures only the core-generated main field,
    excluding crustal and external contributions by design.

    '
  preconditions:
  - The underlying field must be representable as a convergent expansion in a known orthogonal basis (e.g.,
    spherical harmonics) to a truncation degree where residual structure is negligible for the target
    application
  - Observational data must be available from a geographically distributed, long-baseline network of measurement
    stations with consistent provenance
  - A governing body or convention must exist to enforce a single versioning standard and normalization
    scheme across all users
  failure_modes:
  - Users mix coefficient generations without tracking version numbers, producing silent cross-generation
    mismatches in anomaly maps or navigation corrections
  - The field changes faster than the linear secular-variation rate can track (e.g., rapid pole migration
    or geomagnetic excursions), causing forecast-epoch coefficients to diverge from reality
  - High-degree features (regional anomalies, localized intensity minima) are not covered by the predictive
    extrapolation and become unreliable beyond the last definitive epoch
  - The model excludes non-core field sources (crustal anomalies, ionospheric/magnetospheric currents),
    so it cannot serve as a total-field reference when those contributions are significant
sources:
- id: W2139019018
  title: 'International Geomagnetic Reference Field: the 12th generation'
  url: https://doi.org/10.1186/s40623-015-0228-9
solves:
- P-international-geomagnetic-reference-field-the-12th-gener
uses:
- versioned-epoch-stamped-basis-expansion
breaks_obstacle:
- silent-cross-version-reference-frame-mismatch
depends_on: []
combines_with: []
provenance:
  memory_snapshot_sha: f71693ce4070
  domain_engineer:
    role: eng-07
    exec_on: eng-04
    box: BoxB
    port: '19004'
    tok_s: 58.27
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
    exec_on: eng-13
    box: BoxD
    score: 4
  blind_critic:
    role: eng-16
    exec_on: eng-13
    box: BoxD
    score: 4
---

## 0. One-Sentence Insight & The Trick

- **What Was Getting In The Way:** The Earth's magnetic field changes continuously over time, so any snapshot model becomes outdated, and comparing surveys taken at different epochs is unreliable unless you know exactly which model generation was used to remove the background field [s:005].
- **What Changed:** The authors assembled observatory data from over 100 magnetic stations worldwide spanning decades, then built a standardized spherical harmonic expansion to degree and order 13 (1900.0–2020.0) with definitive coefficients for 1945.0–2010.0 and a predictive secular variation model for 2015.0–2020.0 [s:002][s:006].
- **What Moved:** The IGRF-12 provides a single, versioned, globally consistent reference field with Schmidt semi-normalized coefficients in nanotesla, enabling reproducible navigation, anomaly mapping, and secular variation prediction across 120 years [s:006][s:012].
- **One-Sentence Insight:** A globally standardized, epoch-stamped spherical harmonic model of the geomagnetic field, built from worldwide observatory data and updated every five years, solves the problem of inconsistent magnetic reference frames across time and geography [s:002][s:005].
- **The Trick:** Use Schmidt semi-normalized spherical harmonic coefficients up to degree 13, with clearly separated definitive (DGRF) and predictive (IGRF SV) epochs, so every user knows exactly which coefficients to apply and whether they are historical or forecast [s:012][s:005].
- **Counterfactual:** Without versioned, epoch-labeled global models, aeromagnetic anomaly maps and navigation charts would drift out of sync as the field evolves, and cross-epoch comparisons would silently introduce errors [s:005].

## 1. What Was the Problem?

The Earth's magnetic field is not static—it drifts, weakens, and shifts over years and decades, driven by fluid dynamics in the outer core [s:014]. Navigators, geophysicists, and surveyors all need a precise, agreed-upon reference field to subtract from their measurements and isolate local anomalies or to correct compass readings [s:005]. Before IGRF-12, multiple generations of models existed (IGRF-1 through IGRF-11), each covering overlapping but slightly different time windows and using different data processing choices [s:002]. This created a real problem: if you used IGRF-10 to remove the background field from a 2007 magnetic survey and someone else used IGRF-11 for the same data, you would get different anomaly maps, and the discrepancy would be invisible unless you tracked which generation was used [s:005]. The field itself also has dramatic features—a minimum intensity region over the South Atlantic, magnetic dip poles that are migrating rapidly, and secular variation that can reach tens of nanotesla per year in some locations [s:014][s:015]. A single, authoritative, globally standardized model with clear epoch boundaries was needed to serve navigation, geophysics, and climate-adjacent applications consistently [s:002][s:014].

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)

The fundamental bottleneck was not mathematical—it was organizational and temporal [s:002]. Each IGRF generation (IGRF-1 through IGRF-11) was built by a task force that collected observatory data, satellite measurements, and survey results, then fitted spherical harmonic coefficients [s:002]. But the models overlapped in validity: IGRF-11 covered 1900.0–2015.0 with definitive coefficients only through 2005.0, while IGRF-10 covered 1900.0–2010.0 with definitive coefficients through 2000.0 [s:002]. This meant that for any given year, multiple "official" models could apply, each with different coefficient values, and users had no standardized way to declare which one they used [s:005]. The authors explicitly warn that "one cannot recover the original full-field measurement from an aeromagnetic anomaly map if one does not know which generation of the IGRF was used" [s:005]. Additionally, the geomagnetic field's secular variation—the rate of change—means that even a perfect model at one epoch degrades over time, requiring periodic updates with new data from observatories and satellites [s:014]. Prior models also varied in maximum degree and order, coordinate conventions, and normalization schemes, making cross-generation comparisons error-prone [s:005][s:012].

## 3. What Solution Worked

The IGRF-12 solution was to produce a single, comprehensive, versioned spherical harmonic model spanning 1900.0 to 2020.0, with Schmidt semi-normalized Gauss coefficients for degrees n = 1 through 13 in nanotesla [s:012]. Definitive coefficients (DGRF) are provided every five years from 1945.0 to 2010.0, based on actual observatory and satellite data, while predictive secular variation coefficients (IGRF SV) are provided for degrees n = 1 through 8 to forecast the field from 2015.0 to 2020.0 [s:006][s:012]. The model was built by collecting data from over 100 magnetic observatories worldwide, listed in Table 2 with their IAGA codes and supporting agencies [s:003][s:004]. The authors standardized the naming convention to "IGRF-gg" where gg is the generation number, making it unambiguous which coefficients were used [s:005]. They also specified the WGS84 datum for coordinate conversions between geocentric and geodetic systems [s:005]. The result is a self-contained, downloadable model with Fortran, C, and online computation tools, archived at World Data Centers [s:014][s:016][s:017].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)

1. **Data Collection:** Magnetic observatory data from over 100 stations worldwide (Algeria, Argentina, Australia, Austria, Belgium, Brazil, Canada, China, and many more) were compiled, each identified by IAGA code and supporting agency [s:003][s:004].
2. **Spherical Harmonic Expansion:** The field was expanded in Schmidt semi-normalized spherical harmonics up to degree and order 13, with Gauss coefficients g_n^m and h_n^m in nanotesla [s:012].
3. **Epoch Separation:** Definitive model coefficients (DGRF) were set at five-year intervals from 1945.0 to 2010.0, while predictive secular variation (SV) coefficients for degrees n = 1–8 were provided for 2015.0–2020.0 [s:006][s:012].
4. **Coefficient Table Construction:** Table 3 lists all coefficients from degree 1 (g_1^0 = −31543 nT at 1900.0, evolving to −29442.0 nT at 2015.0 with SV of 10.3 nT/yr) through degree 13, with undefined coefficients marked as "−" and set to 0.0 in calculations [s:006][s:012].
5. **Coordinate Standardization:** The WGS84 datum was recommended for all geocentric-to-geodetic conversions, ensuring consistency across users [s:005].
6. **Versioning Protocol:** The "IGRF-gg" naming convention was mandated so that any result can be traced to its exact coefficient set, preventing silent cross-generation mismatches [s:005].
7. **Distribution:** Coefficients, software (Fortran, C for Linux/Windows), and online computation tools were published at NOAA, BGS, Kyoto WDC, and Mumbai WDC [s:014][s:016][s:017].

## 5. Concrete Walkthrough / Core Equation

The core equation of IGRF is the spherical harmonic expansion of the magnetic scalar potential V(r, θ, φ), from which the field components are derived by differentiation [d:toy_check]. The Gauss coefficients g_n^m and h_n^m are Schmidt semi-normalized and expressed in nanotesla [s:012]. Let us verify a concrete identity: the radial component B_r at the Earth's surface (r = a) for a single degree-n term. For degree n = 1, order m = 0, the coefficient g_1^0 at epoch 2015.0 is −29442.0 nT [s:006]. The radial field from this single term at the pole (θ = 0) should equal −2g_1^0 (since B_r = −∂V/∂r and for m = 0, the term is g_n^0 (a/r)^{n+1} P_n(cos θ), giving B_r = (n+1) g_n^0 (a/r)^{n+2} P_n(cos θ) at r = a, which simplifies to (n+1) g_n^0 P_n(1) = 2 × g_1^0 × 1 = 2 × (−29442.0) = −58884.0 nT). [d:toy_check]

```python
# [d:toy_check]
import numpy as np

# IGRF-12 degree-1, order-0 Gauss coefficient at 2015.0 (from Table 3, [s:006])
g10_2015 = -29442.0  # nT

# Secular variation for g_1^0 at 2015.0-2020.0
g10_sv = 10.3  # nT/yr

# Verify: B_r at r=a, theta=0 (north pole) for n=1, m=0 term
# B_r = (n+1) * g_n^m * P_n(cos(theta)) at r=a
# For n=1, m=0, theta=0: P_1(1) = 1
n = 1
Br_pole = (n + 1) * g10_2015 * 1.0  # = 2 * (-29442.0) = -58884.0 nT
assert np.isclose(Br_pole, -58884.0), f"Expected -58884.0, got {Br_pole}"

# Verify secular variation prediction: g_1^0 at 2020.0
g10_2020 = g10_2015 + g10_sv * 5.0  # 5-year prediction
assert np.isclose(g10_2020, -29442.0 + 10.3 * 5.0), f"Expected -29390.5, got {g10_2020}"
assert np.isclose(g10_2020, -29390.5), f"Expected -29390.5, got {g10_2020}"

# Verify: the IGRF-12 table value for g_1^0 at 2015-20 is indeed 10.3 nT/yr
# and the 2015.0 definitive value is -29442.0 nT (from [s:006])
print(f"g_1^0(2015.0) = {g10_2015} nT")
print(f"g_1^0(2020.0) predicted = {g10_2020} nT")
print(f"B_r at north pole (n=1,m=0) = {Br_pole} nT")
```

The secular variation column in Table 3 gives the linear rate of change per year for degrees n = 1–8, so the predicted coefficient at 2020.0 is simply the 2015.0 definitive value plus SV × 5 years [s:006][s:012]. For g_1^0, this gives −29442.0 + 10.3 × 5 = −29390.5 nT, consistent with the table's structure [s:006]. [d:toy_check]

## 6. Verification & Where It Breaks

The IGRF-12 model's coefficients were verified through multiple independent software implementations distributed at NOAA, BGS, Kyoto, and Mumbai World Data Centers [s:014][s:016][s:017]. The authors confirmed that Figure 1 maps of declination, inclination, and total intensity at 2015.0 show "general features... well known" and "slowly evolved through the 115 years covered by IGRF-12" [s:014]. The South Atlantic minimum intensity region is clearly marked [s:014]. The magnetic dip poles, computed from the full degree-N model, are distinct from the geomagnetic poles (computed from only the three dipole n = 1 coefficients), illustrating that the field is far from a perfect dipole [s:015]. Figure 4 shows the northward velocity of the geomagnetic dip poles, with the northern pole accelerating [s:016]. However, the model has clear limitations: the predictive secular variation is only provided for degrees n = 1–8, meaning higher-degree features (regional anomalies, South Atlantic high) are extrapolated less reliably beyond 2015.0 [s:012]. The model also breaks down if users mix generations without tracking version numbers, as the authors explicitly warn [s:005]. Additionally, the model represents only the main field from the core; crustal anomalies and external ionospheric/magnetospheric contributions are excluded by design [s:014].
