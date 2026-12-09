---
schema_version: '2.1'
id: PMC-5584675
kind: solved_problem
title: A spatially resolved estimate of High Mountain Asia glacier mass balances from 2000 to 2016
year: 2017
streams:
- earth-climate
solved_by: Human
epistemic_status: replicated
distillation_status: trusted
source_tier: A
license: OA-Verified
source_sha256: 4787a762c864dfc5de390fe19eba181ae6939dbed883bb7a8e71fec4dd8827d4
one_sentence_insight: By building over 50,000 ASTER stereo-pair DEMs and fitting per-pixel linear elevation-change
  trends, the authors produced the first spatially resolved glacier mass balance covering 92% of High
  Mountain Asia.
the_trick: The authors used freely available ASTER optical stereo imagery processed through the Ames Stereo
  Pipeline to generate dense DEM time series, then fitted per-pixel linear trends and integrated over
  100-m elevation bands to compute mass balance. Because the method relies exclusively on optical data,
  it avoids the signal-penetration uncertainty that plagues radar-derived DEMs like SRTM, where penetration
  depth into snow and ice can reach many metres.
counterfactual: Without the dense ASTER DEM time series, GRACE gravity data would remain contaminated
  by terrestrial water storage signals in large endorheic basins, making HMA-scale mass balance essentially
  unresolvable. Relying on ICESat's 2003–2009 window with sparse sampling would leave large biases, especially
  in the five controversial regions where short-term trends are dominated by individual years.
enabling_conditions:
- Over 50,000 freely available ASTER L1A optical stereo images spanning 2000–2016 provide dense temporal
  and spatial coverage of 92% of HMA glacierised area.
- The Ames Stereo Pipeline enables fully automated DEM generation from optical stereo pairs without radar
  penetration bias.
- Fifth-order polynomial bias correction on stable non-glacier terrain removes planimetric and altimetric
  offsets between DEMs.
- A density conversion factor of 850 ± 60 kg m⁻³ bridges volume change to mass change with quantified
  uncertainty.
problem_structure:
  objects: Per-pixel elevation-change time series derived from co-registered DEMs, grouped into 100-m
    elevation bands within spatial units (individual glaciers, 1°×1° tiles, regions, or river basins)
    across ~100,000 km² of glacierised area.
  unknown: Spatially resolved glacier mass balance (in m w.e. yr⁻¹ and Gt yr⁻¹) for each region and basin
    of High Mountain Asia over 2000–2016, resolving heterogeneity that prior regionally averaged estimates
    could not capture.
  constraints: Only optical stereo imagery is available (no radar due to penetration bias); in-situ measurements
    are extremely sparse (only two discontinuous sites for >40,000 km² of western HMA); DEMs must be bias-corrected
    against stable terrain; pixels with >150 m deviation from SRTM or temporal median are excluded as
    outliers.
  objective: Produce a spatially resolved, validated estimate of glacier mass change rate per pixel, per
    elevation band, per region, and region-wide, with quantified random and systematic uncertainties.
  regime: 'Regional-scale geodetic observation regime: ~100,000 km² of glacierised area, 16-year temporal
    baseline, 30-m spatial resolution, with heterogeneous coverage ranging from dense ASTER stacks to
    tiles with fewer than 8 DEMs.'
  invariants: Glacier area within each elevation band is treated as fixed over the study period; the density
    conversion factor (850 ± 60 kg m⁻³) is assumed constant; linear elevation-change trend is assumed
    valid within each pixel's observation window; stable terrain outside glaciers provides a bias-correction
    reference frame.
failed_attempts:
- approach: Extrapolation from sparse local field or geodetic observations
  operator_class: prior_heuristic
  failure_class: missing_observable
  why_it_failed: Only two discontinuous in-situ mass balance measurements existed for the western HMA,
    which alone hosts more than 40,000 km² of glaciers, and geodetic DEM differencing had been done only
    for areas smaller than a few thousand square kilometres, making extrapolation to the full region unreliable.
  span: s:004
