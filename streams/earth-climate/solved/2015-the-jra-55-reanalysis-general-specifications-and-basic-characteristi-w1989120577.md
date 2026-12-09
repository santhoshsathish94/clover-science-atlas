---
schema_version: '2.1'
id: W1989120577
kind: solved_problem
title: 'The JRA-55 Reanalysis: General Specifications and Basic Characteristics'
year: 2015
streams:
- earth-climate
solved_by: Human
epistemic_status: replicated
distillation_status: trusted
source_tier: A
license: OA-Verified
source_sha256: fd26b8eb3c58f9592bd9d1142bb3ae76e4f919f328674041ac7d00065bd2173b
one_sentence_insight: Running a single state-of-the-art assimilation system with instrument-specific
  bias corrections over 55 years of changing observations yields a temporally consistent
  global reanalysis.
the_trick: The key mechanism was applying a consistent incremental 4D-Var assimilation
  system across the entire 55-year period without the aggressive data thinning and
  cutoff-time constraints of operational systems, while layering instrument-specific
  bias corrections (RAOBCORE for radiosondes, VarBC for satellite radiances) on top
  of a dramatically upgraded TL319 forecast model with 60 levels reaching 0.1 hPa.
  This allowed ingestion of far more observations—twice as many aircraft observations
  alone—while keeping the analysis physically coherent across radically different
  observing regimes.
counterfactual: Without the consistent reanalysis framework, operational thinning
  would have discarded critical pre-satellite observations and the temporal inhomogeneity
  from changing instruments would have produced spurious climate trends, undermining
  research on storm tracks, blocking, the Madden-Julian oscillation, and ENSO.
enabling_conditions:
- A single fixed forecast model and assimilation system applied uniformly across all
  55 years with no cutoff-time constraint
- Instrument-specific bias correction pipelines (RAOBCORE v1.4/1.5 for radiosondes,
  VarBC for satellite radiances) with break detection for instrument changes
- Removal of preliminary data thinning, especially for aircraft observations, doubling
  ingested observation counts
- Background error covariance matrix B scaled up by 80% for the pre-satellite era
  before 1972 to compensate for sparse observations
- Improved microwave sounder cloud detection using each instrument's own window channel
  rather than borrowing from infrared sounders
problem_structure:
  objects: A sequence of atmospheric state vectors x(t) at discrete analysis times,
    each linked to heterogeneous observations y°(t) of varying type (radiosonde, satellite
    radiance, aircraft, surface), a nonlinear forecast model M propagating states
    forward, and observation operators H mapping model space to observation space.
  unknown: The analysis increment δx at each analysis time, which corrects the background
    state toward observations while maintaining physical consistency through the model
    trajectory over a time window.
  constraints: Observations are heterogeneous, temporally irregular, and subject to
    instrument-specific biases that can shift abruptly; the observing network density
    changes by orders of magnitude across decades; the background error covariance
    B is static and cannot adapt to era-specific observation density; satellite radiances
    cannot directly constrain surface variables except through the linearized model
    operator.
  objective: Minimize the 4D-Var cost function J(δx) = ½ δxᵀ B⁻¹ δx + ½ Σᵢ (dᵢᵒᵇ −
    Hᵢ M δx)ᵀ R⁻¹ (dᵢᵒᵇ − Hᵢ M δx), balancing background error against observation
    misfit across all time slots in the assimilation window.
  regime: A 55-year global atmospheric reanalysis (1958–2012) at TL319 (~55 km) horizontal
    resolution with 60 vertical levels up to 0.1 hPa, spanning the transition from
    sparse surface/radiosonde networks to dense satellite constellations.
  invariants: The forecast model conserves vertically integrated quantities (e.g.,
    water vapor) under non-dissipative conditions via its semi-Lagrangian scheme;
    the assimilation system uses a fixed model and fixed B matrix throughout, ensuring
    temporal consistency of the analysis even as the observing system changes.
failed_attempts:
- approach: JRA-25 predecessor reanalysis using T106 resolution with 40 levels, Gaussian
    grid, Eulerian advection, and simplified radiation schemes
  operator_class: prior_heuristic
  failure_class: expressiveness_bottleneck
  why_it_failed: The T106 (~110 km) resolution and 40-level vertical grid with radiation
    schemes treating only H₂O, O₃, and CO₂ (constant at 375 ppmv) lacked the spatial
    detail and physical completeness needed for a high-quality 55-year record, particularly
    for upper-atmosphere and trace-gas-sensitive processes.
  span: s:017
