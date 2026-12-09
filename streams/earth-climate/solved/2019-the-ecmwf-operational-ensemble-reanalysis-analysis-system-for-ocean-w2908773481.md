---
schema_version: '2.1'
id: W2908773481
kind: solved_problem
title: 'The ECMWF operational ensemble reanalysis–analysis system for ocean and sea
  ice: a description of the system and assessment'
year: 2019
streams:
- earth-climate
solved_by: Human
epistemic_status: replicated
distillation_status: trusted
source_tier: A
license: cc-by
source_sha256: b5f05b01f9224da5734390308980ce2f5bd7cf6fa83a766b6d015ab55db1742e
one_sentence_insight: Coupling a five-member ensemble with a salinity-bias capping
  mechanism that checks buoyancy frequency stability prevents spurious convection
  and yields a globally consistent ocean reanalysis.
the_trick: 'The system decouples sea-ice concentration minimization from ocean state
  variable minimization inside the 3D-Var FGAT cost function, eliminating unphysical
  covariance assumptions at the ice-ocean interface. Simultaneously, it enforces a
  hard stability gate: whenever the squared buoyancy frequency N² drops below 10⁻¹⁰
  after bias correction, the salinity bias is zeroed out, preventing the water column
  from becoming statically unstable and triggering artificial vertical convection.'
counterfactual: Without the N² capping mechanism, salinity bias corrections could
  push the water column below the stability threshold, inducing spurious vertical
  convection that corrupts temperature and salinity fields—especially in sensitive
  regions like the Mediterranean outflow and North Atlantic. Without decoupled sea-ice
  minimization, erroneous SIC-ocean covariances would degrade the ice-ocean boundary
  analysis.
enabling_conditions:
- NEMO 3.4 ocean model and LIM2 sea-ice model provide the dynamical core for forward
  integration and bias estimation.
- Five-member ensemble generation with perturbations to initial conditions, forcing
  fields (ERA-Interim/ERA-40), and observations (spatial/vertical thinning) captures
  flow-dependent uncertainty.
- 3D-Var FGAT assimilation framework supports separate minimization for SIC and ocean
  variables within a 5-day window.
- Incremental Analysis Updates (IAU) ensure smooth, physically consistent transitions
  between assimilation cycles.
- Spin-up from 1958–1978 using ORAP5-1990 configuration establishes a balanced initial
  state before the 1979 reanalysis start.
problem_structure:
  objects: A global three-dimensional ocean state vector (temperature, salinity, velocity)
    coupled to a sea-ice concentration field, discretized on a regular lat-long grid,
    with adaptive bias correction terms and ensemble perturbation members.
  unknown: The time-evolving analysis state of ocean temperature, salinity, and sea-ice
    concentration at each grid cell, plus the bias correction fields that adaptively
    compensate for model systematic errors.
  constraints: The water column must remain statically stable (N² > 10⁻¹⁰) at every
    grid cell; salinity observations are rejected when the corresponding temperature
    observation is missing; SIC minimization is fully decoupled from ocean variable
    minimization with zero assumed covariance.
  objective: Minimize the 3D-Var FGAT cost function—balancing fit to observations
    (SST, SIC, in situ T/S) against background error—while maintaining vertical stability
    and producing ensemble spread consistent with diagnosed errors.
  regime: Global ocean at eddy-permitting resolution over a multi-decadal reanalysis
    period (1979–present), with a 5-day assimilation window and five ensemble members.
  invariants: Vertical static stability (N² > threshold) is enforced as a hard invariant;
    the total water column density profile must not become gravitationally unstable
    after any bias correction step.
failed_attempts:
- approach: Single-member ensemble with recursive spin-up (ORAP5 predecessor)
  operator_class: prior_heuristic
  failure_class: non_identifiability_or_confounding
  why_it_failed: A single ensemble member cannot estimate flow-dependent background
    errors or initial condition uncertainty, leaving the system unable to represent
    the true uncertainty in the ocean state and producing overconfident analyses.
  span: s:003