- approach: GRACE satellite gravity measurements
  operator_class: prior_heuristic
  failure_class: non_identifiability_or_confounding
  why_it_failed: GRACE gravity data was contaminated by terrestrial water storage signals, especially
    in the large endorheic basins, and by underground water depletion and monsoon intensity changes, making
    it impossible to isolate the glacier mass-change signal.
  span: s:005
- approach: ICESat laser altimetry
  operator_class: prior_heuristic
  failure_class: asymptotic_or_regime_breakdown
  why_it_failed: ICESat operated only from 2003 to 2009 with sparse spatial sampling, and its 5-year trends
    were strongly influenced by individual years (especially 2003 and 2008), leading to potential large
    bias and contradictory published estimates for five major regions.
  span: s:005
operator_interface:
  requires:
  - A time series of >=8 co-registered raster DEMs spanning the target epoch, each with known sensor geometry
    and void-filled seed DEM
  - A stable-terrain mask (non-analyte pixels) sufficient to fit a polynomial bias correction
  - A density conversion factor with stated uncertainty for volume-to-mass translation
  - A spatial partition scheme (e.g., elevation bands within geographic units) enabling area-weighted
    aggregation
  produces:
  - Per-pixel linear elevation-change rate (m/yr) with per-pixel uncertainty
  - Area-weighted specific mass balance (m w.e./yr) per spatial unit, integrated over elevation bands
  - Region-wide aggregate mass change (Gt/yr) with propagated random and systematic error budgets
  conflicts_with:
  - Regions where the analyte is < 150 km² total extent (insufficient pixels for stable-terrain bias correction)
  - Periods with fewer than ~8 DEM acquisitions (systematic error inflates by ~3×)
  - Targets where the density conversion factor is spatially or temporally variable and unmeasured
operator_card:
  operator_class: divide_and_conquer_or_multiscale
  abstract_form: 'A dense raster time series of a changing scalar field is decomposed into per-pixel linear
    trends, aggregated within stratified spatial bins (elevation bands inside geographic units), and recombined
    into a region-wide integral whose uncertainty is partitioned into random and systematic components.

    '
  before_state: 'A large spatial domain with a scalar field (surface elevation) observed at multiple epochs
    via a freely available, automated remote-sensing pipeline, but with no reliable way to extrapolate
    sparse local measurements to the full domain and no large-scale sensor free of confounding signals.

    '
  obstacle: 'The domain is too large for exhaustive local sampling, yet the only large-scale alternatives
    (gravity-based or short-window altimetry) are contaminated by unrelated signals or temporally too
    sparse, producing contradictory regional estimates with no principled way to reconcile them.

    '
  transformation: '(1) Generate a dense, automated time series of co-registered raster DEMs from freely
    available stereo imagery, correcting each against a seed DEM via polynomial fitting on stable terrain.
    (2) Fit a per-pixel linear trend after iterative outlier rejection (|Δ| > threshold from seed or temporal
    median, then 99 % CI trimming). (3) Partition pixels into stratified bins (elevation bands within
    each geographic unit), compute area-weighted mean rate per bin, and sum bins to obtain total volume
    change. (4) Convert volume to mass via a density factor and propagate uncertainties as quadratic sums
    of random and systematic components.

    '
  invariant_exploited: 'The assumption that elevation change is approximately linear over the observation
    window for each pixel, and that stable (non-analyte) terrain is temporally invariant — enabling polynomial
    bias correction and outlier rejection without modelling the physical processes driving the change.

    '
  cost_paid: 'Requires >=8 DEM acquisitions per pixel to keep systematic error below ~0.07 m w.e./yr;
    drops to ~0.19 m w.e./yr with fewer. Assumes a spatially uniform density conversion factor (±60 kg
    m⁻³ uncertainty). Excludes ~8 % of the domain below a minimum-area threshold, substituting regional
    averages. Computationally intensive (50,000+ DEM pairs).

    '
  preconditions:
  - A freely available, automated stereo-correlation pipeline capable of producing co-registered raster
    DEMs at the target resolution
  - A seed DEM with known void-filling to initialise correlation
  - Sufficient stable-terrain pixels per tile to fit a fifth-order polynomial bias correction
  - A linear (or near-linear) elevation-change signal over the observation window
  - A density conversion factor with quantified uncertainty for volume-to-mass translation
  failure_modes:
  - Non-linear elevation change (e.g., surge-type dynamics) violates the per-pixel linear-trend assumption,
    biasing rates
  - Regions with fewer than ~8 DEM acquisitions suffer a ~3× inflation of systematic error
  - Spatially variable or unknown density conversion introduces unquantified mass-balance bias
  - Tiles below the minimum glacier-area threshold (~150 km²) are excluded, leaving an unquantified coverage
    gap
  - Sensor-specific artifacts (e.g., stereo-correlation failure on featureless snow or steep shadow) produce
    voids that degrade trend fitting if not properly filtered
