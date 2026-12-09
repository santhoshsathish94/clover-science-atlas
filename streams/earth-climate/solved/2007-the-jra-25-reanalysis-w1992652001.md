---
schema_version: '2.1'
id: W1992652001
kind: solved_problem
title: The JRA-25 Reanalysis
year: 2007
streams:
- earth-climate
solved_by: Human
epistemic_status: replicated
distillation_status: trusted
source_tier: A
license: OA-Verified
source_sha256: c1b9934a04a6717a8e292e6cfe4093c56958a7006ccac1d232f23621a32de9c8
one_sentence_insight: JRA-25 achieved a consistent 26-year global reanalysis by conservatively
  selecting satellite channels, applying cycle-updated bias correction, and extending
  assimilation windows for stratospheric data.
the_trick: Rather than assimilating all available satellite channels, JRA-25 selectively
  used only tropospheric TOVS channels requiring simple quality control, applied a
  1D-Var bias correction that automatically refreshed mean departures each assimilation
  cycle to remove instrument drift, and extended the assimilation window to 12 hours
  for stratospheric channels to prevent unstable analyses in data-sparse regions.
counterfactual: Without these conservative choices—particularly the careful SSM/I
  precipitable water adjustment and selective TOVS channel use—satellite data gaps
  and inter-satellite shifts would have introduced severe discontinuities in stratospheric
  and tropical temperatures, degrading the reanalysis's climate utility.
enabling_conditions:
- A single fixed 3D-Var data assimilation system with T106L40 spectral model running
  unaltered for 26 years
- JMA's independent development of TOVS brightness temperature assimilation and quality
  control capability
- Availability of enhanced conventional observations including Chinese snow depth,
  GAME, and Indonesian upper-air data
- Cycle-updated 1D-Var bias correction framework capable of automatically tracking
  instrument drift
problem_structure:
  objects: A fixed numerical weather prediction model (T106L40 GSM), a 3D-Var data
    assimilation system, heterogeneous satellite radiance observations (TOVS/HIRS/SSU/SSM/I),
    radiosonde profiles with solar-elevation-dependent biases, and conventional surface/upper-air
    observations spanning 1979–2004.
  unknown: A temporally consistent, high-quality analysis of atmospheric state variables
    (temperature, wind, humidity, precipitation) across the full 26-year period at
    6-hourly intervals.
  constraints: The assimilation system, model, and supercomputer must remain fixed
    and unaltered throughout the entire period; satellite observation systems changed
    over time introducing discontinuities; stratospheric observations are extremely
    sparse with 12-hour satellite revisit times; radiosonde temperature biases vary
    by country, region, and solar elevation.
  objective: Minimize analysis error while maintaining temporal homogeneity across
    decades, ensuring that changes in the observing system do not introduce spurious
    jumps in the reanalysis fields.
  regime: Multi-decadal reanalysis regime with evolving satellite observing systems,
    data-sparse upper stratosphere, and heterogeneous conventional observation networks
    concentrated in the Northern Hemisphere.
  invariants: The background error covariance uses multivariate coupling based on
    linear geostrophic balance between mass and wind error fields; the 3D-Var cost
    function structure and T106L40 model physics remain fixed throughout the 26-year
    period.
failed_attempts:
- approach: Direct assimilation of all available TOVS satellite channels without selective
    filtering
  operator_class: prior_heuristic
  failure_class: discontinuity_or_nondifferentiability
  why_it_failed: JMA had no previous experience assimilating TOVS brightness temperatures,
    and unfiltered assimilation of satellite data gaps and inter-satellite shifts
    introduced spurious discontinuities in stratospheric and upper tropospheric temperatures
    whenever changes in the observation system took place.
  span: s:008
- approach: Standard 6-hourly assimilation window applied uniformly to all satellite
    channels including stratospheric sensors
  operator_class: prior_heuristic
  failure_class: missing_observable
  why_it_failed: In the upper stratosphere very few observations existed other than
    TOVS, and since a NOAA satellite takes about 12 hours to cover the whole globe,
    unobserved regions were extensive during a 6-hourly assimilation window, leading
    to unstable analyses in data-sparse regions.
  span: s:009
- approach: Uncorrected radiosonde temperature assimilation without accounting for
    solar radiative heating biases
  operator_class: prior_heuristic
  failure_class: non_identifiability_or_confounding
  why_it_failed: Radiosonde temperature biases driven by solar radiative heating combined
    with emitted longwave radiation from the sensor varied by country, region, and
    solar elevation, making uncorrected assimilation unreliable and confounding true
    atmospheric signals with instrument artifacts.
  span: s:011
