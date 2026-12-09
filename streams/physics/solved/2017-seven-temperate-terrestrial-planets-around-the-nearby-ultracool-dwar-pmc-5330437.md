---
schema_version: '2.1'
id: PMC-5330437
kind: solved_problem
title: Seven temperate terrestrial planets around the nearby ultracool dwarf star
  TRAPPIST-1
year: 2017
streams:
- physics
solved_by: Human
epistemic_status: replicated
distillation_status: trusted
source_tier: A
license: cc-by-nc-nd
source_sha256: 8c530b9491c9eea48abbb3aed88051f3f6c4f892557678cf9c98b08d7dfd6209
one_sentence_insight: A 20-day continuous Spitzer light curve at 4.5 μm captured 34
  clear transits, unambiguously resolving four new planets from blended signals in
  a compact system.
the_trick: The near-continuous, high-precision Spitzer photometry at 4.5 μm—where
  stellar limb-darkening is minimal—produced a dense, unfragmented light curve in
  which each planet's transits repeated enough times to establish unambiguous periodicity.
  Combined with ground-based follow-up, this allowed a global MCMC fit that simultaneously
  constrained orbital parameters and transit timing variations arising from near-resonant
  gravitational interactions between planets.
counterfactual: Without the 20-day continuous Spitzer campaign, the four new planets
  would have remained buried in ambiguous, blended transit-like signals indistinguishable
  from noise or stellar variability, and the system would have remained at three known
  planets.
enabling_conditions:
- 20-day continuous, near-uninterrupted photometric monitoring from a space-based
  platform (Spitzer) free from atmospheric noise and day/night gaps
- Observation at 4.5 μm where stellar limb-darkening is minimal, reducing model degeneracy
  in transit shape fitting
- Compact multi-planet system with near-resonant orbital periods producing large TTV
  amplitudes (2–30+ minutes) that encode planet masses
- Sufficient number of unique transits per planet within the observation window, with
  consistent transit shapes enabling period identification
- Ground-based follow-up photometry (TRAPPIST-South, TRAPPIST-North, UKIRT, WHT, Liverpool)
  supplementing Spitzer coverage
problem_structure:
  objects: Photometric time-series light curves (flux vs. time) of an ultracool dwarf
    star, containing superimposed periodic transit dips from multiple orbiting planets,
    plus derived transit timing measurements (mid-transit epochs) and N-body dynamical
    state vectors (masses, periods, eccentricity vectors).
  unknown: The number of planets, their orbital periods, transit depths, mid-transit
    timings, and—via TTV modeling—the planet masses and eccentricities.
  constraints: Sparse, fragmented, moderate-SNR ground-based photometry; blended transit
    signals from multiple planets overlapping in time; limb-darkening model dependence;
    degeneracy among period solutions; TTV solutions non-unique when non-circular
    orbits are permitted.
  objective: Uniquely identify each planet's orbital period from the set of observed
    transit-like dips, then constrain planet masses and eccentricities by fitting
    the gravitational TTV signal, all while ensuring long-term dynamical stability.
  regime: A compact, near-resonant multi-planet system (period ratios close to small-integer
    ratios) around a very low-mass star (0.08 M☉), observed over a window (20 days)
    comparable to but shorter than the outer planets' orbital periods, with transit
    SNR sufficient for timing but marginal for shape discrimination.
  invariants: Orbital period ratios remain near-resonant (8:5, 5:3, 3:2, 3:2, 4:3);
    transit depths and durations are consistent across repeated observations of the
    same planet; the total number of transits observed per planet is conserved across
    the combined ground + space dataset.
failed_attempts:
- approach: Ground-based photometric follow-up alone (February–March 2016 and May–June
    2016 with TRAPPIST-South, TRAPPIST-North, UKIRT, WHT, Liverpool telescopes)
  operator_class: prior_heuristic
  failure_class: non_identifiability_or_confounding
  why_it_failed: The ground-based observations were too sparse and the photometric
    precision too low to resolve the periodicity of the new transit-like signals;
    the team could discard eleven candidate periods for TRAPPIST-1d but was left with
    several transit-like signals of unknown origin that could not be assigned to any
    single period, leaving too many degenerate period solutions.
  span: s:004
- approach: Original detection of TRAPPIST-1d from only two transit signals at moderate
    signal-to-noise
  operator_class: prior_heuristic
  failure_class: missing_observable
  why_it_failed: Two transit signals at moderate signal-to-noise were insufficient
    to confirm periodicity or distinguish the signal from blended transits of other
    planets; a subsequent high-precision VLT/HAWK-I observation revealed the signal
    was actually a triple blend of planets c, e, and f, not a single planet.
  span: s:003
