---
schema_version: '2.1'
id: PMC-7386935
kind: solved_problem
title: Developments in the MPI‐M Earth System Model version 1.2 (MPI‐ESM1.2) and Its Response to Increasing
  CO 2
year: 2019
streams:
- earth-climate
solved_by: Human
epistemic_status: replicated
distillation_status: trusted
source_tier: A
license: cc-by-nc-nd
source_sha256: 1a99599d4de6e3ceaa3f077874471a284ab25469fc53f33bfe2e7c4d69dbcf2e
raw_observation:
  what_was_getting_in_the_way: A cluster of large but partly compensating coding errors in cloud, convection,
    and turbulence parameterizations, combined with a cloud-fraction scheme that forced a binary 0/1 distribution
    and inhibited new cloud formation unless supersaturation occurred, all of which produced energy leaks
    and artificial climate feedbacks [s:006][s:028].
  what_changed: The authors systematically corrected coding errors, replaced the cloud-fraction criterion
    so that condensational growth is allowed as soon as the condensate rate is positive (not requiring
    full supersaturation), introduced a reference-humidity rescaling to capture marine stratocumulus under
    inversions, and swapped in a new radiation scheme (PSrad) with Monte Carlo Independent Column Approximation
    for fractional clouds [s:002][s:028][s:029][s:034].
  what_moved: Fractional cloud cover increased by roughly 10%, total cloud cover and cloud liquid water
    path rose by 1% and 4% globally, the top-of-atmosphere radiation budget decreased by 1.3 W/m², and
    the near-present-day anthropogenic aerosol cooling reached slightly more than −0.6 W/m² [s:028][s:031][s:042].
one_sentence_insight: Correcting interlocking coding errors and relaxing an overly strict cloud-formation
  threshold unlocked a more realistic cloud-radiation coupling that had been masked by compensating bugs.
the_trick: Decouple the cloud-fraction criterion from the condensation scheme so that cloud fraction responds
  to relative humidity alone, while the condensate-positive check is reserved only for the radiation calculation
  [s:028]. This breaks a circular dependency where no condensate meant no cloud and no cloud meant no
  condensational growth pathway, allowing subgrid-scale clouds to form at relative humidity below saturation.
  A reference-humidity rescaling under strong inversions (lapse-rate ratio ≤ 0.25) further lowers the
  cloud-formation threshold to 70% relative humidity, capturing marine stratocumulus that coarse vertical
  resolution cannot explicitly resolve [s:030].
counterfactual: Without these corrections, the model would retain energy leaks whose magnitude depends
  on climate state, creating artificial feedbacks that could be mistaken for real nonlinearities in climate
  sensitivity [s:006]. Previously identified nonlinear behaviors in the model would remain indistinguishable
  from coding artifacts, making it impossible to trust any climate-response projection.
enabling_conditions:
- Cloud-fraction criterion must be fully decoupled from the condensation scheme so that relative humidity
  alone governs cloud formation, with the condensate-positive check moved exclusively to the radiation
  calculation [s:028].
- A new radiation scheme (PSrad) with Monte Carlo Independent Column Approximation must be available to
  correctly handle fractional cloudiness, replacing the earlier inconsistent treatment [s:033][s:034].
- The lapse-rate ratio Γ/Γ_d must be computable at model resolution to identify inversion layers where
  reference-humidity rescaling applies [s:030].
- Anthropogenic aerosol forcing must be parameterized consistently (MACv2-SP) with a Twomey cloud-droplet
  effect to close the aerosol-cloud-radiation loop [s:037][s:040].