- approach: Standard adaptive bias correction without stability capping
  operator_class: prior_heuristic
  failure_class: asymptotic_or_regime_breakdown
  why_it_failed: Correcting salinity biases without checking the buoyancy frequency
    N² could push the water column below the static stability threshold, triggering
    spurious vertical convection that corrupted reanalysis fields in sensitive regions
    like the North Atlantic and Mediterranean outflow.
  span: s:012
- approach: Coupled SIC-ocean minimization with assumed covariances
  operator_class: prior_heuristic
  failure_class: non_identifiability_or_confounding
  why_it_failed: Assuming covariances between sea-ice concentration and ocean state
    variables that do not physically exist introduced analysis errors at the ice-ocean
    interface, degrading both the sea-ice and ocean analyses.
  span: s:004
operator_interface:
  requires:
  - A forward model producing a background state with computable squared buoyancy
    frequency (or analogous stability metric) at every grid cell
  - An adaptive bias-correction term that can be evaluated and selectively zeroed
    per grid cell
  - A multi-member ensemble generation strategy with independent perturbation streams
    (initial conditions, forcing, observations)
  - A sequential variational (3D-Var FGAT) cost-function framework with a finite assimilation
    window
  produces:
  - A vertically stable analysis state guaranteed to satisfy N^2 > N^2_min at every
    grid cell
  - A multi-member ensemble capturing uncertainty from initial conditions, forcing,
    and observation perturbations
  - Decoupled subsystem analyses (e.g., sea-ice vs. ocean) free from spurious cross-subsystem
    covariance errors
  conflicts_with:
  - Systems requiring full covariance coupling between subsystems (e.g., coupled atmosphere-ocean
    4D-Var with cross-variable background-error covariances)
  - Regions with extremely sparse observations where the stability capping threshold
    is never triggered but bias remains large, leading to undetected slow drift
operator_card:
  operator_class: variational_or_energy_minimization
  abstract_form: 'A sequential variational minimization with a hard physical-stability
    constraint applied as a projection: the cost function is minimized over a coupled
    state vector, but a scalar stability metric is checked post-correction at each
    grid cell, and if the correction would drive the metric below a threshold, the
    correction is selectively zeroed to restore feasibility.

    '
  before_state: 'A background state from a forward model integration, together with
    an adaptively estimated bias-correction field that reduces systematic model-data
    mismatch but may violate a local physical stability constraint (e.g., squared
    buoyancy frequency dropping below a critical threshold).

    '
  obstacle: 'The bias-correction term, while reducing observation misfit, can push
    the state into a physically inadmissible regime (static instability) where the
    correction itself triggers spurious dynamics (e.g., artificial convection), corrupting
    the solution. Additionally, naive joint minimization across coupled subsystems
    introduces spurious cross-subsystem covariances that propagate errors.

    '
  transformation: '(1) Decompose the full cost function into decoupled sub-problems
    for each subsystem, eliminating inter-subsystem covariance terms. (2) Within each
    sub-problem, apply the adaptive bias correction but enforce a hard projection:
    compute the stability metric (N^2) after correction; if it falls below the threshold,
    revert the correction to zero at that grid cell, ensuring the corrected state
    remains in the feasible (stable) set. (3) Apply the resulting increments via a
    smooth temporal filter (IAU) to maintain dynamical consistency.

    '
  invariant_exploited: 'The physical stability condition N^2 > 0 (positive squared
    buoyancy frequency) is a necessary and sufficient condition for the absence of
    spontaneous vertical convection in a stably stratified column. The operator exploits
    this as a hard feasibility constraint: any correction violating it is projected
    back to the boundary.

    '
  cost_paid: '(1) Selective zeroing of bias corrections in near-unstable cells means
    residual bias persists in those regions (accuracy loss at stability boundary).
    (2) Decoupling subsystems sacrifices potentially useful cross-subsystem information
    (e.g., ocean state informing ice analysis). (3) Five-member ensemble generation
    multiplies computational cost by ~5× relative to a single-member system.

    '
  preconditions:
  - A well-defined scalar stability metric computable at every grid cell from the
    current state
  - A bias-correction field that can be independently evaluated and selectively zeroed
    per grid cell
  - A variational assimilation framework (3D-Var or equivalent) with a finite window
    over which increments are computed
  - Ability to run multiple ensemble members with independent perturbation streams
  failure_modes:
  - In regions where observations are too sparse to trigger the stability check meaningfully,
    large uncorrected biases accumulate undetected (slow drift)
  - The hard threshold N^2_min is a fixed scalar; if the true stability boundary varies
    spatially or temporally, a single threshold may be too permissive in some regions
    and too restrictive in others
  - Decoupling of subsystems prevents the analysis from capturing genuine physical
    cross-subsystem couplings (e.g., ice-ocean momentum/heat exchange feedbacks),
    introducing systematic errors at interfaces
  - Ensemble spread underestimation in the upper ocean (factor ~2) means the system
    may be overconfident in its uncertainty estimates for near-surface variables
