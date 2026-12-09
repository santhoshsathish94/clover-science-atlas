---
schema_version: '2.1'
id: W2128251347
kind: solved_problem
title: Theoretical basis of some empirical relations in seismology
year: 1975
streams:
- earth-climate
solved_by: Human
epistemic_status: replicated
distillation_status: trusted
source_tier: A
license: OA-Verified
source_sha256: a94fd8762697b4c70069b4b6967cefc4893c3ea27a0153e6ad0479dd587e5fe6
one_sentence_insight: Simple crack and dynamic dislocation models with geometric and
  dynamic similarity conditions explain the empirical scaling laws between seismic
  moment, magnitude, radiated energy, and fault dimension.
the_trick: Imposing three similarity conditions—constant aspect ratio, constant stress
  drop, and constant rupture velocity—on elastic dislocation theory for a circular
  fault yields Mo = (16/7)·Δσ·L³, which directly produces the observed 2/3 log-log
  slope between fault area and seismic moment. The dynamic dislocation model then
  connects rise time and rupture time to the surface-wave measurement period, generating
  distinct scaling regimes that reproduce all empirical magnitude-energy relations
  without ad hoc fitting.
counterfactual: Without the similarity conditions, the scaling relations between magnitude
  and moment would lack theoretical foundation and the empirical log Es ~ 1.5 Ms relation
  would remain an unexplained coincidence. Different earthquake populations would
  show no systematic stress-drop distinction, and the connection between static geological
  parameters and dynamic radiated energy would remain opaque.
enabling_conditions:
- Geometric similarity — constant aspect ratio w/L across earthquakes of different
  sizes
- Constant stress drop Δσ within a tectonic population (e.g., ~30 bars inter-plate,
  ~100 bars intra-plate)
- Dynamic similarity — constant rupture velocity divided by fault length, ensuring
  constant effective stress during rupture
- Elastic dislocation theory applicable to a circular fault geometry
- Surface-wave measurement period T₀ = 20 sec as a fixed reference timescale for magnitude
  scaling
problem_structure:
  objects: Earthquake fault planes modeled as circular cracks in an elastic half-space,
    characterized by fault radius L, slip δ, average stress σ, stress drop Δσ, rupture
    velocity v, rise time τ, and radiated energy Es.
  unknown: The functional scaling relations between seismic moment Mo, surface-wave
    magnitude Ms, radiated seismic energy Es, and fault dimension L, plus the physical
    stress-drop values for different tectonic populations.
  constraints: Elastic dislocation theory governs the source; geometric similarity
    fixes w/L; dynamic similarity fixes v/L; stress drop Δσ is constant within each
    tectonic regime; the Ms measurement period is fixed at T₀ = 20 sec.
  objective: Derive theoretical scaling exponents (e.g., Mo ~ L³, Es ~ L³, Ms ~ (2/3)
    log Mo) that reproduce the empirically observed log-log linear relations and explain
    the population-dependent stress drops.
  regime: Moderate-to-large tectonic earthquakes with fault lengths below ~100 km
    and Ms between 6 and 8, where the circular-crack approximation and constant-stress-drop
    assumption hold; breaks down for great earthquakes (L > 100 km) and very small
    events.
  invariants: Stress drop Δσ is invariant within a tectonic population; the aspect
    ratio w/L is invariant across event sizes; the log-log slope of 2/3 between fault
    area and seismic moment is invariant under the similarity conditions.
failed_attempts:
- approach: Phenomenological treatment of earthquake source parameters without connection
    to elastic dislocation theory
  operator_class: prior_heuristic
  failure_class: missing_observable
  why_it_failed: Previous work treated source parameters as descriptive labels without
    linking the static geological parameters (fault dimension, offset, stress) to
    the dynamic radiated energy through a physical theory, leaving the scaling exponents
    unexplained.
  span: s:002