problem_structure:
  objects: Grid-box atmospheric state variables (relative humidity, temperature lapse rate, condensate
    rate, cloud liquid water and ice), subgrid cloud-fraction field, spectral radiation fluxes, and anthropogenic
    aerosol optical depth fields, all coupled through parameterized physics packages in a global climate
    model [s:028][s:033].
  unknown: The correct mapping from grid-box relative humidity and lapse-rate structure to subgrid cloud
    fraction, and the resulting top-of-atmosphere radiation budget and effective climate sensitivity,
    free of coding artifacts [s:006][s:028].
  constraints: Energy conservation must hold (no spurious energy leaks); cloud fraction must be continuous
    in [0,1] rather than binary; condensational growth must not require supersaturation; the radiation
    scheme must handle fractional clouds consistently with the cloud-fraction field [s:006][s:028][s:034].
  objective: Produce a top-of-atmosphere radiation budget and climate response consistent with observed
    instrumental warming and IPCC AR5 aerosol forcing estimates, while eliminating state-dependent artificial
    feedbacks from coding errors [s:007][s:042].
  regime: Global-scale, coarse-resolution (T63) atmospheric general circulation with parameterized subgrid
    cloud and convection processes, operating under present-day and anthropogenically perturbed CO₂ concentrations
    [s:016][s:020].
  invariants: Total energy of the climate system must be conserved across all parameterization packages;
    cloud fraction must remain in [0,1]; the reference-humidity rescaling must be monotonic in the lapse-rate
    ratio and reduce to unity (no rescaling) when Γ/Γ_d ≥ 0.25 [s:006][s:030].
failed_attempts:
- approach: Binary cloud-fraction criterion requiring both relative-humidity threshold and positive condensate
    (ECHAM6.1 default)
  operator_class: prior_heuristic
  failure_class: discontinuity_or_nondifferentiability
  why_it_failed: Requiring positive cloud liquid water plus ice as a second criterion for cloud formation
    meant new clouds could only appear when supersaturation occurred, forcing cloud fraction into a binary
    0/1 distribution and creating a circular dependency where no condensate meant no cloud and no cloud
    meant no condensational growth pathway [s:028].
  span: s:028
- approach: Gridbox-mean relative humidity as sole predictor of marine stratocumulus cloud fraction
  operator_class: prior_heuristic
  failure_class: expressiveness_bottleneck
  why_it_failed: The gridbox mean relative humidity near subsidence inversions is not a good predictor
    of actual cloud fraction, and the coarse vertical resolution could not capture thin stratocumulus
    decks and cloud-top mixing processes, leaving marine stratocumulus persistently underrepresented [s:029].
  span: s:029
- approach: Compensating coding errors in cloud, convection, and turbulence parameterizations left undetected
  operator_class: prior_heuristic
  failure_class: non_identifiability_or_confounding
  why_it_failed: Multiple large coding errors partially cancelled each other, making it nearly impossible
    to isolate whether observed model nonlinearities (e.g., Heinemann et al. 2009, Meraner et al. 2013)
    were genuine physical responses or artifacts, and the energy leaks introduced state-dependent artificial
    feedbacks [s:006].
  span: s:006
- approach: Inconsistent treatment of fractional cloudiness in the radiation scheme
  operator_class: prior_heuristic
  failure_class: ill_conditioning
  why_it_failed: The old radiation scheme could not properly handle fractional cloud cover, producing
    an inconsistent coupling between the cloud-fraction field and radiative transfer that compounded the
    energy-leak problem [s:025][s:033].
  span: s:033
operator_interface:
  requires:
  - A coupled system where two or more interlocking sub-modules share a circular dependency (output of
    A gates input of B, and output of B gates input of A)
  - A diagnostic threshold criterion that forces a discrete/binary output when a continuous output is
    physically correct
  - A regime-detection signal (e.g., lapse-rate ratio) that can gate a context-dependent rescaling
  produces:
  - A continuous-valued output from a formerly binary-gated sub-module
  - A corrected energy/radiation budget free of state-dependent artificial feedbacks
  - A regime-adaptive rescaling that activates only under physically identified conditions
  conflicts_with:
  - Systems where the binary/discrete output is genuinely correct and the continuous relaxation introduces
    spurious intermediate states
  - Contexts where the regime-detection signal is noisy or unavailable, causing the rescaling to activate
    in wrong regimes