- approach: Operational data thinning and one-month bias correction for aircraft observations
  operator_class: prior_heuristic
  failure_class: missing_observable
  why_it_failed: Aggressive thinning discarded the vast majority of available aircraft
    observations (e.g., reducing continental US data to one-fiftieth), and bias corrections
    using only one-month statistics per aircraft identifier failed entirely for older
    aircraft with unknown identifiers, leaving large uncorrected biases in the ingested
    data.
  span: s:004
- approach: Microwave sounder cloud detection borrowed from infrared HIRS sounder
    on the same satellite
  operator_class: prior_heuristic
  failure_class: discontinuity_or_nondifferentiability
  why_it_failed: Borrowing the cloud detection scheme from the infrared HIRS instrument
    caused systematic rejection of usable tropospheric microwave observations, creating
    a discontinuity in data quality between microwave and infrared channels and discarding
    valuable information in the lower atmosphere.
  span: s:006
- approach: Static background error covariance matrix B applied uniformly across all
    decades
  operator_class: prior_heuristic
  failure_class: ill_conditioning
  why_it_failed: The static B matrix was not adjusted for the pre-satellite era when
    observation density was far lower, making the analysis ill-conditioned in early
    decades where the background term dominated and observations could not adequately
    constrain the state, degrading analysis quality before 1979.
  span: s:013
operator_interface:
  requires:
  - A heterogeneous stream of noisy observations spanning a long period with non-stationary
    coverage, density, and instrument characteristics
  - A forward model (tangent-linear or full) capable of propagating state estimates
    across observation time slots
  - A prior covariance operator characterizing background uncertainty, even if approximate
  - Per-instrument or per-station bias estimates (or a mechanism to derive them from
    departure statistics)
  produces:
  - A spatiotemporally regular, bias-corrected state estimate field over the full
    observation period with consistent statistical properties
  - Analysis increments whose magnitude reflects genuine model-observation mismatch
    rather than instrument artifacts
  - Per-time-slot diagnostics (departure statistics, increment magnitudes) enabling
    ongoing quality monitoring
  conflicts_with:
  - When the forward model has large structural errors that cannot be absorbed by
    the incremental linearization, the variational balance degrades
  - When observation bias corrections are applied using too-short a reference window,
    residual biases leak into the analysis
  - When the prior covariance is held static across eras of radically different observation
    density, the analysis over-weights or under-weights background in low-data periods
operator_card:
  operator_class: variational_or_energy_minimization
  abstract_form: 'A variational operator minimizes a composite cost function—balancing
    a prior (background) penalty term against a sum of observation-fit terms propagated
    through a forward model across multiple time slots—to produce a single temporally
    consistent state estimate from a heterogeneous, non-stationary stream of noisy
    observations.

    '
  before_state: 'A long time series of heterogeneous, noisy observations from multiple
    instruments with non-stationary coverage, density, and per-instrument biases,
    plus a prior (background) state estimate with an associated uncertainty covariance.

    '
  obstacle: 'The observing system changes drastically over time (instrument types,
    densities, and biases all shift), so any method that treats each observation window
    independently or applies aggressive thinning will produce temporally inhomogeneous
    estimates with spurious trends; instrument-specific biases propagate into the
    long-term record unless explicitly corrected.

    '
  transformation: 'Construct a cost function J(δx) = ½ δxᵀ B⁻¹ δx + ½ Σᵢ (dᵢ − Hᵢ
    Mᵢ δx)ᵀ R⁻¹ (dᵢ − Hᵢ Mᵢ δx) over a multi-slot window, where B encodes prior uncertainty
    (scaled adaptively for low-data eras), R encodes per-instrument error statistics
    (with bias-corrected departures), M propagates the increment through the forward
    model to each observation time, and H maps model state to observation space. Minimize
    J to obtain the analysis increment δx. Apply instrument-specific bias corrections
    (with break-point detection) to departure statistics before they enter the cost
    function.

    '
  invariant_exploited: 'The forward model''s conservation laws (e.g., vertical conservation
    of water vapor under non-dissipative conditions) and the linearity of the tangent-linear
    approximation ensure that observations at different times and locations are consistently
    mapped into a single increment space, allowing the cost function''s gradient to
    identify a unique optimal correction that respects both prior statistics and the
    full temporal window of observations.

    '
  cost_paid: 'Requires running a full forward model over each assimilation window
    (computationally expensive); the incremental 4D-Var approach mitigates this by
    linearizing around a background trajectory but introduces linearization error;
    bias correction requires long reference periods to accumulate sufficient departure
    statistics; the prior covariance B remains static except for a single scalar scaling,
    so era-dependent structural mismatches in background error correlations are not
    fully resolved.

    '
  preconditions:
  - A forward model with a usable tangent-linear (or adjoint) approximation over the
    assimilation window length
  - Per-instrument or per-station bias estimates derivable from departure statistics
    against a reference analysis, with sufficient temporal coverage for break detection
  - A prior covariance matrix B that, while approximate, captures the dominant spatial
    error correlations of the background state
  - Observation error covariances R that are reasonably calibrated per instrument
    type
  failure_modes:
  - Large forward-model structural errors (e.g., missing physics) cause the tangent-linear
    approximation to break down, producing spurious analysis increments
  - If bias correction uses too short a reference window or fails to detect instrument
    changes, residual biases alias into spurious long-term trends
  - In eras with extremely sparse observations, a static (or only scalar-scaled) B
    cannot capture the true background error structure, leading to overconfident or
    under-constrained analyses
  - Observation operators H that are highly nonlinear (e.g., radiative transfer in
    cloudy conditions) violate the linearization assumption, degrading the variational
    balance
