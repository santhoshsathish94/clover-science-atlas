---
schema_version: '2.1'
id: PMC-3661305
kind: solved_problem
title: Use of intensity quotients and differences in absolute structure refinement
year: 2013
streams:
- materials
solved_by: Human
epistemic_status: replicated
distillation_status: trusted
source_tier: A
license: cc-by
source_sha256: a4eafdd18b155da85be6c9aa512dc591af7848cc1fbb97676973b61fcc007f7e
one_sentence_insight: Reformulating Friedel-pair intensities as quotients or differences
  refined as restraints alongside all structural parameters yields Flack parameters
  with far higher precision than conventional twin-factor refinement.
the_trick: By expressing the observed quotient Q_obs(h) as a linear function of (1
  − 2x) through structural parameters coded as restraints in TOPAS-Academic or CRYSTALS,
  the Flack parameter x is allowed to correlate with atomic coordinates, displacement
  parameters, and occupancies during full-matrix least-squares refinement. This simultaneous
  correlation captures dependencies that post-refinement methods miss, dramatically
  tightening standard uncertainties.
counterfactual: Without this reformulation, conventional refinement of x as a twin
  scale factor yields standard uncertainties ranging from 0.15 to 0.77, which is insufficient
  to establish absolute structure for any compound with Friedif_stat ≤ 36. The reduced
  χ² of conventional results was only 0.031, indicating uncertainties are overestimated
  by a factor of 5.5.
enabling_conditions:
- Both Friedel-pair intensities must exceed three times their uncertainties to avoid
  spurious quotients from weak data.
- The model quotient must be expressible as a linear function of (1 − 2x) in terms
  of structural parameters, enabling full-matrix least-squares correlation.
- Systematic errors between Friedel pairs must be small relative to overall systematic
  error for approximate cancellation to hold.
- Outlier data points with |D_obs(h)| greater than twice the maximum |D_single| must
  be identified and excluded.
problem_structure:
  objects: Friedel pairs of reflection intensities I(h) and I(−h) from a non-centrosymmetric
    crystal, their computed quotients Q_obs(h) or differences D_obs(h), and the full
    set of structural parameters (atomic coordinates, displacement parameters, occupancies)
    parameterizing the crystal model.
  unknown: The Flack parameter x, representing the fraction of the inverted structure
    present in the crystal, where x = 0 means the model has the correct absolute structure
    and x = 1 means all of the crystal is inverted. Its standard uncertainty must
    be below 0.1.
  constraints: Resonant (anomalous) scattering effects are extremely small for light-atom
    compounds (C, N, O only) at commonly available X-ray energies. Friedif_stat values
    in the range 9–36 produce conventional standard uncertainties between 0.8 and
    0.2. The quotient model must remain linear in x for the restraint formulation
    to work.
  objective: Minimize the standard uncertainty of the Flack parameter x while maintaining
    accuracy, enabling confident determination of absolute structure (u(x) < 0.1)
    for light-atom compounds.
  regime: Light-atom crystallography regime with no element heavier than oxygen, Friedif_stat
    ≤ 36 for Cu Kα radiation, where resonant scattering signal is weak relative to
    measurement noise.
  invariants: The linear relationship Q_model(h) = (1 − 2x) × Q_single(h) is exact
    by construction. The gradient of a Q-plot of Q_obs(h) against Q_single(h) through
    the origin equals (1 − 2x), providing a direct post-refinement estimate independent
    of the restraint formulation.
failed_attempts:
- approach: Hooft Bayesian post-refinement method
  operator_class: prior_heuristic
  failure_class: non_identifiability_or_confounding
  why_it_failed: The Hooft method does not formally allow the Flack parameter x to
    correlate with other structural parameters during refinement, which theoretically
    compromises the standard uncertainties obtained because confounding between x
    and coordinates or displacement parameters is ignored.
  span: s:011
- approach: Reweighting methods that up-weight data sensitive to the Flack parameter
  operator_class: prior_heuristic
  failure_class: ill_conditioning
  why_it_failed: Up-weighting Flack-sensitive data magnifies errors in intensity measurements,
    producing values of x that are precise but inaccurate — one structure saw the
    Flack parameter shift from 0.35 (12) to 0.02 (14) after removing just two poorly
    measured data points, demonstrating extreme sensitivity to outliers.
  span: s:011
- approach: Aspherical scattering factors
  operator_class: prior_heuristic
  failure_class: asymptotic_or_regime_breakdown
  why_it_failed: Aspherical scattering factors improve precision, but in most tested
    examples the improvement was too small to enable sufficiently precise absolute
    structure determination for light-atom compounds, leaving standard uncertainties
    still above the 0.1 threshold needed for confident conclusions.
  span: s:011