operator_card:
  operator_class: unclassified_novel
  proposed_operator_class: circular_dependency_decoupling_with_regime_gated_rescaling
  abstract_form: 'Break a circular gating dependency between two coupled sub-modules by restricting a
    positivity/existence check to the downstream consumer only, then apply a regime-gated linear rescaling
    to a diagnostic threshold so that a formerly binary output becomes continuous and context-adaptive.

    '
  before_state: 'Two sub-modules A and B are coupled such that A''s output gates B''s input and B''s output
    gates A''s input, creating a circular dependency. A diagnostic threshold criterion forces a binary
    (0/1) output distribution. Multiple compensating errors across sub-modules produce a net energy leak
    whose magnitude varies with system state, creating an artificial state-dependent feedback.

    '
  obstacle: 'The circular gating dependency prevents either sub-module from activating independently:
    no condensate means no cloud, and no cloud means no condensational growth pathway. The binary threshold
    forces a discrete output where continuous subgrid-scale behavior is physically correct. Compensating
    errors across multiple sub-modules mask each other, making it impossible to isolate whether observed
    nonlinearities are physical or artifactual.

    '
  transformation: '(1) Decouple: restrict the positivity/existence check from the gating sub-module to
    the downstream consumer only, so the upstream sub-module responds continuously to its driving variable
    without waiting for the downstream to confirm. (2) Rescale: introduce a regime-detection signal (e.g.,
    a dimensionless ratio below a critical value) that activates a linear rescaling of the diagnostic
    threshold, mapping a bounded interval [η_min, 1] onto the threshold so that the formerly binary output
    becomes continuous and regime-adaptive. (3) Audit: systematically correct interlocking errors across
    all sub-modules simultaneously, since compensating errors prevent isolated fixes from being validated.

    '
  invariant_exploited: 'The physical existence of a subgrid-scale quantity (e.g., partial cloudiness)
    does not require the grid-box-mean of a derived quantity (e.g., condensate) to exceed zero; the two
    are related but not logically equivalent at subgrid resolution. The regime-detection signal (lapse-rate
    ratio) provides a physically meaningful partition that allows a single rescaling parameter to smoothly
    interpolate between no-rescaling (neutral stability) and maximal-rescaling (strong inversion).

    '
  cost_paid: 'Simultaneous correction of multiple interlocking sub-modules requires a full re-tuning and
    re-spin-up of the coupled system, since previously tuned parameters were compensating for errors.
    The regime-gated rescaling introduces two new free parameters (the minimum threshold η_min and the
    regime-detection cutoff) that require empirical calibration. The Monte Carlo sampling for subgrid
    heterogeneity adds stochastic variance to the radiation calculation.

    '
  preconditions:
  - A circular gating dependency exists between at least two sub-modules where each gates the other
  - A diagnostic threshold forces a discrete/binary output where continuous subgrid behavior is physically
    correct
  - A regime-detection signal is available that cleanly partitions the domain into rescaling and non-rescaling
    regions
  - Multiple compensating errors can be identified and corrected simultaneously (not in isolation)
  failure_modes:
  - If the regime-detection signal is noisy or ambiguous near its cutoff, the rescaling activates discontinuously,
    introducing spurious jumps in the output
  - If compensating errors are not fully identified, partial correction can worsen the net bias by removing
    one error without removing its compensating partner
  - If the decoupled sub-module's continuous output is fed back into the formerly-gating sub-module without
    damping, oscillatory instabilities can arise from the now-uncoupled feedback loop
  - The rescaling parameters calibrated for one regime may not transfer to a different regime without
    re-calibration, limiting generalizability
sources:
- id: PMC-7386935
  title: Developments in the MPI‐M Earth System Model version 1.2 (MPI‐ESM1.2) and Its Response to Increasing
    CO 2
  url: https://doi.org/10.1029/2018ms001400