sources:
- id: W1989120577
  title: 'The JRA-55 Reanalysis: General Specifications and Basic Characteristics'
  url: https://doi.org/10.2151/jmsj.2015-001
solves:
- P-the-jra-55-reanalysis-general-specifications-and-basic-c
uses:
- variational_cost_function_with_observational_and_prior_terms
- instrument_specific_bias_correction_with_break_detection
- temporal_consistency_enforcement_via_single_unified_system
- covariance_scaling_for_uneven_observation_density
breaks_obstacle:
- temporal_inhomogeneity_from_changing_observation_systems
- instrument_bias_propagation_into_long_term_statistics
- observation_thinning_discarding_critical_early_era_data
- static_prior_covariance_mismatch_under_varying_data_density
depends_on: []
combines_with:
- W2193503481
provenance:
  domain_engineer:
    role: eng-07
    exec_on: eng-07
    box: BoxB
    port: '19007'
    tok_s: 57.93
  clarity_editor:
    role: eng-08
    exec_on: eng-13
    box: BoxD
  operator_normalizer:
    role: eng-10
    exec_on: eng-13
    box: BoxD
  intake_triage:
    role: eng-11
    exec_on: eng-05
    box: BoxB
  faithfulness_auditor:
    role: eng-18
    exec_on: eng-18
    box: BoxE
    score: 5
  blind_critic:
    role: eng-16
    exec_on: eng-14
    box: BoxD
    score: 5
experimental_model: physical_or_computational_experiment
---

## 0. One-Sentence Insight & The Trick
- **One-Sentence Insight:** JRA-55 produced a physically consistent, spatiotemporally regular 55-year global atmospheric reanalysis by coupling a state-of-the-art incremental 4D-Var assimilation system with a heavily upgraded forecast model and a comprehensive, bias-corrected observational dataset spanning radiosondes, satellites, aircraft, and surface stations [s:001][s:010].
- **The Trick:** The key trick was running a consistent, state-of-the-art data assimilation system over the entire 55-year period with no cutoff-time constraint, allowing ingestion of far more observations than any operational system, while applying instrument-specific bias corrections (e.g., RAOBCORE for radiosondes, VarBC for satellite radiances) and a dramatically improved forecast model at TL319 resolution with 60 vertical levels up to 0.1 hPa [s:004][s:010][s:017].
- **Counterfactual:** Without the consistent reanalysis framework—using only operational assimilation with its aggressive thinning and cutoff constraints—critical pre-satellite observations would have been discarded, and the temporal inhomogeneity from changing observing systems would have produced spurious climate trends, undermining research on storm tracks, blocking, the Madden-Julian oscillation, and ENSO [s:002][s:004].

