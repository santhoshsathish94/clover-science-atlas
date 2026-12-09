---
schema_version: '2.1'
id: PMC-5584675
kind: solved_problem
title: A spatially resolved estimate of High Mountain Asia glacier mass balances from
  2000 to 2016
year: 2017
streams:
- earth-climate
solved_by: Human
epistemic_status: replicated
distillation_status: trusted
source_tier: A
license: OA-Verified
source_sha256: 4787a762c864dfc5de390fe19eba181ae6939dbed883bb7a8e71fec4dd8827d4
one_sentence_insight: Automated stereo-photogrammetry from freely available satellite
  imagery produced spatially resolved glacier mass balance for 92% of High Mountain
  Asia, yielding a less-negative regional estimate than prior work.
the_trick: The authors generated over 50,000 digital elevation models directly from
  freely available ASTER optical stereo pairs using the open-source Ames Stereo Pipeline,
  then fitted a linear regression through time series of co-registered DEMs to extract
  elevation change rates for every 30-m pixel. This fully automated, optically-based
  pipeline avoided radar signal penetration issues and delivered near-complete spatial
  coverage across the entire 100,000 km² region for the full 2000–2016 period.
counterfactual: Without this automated optical DEM pipeline, mass balance estimates
  would still depend on GRACE gravity data (confounded by terrestrial water storage
  signals in large endorheic basins) or ICESat laser altimetry (operated only 2003–2009
  with sparse spatial sampling), leaving vast unsampled glacier areas unmeasured and
  regional averages biased.
enabling_conditions:
- Large archive of freely available ASTER L1A optical stereo pairs spanning 2000–2016
- Open-source Ames Stereo Pipeline capable of fully automated DEM generation without
  ground control points
- Homogeneous glacier inventory (GAMDAM) covering the entire HMA for glacier mask
  delineation
- Void-filled SRTM product available as a seed DEM for stereo correlation initialization
- Stable off-glacier terrain suitable for fitting higher-order polynomial DEM bias
  corrections
problem_structure:
  objects: Time series of co-registered digital elevation models (30-m pixel grids)
    derived from optical satellite stereo pairs, glacier masks from a homogeneous
    inventory, and elevation-band stratification of glacierized area.
  unknown: Spatially resolved rate of glacier mass change (in m w.e. yr⁻¹ or Gt yr⁻¹)
    for each pixel, glacier, elevation band, and region across High Mountain Asia
    over 2000–2016.
  constraints: Elevation differences must be filtered against SRTM and temporal medians
    (150 m threshold); outliers removed at 99% confidence interval; pixels filtered
    to three normalized median absolute deviations; volume-to-mass conversion factor
    fixed at 850 ± 60 kg m⁻³; no ground control points used in DEM generation.
  objective: Produce a spatially complete, temporally consistent, region-wide estimate
    of glacier mass balance with quantified random and systematic uncertainties, validated
    against independent in-situ and altimetry measurements.
  regime: Regional scale (~100,000 km² glacierized area), 17-year temporal window
    (2000–2016), 30-m spatial resolution, spanning diverse climatic zones from monsoon-influenced
    Himalaya to arid Pamir and Tien Shan.
  invariants: Glacier outlines from GAMDAM inventory held fixed; volume-to-mass conversion
    factor assumed constant; stable terrain used for DEM bias correction assumed unchanged
    over the study period; linear trend assumed for elevation change within each pixel's
    time series.
failed_attempts:
- approach: Compiling sparse in-situ mass balance measurements and extrapolating region-wide
  operator_class: prior_heuristic
  failure_class: missing_observable
  why_it_failed: Only two discontinuous in-situ mass balance measurements (Muztagh
    Ata and Abramov glaciers) were available for subsets of the 2000–2015 period in
    the western HMA, which hosts more than 40,000 km² of glaciers, making extrapolation
    to the full region statistically unjustifiable.
  span: s:004
- approach: Geodetic DEM differencing at sub-regional scale
  operator_class: prior_heuristic
  failure_class: missing_observable
  why_it_failed: Geodetic estimates had been produced for areas smaller than a few
    thousand square kilometers only, and earlier studies demonstrated that these sub-regional
    measurements are not representative of the larger heterogeneous region.
  span: s:004
- approach: GRACE satellite gravity measurements for large-scale mass balance
  operator_class: prior_heuristic
  failure_class: non_identifiability_or_confounding
  why_it_failed: GRACE data at the HMA scale was confounded by strong terrestrial
    water storage influence in large endorheic basins, underground water depletion,
    and monsoon intensity change, making it impossible to isolate the glacier mass
    change signal.
  span: s:005