sources:
- id: PMC-5584675
  title: A spatially resolved estimate of High Mountain Asia glacier mass balances from 2000 to 2016
  url: https://doi.org/10.1038/ngeo2999
solves:
- P-a-spatially-resolved-estimate-of-high-mountain-asia-glac
uses:
- automated-stereo-pair-dem-generation
- per-pixel-linear-trend-fitting
- elevation-band-integration
- polynomial-bias-correction-on-stable-terrain
- outlier-filtering-via-confidence-interval
breaks_obstacle:
- sparse-spatial-sampling-of-field-observations
- gravity-signal-contamination-by-terrestrial-water-storage
- short-temporal-window-of-altimetry-mission
- radar-signal-penetration-depth-uncertainty
depends_on: []
combines_with:
- W3157632309
provenance:
  domain_engineer:
    role: eng-07
    exec_on: eng-15
    box: BoxD
    port: '19015'
    tok_s: 59.77
  clarity_editor:
    role: eng-08
    exec_on: eng-01
    box: BoxA
  operator_normalizer:
    role: eng-10
    exec_on: eng-01
    box: BoxA
  intake_triage:
    role: eng-11
    exec_on: eng-17
    box: BoxE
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
---

## 0. One-Sentence Insight & The Trick

- **One-Sentence Insight:** By building over 50,000 ASTER stereo-pair DEMs and fitting linear elevation-change trends per 30-m pixel, the authors produced the first spatially resolved glacier mass balance for 92 % of High Mountain Asia's glacierised area, yielding a region-wide average of −16.3 ± 3.5 Gt yr⁻¹ (−0.18 ± 0.04 m w.e. yr⁻¹) for 2000–2016 — notably less negative than most prior estimates [s:002][s:007].
- **The Trick:** Instead of relying on sparse in-situ measurements or satellite altimetry with poor temporal/spatial coverage, the authors used freely available ASTER optical stereo imagery processed through the Ames Stereo Pipeline to generate dense DEM time series, then fitted per-pixel linear trends and integrated over elevation bands — a fully automated, exclusively optical approach immune to radar signal-penetration bias [s:007][s:026].
- **Counterfactual:** Had the authors continued using GRACE gravity data, terrestrial water storage contamination in large endorheic basins would have made HMA-scale mass balance essentially unresolvable; had they relied on ICESat, the 2003–2009 window and sparse sampling would have left large biases, especially in the five controversial regions [s:005][s:021].

## 1. What Was the Problem?

High Mountain Asia hosts the largest glacier concentration outside the polar regions, covering roughly 100,000 km² across the Tibetan Plateau and surrounding ranges including Himalaya, Karakoram, Pamir, and Tien Shan [s:002][s:003]. These glaciers are critical contributors to streamflow in one of the most populated areas on Earth, making accurate mass-balance estimates essential for water-resource planning and sea-level-rise budgets [s:002]. Prior to this study, only regionally averaged mass balances were available, and the pattern of glacier mass change across HMA was known to be strongly heterogeneous — ranging from strongly negative in Nyainqentanglha to slightly positive in Kunlun [s:002][s:004]. The problem was that existing methods could not resolve this heterogeneity at the scale needed: local measurements were too sparse (only two discontinuous in-situ mass balance measurements existed for the western 40,000+ km² of HMA), and large-scale satellite methods like GRACE and ICESat each had fundamental limitations that prevented reliable region-wide estimates [s:004][s:005].

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)