operator_interface:
  requires:
  - A fixed variational analysis operator (cost function with background + observation
    terms) held constant over the entire assimilation period
  - Multiple heterogeneous observation streams with known or estimable systematic
    biases per instrument/epoch
  - A background (first-guess) forecast state available at each assimilation cycle
    to compute departures
  - Sufficient observation density within each assimilation window to estimate mean
    departure as a bias proxy
  produces:
  - A temporally consistent multi-decade analysis record free of instrument-switch
    discontinuities (to the extent bias correction converges)
  - Bias-corrected observation departures with zero cycle-mean by construction
  - Conservative subset of assimilated channels that avoids propagating inter-instrument
    shifts into the analysis
  conflicts_with:
  - When observation-system changes are so abrupt that cycle-updated bias correction
    cannot converge within one assimilation cycle
  - When the background forecast equilibrium state is itself biased, causing the mean-departure
    bias estimate to absorb model error rather than instrument error
  - When extending the assimilation window to cover sparse regions introduces excessive
    temporal smoothing that degrades time-resolved signals
operator_card:
  operator_class: variational_or_energy_minimization
  abstract_form: 'A fixed variational (cost-function-minimizing) analysis operator
    is held invariant over a long time series while heterogeneous observation streams
    are selectively filtered, cycle-updated bias-corrected via mean-departure estimation,
    and temporally window-extended for sparse-coverage regions, yielding a temporally
    consistent reanalysis record.

    '
  before_state: 'A heterogeneous stream of observations from multiple instruments
    spanning decades, each with unknown or drifting systematic biases, sparse coverage
    in certain regions/layers, and abrupt discontinuities at instrument transitions,
    fed into a fixed variational analysis system whose background state may itself
    be biased.

    '
  obstacle: 'Instrument heterogeneity and drift over decades introduce spurious discontinuities
    in the analysis; sparse observational coverage in certain regions/layers means
    a short assimilation window leaves large unobserved areas, and uncorrected systematic
    biases (e.g., sensor radiative heating) corrupt the cost-function minimum, propagating
    errors into the analysis.

    '
  transformation: '(1) Select a conservative subset of observation channels (those
    requiring only simple QC) to minimize propagation of inter-instrument shifts.
    (2) At each assimilation cycle, compute the mean departure (observation minus
    background) over the selected channels and subtract it as a bias correction, updating
    every cycle (cycle-updated 1D-Var). (3) For sparse-coverage regions, extend the
    assimilation temporal window (e.g., doubling from 6h to 12h) and double the spatial
    thinning to reduce the large spatial impact of isolated observations. (4) Apply
    stratified bias correction (by sub-region and covariate class) to conventional
    observations with known physical bias drivers. (5) Carefully adjust retrieved
    geophysical quantities to better fit the first guess, preventing spin-up degradation
    at instrument introduction.

    '
  invariant_exploited: 'The variational cost function''s background–observation balance
    is preserved under cycle-updated bias correction: by construction the mean corrected
    departure is zero, so the bias estimate does not shift the analysis mean but only
    removes the systematic offset. The fixed analysis operator (same cost function,
    same model, same resolution) guarantees temporal consistency of the variational
    mapping, so any change in the analysis is attributable solely to changes in observations,
    not to changes in the assimilation machinery.

    '
  cost_paid: 'Conservative channel selection discards potentially useful information
    from excluded channels, reducing analysis information content. Cycle-updated bias
    correction assumes the mean departure is dominated by instrument bias rather than
    model error, conflating the two when the background is systematically biased.
    Extended assimilation windows smooth temporal variability, degrading time-resolved
    signals in sparse regions. Stratified bias correction requires external metadata
    (country, solar elevation class) and empirical calibration, adding complexity
    and potential overfitting.

    '
  preconditions:
  - A single fixed variational analysis system (model, resolution, cost function)
    must be held constant over the entire multi-decade period
  - Observation biases must be estimable as a systematic mean departure from the background,
    separable from random noise
  - Sufficient observation density within each (possibly extended) assimilation window
    to compute a stable mean departure
  - Conventional observations with physical bias drivers must be stratifiable by known
    covariates (e.g., sub-region, solar elevation)
  failure_modes:
  - When instrument changes are so abrupt that the cycle-updated bias correction cannot
    converge within one cycle, residual discontinuities persist in the analysis
  - When the background forecast itself carries a systematic bias, the mean-departure
    estimate absorbs model error, corrupting both the bias correction and the analysis
  - When extended temporal windows are applied to regions with genuinely high temporal
    variability, the smoothing destroys real signals
  - When the conservative channel selection is too aggressive, the analysis loses
    sensitivity to important atmospheric variables, degrading quality in data-sparse
    regions