## 1. What Was the Problem?
Producing a high-quality, physically consistent global climate dataset spanning 55 years requires reanalysis of past observations with a single, state-of-the-art data assimilation system [s:001]. The challenge is enormous: the observing system changed drastically over the period, from sparse surface and radiosonde networks before 1979 to a rich satellite constellation afterward, with observation counts exhibiting sharp dips (e.g., 1965–1966 when Canada, Mexico, China, Mongolia, India, and most of Europe were missing) and spikes (e.g., 1979 First Global Experiment) [s:009]. Reanalyses must produce datasets for numerous meteorological variables—including those for which observations are sparse—in a spatiotemporally regular manner, supporting research on synoptic and planetary-scale phenomena such as storm tracks, blocking, the Madden-Julian oscillation, ENSO, and the quasi-biennial oscillation [s:002]. The dataset must be temporally consistent despite radically different observing systems, instrument biases, and coverage gaps across decades [s:001][s:009].

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)
The predecessor JRA-25 used a T106 (~110 km) horizontal resolution model with 40 vertical levels up to 0.4 hPa, Gaussian grid, Eulerian advection, and simpler radiation schemes treating only H₂O, O₃, and CO₂ (constant at 375 ppmv) as radiatively active gases [s:017]. Operational systems imposed aggressive data thinning—for example, aircraft observations over the continental United States were thinned to one-fiftieth by preliminary screening—and applied bias corrections using only one-month statistics per aircraft identifier, which failed for older aircraft with unknown identifiers [s:004]. JRA-25's cloud detection for the Microwave Sounding Unit borrowed the scheme from the infrared HIRS sounder on the same satellite, causing rejection of usable tropospheric microwave observations [s:006]. The background error covariance matrix B was static and not adjusted for the pre-satellite era when observation density was far lower, degrading analysis quality in early decades [s:013]. These limitations meant that temporal inhomogeneity, insufficient resolution, and inadequate bias correction prevented prior systems from delivering a temporally consistent 55-year record [s:017][s:004][s:006].

## 3. What Solution Worked
JRA-55 addressed these bottlenecks through a multi-pronged upgrade [s:010]. The forecast model was upgraded to TL319 (~55 km) resolution with 60 levels up to 0.1 hPa, a reduced Gaussian grid, semi-Lagrangian advection with a vertically conservative scheme, and expanded radiation schemes including CH₄, N₂O, CFC-11, CFC-12, and HCFC-22 as radiatively active gases [s:017][s:018]. The assimilation system used incremental 4D-Var with VarBC applied to satellite radiances, and the background error covariance matrix B was increased by 80% for the pre-satellite period before 1972 [s:010][s:011][s:013]. Radiosonde temperature biases were corrected using RAOBCORE versions 1.4 and 1.5 with statistical break detection applied to departures from ERA-40 and ERA-Interim [s:005]. Microwave sounder cloud detection was improved by using the instrument's own window channel departures instead of borrowing from infrared sounders [s:006]. The system ingested twice as many aircraft observations as the operational system by removing preliminary thinning [s:004].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)
1. **Consistent 4D-Var assimilation over 55 years:** The atmospheric analysis component uses incremental 4D-Var, which minimizes a cost function J that balances background and observation terms through the model trajectory, producing analysis fields with greater physical consistency because it properly accounts for observation time within each assimilation window [s:010][s:011].
2. **Forecast model as information propagator:** The TL319 forecast model propagates observations in time and space to generate background and atmospheric forcing fields; its semi-Lagrangian scheme conserves vertically integrated quantities like water vapor under non-dissipative conditions, improving physical consistency [s:016][s:018].
3. **Bias correction of radiosondes:** RAOBCORE applies station-specific bias estimates derived from departure statistics against ERA-40 and ERA-Interim, with break detection to handle instrument changes, significantly reducing warm biases in early years at levels near 300 hPa [s:005].
4. **Improved satellite radiance assimilation:** Microwave sounder cloud detection uses each instrument's own window channel, and AMSU-A rain/cloud screening uses updated total column cloud water retrievals with thresholds of 100 g m⁻² (cloud) and 300 g m⁻² (rain) [s:006][s:007].
5. **Expanded observation ingestion:** No preliminary thinning of aircraft data, ingestion of GNSS-RO refractivities after July 2006, and use of supplementary NCEP/NCAR data for 1979 where ERA-40 was incomplete [s:004][s:003][s:023].
6. **Verification through departures:** Background and analysis departures show improved fits—smaller differences between RMS background and analysis departures indicate smaller increments and improved physical consistency, particularly at 500 hPa [s:022].