- approach: Aki's statistical asperity model with correlation time and correlation
    length parameters
  operator_class: prior_heuristic
  failure_class: expressiveness_bottleneck
  why_it_failed: Aki's model introduced correlation time and correlation length as
    phenomenological replacement parameters rather than deriving them from physical
    mechanisms, so the model could fit data but could not explain why the similarity
    conditions held or predict stress drops for different tectonic regimes.
  span: s:004
operator_interface:
  requires:
  - A family of observable quantities linked by empirical power-law scaling relations
  - An underlying physical model with at least one free parameter (e.g., stress drop)
    that can be held constant across the family
  - Geometric similarity (constant aspect ratio) and dynamic similarity (constant
    velocity ratio) across the family
  produces:
  - Theoretical derivation of empirical log-log scaling exponents from first-principles
    model parameters
  - Regime boundaries where scaling breaks down, identified by comparing characteristic
    timescales to a measurement period
  - Physical interpretation of phenomenological constants (e.g., stress drop values
    for distinct sub-populations)
  conflicts_with:
  - Systems where the constant-parameter assumption (e.g., constant stress drop) is
    violated at large scales
  - Populations where geometric or dynamic similarity does not hold across the full
    range of observed sizes
operator_card:
  operator_class: problem_reduction_or_unified_interface
  abstract_form: 'A family of empirical power-law scaling relations among observable
    quantities is reduced to a single-parameter physical model by imposing geometric
    and dynamic similarity constraints, yielding theoretical exponents and regime
    boundaries from first principles.

    '
  before_state: 'Multiple empirical log-log scaling relations among observable quantities
    (e.g., energy, amplitude, size) are observed but lack mechanistic explanation;
    distinct sub-populations show different proportionality constants with no physical
    justification.

    '
  obstacle: 'Static and dynamic source parameters are known individually but their
    interrelation is unexplained; phenomenological models fit data but provide no
    mechanistic bridge between static geometry and dynamic radiated output, and scaling
    breaks down at extreme scales.

    '
  transformation: 'Impose three similarity conditions—constant aspect ratio (geometric
    similarity), constant stress drop (constant strain drop), and constant rupture-velocity-to-length
    ratio (dynamic similarity)—on a simple crack/dislocation model, then derive scaling
    exponents analytically and identify regime boundaries by comparing characteristic
    timescales (rise time, rupture time) to a fixed measurement period.

    '
  invariant_exploited: 'Constant stress drop Δσ is the key invariant: under elastic
    dislocation theory for a fixed-geometry fault, Mo ∝ Δσ · L³, so holding Δσ constant
    across the family collapses the three-parameter static description (L, δ, σ) to
    a single scaling exponent, and the log-log slope becomes a direct readout of the
    invariant.

    '
  cost_paid: 'The similarity assumptions (constant aspect ratio, constant stress drop,
    constant rupture velocity) are approximate; they break down at extreme scales
    where fault geometry or stress state varies systematically, requiring regime-dependent
    corrections outside the validity domain.

    '
  preconditions:
  - A family of events or systems sharing a common geometric shape (constant aspect
    ratio)
  - A physical model with a closed-form relation between a single invariant parameter
    and the observable scaling exponent
  - A characteristic measurement period or timescale against which dynamic times can
    be compared to define regimes
  failure_modes:
  - At extreme scales the constant-stress-drop assumption is violated, causing deviation
    from predicted scaling exponents
  - When the characteristic dynamic times (rise time, rupture time) cross the measurement
    period, the scaling regime changes and a single exponent no longer applies
  - If geometric similarity (constant aspect ratio) does not hold across the population,
    the area-length relation S ~ L² fails and the derived exponents are invalid
sources:
- id: W2128251347
  title: Theoretical basis of some empirical relations in seismology
  url: https://authors.library.caltech.edu/48527/