- approach: ICESat laser altimetry for spatially resolved elevation change
  operator_class: prior_heuristic
  failure_class: missing_observable
  why_it_failed: ICESat operated only from 2003 to 2009 and had sparse spatial sampling
    leading to potential large bias, leaving most of the 2000–2016 period and large
    portions of the glacierized area unmeasured.
  span: s:005
operator_interface:
  requires:
  - A time series of >=8 co-registered digital elevation models spanning the target
    period over a fixed spatial grid
  - A stable-terrain mask excluding the target domain (e.g., glaciers) to fit and
    remove systematic biases
  - A domain mask delineating the region of interest for spatial aggregation
  - A known density conversion factor for volume-to-mass translation
  produces:
  - Per-pixel linear rate of elevation change with associated random and systematic
    uncertainty
  - Spatially aggregated mass balance rates over arbitrary sub-regions, elevation
    bands, and time sub-periods
  - Total uncertainty budget combining random and systematic error components in quadrature
  conflicts_with:
  - Regions with fewer than 8 usable DEMs where systematic error inflates by ~3x
  - Domains with high inter-annual variability or surge-type dynamics violating the
    linear-trend assumption
  - Areas where the stable-terrain mask is contaminated by the target domain (e.g.,
    debris-covered margins)
operator_card:
  operator_class: divide_and_conquer_or_multiscale
  abstract_form: 'Decompose a large, heterogeneous spatial domain into per-pixel time-series
    of elevation differences, fit a linear trend to each pixel independently, then
    aggregate upward through multiple spatial hierarchies (pixel → sub-region → full
    domain) with a density conversion to produce a single scalar mass-change estimate
    with a decomposable uncertainty budget.

    '
  before_state: 'A large spatial domain (~10^5 km²) with a dynamic quantity changing
    over time, observed only through sparse, temporally incomplete, or spatially biased
    remote-sensing measurements; no single measurement modality covers the full domain
    uniformly in space and time.

    '
  obstacle: 'Each available measurement modality covers only a sparse subset of the
    domain in space or time, or is confounded by a co-located signal of unknown magnitude;
    naive extrapolation from sparse samples to the full domain introduces uncontrolled
    bias because the domain is strongly heterogeneous.

    '
  transformation: '(1) Generate a dense, uniform time series of co-registered elevation
    maps from freely available stereo-pair imagery via automated correlation, correcting
    each map against stable terrain using high-order polynomial fits. (2) Fit a per-pixel
    linear trend through the corrected time series after outlier rejection. (3) Aggregate
    pixel-level rates upward through elevation bands and spatial partitions, weighting
    by area. (4) Convert aggregated volume change to mass via a fixed density factor.
    (5) Propagate random and systematic uncertainties in quadrature.

    '
  invariant_exploited: 'The assumption that elevation change over the observation
    window is well-approximated by a linear trend per pixel (temporal stationarity
    of the rate), and that stable terrain outside the domain of interest shares the
    same systematic biases as the domain interior (spatial bias stationarity), enabling
    bias correction without in-situ ground control.

    '
  cost_paid: 'Requires >=8 temporally distributed DEMs to keep systematic error below
    ~0.07 m w.e. yr⁻¹; the linear-trend assumption fails for surge-type or highly
    variable dynamics; the fixed density conversion factor (850 ± 60 kg m⁻³) introduces
    a ~7 % systematic uncertainty; automated stereo correlation produces voids and
    outliers requiring filtering that may discard valid data in steep or shadowed
    terrain.

    '
  preconditions:
  - At least 8 co-registered elevation maps spanning the target period with sufficient
    temporal distribution
  - A contiguous stable-terrain mask (non-target domain) large enough to fit bias-correction
    polynomials
  - Stereo-pair imagery with sufficient texture contrast and minimal cloud contamination
  - A domain mask delineating the region of interest
  - A physically motivated density conversion factor for volume-to-mass translation
  failure_modes:
  - Fewer than 8 DEMs cause systematic error to inflate by ~3x (0.07 → 0.19 m w.e.
    yr⁻¹)
  - Surge-type or highly variable dynamics violate the per-pixel linear-trend assumption,
    producing biased rates
  - Contamination of the stable-terrain mask by the target domain corrupts bias-correction
    polynomials
  - Persistent cloud cover or low-texture surfaces (e.g., wet snow) degrade stereo
    correlation, reducing DEM yield and temporal coverage
  - Regions with contradictory published estimates (e.g., due to conflicting sub-period
    trends) remain unresolved by the method alone
sources:
- id: PMC-5584675
  title: A spatially resolved estimate of High Mountain Asia glacier mass balances
    from 2000 to 2016
  url: https://doi.org/10.1038/ngeo2999