Two main strategies had been tried, and both hit hard walls. **Strategy one** — compiling local field or geodetic observations and extrapolating — failed because of extreme spatial sparsity. Only two discontinuous in-situ mass balance measurements (Muztagh Ata and Abramov glaciers) covered subsets of 2000–2015 in the western HMA, which alone hosts more than 40,000 km² of glaciers [s:004]. Geodetic DEM differencing had been done only for areas smaller than a few thousand square kilometres, and earlier studies demonstrated these sub-regional measurements were not representative of the larger region [s:004]. **Strategy two** — large-scale satellite measurements — also fell short. GRACE gravity data was contaminated by terrestrial water storage signals, especially in the large endorheic basins, and by underground water depletion and monsoon intensity changes [s:005]. ICESat laser altimetry operated only from 2003 to 2009 and had sparse spatial sampling leading to potential large bias [s:005]. The result was contradictory published estimates for five major regions (Pamir Alay, Pamir, Hindu Kush, Bhutan, and Nyainqentanglha), where different studies reported wildly different mass-change rates — for example, Pamir was reported at −0.48 ± 0.14 m yr⁻¹ by one study, −0.13 ± 0.22 m yr⁻¹ by another, and even +0.16 ± 0.15 m yr⁻¹ by a third [s:017].

## 3. What Solution Worked

The authors bridged the gap between local and satellite strategies by applying a fully automated method to compute DEMs from over 50,000 freely available ASTER optical satellite stereo pairs, covering 92 % of HMA's glacierised area (91,990 km² in the GAMDAM inventory) for the period 2000–2016 [s:006][s:007][s:010]. The DEMs were generated from L1A ASTER images using the Ames Stereo Pipeline with a 7-pixel correlation kernel, using void-filled SRTM as a seed, and corrected for planimetric and altimetric biases by fitting fifth-order polynomials to elevation differences on stable ground [s:007][s:023]. A linear regression was then fitted through the time series of co-registered ASTER DEMs to estimate the rate of elevation change for each 30-m pixel, which was converted to mass balance using a density factor of 850 ± 60 kg m⁻³ [s:007][s:008]. Crucially, because the method relies exclusively on optical data, it avoids the signal-penetration uncertainty that plagues radar-derived DEMs like SRTM, where penetration depth into snow and ice is mostly unknown and can reach many metres [s:007].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)

1. **DEM generation:** Over 50,000 DEMs were computed from L1A ASTER images using the Ames Stereo Pipeline, with SRTM as a seed and fifth-order polynomial bias correction on stable (non-glacier, non-water) terrain [s:007][s:023].
2. **Outlier filtering:** For each 30-m pixel, elevation values with absolute difference >150 m from SRTM or the temporal median were excluded; a first-guess linear trend was fitted, points outside the 99 % confidence interval were removed, and a final linear trend was fitted to ASTER data only [s:024].
3. **Elevation-band integration:** Pixels were grouped into 100-m elevation bands within each spatial unit (individual glacier, 1°×1° tile, region, or river basin), filtered to 3 NMAD from the band median, and summed as mean elevation-change rate × area per band to get total volume change [s:026].
4. **Volume-to-mass conversion:** A density factor of 850 ± 60 kg m⁻³ was applied, with uncertainty propagated as the quadratic sum of random errors (elevation-change rate, glacier area, density conversion) and a systematic error derived from sub-period triangulation residuals [s:008][s:027][s:030].
5. **Validation:** Results were checked against Chhota Shigri glaciological mass balance (2002–2014), six independent geodetic study areas, and 60 individual glaciers >2 km², yielding a mean difference of −0.07 m w.e. yr⁻¹ and residual standard deviation of 0.17 m w.e. yr⁻¹ [s:009].
6. **Regional results:** The method revealed that the "Karakoram anomaly" extends to Kunlun and West Pamir, with Nyainqentanglha showing the most negative balance (−0.62 ± 0.23 m w.e. yr⁻¹) and Kunlun slightly positive (+0.14 ± 0.08 m w.e. yr⁻¹) [s:010][s:035].

## 5. Concrete Walkthrough / Core Equation

The core computation converts per-pixel elevation-change rates into a glacier-wide mass balance by integrating over elevation bands. Consider a toy glacier with three 100-m elevation bands. `[d:toy_check]`