solves:
- P-theoretical-basis-of-some-empirical-relations-in-seismol
uses:
- elastic-dislocation-scaling
- geometric-similarity-constraint
- dynamic-similarity-constraint
- regime-dependent-timescale-scaling
breaks_obstacle:
- unexplained-empirical-power-law-exponents
- missing-mechanistic-link-static-to-dynamic-source-parameters
depends_on: []
combines_with: []
provenance:
  memory_snapshot_sha: 031982e74197
  domain_engineer:
    role: eng-07
    exec_on: eng-03
    box: BoxA
    port: '19003'
    tok_s: 56.05
  clarity_editor:
    role: eng-08
    exec_on: eng-07
    box: BoxB
  operator_normalizer:
    role: eng-10
    exec_on: eng-14
    box: BoxD
  intake_triage:
    role: eng-11
    exec_on: eng-14
    box: BoxD
  faithfulness_auditor:
    role: eng-18
    exec_on: eng-07
    box: BoxB
    score: 5
  blind_critic:
    role: eng-16
    exec_on: eng-14
    box: BoxD
    score: 4
experimental_model: physical_or_computational_experiment
---

## 0. One-Sentence Insight & The Trick

- **One-Sentence Insight:** Simple crack and dynamic dislocation models, combined with geometric and dynamic similarity conditions, can explain the empirical scaling relations between seismic moment, magnitude, radiated energy, and fault dimension observed for large earthquakes [s:001].
- **The Trick:** The remarkable linearity with slope 2/3 between log S and log Mo indicates constant stress drop, which follows directly from elastic dislocation theory for a circular fault where Mo = (16/7)·Δσ·L³ [s:008].
- **Counterfactual:** Without the similarity conditions (constant aspect ratio, constant strain drop, and dynamic similarity), the scaling relations between magnitude and moment would not hold, and the empirical log Es ~ 1.5 Ms relation would lack theoretical foundation [s:009].

## 1. What Was the Problem?

Seismologists had accumulated extensive empirical data showing relationships between seismic moment Mo, surface-wave magnitude Ms, radiated energy Es, and fault dimension L, but lacked a theoretical framework explaining why these relations held [s:001]. The key puzzle was the remarkably linear relation with slope 2/3 between log S (fault area) and log Mo, which implied constant stress drop but had no mechanistic explanation [s:008]. Additionally, different earthquake populations (inter-plate versus intra-plate) showed systematically different stress drops of 30 bars versus 100 bars respectively, requiring physical justification [s:001]. The problem extended to understanding why very large earthquakes (fault lengths exceeding 100 km) deviated from the standard scaling relations observed for moderate events [s:015].

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)

Previous work treated earthquake source parameters phenomenologically without connecting them to elastic dislocation theory [s:002]. The static geological parameters (fault dimension L, offset δ, and average stress σ) were known, but their dynamic relationship to radiated seismic energy remained unclear [s:002]. Aki's statistical model introduced correlation time and correlation length parameters, but these were phenomenological replacements rather than physical mechanisms [s:004]. The critical bottleneck was recognizing that simple geometric and dynamic similarity conditions—constant aspect ratio, constant strain drop, and constant effective stress—could bridge the gap between static source parameters and observed scaling laws [s:009].

## 3. What Solution Worked

The solution employed simple crack models and dynamic dislocation models with three similarity conditions: geometric similarity (constant aspect ratio w/L), constant strain drop (constant stress drop Δσ), and dynamic similarity (constant rupture velocity) [s:009]. For a circular fault, elastic dislocation theory gives Mo = (16/7)·Δσ·L³, which directly yields the observed 2/3 slope between log S and log Mo when stress drop is constant [s:008]. The dynamic dislocation model connects rise time τ and rupture time L/v to the measurement period (20 sec for Ms), producing different scaling regimes depending on whether these times are shorter or longer than the characteristic period [s:010]. This framework successfully predicts Ms ~ (2/3) log Mo ~ (2/3) log L for most earthquakes, with different scaling for very large or very small events [s:001].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)