- approach: Conventional twin-factor refinement of x as a simple scale factor
  operator_class: prior_heuristic
  failure_class: non_identifiability_or_confounding
  why_it_failed: Conventional least-squares refinement treats x as a simple twin scale
    factor decoupled from structural parameters, yielding pessimistic uncertainty
    estimates — the reduced χ² from conventional results was only 0.031, suggesting
    uncertainties are overestimated by a factor of 5.5, and standard uncertainties
    ranged from 0.15 to 0.77.
  span: s:029
operator_interface:
  requires:
  - Paired observations indexed by a sign-reversal (inversion) symmetry, each with
    an associated measurement uncertainty
  - A forward model expressible as a linear function of a single scalar mixing parameter
    multiplied by a known per-observation sensitivity
  - Simultaneous access to symmetry-averaged and symmetry-difference data for joint
    refinement
  produces:
  - A scalar mixing parameter with standard uncertainty reduced by a factor of 5–10×
    compared to post-hoc or decoupled estimation
  - A linear diagnostic plot (observed vs. single-observation sensitivity) whose gradient
    through the origin yields an independent estimate of the mixing parameter
  conflicts_with:
  - When the symmetry-difference signal is below the measurement noise floor (extremely
    low sensitivity regime), the linear model degenerates and the parameter becomes
    unresolvable
  - When systematic errors between paired observations are not approximately equal,
    the quotient cancellation assumption fails and the estimator becomes biased
operator_card:
  operator_class: residual_or_identity_reparameterization
  abstract_form: 'Reformulate paired observations as normalized quotients or differences
    that are linear in a single scalar mixing parameter, then refine this parameter
    simultaneously with all structural parameters via joint least-squares restraints
    rather than estimating it post hoc.

    '
  before_state: 'A set of paired observations indexed by a sign-reversal symmetry,
    each carrying a small anomalous signal proportional to a scalar mixing parameter
    x, where conventional refinement treats x as a decoupled scale factor estimated
    independently of the remaining parameters.

    '
  obstacle: 'The scalar mixing parameter x is estimated post hoc or as a decoupled
    scale factor, preventing it from correlating with the remaining structural parameters
    during refinement; this yields standard uncertainties inflated by a factor of
    ~5× (reduced χ² ≈ 0.03), insufficient to resolve x when the per-observation signal
    is weak.

    '
  transformation: '(1) Express each paired observation as a normalized quotient Q_obs(h)
    = (I(h) − I(−h)) / (I(h) + I(−h)) or difference D_obs(h), canceling common systematic
    errors. (2) Write the model quotient as Q_model(h) = (1 − 2x) × Q_single(h), which
    is linear in x. (3) Encode Q_obs(h) as restraints in a joint full-matrix least-squares
    refinement alongside symmetry-averaged intensities, allowing x to refine simultaneously
    with all structural parameters (coordinates, displacement parameters, occupancies).

    '
  invariant_exploited: 'Exact linearity of the model quotient in (1 − 2x): the ratio
    Q_model / Q_single is independent of all structural parameters, so a weighted
    least-squares fit through the origin recovers the gradient (1 − 2x) directly,
    and the simultaneous refinement captures all cross-correlations between x and
    structural parameters that post-hoc methods miss.

    '
  cost_paid: 'Outlier sensitivity: quotient values from weak or noisy paired observations
    can dominate the restraint weights, requiring explicit outlier elimination (|D_obs|
    > 2 × max|D_single|) and iterative weight rescaling by 1/χ² after initial cycles;
    additionally, the approximate cancellation of systematic errors between Friedel
    pairs is only valid when the differential systematic error is small relative to
    the overall systematic error.

    '
  preconditions:
  - Paired observations exist under a sign-reversal (inversion) symmetry with measurable
    uncertainties on each member
  - The forward model for each paired observation is linear in the scalar mixing parameter
    (1 − 2x) × sensitivity(h)
  - Systematic errors between paired observations are approximately equal (differential
    systematic error ≪ overall systematic error)
  - Per-observation signal-to-noise is sufficient that quotients are not dominated
    by noise (both intensities exceed ~3× their uncertainties)
  failure_modes:
  - When the per-observation anomalous signal is extremely weak relative to noise
    (very low sensitivity regime), the quotient restraints carry no information and
    x remains imprecise
  - When differential systematic errors between paired observations are large, the
    quotient cancellation assumption breaks and x becomes biased
  - When outlier observations are not removed, a small number of high-leverage data
    points can shift x by amounts exceeding its standard uncertainty