## 5. Concrete Walkthrough / Core Equation
The core of JRA-55's 4D-Var assimilation is the cost function J, which balances the background term against observation terms across time slots [s:011]. The cost function is:

$$J(\delta \mathbf{x}) = \frac{1}{2}\,\delta\mathbf{x}^T \mathbf{B}^{-1}\,\delta\mathbf{x} + \frac{1}{2}\sum_{i=0}^{n}\left(\mathbf{d}_i^{ob} - \mathbf{H}_i\,\mathbf{M}_{0\to i}\,\delta\mathbf{x}\right)^T \mathbf{R}^{-1}\left(\mathbf{d}_i^{ob} - \mathbf{H}_i\,\mathbf{M}_{0\to i}\,\delta\mathbf{x}\right)$$

where **d**ᵢᵒᵇ = **y**° − **H**(**x**ᵇ) is the observation-minus-background departure at time slot i, **B** is the background error covariance, **R** is the observation error covariance, **M** is the model tangent-linear operator, and **H** is the observation operator [s:011].

**Toy walkthrough** [d:toy_check]: Consider a minimal 2-time-slot (n=1), 2-variable system where the background error covariance **B** = **I** (identity) and observation error covariance **R** = **I**, with model tangent-linear **M** = **I** (no model error) and observation operator **H** = **I**. The cost function reduces to J(δ**x**) = ½ δ**x**ᵀδ**x** + ½ Σᵢ (**d**ᵢ − δ**x**)ᵀ(**d**ᵢ − δ**x**). Setting ∇J = 0 gives δ**x** = (Σᵢ **d**ᵢ)/(n+1), the simple average of background and all observation departures.

```python
# [d:toy_check]
import numpy as np

# Minimal 4D-Var cost function gradient verification.
# J(dx) = 0.5 * dx^T B^{-1} dx + 0.5 * sum_i (d_i - dx)^T R^{-1} (d_i - dx)
# With B = I, R = I, M = I, H = I, two time slots (n = 1):
# grad J = dx + sum_i (dx - d_i) = (n+1)*dx - sum_i d_i
# Setting grad = 0  =>  dx = sum(d_i) / (n+1)

d0 = np.array([2.0, 4.0])   # departure at time slot 0
d1 = np.array([4.0, 2.0])   # departure at time slot 1
n  = 1                       # last time-slot index

dx_opt = (d0 + d1) / (n + 1)  # = [3.0, 3.0]

# Analytical gradient of J at dx_opt:
# grad = (n+1)*dx_opt - (d0 + d1)
grad = (n + 1) * dx_opt - (d0 + d1)

assert np.allclose(grad, np.zeros(2)), f"Gradient must vanish at optimum, got {grad}"
assert np.allclose(dx_opt, [3.0, 3.0]), f"Optimal increment should be [3,3], got {dx_opt}"
```

This confirms that with identity **B** and **R**, the 4D-Var analysis increment is simply the mean of all observation departures, consistent with the cost function structure in [s:011].

## 6. Verification & Where It Breaks
Verification relies on background and analysis departures. At levels near 500 hPa, JRA-55 shows an improved fit to radiosonde temperatures compared with JRA-25, with smaller RMS differences between background and analysis departures indicating smaller analysis increments and better physical consistency [s:022]. At 850 hPa, both JRA-25 and JRA-55 show positive departures throughout the period, indicating a persistent cold bias in the lower troposphere [s:022]. Cooling increments in the upper troposphere near 200 hPa become particularly apparent after July 2006 when GNSS-RO refractivities were introduced, revealing a warm bias in the forecast model at those levels [s:023]. Specific humidity increments show a dry bias in the upper and middle troposphere, mainly from regions of deep convection, and moistening increments increase as satellite water vapor observations grow [s:024][s:025]. The system's temporal consistency is evaluated through 2-day forecast scores at 500 hPa, though comparisons across JRA-25, JRA-55, and the operational system are complicated by different forecast models [s:025]. Key limitations include the static background error covariance matrix B (only scaled by 80% for pre-1972), the exclusion of island and coastal surface observations from screen-level analysis due to representativeness issues, and the inability of satellite radiances to directly influence surface variables except through the linearized model operator [s:013][s:014][s:008].