1. **Establish geometric similarity:** Assume constant aspect ratio w/L = const, which holds for most earthquakes and allows fault area S ~ L² [s:009].

2. **Apply constant stress drop:** For a circular fault, Mo = (16/7)·Δσ·L³ from elastic dislocation theory, giving 3 log Mo = 2 log S + constant when Δσ is constant [s:008].

3. **Introduce dynamic similarity:** The condition v_r/L = const (constant rupture velocity divided by fault length) ensures constant effective stress during rupture [s:009].

4. **Connect to magnitude scaling:** Surface-wave magnitude Ms depends on the ratio of rise time τ and rupture time L/v to the measurement period T₀ = 20 sec, producing four scaling regimes based on whether these times exceed or fall below T₀ [s:010].

5. **Derive energy relation:** Using the similarity conditions, radiated energy scales as Es ~ L³, which combined with Ms ~ (2/3) log L for large earthquakes gives the empirical relation log Es ~ 1.5 Ms [s:014].

6. **Validate against data:** Earthquake data from Table 1 show stress drops of 30 bars for inter-plate events and 100 bars for intra-plate events, consistent with the theoretical predictions [s:019].

## 5. Concrete Walkthrough / Core Equation

Let's verify the fundamental scaling relation for a circular fault with constant stress drop. For a circular fault of radius L, the seismic moment is Mo = (16/7)·Δσ·L³ [s:008]. If we double the fault radius, the moment should increase by a factor of 8 (since 2³ = 8). [d:toy_check]

```python
# [d:toy_check]
import numpy as np

# Verify Mo ~ L^3 scaling for circular fault
# From equation (6): Mo = (16/7) * Δσ * L^3 [s:008]

# Test case: two faults with different radii, same stress drop
delta_sigma = 30  # bars, typical inter-plate stress drop [s:001]
L1 = 10  # km
L2 = 20  # km (doubled)

# Calculate moments (using arbitrary rigidity factor for scaling test)
mu_over_7 = 1.0  # normalization constant
Mo1 = (16/7) * delta_sigma * L1**3
Mo2 = (16/7) * delta_sigma * L2**3

# Verify scaling: Mo2/Mo1 should equal (L2/L1)^3 = 8
scaling_ratio = Mo2 / Mo1
expected_ratio = (L2 / L1)**3

assert abs(scaling_ratio - expected_ratio) < 1e-10, f"Scaling violated: {scaling_ratio} != {expected_ratio}"

# Verify log-log slope is 3: log(Mo2/Mo1) / log(L2/L1) = 3
log_slope = np.log10(Mo2 / Mo1) / np.log10(L2 / L1)
assert abs(log_slope - 3.0) < 1e-10, f"Log-log slope is {log_slope}, expected 3.0"

print(f"Verified: Mo ~ L^3 scaling holds. Ratio = {scaling_ratio:.1f}, log-log slope = {log_slope:.1f}")
```

## 6. Verification & Where It Breaks

The theoretical framework successfully explains scaling relations for most earthquakes with Ms between 6 and 8, where fault lengths are less than 100 km [s:015]. The predicted stress drops of 30 bars for inter-plate and 100 bars for intra-plate earthquakes match observational data from Table 1 [s:019]. However, the model breaks down for very large earthquakes like the 1960 Chilean, 1964 Alaskan, and 1965 Rat Island events, which show much steeper scaling with log Mo ~ 3 Ms instead of the standard log Mo ~ 1.5 Ms [s:015]. These deviations occur because fault lengths exceed 100 km, violating the assumption of constant stress drop and dynamic similarity [s:015]. The data points for these earthquakes are explicitly bracketed in Figure 4, showing they fall outside the predicted scaling relation [s:015]. Additionally, very small earthquakes with short rise times follow Ms ~ log L³ scaling rather than the Ms ~ (2/3) log L relation for moderate events [s:011].