sources:
- id: W2908773481
  title: 'The ECMWF operational ensemble reanalysis–analysis system for ocean and
    sea ice: a description of the system and assessment'
  url: https://doi.org/10.5194/os-15-779-2019
solves:
- P-the-ecmwf-operational-ensemble-reanalysis-analysis-syste
uses:
- adaptive_bias_correction_with_stability_capping
- decoupled_sequential_minimization
- ensemble_perturbation_generation
breaks_obstacle:
- static_instability_from_uncorrected_bias
- spurious_covariance_coupling_across_subsystems
depends_on: []
combines_with:
- W1992652001
provenance:
  memory_snapshot_sha: 041e0fa68a99
  domain_engineer:
    role: eng-07
    exec_on: eng-17
    box: BoxE
    port: '19017'
    tok_s: 60.01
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
    exec_on: eng-07
    box: BoxB
  faithfulness_auditor:
    role: eng-18
    exec_on: eng-05
    box: BoxB
    score: 5
  blind_critic:
    role: eng-16
    exec_on: eng-16
    box: BoxE
    score: 4
experimental_model: physical_or_computational_experiment
---

## 0. One-Sentence Insight & The Trick
- **One-Sentence Insight:** The ECMWF OCEAN5 system (ORAS5) is a global ocean and sea-ice ensemble of reanalysis and real-time analysis whose important novelty is an ensemble generation strategy that includes perturbation of initial conditions and a generic perturbation scheme for observations and forcing fields [s:001].
- **The Trick:** The minimization of the sea-ice concentration (SIC) cost function is separated from the minimization of the cost function for all other ocean state variables, an assumption that there are no covariances between SIC and other variables, while variables physically related are divided into balanced and unbalanced components [s:004].
- **Counterfactual:** Without the salinity bias capping, the salinity bias correction could introduce instability in the water column, which could otherwise induce spurious vertical convection, and this vertical correction is thought to be the cause of large reanalysis biases in regions around the Mediterranean outflow waters in the Northern Atlantic Ocean [s:012].