sources:
- id: W1992652001
  title: The JRA-25 Reanalysis
  url: https://doi.org/10.2151/jmsj.85.369
solves:
- P-the-jra-25-reanalysis
uses:
- variational-cost-function-minimization
- cycle-updated-mean-departure-bias-correction
- conservative-channel-subset-selection
- temporal-window-extension-for-sparse-coverage
breaks_obstacle:
- multi-decade-instrument-heterogeneity-discontinuities
- sparse-coverage-upper-region-assimilation-gap
- systematic-sensor-bias-corrupted-observations
depends_on: []
combines_with: []
provenance:
  memory_snapshot_sha: ef665ed52e24
  domain_engineer:
    role: eng-07
    exec_on: eng-07
    box: BoxB
    port: '19007'
    tok_s: 62.61
  clarity_editor:
    role: eng-08
    exec_on: eng-04
    box: BoxB
  operator_normalizer:
    role: eng-10
    exec_on: eng-00
    box: BoxA
  intake_triage:
    role: eng-11
    exec_on: eng-19
    box: BoxE
  faithfulness_auditor:
    role: eng-18
    exec_on: eng-05
    box: BoxB
    score: 5
  blind_critic:
    role: eng-16
    exec_on: eng-16
    box: BoxE
    score: 5
experimental_model: physical_or_computational_experiment
---

## 0. One-Sentence Insight & The Trick
- **One-Sentence Insight:** JRA-25 produced a consistent 26-year global atmospheric reanalysis (1979–2004) by combining a fixed 3D-Var assimilation system with carefully bias-corrected satellite data, conservative channel selection, and enhanced conventional observations—especially over Eastern Asia and the tropics [s:003].
- **The Trick:** Rather than assimilating all available satellite channels, JRA-25 selectively used only tropospheric TOVS channels requiring simple QC, applied cycle-updated 1D-Var bias correction to remove instrument drift, and extended the assimilation time window to 12 hours for stratospheric channels to prevent unstable analyses in data-sparse regions [s:008] [s:009].
- **Counterfactual:** Without these conservative choices—particularly the careful SSM/I precipitable water adjustment and selective TOVS channel use—satellite data gaps and inter-satellite shifts would have introduced severe discontinuities in stratospheric and tropical temperatures, degrading the reanalysis's climate utility [s:020].

## 1. What Was the Problem?
Producing a consistent, high-quality historical analysis dataset spanning several decades requires using a single fixed data assimilation system, numerical model, and supercomputer throughout, unaltered during execution [s:002]. Prior reanalyses (NCEP/NCAR R1 at T62, ECMWF ERA-15 at T106) had already demonstrated the concept, but significant problems remained in the assimilation of satellite data, particularly causing spurious discontinuities when observation systems changed [s:002] [s:003]. JRA-25 specifically aimed to produce higher quality analyses in Eastern Asia and the tropics by assimilating data unused in other reanalyses, including Chinese daily snow depth data and enhanced GEWEX Asia Monsoon Experiment observations [s:003] [s:004]. The dataset needed to serve as a basis for JMA's operational climate monitoring and for validation of seasonal forecast models [s:003].

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)
The core bottleneck was satellite data heterogeneity over decades. TOVS observations spanned January 1979 to October 1998, but JMA had no previous experience assimilating TOVS brightness temperatures, requiring an independently developed assimilation and QC system [s:008]. Temperatures in the stratosphere and upper troposphere suffered from discontinuities whenever changes in the observation system took place, caused by discrepancy between the forecast equilibrium state and the observations [s:010]. In the upper stratosphere, very few observations existed other than TOVS, and since a NOAA satellite takes about 12 hours to cover the whole globe, unobserved regions were extensive during a 6-hourly assimilation window [s:009]. Radiosonde temperature biases—driven by solar radiative heating combined with emitted longwave radiation from the sensor—varied by country, region, and solar elevation, making uncorrected assimilation unreliable [s:011].

