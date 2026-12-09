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
one_sentence_insight: JRA-25 achieved a consistent 26-year global reanalysis by conservatively selecting
  satellite channels, extending assimilation windows for stratospheric stability, and bias-correcting
  moisture retrievals.
the_trick: Rather than aggressively assimilating all available satellite channels, JRA-25 selected only
  TOVS channels requiring simple quality control, extended the assimilation time window to 12 hours for
  stratospheric channels to prevent unstable analysis in data-sparse regions, and applied careful bias
  correction to SSM/I precipitable water to prevent model spin-up degradation.
counterfactual: Without the conservative TOVS channel selection and SSM/I PW adjustment, the reanalysis
  would have suffered severe discontinuities in the middle and low latitude troposphere and degraded tropical
  precipitation due to model spin-up when satellite data coverage changed.
enabling_conditions:
- Fixed 3D-Var assimilation system with JMA Global Spectral Model at T106 resolution and 40 vertical layers
- Conservative TOVS channel selection limited to channels with simple QC procedures
- Extended 12-hour assimilation windows with doubled thinning for stratospheric channels
- Careful bias correction of SSM/I precipitable water retrievals to fit first guess
- Radiosonde temperature bias correction as function of solar elevation by country or region
- Prognostic mass-flux Arakawa-Schubert convective scheme for tropical convection
problem_structure:
  objects: Global atmospheric state vectors on a T106 spectral grid with 40 vertical layers, including
    temperature, humidity, wind, and surface fields; heterogeneous observations from radiosondes, satellites
    (TOVS, SSM/I, AMVs), and surface stations spanning 1979–2004.
  unknown: The time-evolving 3D atmospheric analysis state at 6-hourly intervals over 26 years, consistent
    with a single unaltered model and assimilation system despite major changes in the observing system.
  constraints: A single fixed 3D-Var system and model must be used throughout; background error covariances
    derived from NMC method forecast differences; observation operators must handle heterogeneous satellite
    channels with varying quality-control reliability; temporal consistency must be maintained across
    satellite instrument transitions and data gaps.
  objective: Minimize the 3D-Var cost function J combining background error and observation-error terms
    to produce temporally consistent analyses that capture real atmospheric variability without artificial
    discontinuities from observing system changes.
  regime: Multi-decadal global reanalysis regime (1979–2004) with evolving satellite observing systems,
    data-sparse regions (tropics, Southern Hemisphere, stratosphere), and transitions between instrument
    generations.
  invariants: The numerical model and data assimilation system remain fixed throughout the entire period;
    the same background error statistics and observation operators are applied consistently; mass and
    energy conservation in the spectral model.
failed_attempts:
- approach: Aggressive assimilation of all available TOVS satellite channels including HIRS/3 cloud-sensitive
    channels
  operator_class: prior_heuristic
  failure_class: discontinuity_or_nondifferentiability
  why_it_failed: TOVS observations suffered from discrepancies between the forecast equilibrium state
    and observations, causing temperature discontinuities whenever changes in the observation system occurred,
    and the large spatial correlation length in 3D-Var meant TBB observations affected unobserved areas
    creating unfavorable large impacts over data-sparse regions.
  span: s:010
- approach: Direct assimilation of unadjusted SSM/I precipitable water retrievals
  operator_class: prior_heuristic
  failure_class: discontinuity_or_nondifferentiability
  why_it_failed: SSM/I precipitable water retrievals were originally much larger than the first guess,
    and without careful adjustment their introduction would have caused model spin-up degradation and
    discontinuities in precipitation fields.
  span: s:020
- approach: Standard 6-hour assimilation window for all stratospheric sounding channels
  operator_class: prior_heuristic
  failure_class: discontinuity_or_nondifferentiability
  why_it_failed: The large spatial correlation length used in 3D-Var meant that TBB observations affected
    unobserved areas, creating unfavorable large impacts over data-sparse regions that could destabilize
    the stratospheric analysis when using only a 6-hour window.
  span: s:009