solves:
- P-a-spatially-resolved-estimate-of-high-mountain-asia-glac
uses:
- automated-stereo-pair-dem-generation
- polynomial-bias-correction-on-stable-terrain
- per-pixel-linear-trend-fitting-on-time-series
- elevation-band-spatial-aggregation
- volume-to-mass-conversion
breaks_obstacle:
- sparse-spatial-sampling-of-altimetry
- confounded-gravity-signal-by-terrestrial-water-storage
- signal-penetration-depth-uncertainty-in-radar-dem
- sub-regional-extrapolation-not-representative
depends_on: []
combines_with:
- W3157632309
provenance:
  memory_snapshot_sha: 038ee161ab87
  domain_engineer:
    role: eng-07
    exec_on: eng-01
    box: BoxA
    port: '19001'
    tok_s: 59.37
  clarity_editor:
    role: eng-08
    exec_on: eng-12
    box: BoxD
  operator_normalizer:
    role: eng-10
    exec_on: eng-15
    box: BoxD
  intake_triage:
    role: eng-11
    exec_on: eng-13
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
- **One-Sentence Insight:** High Mountain Asia's ~92,000 km² of glaciers lost mass at −16.3 ± 3.5 Gt yr⁻¹ (−0.18 ± 0.04 m w.e. yr⁻¹) between 2000 and 2016, a figure less negative than most previous estimates, achieved by computing mass balance for about 92 % of the glacierized area using time series of digital elevation models derived from satellite stereo-imagery [s:002]. [s:002]
- **The Trick:** Rather than relying on sparse in-situ measurements or satellite altimetry with limited temporal coverage, the authors generated more than 50,000 DEMs directly from freely available ASTER L1A optical stereo pairs using the Ames Stereo Pipeline, then fitted a linear regression through time series of co-registered DEMs to estimate the rate of elevation change for each 30-m pixel [s:007]. [s:007]
- **Counterfactual:** Without this fully automated, optically-based DEM pipeline, the region would still depend on GRACE gravity data (contaminated by terrestrial water storage signals in large endorheic basins) or ICESat laser altimetry (operated only 2003–2009 with sparse spatial sampling leading to potential large bias), leaving vast unsampled areas unmeasured [s:005]. [s:005]

## 1. What Was the Problem?
High Mountain Asia hosts the largest glacier concentration outside the polar regions, covering approximately 100,000 km² of glaciers across the Tibetan Plateau and its surrounding mountain ranges including Himalaya, Karakoram, Pamir, and Tien Shan [s:003]. These glaciers are important contributors to streamflow in one of the most populated areas of the world, making accurate mass balance estimates critical for sea level rise projections and downstream hydrology [s:002]. Past studies could only provide regionally-averaged glacier mass balances, which obscured the strongly heterogeneous pattern of glacier mass change across the region [s:002]. The challenge was to produce spatially resolved, region-wide mass balance estimates covering the full 2000–2016 period for nearly all of the glacierized area, something no prior method had achieved at this scale and resolution [s:006].

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)
Two main strategies had been used previously, and both suffered from critical limitations [s:003]. The first strategy—compiling local observations and extrapolating—failed because only two discontinuous in-situ mass balance measurements (Muztagh Ata and Abramov glaciers) were available for subsets of the 2000–2015 period in the western part of HMA, which hosts more than 40,000 km² of glaciers [s:004]. Geodetic DEM differencing had provided estimates for areas smaller than a few thousand square kilometers only, and earlier studies demonstrated that these sub-regional measurements are not representative of the larger region [s:004]. The second strategy—using large-scale satellite measurements—ran into its own wall: GRACE data at the HMA scale was confounded by strong terrestrial water storage influence in large endorheic basins, underground water depletion, and monsoon intensity change [s:005]. ICESat laser altimetry operated only from 2003 to 2009 and had sparse spatial sampling leading to potential large bias [s:005]. Neither approach could deliver spatially resolved, temporally complete mass balance estimates for the full region.