sources:
- id: PMC-3661305
  title: Use of intensity quotients and differences in absolute structure refinement
  url: https://doi.org/10.1107/s2052519213010014
solves:
- P-use-of-intensity-quotients-and-differences-in-absolute-s
uses:
- mechanical-exfoliation-to-atomically-thin-limit
- optical-contrast-layer-identification
breaks_obstacle:
- post-hoc-parameter-decoupling-in-least-squares
- weak-signal-snr-floor-in-conventional-refinement
depends_on: []
combines_with: []
provenance:
  memory_snapshot_sha: 2378ba650344
  domain_engineer:
    role: eng-05
    exec_on: eng-07
    box: BoxB
    port: '19007'
    tok_s: 59.15
  clarity_editor:
    role: eng-08
    exec_on: eng-08
    box: BoxC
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
    exec_on: eng-02
    box: BoxA
    score: 5
experimental_model: physical_or_computational_experiment
---

## 0. One-Sentence Insight & The Trick

- **One-Sentence Insight:** Reformulating Friedel-pair intensity data as quotients or differences and refining them as restraints alongside all structural parameters yields Flack parameters with far higher precision than conventional twin-factor refinement, even for light-atom structures with no element heavier than oxygen [s:002][s:012].
- **The Trick:** By expressing the observed quotient Q_obs(h) as a linear function of (1 − 2x) through structural parameters coded as restraints in TOPAS-Academic or CRYSTALS, the Flack parameter x is allowed to correlate with atomic coordinates, displacement parameters, and occupancies during full-matrix least-squares refinement, rather than being estimated post hoc [s:035][s:022].
- **Counterfactual:** Without this reformulation, conventional refinement of x as a twin scale factor yields standard uncertainties ranging from 0.15 to 0.77, which is insufficient to establish absolute structure for any compound with Friedif_stat ≤ 36 [s:002][s:028].

## 1. What Was the Problem?

Absolute structure determination in non-centrosymmetric crystals relies on detecting small intensity differences between Friedel pairs (h and −h) caused by resonant (anomalous) scattering [s:004]. For light-atom compounds containing only C, N, and O, the resonant scattering effects are extremely small at commonly available X-ray energies, making it difficult to determine the Flack parameter with sufficient precision [s:008]. The Flack parameter x represents the fraction of the inverted structure present in the crystal, where x = 0 means the model has the correct absolute structure and x = 1 means all of the crystal is inverted [s:005]. Before any conclusions about absolute structure can be drawn, the standard uncertainty of x must be less than 0.1, even for enantiopure materials [s:006]. For compounds with Friedif_stat values in the range 9–36, conventional refinement yields standard uncertainties between 0.8 and 0.2, which is far too imprecise [s:028]. For example, l-alanine with Cu Kα radiation has a Friedif_stat of only 34, and conventional refinement gave a Flack parameter of −0.04 (27), despite excellent data quality [s:008].

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)

Several prior methods aimed at improving Flack parameter precision each carried critical limitations [s:011]. The Hooft Bayesian post-refinement method does not formally allow x to correlate with other structural parameters during refinement, which theoretically compromises the standard uncertainties obtained [s:011]. Reweighting methods that up-weight data sensitive to the Flack parameter can magnify errors in intensity measurements, producing values of x that are precise but inaccurate — one structure saw the Flack parameter shift from 0.35 (12) to 0.02 (14) after removing just two poorly measured data points [s:011]. Aspherical scattering factors improve precision, but in most tested examples the improvement was too small to enable sufficiently precise absolute structure determination for light-atom compounds [s:011]. The fundamental bottleneck is that conventional least-squares refinement treats x as a simple twin scale factor, which yields pessimistic uncertainty estimates — the reduced χ² from conventional results was only 0.031, suggesting uncertainties are overestimated by a factor of 5.5 [s:029].

## 3. What Solution Worked

The solution is to reformulate Friedel-pair information as intensity quotients Q_obs(h) or differences D_obs(h) and incorporate them into refinement as restraints coded explicitly in terms of structural parameters [s:012][s:035]. The observed quotient is defined so that systematic errors partially cancel, and the model quotient Q_model(h) is written as a linear function of (1 − 2x) in terms of atomic coordinates, displacement parameters, and occupancies [s:015][s:016]. In TOPAS-Academic, these equations are implemented as restraints alongside Friedel-averaged intensity data A_obs(h), allowing x to correlate with all other parameters during full-matrix least-squares refinement [s:022][s:035]. The same approach using difference restraints was implemented in CRYSTALS following Thompson & Watkin (2011) [s:040]. A linear Q-plot of Q_obs(h) against Q_single(h) should yield a straight line through the origin with gradient (1 − 2x), providing a direct post-refinement estimate as well [s:031]. All methods — quotient restraints, difference restraints, and post-refinement Q-plot fitting — yielded accurate and much more precise Flack parameters than conventional refinement [s:034][s:037][s:040].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)