- Band 1 (lowest): area = 10 km², mean elevation change = −1.0 m yr⁻¹ [d:toy_check]
- Band 2 (middle): area = 5 km², mean elevation change = −0.5 m yr⁻¹ [d:toy_check]
- Band 3 (highest): area = 3 km², mean elevation change = +0.2 m yr⁻¹ [d:toy_check]

Total volume change rate = Σ(band area × band rate) = (10 × −1.0) + (5 × −0.5) + (3 × +0.2) = −10 − 2.5 + 0.6 = −11.9 × 10⁶ m³ yr⁻¹. Applying the density factor ρ = 850 kg m⁻³ gives a mass change rate of −11.9 × 10⁶ × 850 = −10.115 × 10⁹ kg yr⁻¹ ≈ −10.115 Gt yr⁻¹. The area-weighted mean specific mass balance is −11.9 / 18 = −0.661 m w.e. yr⁻¹ (since 1 m of water equivalent ≈ 1000 kg m⁻³, and we divide volume change by total area). `[d:toy_check]`

```python
# [d:toy_check]
import numpy as np

# Toy glacier: 3 elevation bands
areas_km2 = np.array([10.0, 5.0, 3.0])          # km² per band
dhdt_myr  = np.array([-1.0, -0.5, 0.2])          # m/yr per band
rho       = 850.0                                  # kg/m³ density factor

# Volume change rate (m³/yr): area [km²] → m² (×1e6) × rate [m/yr]
dVdt = np.sum(areas_km2 * 1e6 * dhdt_myr)         # m³/yr = -11.9e6

# Mass change rate in Gt/yr (1 Gt = 1e9 tonnes = 1e12 kg)
dMdt_Gt = dVdt * rho / 1e12                        # = -11.9e6 * 850 / 1e12 = -0.010115

# Area-weighted mean specific mass balance (m w.e./yr)
total_area_km2 = np.sum(areas_km2)
mean_mb = dVdt / (total_area_km2 * 1e6)            # = -11.9e6 / 18e6 = -0.6611…

# Verify
assert np.isclose(dVdt, -11.9e6, atol=1e2), f"dVdt={dVdt}"
assert np.isclose(dMdt_Gt, -0.010115, atol=1e-6), f"dMdt={dMdt_Gt}"
assert np.isclose(mean_mb, -11.9 / 18.0, atol=1e-10), f"mean_mb={mean_mb}"
```

This mirrors the paper's procedure: sum of (band area × band elevation-change rate) gives total volume change, which is multiplied by the density factor to get mass change, and divided by total glacier area to get specific mass balance [s:026][s:008].

## 6. Verification & Where It Breaks

The method was validated against multiple independent datasets. For 60 individual glaciers larger than 2 km², the mean difference between published values and the ASTER estimates was −0.07 m w.e. yr⁻¹ with a residual standard deviation of 0.17 m w.e. yr⁻¹ [s:009]. Region-wide results agreed well with ICESat laser altimetry for seven out of twelve regions (Tien Shan, Karakoram, Kunlun, Spiti Lahaul, East Nepal, West Nepal, and Inner TP) [s:016]. However, five regions remained controversial — Pamir Alay, Pamir, Hindu Kush, Bhutan, and Nyainqentanglha — where the ASTER results diverged from some ICESat-based estimates, partly because the 5-year ICESat trends are strongly influenced by individual years (especially 2003 and 2008) due to the short sampling interval [s:017][s:021]. The total HMA mass change estimate of −16.3 ± 3.5 Gt yr⁻¹ is in marked disagreement with the commonly used model-based estimate of 46 ± 15 Gt yr⁻¹, with model contributions nearly four times larger for Central Asia [s:019]. The systematic error component — derived from sub-period triangulation residuals — was 0.07 m w.e. yr⁻¹ for estimates using more than 8 DEMs but jumped to 0.19 m w.e. yr⁻¹ for those with fewer, highlighting that regions with sparse ASTER coverage carry higher uncertainty [s:030]. The remaining 8 % of glacierised area (tiles with <150 km² glacier cover) was not processed and its signal was substituted by regional averages, introducing a small but unquantified gap [s:010].