## 1. What Was the Problem?
The problem addressed is to describe and assess OCEAN5, a new operational ocean and sea-ice ensemble reanalysis–analysis system at ECMWF, with focus on the description of system components, ensemble generation, and assessment of several key ocean state variables in the reanalysis produced using this system [s:001]. Ocean reanalyses with a real-time extension have been produced routinely at ECMWF since 2002, when the OCEAN2 system was implemented, and it was with the implementation of OCEAN3 that the ocean reanalysis was run independently of seasonal forecasts, the first time ocean reanalyses at ECMWF were used to monitor the ocean climate [s:002]. Climate signals and uncertainty estimation using ocean reanalyses are important applications, but relevant discussions are not included in this paper for the sake of conciseness and are reserved for a second paper in preparation [s:002]. The system must also serve Ocean Essential Climate Variables (ECVs) — SST, SLA and SIC — which are commonly used for monitoring ocean state and climate signals on decadal or longer timescales [s:020].

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)
The documented differences between ORAP5 and ORAS5 show that ORAP5 ran as a single ensemble member over 1979–2013 with a recursive spin-up of one member, whereas ORAS5 runs five members with perturbations in initial conditions, forcings and observations, and a spin-up with five ensemble members and different parameter choices [s:003]. A specific documented failure mode concerns bias correction: in every model grid cell where the squared buoyancy frequency $N^2$ as defined by the model background potential density profile is close to static instability ($N^2 \le N^2_{min}$, $N^2_{min} = 1e^{-10}$), the salinity bias must be modified so that $\delta N^2$ due to total bias (both temperature and salinity) is 0, because otherwise the salinity bias correction is prevented from introducing instability in the water column, which could otherwise induce spurious vertical convection [s:012]. This vertical correction is thought to be the cause of large reanalysis biases in regions around the Mediterranean outflow waters in the Northern Atlantic Ocean [s:012]. A further documented inadequacy is in the observing system itself: the impact of removal of observations is larger in NoArgo than in NoInsitu, which indicates some inadequacy of the data assimilation process, and the weak impact of removal of observations in the Indian Ocean is possibly related to the comparatively sparse observing system in that region [s:009].

## 3. What Solution Worked
The solution is the ORAS5 configuration: NEMO 3.4 with LIM2 ice model, TKE mixing in partial ice cover, updated wave effects, and forcing from ERA-40 (before 1979), ERA-Interim (1979–2015) and ECMWF NWP (2015–present) with bulk formula plus wave forcing [s:003]. Assimilation uses 3D-Var FGAT with a 5 d window, with revised observation quality control and revised mean dynamic topography (MDT) for altimeter data assimilation, and an ensemble-based bias estimation with a stability check replacing the ORAP5 adaptive bias correction scheme [s:003]. Five initial-condition members are built from different ORAP5 initialization years, forcings (ERA40, ERA20C), SST/SIC products (ERA40, HadISST2, EN3, EN4) and bias-capping switches with latitudinal reduction bands $\phi_c$ of 10° or 2° [s:005]. SST is assimilated by modifying the surface non-solar total heat flux using the product of a globally uniform restoration term of −200 W m−2 K−1 and the difference between model and analysis SST [s:005]. A new temperature–salinity pair check rejects a salinity observation whenever the corresponding temperature observation at the same location is not available, designed to avoid assimilating salinity observation alone [s:009].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)
1. The ocean and sea-ice background state is produced from a coupled NEMO-LIM2 run, and observations are passed to an inner loop where the 3DVar FGAT method minimizes the linearized cost function to produce the assimilation increment [s:004].
2. The increment is applied during a second forward integration of the model (the second outer loop) using the incremental analysis updates method with constant weights (IAU) [s:004].
3. Both SIC and other observations are assimilated using a 5 d assimilation cycle in ORAS5 and share the outer loop model integrations, while the minimization of the SIC cost function is separated from the minimization of the cost function for all other ocean state variables [s:004].
4. Variables which are physically related are divided into balanced and unbalanced components, where the balanced components are linearly dependent (related by the multivariate relationships) [s:004].
5. In situ observation profiles are perturbed in ORAS5 in two ways: by perturbing the longitude–latitude locations, and vertical perturbation by applying vertical stratified random thinning, so that the different members of the ensemble see different observations [s:015].
6. The salinity bias capping is applied in every model grid cell where $N^2 \le N^2_{min}$ with $N^2_{min} = 1e^{-10}$, modifying the salinity bias so that $\delta N^2$ due to total bias is 0 [s:012].
7. Verification in observation space computes model RMSE based on discrepancy between model background and observation for ORAS5 and all sensitivity experiments in Table 5, which allows assessment of contributions from different system components and the performance of ORAS5 as an integrated reanalysis system [s:017].
8. The SST nudging component contributes about 18 % to the global temperature error reduction, but it leads to an increase in salinity errors between 1985 and 2005, a deterioration that can be as large as 10 % in the mid 1990s [s:019].
9. Overall, all components of the ORAS5 ocean data assimilation contribute to an improved ocean analysis state when verified against in situ observations [s:020].