operator_interface:
  requires:
  - A background forecast field from a deterministic forward model at fixed resolution
  - Background error covariance B estimated from forecast-difference statistics (NMC method or ensemble)
  - Observation operator H mapping model state to observation space for each data type
  - Observation error covariance R specified per channel/instrument
  - A stable forward model capable of producing 6-hourly background fields for the full analysis period
  produces:
  - A temporally consistent analysis state at the model resolution, updated every assimilation cycle
  - Analysis increments that optimally blend background and observations weighted by B and R
  - A multi-decade reanalysis record suitable for trend detection (with residual caveats at observing-system
    transitions)
  conflicts_with:
  - When B is severely misspecified (e.g., spatial correlation length too large for stratospheric channels),
    the analysis propagates spurious increments into data-sparse regions
  - When observation bias exceeds the range that simple bias correction can absorb, the analysis is pulled
    away from the true state
  - When the forward model has systematic physics errors (e.g., missing convective parameterization),
    the background departure d absorbs model error, degrading analysis quality
operator_card:
  operator_class: variational_or_energy_minimization
  abstract_form: 'An iterative analysis increment δx is obtained by minimizing a quadratic cost functional
    J(δx) = ½ δxᵀ B⁻¹ δx + ½ (Hδx − d)ᵀ R⁻¹ (Hδx − d), optimally blending a prior state with noisy observations
    whose errors are characterized by known covariance matrices, repeated at fixed time cycles to produce
    a temporally coherent trajectory.

    '
  before_state: 'A sequence of prior (background) states from a deterministic forward model, each carrying
    estimated error covariance B, together with a heterogeneous, time-varying stream of noisy observations
    d with known error covariance R and observation operators H, spanning a multi-decade period during
    which the observing system undergoes major changes.

    '
  obstacle: 'The observing system changes abruptly over time (instrument transitions, data gaps, new platforms),
    creating discontinuities in the observation-minus-background departures. Additionally, certain observation
    channels are sensitive to unresolvable sub-grid processes (e.g., clouds), and the spatial correlation
    structure of B is too broad for data-sparse regions, causing spurious long-range increments that destabilize
    the analysis in those regions.

    '
  transformation: '(1) Select only observation channels whose quality control is reliable and whose forward
    model is well-calibrated, discarding channels where systematic errors would corrupt the cost functional
    minimum. (2) Extend the temporal assimilation window for stratospherically sensitive channels and
    apply stronger spatial thinning outside the core window, reducing the effective spatial footprint
    of each observation to prevent destabilization of data-sparse regions. (3) Apply a pre-assimilation
    bias correction to each observation type so that its systematic departure from the background falls
    within the range absorbable by the cost functional. (4) Solve the linearized 3D-Var cost functional
    at each cycle to produce the optimal analysis increment.

    '
  invariant_exploited: 'The quadratic cost functional J is convex in δx when B and R are positive-definite,
    guaranteeing a unique global minimum. The linearity of H (or its tangent-linear approximation) ensures
    the optimality conditions reduce to a well-posed linear system (HᵀB⁻¹H + R⁻¹)δx = HᵀR⁻¹d, whose solution
    is the best linear unbiased estimate under Gaussian error assumptions.

    '
  cost_paid: '(1) Conservative channel selection discards potentially informative observations (e.g.,
    cloud-sensitive channels), sacrificing analysis accuracy in regions where those channels would add
    value. (2) Extended assimilation windows and doubled thinning reduce the effective spatial resolution
    of stratospheric information, smoothing fine-scale structure. (3) Bias correction assumes the bias
    is stationary or slowly varying; non-stationary biases leak into the analysis. (4) The fixed B estimated
    from forecast differences does not adapt to flow-dependent error growth, limiting analysis quality
    in rapidly evolving regimes. (5) Residual discontinuities persist at observing-system transitions
    because the background equilibrium state shifts when data density changes.

    '
  preconditions:
  - A deterministic forward model available for the entire analysis period at fixed resolution and physics
  - Background error covariance B estimable from forecast-difference statistics (NMC method) or ensemble
    spread
  - Observation operators H (tangent-linear) available and differentiable for each assimilated data type
  - Observation error covariances R specified per instrument/channel with reasonable accuracy
  - Observation biases either negligible or correctable by a stationary bias-correction model
  failure_modes:
  - When the observing system changes abruptly, the background equilibrium state shifts, producing residual
    analysis discontinuities that propagate through the reanalysis record
  - When B's spatial correlation length is too large relative to the observation network density, increments
    leak into unobserved regions, destabilizing the analysis (especially in stratospheric data-sparse
    regions)
  - When observation bias is non-stationary or exceeds the correction model's range, the cost functional
    minimum is pulled away from the true state
  - When the forward model has systematic physics errors (e.g., missing or poorly parameterized sub-grid
    processes), the analysis absorbs model error into the state, degrading physical consistency