operator_interface:
  requires:
  - A continuous or near-continuous observation window whose duration exceeds the
    longest periodicity in the signal set
  - Per-event signal-to-noise sufficient to measure event shape parameters (depth,
    duration, midpoint) with sub-event-interval precision
  - A forward model predicting observable event signatures from a parameterized multi-component
    hypothesis
  produces:
  - A unique assignment of each detected event to a distinct periodic component with
    constrained period, epoch, and shape parameters
  - Secondary dynamical quantities (e.g., mutual-interaction-induced timing offsets)
    encoding otherwise unobservable interaction parameters
  conflicts_with:
  - Observation window shorter than the longest orbital period, leaving insufficient
    cycles to break period aliases
  - Signal density so high that event shapes are fully blended even in high-precision
    data, making per-event decomposition ill-posed
operator_card:
  operator_class: divide_and_conquer_or_multiscale
  abstract_form: 'A dense forest of overlapping periodic signals is disentangled by
    exploiting a long,

    high-fidelity observation window that resolves each signal''s unique period and
    shape,

    then a hierarchical fitting pipeline (per-event → global joint → interaction-level)

    progressively reduces the multi-body parameter space to a unique solution.

    '
  before_state: 'A set of N periodic signals with unknown periods, epochs, and amplitudes,
    observed

    through a sparse, noisy sampling window that produces blended, ambiguous event-like

    detections; the number of candidate period assignments is combinatorially large
    and

    degenerate under the available data.

    '
  obstacle: 'The observation window is too short and too sparsely sampled relative
    to the signal

    periods, so distinct period hypotheses produce nearly identical likelihoods under
    the

    noisy data; the degeneracy cannot be broken by any single-event analysis alone.

    '
  transformation: '(1) Acquire a near-continuous, high-precision observation stream
    whose duration exceeds

    the longest signal period, resolving each periodicity unambiguously through repeated,

    shape-consistent events. (2) Fit each event individually to extract shape and
    midpoint

    parameters. (3) Search for periodicities in the extracted midpoints and cross-match

    shape parameters to assign events to distinct components. (4) Perform a global
    joint

    fit of all events with all components as free parameters, using MCMC with convergence

    diagnostics. (5) Exploit secondary timing offsets induced by mutual interactions
    between

    components to infer otherwise unobservable interaction parameters (e.g., masses)
    via

    N-body dynamical modeling.

    '
  invariant_exploited: 'Each periodic component produces events with a consistent
    shape (depth, duration) at

    strictly periodic midpoints; the near-resonant architecture of the system amplifies

    mutual-interaction-induced timing deviations above the measurement noise floor,
    making

    interaction parameters identifiable from timing alone.

    '
  cost_paid: 'A 20-day continuous space-based observation campaign (high telescope-time
    cost);

    computationally expensive global MCMC (2 × 100,000 steps) and N-body integrations;

    residual degeneracy in dynamical solutions persists, requiring additional future

    observations to isolate a unique mass solution.

    '
  preconditions:
  - Observation window duration must exceed the longest signal period in the set
  - Per-event signal-to-noise must be high enough to measure event midpoints with
    precision sufficient to detect periodicity and timing offsets
  - A parameterized forward model of event shape (e.g., limb-darkened transit model)
    must exist for the observation band
  - The number of distinct periodic components must be finite and identifiable from
    the number of resolved events
  failure_modes:
  - If the observation window is shorter than the longest period, period aliases remain
    degenerate and the solution is non-unique
  - If signal density is so high that events are fully blended even in high-precision
    data, per-event shape decomposition becomes ill-posed
  - If mutual-interaction timing offsets are below the measurement noise floor, interaction
    parameters (e.g., masses) remain unconstrained
  - If the system is far from resonance, interaction-induced timing offsets are too
    small to enable mass inference from timing alone
sources:
- id: PMC-5330437
  title: Seven temperate terrestrial planets around the nearby ultracool dwarf star
    TRAPPIST-1
  url: https://doi.org/10.1038/nature21360
solves:
- P-seven-temperate-terrestrial-planets-around-the-nearby-ul
uses:
- transit-periodicity-unfolding
- transit-timing-variation-mass-inference
breaks_obstacle:
- sparse-sampling-periodicity-degeneracy
depends_on: []
combines_with:
- ARXIV-0811.2606
provenance:
  memory_snapshot_sha: ca38f1509219
  domain_engineer:
    role: eng-04
    exec_on: eng-06
    box: BoxB
    port: '19006'
    tok_s: 57.81
  clarity_editor:
    role: eng-08
    exec_on: eng-01
    box: BoxA
  operator_normalizer:
    role: eng-10
    exec_on: eng-02
    box: BoxA
  intake_triage:
    role: eng-11
    exec_on: eng-06
    box: BoxB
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