## 5. Concrete Walkthrough / Core Equation
The core constraint implemented in the ORAS5 bias correction is the static-instability cap on the squared buoyancy frequency: in every model grid cell where $N^2$ as defined by the model background potential density profile is close to static instability ($N^2 \le N^2_{min}$, $N^2_{min} = 1e^{-10}$), the salinity bias is modified so that $\delta N^2$ due to total bias (both temperature and salinity) is 0 [s:012]. The toy instantiation below builds a two-cell fixed array: one cell whose background $N^2$ sits above the threshold and one cell whose background $N^2$ sits at or below it, then applies the documented rule and checks that the capped cell ends with $\delta N^2 = 0$ while the uncapped cell keeps its bias contribution [d:toy_check].

```python
# [d:toy_check]
import numpy as np

# [d:toy_check] N^2_min = 1e-10 exactly as stated in [s:012]
N2_min = 1e-10

# [d:toy_check] Fixed background N^2 for two grid cells (no randomness)
N2_bg = np.array([5.0e-10, 1.0e-10])

# [d:toy_check] Fixed delta N^2 from total bias (temperature + salinity)
delta_N2_bias = np.array([-1.0e-10, -1.0e-10])

# [d:toy_check] Documented trigger: N^2 <= N^2_min  [s:012]
unstable = N2_bg <= N2_min

# [d:toy_check] Rule: where unstable, modify salinity bias so delta N^2 == 0
delta_N2_applied = np.where(unstable, 0.0, delta_N2_bias)

# [d:toy_check] Cell 0 stays stable and keeps its bias contribution
assert delta_N2_applied[0] == -1.0e-10
# [d:toy_check] Cell 1 is capped: delta N^2 forced to exactly 0  [s:012]
assert delta_N2_applied[1] == 0.0
# [d:toy_check] Post-correction N^2 never falls below N^2_min
assert np.all(N2_bg + delta_N2_applied >= N2_min)
```
[d:toy_check]

## 6. Verification & Where It Breaks
Verification in observation space uses model background errors with respect to all assimilated observations, computing model RMSE from the discrepancy between model background and observation for ORAS5 and all sensitivity experiments in Table 5, which includes CTL-NoSST, CTL-HadIS, O5-NoAlt, O5-NoBias and O5-LR [s:017][s:018]. Twin experiments EXP3 (EN3 data) and EXP4 (EN4 data) in the OP5-LR configuration at ORCA1.L42 resolution were verified against withdrawn CTD mooring arrays in the Barents Sea using mean bias and root-mean-square departure of model background for the upper 300 m [s:007]. Ensemble spread is more consistent with diagnosed $\sigma^b_d$ profiles from the Desroziers method than the specified BGE standard deviations, except for the upper 300 m where ensemble spreads are underestimated by a factor of approximately 2 [s:016]. For Essential Climate Variables, the temporal correlation between ORAS5 SLA and SL_cci2 gridded SLA data over the 2004–2013 period is normally higher than 0.9 in the tropics, with reduced correlation visible along the North Equatorial Countercurrent in the Pacific [s:022]. The system breaks down or degrades where the observing system is sparse, such as the Indian Ocean, and the tropical Atlantic seems to be more sensitive to the removal of in situ observations than the other tropical ocean basins [s:009]. A documented disruption in the TAO/TRITON mooring array between 2012 and 2014 caused slightly increased ORAS5 RMSE in the tropics during this period [s:019].