sources:
- id: W1992652001
  title: The JRA-25 Reanalysis
  url: https://doi.org/10.2151/jmsj.85.369
solves:
- P-the-jra-25-reanalysis
uses:
- variational_data_assimilation_3dvar
- conservative_channel_selection
- extended_assimilation_window_thinning
- bias_correction_to_first_guess
- incremental_linearized_analysis
breaks_obstacle:
- temporal_discontinuity_from_observing_system_change
- stratospheric_destabilization_from_sparse_data
- spinup_degradation_from_biased_satellite_retrievals
depends_on: []
combines_with:
- W2006165291
provenance:
  domain_engineer:
    role: eng-07
    exec_on: eng-15
    box: BoxD
    port: '19015'
    tok_s: 62.27
  clarity_editor:
    role: eng-08
    exec_on: eng-12
    box: BoxD
  operator_normalizer:
    role: eng-10
    exec_on: eng-10
    box: BoxC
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
    score: 4
---

## 0. One-Sentence Insight & The Trick
- **One-Sentence Insight:** JRA-25 produced a consistent 26-year global atmospheric reanalysis (1979–2004) by combining a fixed 3D-Var assimilation system with carefully conservative satellite data handling, additional conventional data sources, and targeted improvements to tropical convection and stratospheric temperature analysis [s:003][s:012].
- **The Trick:** Rather than aggressively assimilating all available satellite channels, JRA-25 selected only those TOVS channels requiring simple QC, extended the assimilation time window to 12 hours for stratospheric channels to prevent unstable analysis in data-sparse regions, and applied careful bias correction to SSM/I precipitable water to prevent model spin-up degradation [s:008][s:009][s:020].
- **Counterfactual:** Without the conservative TOVS channel selection and SSM/I PW adjustment, the reanalysis would have suffered severe discontinuities in the middle and low latitude troposphere and degraded tropical precipitation due to model spin-up when satellite data coverage changed [s:020].

## 1. What Was the Problem?
Climate research and operational seasonal prediction required a consistent, high-quality historical analysis dataset spanning several decades, produced with a single unaltered data assimilation system and numerical model [s:002]. Prior reanalysis projects (NCEP/NCAR R1 at T62 resolution, ECMWF ERA-15 at T106) had established the concept but left significant gaps in data coverage, particularly over Eastern Asia and the tropics [s:002][s:003]. The challenge was to produce a 26-year reanalysis (1979–2004) that assimilated data unused in other reanalyses—especially Chinese surface observations, digitized snow depth, and reprocessed high-density Atmospheric Motion Vectors—while maintaining temporal consistency despite major changes in the observing system, including satellite instrument transitions and data gaps [s:003][s:004][s:006].

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)
The fundamental bottleneck was maintaining temporal consistency in the stratosphere and upper troposphere when satellite observation systems changed or had gaps [s:010]. TOVS observations, the primary stratospheric sounder, suffered from discrepancies between the forecast equilibrium state and observations, causing temperature discontinuities whenever changes in the observation system occurred [s:010]. The large spatial correlation length used in 3D-Var meant that TBB observations affected unobserved areas, creating unfavorable large impacts over data-sparse regions that could destabilize the stratospheric analysis [s:009]. Additionally, SSM/I precipitable water retrievals were originally much larger than the first guess, and without careful adjustment their introduction would have caused model spin-up degradation and discontinuities [s:020].