solves:
- P-developments-in-the-mpi-m-earth-system-model-version-1-2
uses:
- threshold-decoupling
- reference-humidity-rescaling
- monte-carlo-column-sampling
- compensating-error-audit
breaks_obstacle:
- binary-cloud-fraction-coupling
- compensating-coding-errors-masking-feedback
- subgrid-cloudiness-underrepresentation
depends_on: []
combines_with: []
provenance:
  memory_snapshot_sha: b3879250816b
  domain_engineer:
    role: eng-07
    exec_on: eng-07
    box: BoxB
    port: '19007'
    tok_s: 59.18
  clarity_editor:
    role: eng-08
    exec_on: eng-01
    box: BoxA
  operator_normalizer:
    role: eng-10
    exec_on: eng-07
    box: BoxB
  intake_triage:
    role: eng-11
    exec_on: eng-01
    box: BoxA
  faithfulness_auditor:
    role: eng-18
    exec_on: eng-05
    box: BoxB
    score: 5
  blind_critic:
    role: eng-16
    exec_on: eng-05
    box: BoxB
    score: 4
---

## 0. One-Sentence Insight & The Trick

- **What Was Getting In The Way:** A cluster of large but partly compensating coding errors in cloud, convection, and turbulence parameterizations, combined with a cloud-fraction scheme that forced a binary 0/1 distribution and inhibited new cloud formation unless supersaturation occurred, all of which produced energy leaks and artificial climate feedbacks [s:006][s:028].
- **What Changed:** The authors systematically corrected coding errors, replaced the cloud-fraction criterion so that condensational growth is allowed as soon as the condensate rate is positive (not requiring full supersaturation), introduced a reference-humidity rescaling to capture marine stratocumulus under inversions, and swapped in a new radiation scheme (PSrad) with Monte Carlo Independent Column Approximation for fractional clouds [s:002][s:028][s:029][s:034].
- **What Moved:** Fractional cloud cover increased by roughly 10%, total cloud cover and cloud liquid water path rose by 1% and 4% globally, the top-of-atmosphere radiation budget decreased by 1.3 W/m², and the near-present-day anthropogenic aerosol cooling reached slightly more than −0.6 W/m² [s:028][s:031][s:042].
- **One-Sentence Insight:** Correcting interlocking coding errors and relaxing an overly strict cloud-formation threshold unlocked a more realistic cloud-radiation coupling that had been masked by compensating bugs [s:002][s:028].
- **The Trick:** Decouple the cloud-fraction criterion from the condensation scheme so that cloud fraction responds to relative humidity alone, while the condensate-positive check is reserved only for the radiation calculation [s:028].
- **Counterfactual:** Without these corrections, the model would retain energy leaks whose magnitude depends on climate state, creating artificial feedbacks that could be mistaken for real nonlinearities in climate sensitivity [s:006].

## 1. What Was the Problem?

The MPI-ESM climate model, like many complex Earth system models, suffered from a suite of large but partly compensating coding errors in its cloud, convection, and turbulence parameterizations [s:002]. These errors caused the model to leak energy — either sitting at a nonzero radiation imbalance or cooling while simultaneously having a positive imbalance — a pathology documented across many climate models [s:006]. The energy leakage was especially dangerous because its magnitude depended on the climate state, meaning it introduced an artificial feedback to climate change rather than a constant offset [s:006]. Scientists feared that previously identified nonlinearities in the model's behavior, such as those reported by Heinemann et al. (2009) and Meraner et al. (2013), were merely artifacts of these coding errors rather than genuine physical responses [s:006]. Beyond energy conservation, the model also exhibited poor representation of boundary layer clouds, inconsistent treatments of fractional cloudiness, and problems with condensational growth and cloud-radiation interactions [s:025]. The sheer complexity of models comprising hundreds of thousands of lines of code inevitably leads to programming errors that are hard to detect [s:006].

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)