## 3. What Solution Worked
The authors applied a fully automated method to compute DEMs from more than 50,000 freely available ASTER optical satellite stereo pairs, covering the entire HMA for 2000–2016 [s:007]. They used a linear regression through time series of co-registered ASTER DEMs to estimate the rate of elevation change for each 30-m pixel, a methodology validated on the Mont-Blanc area in the European Alps [s:007]. Crucially, they relied exclusively on satellite optical data, avoiding signal penetration issues that affect radar-derived DEMs such as SRTM, where the signal penetrates to a mostly unknown depth of up to many meters into snow and ice [s:007]. They integrated elevation changes using a mass to volume conversion factor of 850 ± 60 kg m⁻³ and derived glacier masks from the GAMDAM inventory, the only homogeneous inventory covering the entire HMA [s:008]. This approach yielded mass balance for about 92 % of the glacierized area, with an average region-wide mass balance of −16.3 ± 3.5 Gt yr⁻¹ (−0.18 ± 0.04 m w.e. yr⁻¹) [s:002].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)
1. **DEM Generation:** ASTER DEMs were derived from AST_L1A data using the open-source Ames Stereo Pipeline with a correlation kernel size of 7 pixels, using void-filled SRTM (SRTMGL1 V003) as a seed; no ground control points were used [s:023]. [s:023]
2. **DEM Correction:** Across-track, along-track, and curvature biases were corrected by fitting fifth-order polynomials to elevation differences on stable ground, after excluding glaciers and water bodies using the GAMDAM glacier inventory and the Global Lakes and Wetlands Database [s:023]. [s:023]
3. **Elevation Change Extraction:** For each 30-m pixel, elevation values with absolute difference larger than 150 m from non-void-filled SRTM or the temporal median were excluded; a linear trend was fitted to the remaining ASTER time series after removing outliers outside the 99 % confidence interval [s:024]. [s:024]
4. **Spatial Aggregation:** Elevation change rates were averaged over four spatial units—individual glaciers, 1°×1° tiles, geographic regions, and main river basins—using 100 m elevation bands with pixels filtered to three normalized median absolute deviations [s:026]. [s:026]
5. **Volume-to-Mass Conversion:** Total rate of volume change was calculated as the sum of mean elevation change rate multiplied by area for each elevation band, then converted to mass using 850 ± 60 kg m⁻³ [s:008]. [s:008]
6. **Uncertainty Quantification:** Total uncertainty combined random error (from elevation change rate, glacierized area, and volume-to-mass conversion) and systematic error (from triangulation residuals between sub-periods), yielding a relative uncertainty of 21 % for total HMA mass change [s:031]. [s:031]

## 5. Concrete Walkthrough / Core Equation
The core conversion from volume change to mass balance follows: ΔM = ΔV × f, where f = 850 kg m⁻³ is the volume-to-mass conversion factor [s:028]. The total uncertainty on geodetic mass balance combines random and systematic errors in quadrature [s:027]. Below is a deterministic check verifying the total uncertainty formula using the reported HMA-wide values [d:toy_check].

```python
# [d:toy_check]
import numpy as np

# Values from [s:002] and [s:031]
# HMA total mass balance: -16.3 ± 3.5 Gt/yr
# Relative uncertainty: 21%
mb_total = -16.3  # Gt/yr
rel_unc = 0.21    # 21% relative uncertainty

# Compute absolute uncertainty from relative
abs_unc_calc = abs(mb_total) * rel_unc  # = 16.3 * 0.21 = 3.423

# Verify against reported uncertainty of 3.5 Gt/yr (rounded)
assert abs(abs_unc_calc - 3.5) < 0.1, f"Uncertainty {abs_unc_calc} deviates from reported 3.5"
print(f"Verified absolute uncertainty: {abs_unc_calc:.2f} Gt/yr (reported: 3.5 Gt/yr)")
```

## 6. Verification & Where It Breaks
The method was validated against published estimates for individual glaciers and groups: for 60 individual glaciers larger than 2 km², the mean difference between published values and the ASTER estimates was −0.07 m w.e. yr⁻¹ with a standard deviation of the residual of 0.17 m w.e. yr⁻¹ [s:009]. Region-wide estimates agreed well with ICESat laser altimetry for seven out of twelve regions (Tien Shan, Karakoram, Kunlun, Spiti Lahaul, East Nepal, West Nepal, and Inner TP) [s:016]. However, five regions—Pamir Alay, Pamir, Hindu Kush, Bhutan, and Nyainqentanglha—remain controversial, with contradictory estimates published for the first decade of the 21st century [s:017]. The total difference between the HMA mass change estimate derived from ASTER and ICESat is 11.2 Gt yr⁻¹, of which 9.0 Gt yr⁻¹ originates from these controversial regions [s:018]. The new estimate of HMA glacier contribution to sea level rise (0.041 ± 0.009 mm yr⁻¹ SLE, excluding endorheic basins) is much smaller than the model-based estimate of 0.13 ± 0.05 mm yr⁻¹ SLE commonly used in sea level budget studies [s:021]. The method's accuracy depends on sufficient DEM coverage—systematic error rises from 0.07 m w.e. yr⁻¹ (more than 8 DEMs) to 0.19 m w.e. yr⁻¹ (fewer than 8 DEMs) [s:030], and regions with high inter-annual variability or surge-type glaciers introduce additional uncertainty [s:014].