1. **Collect data and compute Friedel-pair quotients.** For each Friedel pair, compute Q_obs(h) = (I_obs(h) − I_obs(−h)) / (I_obs(h) + I_obs(−h)), requiring both intensities to exceed three times their uncertainties to avoid spurious quotients from weak data [s:023]. Outliers with |D_obs(h)| greater than twice the maximum |D_single| are excluded [s:023].

2. **Define the model quotient as a linear restraint.** Write Q_model(h) in terms of structural parameters (atomic positions, displacement parameters, occupancies) so that it is linear in x, with the relationship Q_model(h) = (1 − 2x) × Q_single(h) [s:015][s:031]. This linearity is the key advantage over earlier nonlinear quotient formulations [s:015].

3. **Refine Friedel-averaged intensities and quotient restraints simultaneously.** Merge data in the centrosymmetric Laue group to obtain A_obs(h), then refine against both A_obs(h) and Q_obs(h) restraints in TOPAS, with initial restraint weights w_restraint(h) = 1/u²[Q_obs(h)] rescaled by 1/χ² after initial cycles [s:024][s:025].

4. **Allow x to correlate with all structural parameters.** Because the quotient restraints are coded in terms of structural parameters, the Flack parameter x refines simultaneously with coordinates, displacement parameters, and occupancies, capturing correlations that post-refinement methods miss [s:035][s:037].

5. **Validate with normal probability plots and leverage analysis.** Inspect normal probability plots of deviates to detect outliers, and use leverage analysis to confirm that influential data points drive the fit [s:025][s:033].

## 5. Concrete Walkthrough / Core Equation

Consider a toy example with three Friedel pairs where we verify the linear relationship Q_model(h) = (1 − 2x) × Q_single(h) and the gradient extraction of x from a Q-plot [d:toy_check]. Suppose the true Flack parameter is x = 0.05, so the expected gradient is (1 − 2 × 0.05) = 0.90. We construct three Q_single values and compute Q_model, then verify that a least-squares fit through the origin recovers the gradient and hence x [d:toy_check].

```python
# [d:toy_check]
import numpy as np

# Toy Friedel-pair data: Q_single values and true Flack parameter
x_true = 0.05
Q_single = np.array([0.30, 0.50, 0.70])
Q_model = (1 - 2 * x_true) * Q_single  # linear model through origin

# Least-squares fit through origin: gradient = sum(Q_model*Q_single)/sum(Q_single^2)
gradient = np.dot(Q_model, Q_single) / np.dot(Q_single, Q_single)
x_recovered = (1 - gradient) / 2

# Verify exact recovery
assert np.isclose(gradient, 0.90, atol=1e-12), f"Gradient mismatch: {gradient}"
assert np.isclose(x_recovered, 0.05, atol=1e-12), f"x mismatch: {x_recovered}"
```

The identity Q_model(h) = (1 − 2x) × Q_single(h) is exact by construction, and the least-squares gradient through the origin recovers x perfectly when the model is correct [d:toy_check]. This mirrors the Q-plot procedure described in the paper, where the gradient of the weighted best-fit line yields the Flack parameter — for l-alanine, the gradient was 0.984 (68), giving x = 0.01 (3) [s:032].

## 6. Verification & Where It Breaks

The quotient and difference restraint methods were validated on 23 crystals with no element heavier than oxygen, all with Friedif_stat of 36 or less for Cu Kα radiation [s:018]. Conventional refinement yielded standard uncertainties of the Flack parameter ranging from 0.15 to 0.77, while the quotient and difference methods achieved much higher precision, with acceptable results even for Friedif_stat as low as 12 [s:002][s:037]. For l-alanine (Friedif_stat = 34), the Q-plot method gave x = 0.01 (3), dramatically more precise than the conventional result of −0.04 (27) [s:032][s:008]. For cholestane (Friedif_stat = 9), the Q-plot yielded x = −0.02 (12), still usable though the trend is harder to discern by eye [s:033]. The method is sensitive to outliers: for data-set TWA16a, refinement without outlier elimination gave x = 0.18 (8), but removing a single outlier changed it to 0.08 (8) [s:038]. The approach breaks down when Friedif_stat is extremely low, as the resonant scattering signal becomes too weak relative to measurement noise [s:008][s:009]. Additionally, the approximate cancellation of systematic errors assumed for area-detector data is only valid when the difference in systematic errors between Friedel pairs is small relative to the overall systematic error [s:016][s:041].