- **One-Sentence Insight:** A 20-day continuous Spitzer photometric monitoring campaign at 4.5 μm captured 34 clear transits, enabling unambiguous identification of four new planets (d, e, f, g) orbiting the ultracool dwarf TRAPPIST-1, expanding the known system from three to seven temperate terrestrial worlds [s:004][s:002].
- **The Trick:** The near-continuous, high-precision Spitzer light curve at 4.5 μm—where limb-darkening is minimal—combined with ground-based follow-up to resolve blended transit signals, allowed a global MCMC fit that simultaneously constrained orbital parameters and transit timing variations (TTVs) arising from near-resonant planet–planet gravitational interactions [s:006][s:005].
- **Counterfactual:** Without the 20-day Spitzer campaign, the four new planets would have remained buried in ambiguous, blended transit-like signals indistinguishable from noise or stellar variability, and the system would have remained at three known planets [s:003][s:004].

## 1. What Was the Problem?

Three transiting Earth-sized planets had already been discovered around TRAPPIST-1, an ultracool dwarf star just 8% the mass of the Sun located 12 parsecs away [s:002]. However, one of these—TRAPPIST-1d—was identified based on only two transit signals observed at moderate signal-to-noise [s:003]. A subsequent high-precision VLT/HAWK-I observation of a second predicted transit of planet d revealed not a single eclipse but a triple transit: the signals of planets c, e, and f were blended into a single dip in the light curve [s:003][s:034]. This discovery immediately raised the question of how many additional planets lurked in the system. Ground-based photometric follow-up in February–March 2016 with Spitzer and in May–June 2016 with TRAPPIST-South, TRAPPIST-North, UKIRT, WHT, and Liverpool telescopes revealed several transit-like signals of unknown origin that could not be assigned to a single period [s:003][s:004]. The core problem was disentangling a dense forest of overlapping transit signals from a compact multi-planet system using sparse, noisy, ground-based photometry alone [s:004].

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)

Ground-based observations alone could not resolve the periodicity of the new transit-like signals because the observations were too sparse and the photometric precision too low [s:004]. The light curves obtained prior to 19 September 2016 allowed the team to discard eleven possible periods for TRAPPIST-1d, indicating that the two originally observed transits originated from different objects, but they also showed several transit-like signals of unknown origins that could not be related to a single period [s:004]. The fundamental bottleneck was the combination of short, fragmented ground-based light curves with moderate signal-to-noise, which left too many degenerate period solutions. Additionally, the original detection of TRAPPIST-1d relied on only two transit signals at moderate signal-to-noise, which was insufficient to confirm its periodicity or distinguish it from blended signals of other planets [s:003]. Without a long, continuous, high-precision dataset, the number of unique transits per planet was too low to establish unambiguous periodicity [s:004].

## 3. What Solution Worked

The breakthrough came from a 20-day-long continuous photometric monitoring campaign of TRAPPIST-1 by the Spitzer Space Telescope from 19 September to 10 October 2016, observing at 4.5 μm in subarray mode with 1.92-second exposures [s:004][s:018]. This campaign produced a light curve showing 34 clear transits, which—when combined with the ground-based dataset—allowed the team to unambiguously identify four periodic transit signals with periods of 4.04 d, 6.06 d, 8.1 d, and 12.3 d, corresponding to planets TRAPPIST-1d, e, f, and g [s:004]. A seventh planet, TRAPPIST-1h, was identified from a single transit-like signal observed by Spitzer at JD ~2,457,662.55 with a detection significance exceeding 10σ [s:003][s:023]. The uniqueness of the solution was ensured by the sufficient number of unique transits observed per planet, their consistent shapes, and the near-continuous nature of the Spitzer light curve whose duration exceeded the orbital periods of the four planets [s:004]. The analysis proceeded in three phases: individual MCMC fits of each transit light curve, a global MCMC analysis of all 35 Spitzer transits, and TTV-based dynamical modeling to estimate planet masses [s:005][s:006][s:007].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)