The core bottleneck was a deeply coupled set of interlocking problems in the cloud parameterization. In ECHAM6.1, cloud fraction was computed diagnostically from relative humidity exceeding a threshold, but a second criterion — requiring positive cloud liquid water plus ice — meant that new cloud formation was inhibited unless supersaturation occurred in the grid box [s:028]. This forced a binary distribution of cloud fraction, preferring values of 0 or 1, which is physically unrealistic for subgrid-scale cloudiness [s:028]. The problem was compounded because cloud fraction served as a weighting factor in the condensation scheme itself, creating a circular dependency: no condensate meant no cloud, and no cloud meant no condensational growth pathway [s:028]. Marine stratocumulus clouds — abundant below subsidence inversions in tropical and subtropical upwelling regions — were persistently underrepresented because the gridbox mean relative humidity near inversions is not a good predictor of actual cloud fraction, and the coarse vertical resolution could not capture the thin stratocumulus decks and cloud-top mixing processes [s:029]. Meanwhile, energy leaks from multiple compensating errors made it nearly impossible to isolate whether model nonlinearities were physical or artifactual [s:006].

## 3. What Solution Worked

The solution was a multi-pronged correction strategy applied simultaneously across the atmospheric physics package [s:002][s:025]. First, the cloud-fraction criterion was decoupled from the condensation scheme: the requirement that condensate be positive was moved exclusively to the radiative transfer calculation, while the relative-humidity threshold alone governs condensational growth, allowing clouds to form at subgrid scales without requiring supersaturation [s:028]. Second, a reference-humidity rescaling was introduced for marine stratocumulus: in the boundary layer over ocean where the temperature lapse rate drops below 25% of the dry adiabatic rate, the relative humidity is divided by a reference value η_ref (ranging from 0.7 to 0.95), so that cloud fraction reaches 1 at relative humidity as low as 70% under strong inversions [s:030]. Third, the radiation scheme was replaced with PSrad, which uses the RRTMG gas optics and treats fractional cloudiness via the Monte Carlo Independent Column Approximation, resolving the earlier inconsistent treatment of fractional clouds in radiation [s:033][s:034]. Fourth, anthropogenic aerosol radiative effects were updated with the MACv2-SP parameterization, which prescribes aerosol optical depth and includes a Twomey cloud-droplet effect [s:037][s:040].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)

1. **Decouple cloud fraction from condensation:** By restricting the condensate-positive check to the radiation scheme only, the model allows cloud fraction to respond to relative humidity exceeding the threshold η_crit without waiting for supersaturation, producing a substantial increase in fractional cloud cover of the order of 10% [s:028].
2. **Introduce reference-humidity rescaling for inversions:** In the height range 300 m to 2 km over ocean, where the lapse rate ratio Γ/Γ_d ≤ 0.25, the relative humidity is rescaled by η_ref computed from η_sc = 0.7, so that cloud fraction reaches unity at relative humidity as low as 70% under real temperature inversions, applied only in the model layer beneath the inversion [s:030].
3. **Replace radiation scheme with PSrad:** The new scheme uses 140 quasi-monochromatic spectral integration points in 16 longwave bands and 112 points in 14 shortwave bands via the correlated-k approach, and treats fractional cloudiness through Monte Carlo Independent Column Approximation with subcolumns sampled consistent with cloud fraction at each level [s:033][s:034].
4. **Add MACv2-SP anthropogenic aerosol forcing:** Nine pairs of rotated Gaussian plumes approximate the spatial distribution of anthropogenic aerosol optical depth, scaled by CMIP6 emission inventories, with a Twomey effect parameterized through a factor η_N multiplying background cloud-droplet number concentration in radiation only [s:037][s:040][s:041].
5. **Verify energy conservation and climate response:** The corrected model was tuned to match observed instrumental-record warming, and the resulting anthropogenic aerosol cooling of slightly more than −0.6 W/m² is consistent with IPCC AR5 best estimates [s:007][s:042].

## 5. Concrete Walkthrough / Core Equation