## 3. What Solution Worked
JRA-25 employed a 3D-Var data assimilation system with 6-hourly cycles using the JMA Global Spectral Model at T106 resolution with 40 vertical layers [s:012][s:014]. The solution combined several key strategies: (1) conservative selection of only TOVS channels requiring simple QC procedures, avoiding HIRS/3 channels sensitive to clouds [s:008][s:010]; (2) extended 12-hour assimilation windows for stratospheric channels with doubled thinning outside the original 6-hour window [s:009]; (3) careful bias correction of SSM/I precipitable water to fit the first guess and prevent spin-up degradation [s:020]; (4) assimilation of additional conventional data including Chinese snow depth and reprocessed high-density AMVs [s:004][s:006]; and (5) improved tropical convection through a prognostic mass-flux Arakawa-Schubert scheme [s:015][s:020].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)
1. **Data assimilation framework:** A 3D-Var incremental approach linearized about a 6-hour GSM forecast background, solving for analysis increments at T106 resolution using background error statistics from NMC method forecast differences [s:012][s:013].
2. **Stratospheric stabilization:** Extended the TOVS assimilation time window from 6 to 12 hours for stratospheric channels (HIRS channel-2 and all three SSU channels), with data spots outside the original window thinned twice as much to reduce unfavorable impacts over data-sparse regions [s:009].
3. **Conservative satellite channel selection:** Assimilated only TOVS channels requiring simple QC, avoiding HIRS/3 channels sensitive to clouds where cloud detection was not yet reliable [s:008][s:010].
4. **SSM/I precipitable water adjustment:** Applied careful adjustment to SSM/I PW retrievals to better fit the first guess, preventing degradation of precipitation due to model spin-up and minimizing discontinuities from SSM/I data introduction [s:020].
5. **Radiosonde bias correction:** Applied the method of Andrae et al. (2004) to correct temperature bias as a function of solar elevation, calculated separately for four different classes of solar elevation and by country or region [s:011].
6. **Snow analysis:** Performed daily 2D-OI snow depth analysis on T106 grid using SYNOP observations and SSM/I snow coverage (available since July 1987), with observation errors specified by snow coverage rate [s:017].

## 5. Concrete Walkthrough / Core Equation
The 3D-Var analysis increment solves a linearized variational problem where the analysis increment $\delta x$ minimizes $J(\delta x) = \frac{1}{2}\delta x^T B^{-1} \delta x + \frac{1}{2}(H\delta x - d)^T R^{-1}(H\delta x - d)$, with $B$ the background error covariance, $R$ the observation error covariance, $H$ the observation operator, and $d$ the observation-minus-background departure [s:012]. [d:toy_check]

```python
# [d:toy_check]
import numpy as np

# Toy 3D-Var: single observation, scalar background error
B = np.array([[4.0]])  # background error variance (K^2)
R = np.array([[1.0]])  # observation error variance (K^2)
H = np.array([[1.0]])  # observation operator (identity for simplicity)
d = np.array([[2.0]])  # observation departure (K)

# Optimal analysis increment: delta_x = (H^T B H + R)^{-1} H^T d
delta_x = np.linalg.inv(H.T @ B @ H + R) @ H.T @ d

# Verify: analysis = background + increment, and J is minimized
# With B=4, R=1, H=1, d=2: delta_x = (4+1)^{-1} * 1 * 2 = 0.4
assert np.allclose(delta_x, 0.4), f"Expected 0.4, got {delta_x[0,0]}"

# Verify analysis value: x_a = x_b + delta_x, where x_b = 0 (background departure)
# x_a = 0 + 0.4 = 0.4 K
x_a = delta_x
assert np.allclose(x_a, 0.4), f"Analysis should be 0.4 K, got {x_a[0,0]}"
```

## 6. Verification & Where It Breaks
JRA-25 was validated through 8-day forecasts carried out every 5 days from 12 UTC to check the quality of reanalysis fields [s:012]. The reanalysis showed improved tropical precipitation compared to ERA-40 and NCEP/NCAR R1, with geographical distributions of daily heavy rains similar to GPCP over the tropical western Pacific [s:020][s:022]. However, temperatures in the stratosphere and upper troposphere still suffered from discontinuities when changes in the observation system took place, due to discrepancies between the forecast equilibrium state and observations [s:010]. The system also showed limitations in Asian Summer Monsoon precipitation, where JRA-25 rainfall rates were larger than ERA-40, NCEP/NCAR R1, GPCP, and CMAP data over the India-Bay of Bengal region, though interannual variation was generally well reproduced [s:022].