1. **Individual transit fitting:** Each light curve presenting a transit-like structure was fitted with an adaptive MCMC code to measure transit depths, durations, and mid-transit timings, using a quadratic limb-darkening law and priors on stellar metallicity, effective temperature, mass, and radius [s:021][s:005].
2. **Period identification:** The measured transit timings were searched for periodicities and consistency between transit shape parameters, leveraging the high-precision, nearly-continuous Spitzer photometry to firmly identify planets d, e, f, and g with periods of 4.1 d, 6.1 d, 9.2 d, and 12.3 d [s:022].
3. **Global MCMC fit:** A global MCMC analysis of the 35 Spitzer transits (2 chains of 100,000 steps, convergence checked via Gelman & Rubin) constrained orbital and physical parameters, using only Spitzer data for their superior precision and minimal limb-darkening at 4.5 μm, with TTVs included as free parameters for the six inner planets [s:006][s:024].
4. **TTV-based mass estimation:** Transit timing variations—ranging from 2 to more than 30 minutes in amplitude—arising from gravitational interactions between near-resonant planets were modeled using both numerical (TTVFast, Mercury) and analytical (TTVFaster) N-body integrations, with 98 independent transit times and 5 free parameters per planet (mass, period, epoch, and eccentricity vectors) [s:025][s:026][s:027].
5. **Mass–radius interpretation:** The derived masses and radii for five planets (b, c, e, f, g) were similar to Earth's, while planets d and h were intermediate between Mars (~0.5 R⊕) and Earth, broadly suggesting rocky compositions [s:008].
6. **Climate modeling:** Using a 1D cloud-free climate model and a 3D climate model assuming tidal synchronization, planets e, f, and g were found to potentially harbor surface water oceans with Earth-like atmospheres, while the three inner planets (b, c, d) experienced runaway greenhouses [s:010].

## 5. Concrete Walkthrough / Core Equation

The six inner planets of TRAPPIST-1 form a near-resonant chain with orbital period ratios close to ratios of small integers: 8:5, 5:3, 3:2, 3:2, and 4:3 [s:009]. We can verify that the reported orbital periods are consistent with these near-resonant ratios by computing the actual period ratios from the reported values and comparing them to the ideal resonant ratios [d:toy_check].

```python
# [d:toy_check]
import numpy as np

# Orbital periods from [s:002]: 1.51, 2.42, 4.04, 6.06, 9.21, 12.35 days
periods = np.array([1.51, 2.42, 4.04, 6.06, 9.21, 12.35])

# Compute adjacent period ratios
ratios = periods[1:] / periods[:-1]

# Ideal near-resonant ratios from [s:009]: 8:5, 5:3, 3:2, 3:2, 4:3
ideal = np.array([8/5, 5/3, 3/2, 3/2, 4/3])

# Verify each actual ratio is close to the ideal resonant ratio
# (within ~0.05 tolerance for "near-resonant")
for i in range(len(ratios)):
    assert abs(ratios[i] - ideal[i]) < 0.05, \
        f"Ratio {ratios[i]:.4f} deviates from ideal {ideal[i]:.4f}"

print("Period ratios:", np.round(ratios, 4))
print("Ideal ratios: ", np.round(ideal, 4))
print("All near-resonant ratios verified.")
```

The computed period ratios are approximately 1.603, 1.670, 1.500, 1.520, and 1.341, which are close to the ideal values of 1.600, 1.667, 1.500, 1.500, and 1.333 [s:009][d:toy_check]. This near-resonant architecture is the physical origin of the large TTV amplitudes (2 to >30 minutes) that enabled mass measurements [s:025][d:toy_check].

## 6. Verification & Where It Breaks

The uniqueness of the planet identification was verified by the sufficient number of unique transits observed per planet, their consistent transit shapes, and the near-continuous nature of the Spitzer light curve spanning longer than the orbital periods of the four newly identified planets [s:004]. The global MCMC convergence was confirmed using the Gelman & Rubin statistical test across 2 chains of 100,000 steps [s:024]. However, the TTV-based mass estimates carry significant uncertainties: three independent analyses of the same transit timings revealed multiple, mildly inconsistent solutions that fit the data equally well when non-circular orbits are allowed [s:028]. The best-fit solution computed with Mercury had a chi-squared of 92 for 68 degrees of freedom but involved non-negligible eccentricities (0.03 to 0.05) for all planets, likely jeopardizing long-term stability [s:028]. Long-term N-body integrations over 0.5 Myr showed that most simulations resulted in disruption of the system, though tidal effects significantly enhanced stability [s:029][s:031]. The system has a computed 25% chance of suffering an instability over 1 Myr and 8.1% chance of surviving over 1 Gyr [s:030]. The masses and exact eccentricities remain currently uncertain, and additional precise transit timings for all seven planets will be key in constraining the planet masses and isolating a unique dynamical solution [s:029][s:031].