The reference-humidity rescaling for marine stratocumulus cloud formation provides a clean algebraic identity to verify. When the lapse-rate ratio Γ/Γ_d falls below 0.25, the reference humidity η_ref is computed according to the formula described in [s:030], with η_sc = 0.7 setting the lower bound. The cloud fraction reaches 1 when the rescaled relative humidity η/η_ref exceeds the threshold η_crit. Below, we verify that at the extreme case of a real temperature inversion (Γ ≥ 0, so Γ/Γ_d ≤ 0), the formula yields η_ref = η_sc = 0.7, and that cloud fraction equals 1 at η = 0.7 as stated in the paper. [d:toy_check]

```python
# [d:toy_check]
import numpy as np

# Parameters from [s:030]
eta_sc = 0.7  # scaling parameter setting lower bound of eta_ref

# Case 1: Real temperature inversion (Gamma >= 0), so Gamma/Gamma_d <= 0
# The formula reduces to eta_ref = eta_sc
Gamma_over_Gamma_d = 0.0  # extreme inversion
eta_ref_extreme = eta_sc + (1.0 - eta_sc) * (Gamma_over_Gamma_d / 0.25)
assert np.isclose(eta_ref_extreme, 0.7), "Extreme inversion should give eta_ref = 0.7"

# Case 2: Lapse rate ratio at threshold boundary (Gamma/Gamma_d = 0.25)
# eta_ref should equal 1.0 (no rescaling)
Gamma_over_Gamma_d_boundary = 0.25
eta_ref_boundary = eta_sc + (1.0 - eta_sc) * (Gamma_over_Gamma_d_boundary / 0.25)
assert np.isclose(eta_ref_boundary, 1.0), "At boundary, eta_ref should be 1.0"

# Case 3: Cloud fraction reaches 1 when eta = eta_ref (rescaled RH = 1)
eta_test = 0.7  # relative humidity equals eta_ref at extreme inversion
rescaled_eta = eta_test / eta_ref_extreme
assert np.isclose(rescaled_eta, 1.0), "Rescaled RH should be 1.0, giving f_cld = 1"

# Case 4: Verify monotonicity — eta_ref increases as Gamma/Gamma_d increases
ratios = np.linspace(0.0, 0.25, 10)
eta_refs = eta_sc + (1.0 - eta_sc) * (ratios / 0.25)
assert np.all(np.diff(eta_refs) > 0), "eta_ref must increase monotonically"
assert np.isclose(eta_refs[0], 0.7) and np.isclose(eta_refs[-1], 1.0)
```

## 6. Verification & Where It Breaks

The corrected MPI-ESM1.2 was verified through multiple checks. The model was tuned to match observed instrumental-record warming as an explicit development target, ensuring energy conservation and reducing artificial feedbacks [s:007]. The anthropogenic aerosol effective radiative forcing from atmosphere-only simulations yields a near-present-day cooling of slightly more than −0.6 W/m², consistent with the IPCC AR5 best estimate and slightly stronger than the −0.50 W/m² found by Fiedler et al. (2017) for 2005 [s:042]. The marine stratocumulus fix produces globally coherent changes: total cloud cover increases by 1%, cloud liquid water path by 4%, and the top-of-atmosphere radiation budget decreases by 1.3 W/m², with a net atmospheric cooling of 0.4 W/m² driven largely by longwave cloud radiative cooling of 0.5 W/m² [s:031]. However, the model has known limitations. The HR and CR configurations were tuned and spun up in earlier model versions and require new spin-up and possibly fine-tuning when used with MPI-ESM1.2 boundary conditions and the ocean mixing bug fix [s:016]. The ER configuration is not tuned or spun up to the same standard, leaving users to deal with drifts from ocean disequilibrium [s:020]. The Twomey effect parameterization uses a simplified background aerosol that is independent from the natural aerosol climatology, which is a known simplification [s:040]. Finally, the Monte Carlo Spectral Integration feature of PSrad, while computationally attractive, was not enabled in the base simulations because its error depends on sparsity regardless of whether it is in time or spectral space [s:036].