## 3. What Solution Worked
JRA-25 employed a 3D-Var analysis with 6-hourly cycles using the JMA Global Spectral Model at T106 resolution with 40 vertical layers (top at 0.4 hPa) [s:012] [s:014]. The solution combined several key elements: (1) a conservative TOVS assimilation strategy selecting only tropospheric channels with simple QC [s:008]; (2) 1D-Var bias correction where the mean departure of observation from the optimal solution was treated as bias and automatically updated each cycle [s:009]; (3) extended 12-hour assimilation windows for stratospheric channels with doubled thinning outside the original 6-hour window [s:009]; (4) radiosonde temperature bias correction by country/region and solar elevation class following Andrae et al. (2004) [s:011]; and (5) careful SSM/I precipitable water adjustment to prevent model spin-up degradation [s:020].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)
1. **Fixed system, fixed model:** A single 3D-Var DA system with T106L40 GSM ran unaltered for 26 years, ensuring temporal consistency [s:012] [s:014].
2. **Conservative satellite channel selection:** Only TOVS tropospheric channels requiring simple QC were assimilated, preventing ill effects of satellite data gaps and shifts in the middle and low latitude troposphere [s:008] [s:020].
3. **Cycle-updated bias correction:** 1D-Var produced optimal profile estimates; mean departures became bias corrections refreshed every assimilation cycle, removing instrument drift automatically [s:009].
4. **Stratospheric time-window extension:** HIRS channel-2 and SSU channels used 12-hour windows with doubled thinning, reducing the large spatial impact of sparse data in the upper stratosphere [s:009].
5. **Radiosonde solar-elevation bias correction:** Temperature biases were computed per country/region across four solar elevation classes, with three correction types selected by month [s:011].
6. **SSM/I precipitable water careful adjustment:** Retrieved SSM/I PW values were adjusted to better fit the first guess, preventing precipitation degradation from model spin-up and minimizing discontinuities at SSM/I introduction [s:020].
7. **Enhanced conventional data:** Chinese snow depth, GAME, and Indonesian upper-air data supplemented existing archives, improving regional analyses in Eastern Asia and the tropics [s:004] [s:005].

## 5. Concrete Walkthrough / Core Equation
The 3D-Var incremental approach solves for an analysis increment **x** that minimizes a cost function combining a background term and observation term. A key identity is that the background term uses multivariate coupling based on linear geostrophic balance between mass and wind error fields [s:013]. Consider a simplified 1D-Var bias correction: if the mean departure (observation minus background) over a cycle is δ, then the bias-corrected observation is y_corrected = y_obs − δ, and the corrected departure becomes zero by construction [d:toy_check].

```python
# [d:toy_check]
import numpy as np

# Simulate 5 observations with a known bias of +2.0 K
true_bias = 2.0
y_obs = np.array([10.0, 12.0, 11.5, 13.0, 12.5])  # observed values
x_bg = np.array([8.0, 10.0, 9.5, 11.0, 10.5])      # background (first guess)

# Step 1: compute departures
departures = y_obs - x_bg  # all should be ~2.0

# Step 2: mean departure = bias estimate
bias_estimate = np.mean(departures)

# Step 3: bias-corrected observations
y_corrected = y_obs - bias_estimate

# Step 4: corrected departures should have zero mean
corrected_departures = y_corrected - x_bg

# Verify: mean corrected departure is zero (bias removed)
assert np.allclose(np.mean(corrected_departures), 0.0), "Bias correction failed"
# Verify: bias estimate equals true bias
assert np.allclose(bias_estimate, true_bias), "Bias estimate mismatch"
```
[d:toy_check]

## 6. Verification & Where It Breaks
JRA-25 was validated through 8-day forecasts every 5 days from 12UTC to check reanalysis field quality [s:012]. Comparisons with GPCP and CMAP precipitation showed that JRA-25 rainfall over the South Asian Monsoon region (CN1: 70°E–100°E, 10°N–25°N) was larger than ERA-40, NCEP/NCAR R1, GPCP, and CMAP, but slightly less than NCEP-R2, with interannual variation generally well reproduced [s:022]. The introduction of SSM/I significantly improved tropical ocean precipitation, and geographical distributions of daily heavy rains were similar to GPCP over the tropical western Pacific [s:020]. However, despite all conservative measures, temperatures in the stratosphere and upper troposphere still suffered from discontinuities when changes or gaps in satellite data coverage occurred, due to discrepancy between the forecast equilibrium state and observations [s:010] [s:020]. The 3D-Var system itself was replaced by 4D-Var in JMA operations in February 2005, marking the limit of this approach's temporal consistency [s:012].
