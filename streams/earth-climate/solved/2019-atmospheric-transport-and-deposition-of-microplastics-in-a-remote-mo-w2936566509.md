---
schema_version: '2.1'
id: W2936566509
kind: solved_problem
title: Atmospheric transport and deposition of microplastics in a remote mountain
  catchment
year: 2019
streams:
- earth-climate
solved_by: Human
epistemic_status: replicated
distillation_status: trusted
source_tier: A
license: OA-Verified
source_sha256: 54b5a668fde89f4d6f944caa65bb06f21592bfd9f946e155bac50d6f34a9488a
one_sentence_insight: Microplastics travel through the atmosphere up to 95 km and
  deposit as fallout in remote, pristine mountain regions far from any direct local
  source.
the_trick: Deploy passive open-atmosphere deposition collectors in a remote, low-emission
  mountain environment, then identify captured particles via µRaman spectroscopy and
  trace their origins using settling-velocity back-trajectory calculations and Hysplit4
  modelling. This combination proves that atmospheric transport—not just river or
  ocean pathways—delivers microplastics to environments previously considered pristine.
counterfactual: Without remote, source-specific atmospheric sampling beyond intra-city
  studies, the direct atmospheric fallout pathway of microplastics to remote areas
  would have remained unevidenced, leaving only river and ocean transport as recognized
  contamination vectors.
enabling_conditions:
- Remote sampling site (Bernadouze, 1425 m, Pyrenees) with negligible local plastic
  emission sources
- Passive open-atmosphere deposition collectors capturing both dry and wet fallout
  over multi-month periods
- µRaman spectroscopic polymer identification confirming particle composition (PS,
  PE, PP)
- Simple settling-velocity calculation combined with Hysplit4 back-trajectory modelling
  for transport distance estimation
- Meteorological correlation analysis linking wind speed and rainfall intensity to
  deposition events
problem_structure:
  objects: Microplastic particles (fragments, fibres, films; 1–5000 µm) of varying
    polymer types (PS, PE, PP), atmospheric deposition fluxes, meteorological variables
    (wind speed, rainfall intensity, planetary boundary layer depth), and particle
    settling velocities.
  unknown: Whether and how far microplastics are transported atmospherically to remote
    environments, the deposition rate, the polymer composition of deposited particles,
    and the source regions contributing to atmospheric fallout.
  constraints: Sampling limited to five months with variable durations (12–41 days
    per sample); no local emission sources to confound results; particle identification
    requires spectroscopic confirmation; simple settling model omits convective mixing
    and advection that Hysplit4 captures.
  objective: Provide unequivocal evidence of direct atmospheric fallout of microplastics
    in a remote area and quantify transport distances, deposition rates, and polymer
    composition.
  regime: Regional-to-continental atmospheric transport scale (up to 95 km), mid-latitude
    mountain boundary layer dynamics, particle sizes from 1 µm to 5000 µm, low-concentration
    remote environment.
  invariants: Polymer identity of captured particles is conserved through atmospheric
    transport; particle size distribution follows known patterns (fragments ≤50 µm,
    fibres 200–700 µm); deposition correlates with wind speed >1 m/s and maximum rainfall
    intensity.
failed_attempts:
- approach: Intra-city atmospheric microplastic studies limited to Paris and Dongguan
    mega-cities
  operator_class: prior_heuristic
  failure_class: missing_observable
  why_it_failed: Prior research was confined to two mega-city studies that could not
    distinguish local urban contamination from genuine long-range atmospheric transport,
    leaving remote areas unsampled and the atmospheric fallout pathway to pristine
    environments unevidenced.
  span: s:001
- approach: Source-specific and remote atmospheric sampling beyond intra-city deposition
  operator_class: prior_heuristic
  failure_class: missing_observable
  why_it_failed: Determination of atmospheric microplastics beyond intra-city deposition
    required source-specific and remote atmospheric sampling, which had simply not
    been conducted, making it impossible to confirm whether microplastics could reach
    remote areas through atmospheric pathways.
  span: s:003
- approach: Simple meteorological correlation analysis without remote sampling context
  operator_class: prior_heuristic
  failure_class: non_identifiability_or_confounding
  why_it_failed: Initial correlation analysis did not indicate any strong, significant
    correlations between plastic type and recorded meteorology, suggesting no simple
    meteorological mechanism drives specific or preferential plastic deposition when
    local contamination confounds the signal.
  span: s:008
operator_interface:
  requires:
  - A remote sampling site with negligible local emission sources (low local population
    density, distance from industrial centres)
  - Passive open-atmosphere deposition collectors with known sampling area and exposure
    duration
  - Spectroscopic identification capability to confirm target particle class (not
    just morphological presence)
  - Meteorological time-series (wind speed, direction, rainfall intensity, boundary-layer
    depth) co-registered with sampling windows
  - A deterministic settling-velocity estimate for the target particle class within
    the relevant boundary-layer regime
  produces:
  - Unequivocal evidence of long-range atmospheric transport of a specific particle
    class to a remote site
  - First-order horizontal transport distance estimates via settling-time × wind-speed
    identity
  - Back-trajectory source-area bounding (up to ~95 km in this case)
  - Correlation structure between meteorological drivers and deposition flux
  conflicts_with:
  - Sampling duration too short to resolve seasonal or episodic deposition patterns
  - Local emission sources present within the back-trajectory radius, confounding
    source attribution
  - Target particle class has settling velocity comparable to boundary-layer turbulent
    mixing velocity (particles remain suspended indefinitely)
operator_card:
  operator_class: unclassified_novel
  proposed_operator_class: remote_sink_attribution_via_passive_collection_and_back_trajectory
  abstract_form: 'Deploy passive collectors at a site with negligible local sources,
    identify and quantify deposited particles via spectroscopic confirmation, then
    combine deterministic settling-velocity transport estimates with meteorological
    back-trajectory modelling to attribute observed deposits to distant sources.

    '
  before_state: 'A contaminant pathway is hypothesized to deliver particles from distant
    sources to a remote region, but no direct observational evidence exists; prior
    sampling is confined to source-proximal urban environments, making it impossible
    to distinguish local generation from long-range transport.

    '
  obstacle: 'The absence of sampling sites in low-emission remote regions means that
    any detected particles could be attributed to local sources or resuspension, and
    no independent evidence of a long-range atmospheric delivery mechanism can be
    established.

    '
  transformation: '(1) Select a remote site with quantifiably low local emission density.
    (2) Deploy passive open-atmosphere collectors over extended periods to accumulate
    both dry and wet deposition. (3) Apply spectroscopic identification to confirm
    particle class beyond morphological suspicion. (4) Compute settling time as boundary-layer
    depth divided by settling velocity, then multiply by event wind speed to obtain
    a first-order transport distance. (5) Run Lagrangian back-trajectory modelling
    incorporating convective mixing and advection to extend and bound the source region.

    '
  invariant_exploited: 'The deterministic identity transport_distance = (boundary_layer_depth
    / settling_velocity) × wind_speed, which factorises vertical settling and horizontal
    advection into independent multiplicative components under steady-state boundary-layer
    assumptions.

    '
  cost_paid: 'Long sampling durations (months) required for sufficient accumulation;
    spectroscopic identification is particle-by-particle and labor-intensive; the
    simple settling calculation neglects updraft, convective mixing, and advection
    (requiring a separate trajectory model); back-trajectory resolution is limited
    by meteorological reanalysis data resolution; source attribution cannot reach
    beyond ~95 km without higher-resolution modelling.

    '
  preconditions:
  - Remote site with negligible local emission sources of the target particle class
  - Passive deposition collectors with known and fixed sampling area
  - Spectroscopic (not merely morphological) identification capability for the target
    particle class
  - Co-registered meteorological data (wind speed, direction, precipitation, boundary-layer
    depth) over the sampling period
  - A reasonable settling-velocity estimate for the target particle size range within
    the planetary boundary layer
  failure_modes:
  - If local sources exist within the back-trajectory radius, source attribution becomes
    ambiguous
  - If sampling duration is too short relative to deposition frequency, statistical
    power is insufficient to distinguish signal from noise
  - If particle settling velocity is comparable to turbulent mixing velocity in the
    boundary layer, particles remain suspended and the deterministic settling identity
    breaks down
  - If meteorological reanalysis data lacks sufficient spatial or temporal resolution,
    back-trajectory endpoints are unreliable
  - If the target particle class is morphologically ambiguous and spectroscopic confirmation
    is unavailable, false-positive identification inflates deposition estimates
sources:
- id: W2936566509
  title: Atmospheric transport and deposition of microplastics in a remote mountain
    catchment
  url: https://doi.org/10.1038/s41561-019-0335-5
solves:
- P-atmospheric-transport-and-deposition-of-microplastics-in
uses:
- passive-open-atmosphere-deposition-collection
- spectroscopic-polymer-identification
- settling-velocity-back-trajectory-modelling
breaks_obstacle:
- absence-of-remote-sampling-evidence-for-atmospheric-contaminant-pathway
- inability-to-distinguish-local-from-distant-source-contamination
depends_on: []
combines_with:
- W1485504984
provenance:
  memory_snapshot_sha: e71dd9a14667
  domain_engineer:
    role: eng-07
    exec_on: eng-08
    box: BoxC
    port: '19008'
    tok_s: 54.85
  clarity_editor:
    role: eng-08
    exec_on: eng-12
    box: BoxD
  operator_normalizer:
    role: eng-10
    exec_on: eng-17
    box: BoxE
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
    exec_on: eng-16
    box: BoxE
    score: 5
experimental_model: physical_or_computational_experiment
---

## 0. One-Sentence Insight & The Trick

- **One-Sentence Insight:** Microplastics are transported through the atmosphere over distances of up to 95 km and deposited as fallout in remote, sparsely inhabited mountain regions far from any direct local source [s:002].
- **The Trick:** Combine passive open-atmosphere deposition collectors with µRaman spectroscopic polymer identification and simple settling-velocity back-trajectory modelling to prove that atmospheric transport—not just river or ocean pathways—delivers microplastics to pristine environments [s:003][s:010].
- **Counterfactual:** Without source-specific and remote atmospheric sampling beyond intra-city studies, the direct atmospheric fallout pathway of microplastics to remote areas would have remained unevidenced, leaving only river and ocean transport as recognized vectors [s:003].

## 1. What Was the Problem?

Plastic litter is an ever-increasing global issue, with 335 million tonnes of plastic manufactured globally in 2016 [s:002]. Microplastics had been shown to reach oceans via river transport on a global scale, but outside two mega-cities—Paris and Dongguan—there was a lack of information on atmospheric transport and deposition of microplastics [s:001]. The critical gap was whether microplastics could reach and affect remote, sparsely inhabited areas through atmospheric transport rather than solely through aquatic pathways [s:002]. Plastic waste degrades over time into microplastic (5 mm–1 µm) and nanoplastic (<1 µm) particles, and approximately 10% of created plastics enter the ocean annually [s:002]. The problem was to provide unequivocal evidence of direct atmospheric fallout of microplastics in a remote area, demonstrating a previously unconfirmed contamination pathway [s:003].

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)

Prior research on atmospheric microplastics was limited to two mega-city studies—Paris and Dongguan—which primarily focused on microplastic fibres in urban environments [s:001][s:009]. Determination of atmospheric microplastics beyond intra-city deposition required source-specific and remote atmospheric sampling, which had not been conducted [s:003]. The Pyrenees mountainous regions are anecdotally considered pristine wilderness due to limited development, difficulty of human access, and distance from major populations or industrial centres [s:003]. Without remote sampling sites, it was impossible to distinguish local urban contamination from genuine long-range atmospheric transport [s:003]. Additionally, the complexity of plastic composition—varying polymer types, shapes, and sizes—meant that initial correlation analysis did not indicate any strong, significant correlations between plastic type and recorded meteorology, suggesting no simple meteorological mechanism drives specific or preferential plastic deposition [s:008].

## 3. What Solution Worked

The research team deployed two independent atmospheric deposition collectors at the Bernadouze meteorological station (1425 m a.s.l.) in the Vicdessos catchment, Mid-Pyrenees mountains, south-west France [s:003]. They used a Palmex Rain Sampler (RS1) with a sampling area of 0.014 m² and a NILU Particulate Fallout Collector with a sampling area of 0.03 m², both open to the atmosphere [s:019]. Samples were collected over five months (November to March, 2017–2018) and processed through gentle chemical digestion with zinc chloride at 1.6 g/ml density, followed by µRaman spectroscopy for polymer identification [s:021]. Local-to-regional transport was analysed using two methods: a simple MP settling calculation using settling velocity, event wind speed and direction, and planetary boundary layer depth, and short-duration Hysplit4 back-trajectory modelling [s:010]. This combined approach provided unequivocal evidence of direct atmospheric fallout of microplastics in a remote mountain area [s:003].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)

1. **Site selection in a remote, low-emission environment** ensured that any detected microplastics must have been transported atmospherically from distant sources, not generated locally [s:003].
2. **Passive open-atmosphere deposition collectors** captured both dry and wet (rain and snow) fallout over extended sampling periods of 12, 19, 34, 41, and 34 days respectively [s:019].
3. **µRaman spectroscopic analysis** confirmed fragments, fibres, and films as plastic, identifying PS, PE, and PP as the three greatest contributors to atmospheric fallout at this location [s:008][s:007].
4. **Meteorological correlation analysis** showed that wind speeds >1 m/s correlated strongly with MP deposition (r>0.8, p<0.05), and maximum rainfall intensity showed a strong positive correlation (r>0.9, p<0.05), suggesting rain, snow, and wind events drive MP deposition [s:005].
5. **Particle size analysis** revealed the majority of identified MP fragments fell ≤50 µm, with fibres predominantly between 200–700 µm (47%), consistent with previous urban studies [s:006][s:007].
6. **Settling velocity calculations** using 0.1 m/s settling velocity for 600 m a.g.l. planetary boundary layer depth provided basic linear back-trajectories for MP deposited at the field site [s:010].
7. **Hysplit4 back-trajectory modelling** extended the MP transport trajectories and source area to 60 km east, 75 km west, south, and 95 km north of the site, incorporating localised updraft, convective mixing, and advection [s:011].
8. **Comparison with mega-city data** showed relative daily MP fibre deposition of 36(±18) fibres/m²/day ≥100 µm, comparable to mega-city average MP counts, confirming the significance of remote atmospheric delivery [s:009].

## 5. Concrete Walkthrough / Core Equation

The simple MP settling calculation estimates horizontal transport distance by combining the particle's settling velocity through the planetary boundary layer with the horizontal wind speed during transport [d:toy_check]. The settling time is the boundary layer depth divided by the settling velocity, and the transport distance is settling time multiplied by wind speed [d:toy_check]. For a particle with settling velocity 0.1 m/s in a 600 m planetary boundary layer, the settling time is 6000 seconds; at a wind speed of 2 m/s, the horizontal transport distance is 12,000 m (12 km) [d:toy_check]. This deterministic calculation provides a first-order estimate of how far atmospheric microplastics can travel before deposition [d:toy_check].

```python
# [d:toy_check]
import numpy as np

# Parameters from [s:010]
settling_velocity = 0.1        # m/s, settling velocity for 600m a.g.l. PBL
pbl_depth = 600.0              # m, planetary boundary layer depth
wind_speed = 2.0               # m/s, minimum wind event threshold from [s:004]

# Core settling-transport identity
settling_time = pbl_depth / settling_velocity          # seconds
transport_distance = settling_time * wind_speed        # metres

# Verify: settling_time = 600 / 0.1 = 6000 s
assert settling_time == 6000.0, f"Expected 6000 s, got {settling_time}"

# Verify: transport_distance = 6000 * 2 = 12000 m
assert transport_distance == 12000.0, f"Expected 12000 m, got {transport_distance}"

# Verify identity: transport_distance = pbl_depth * wind_speed / settling_velocity
assert transport_distance == pbl_depth * wind_speed / settling_velocity
```

## 6. Verification & Where It Breaks

The study provides unequivocal evidence of direct atmospheric fallout of microplastics in a remote Pyrenean mountain location, with MP fragments, fibres, and films confirmed through µRaman analysis in all atmospheric deposition samples collected [s:003][s:004]. The dataset is acknowledged as limited, with sample durations of 12, 19, 34, 41, and 34 days over five months [s:005][s:019]. The back-trajectory analysis falls short of reaching the more densely populated and industrialised areas likely to be significant MP emission sources such as Toulouse (population ~466,000), Barcelona (population 1.6 million), and Zaragoza (population ~661,000) [s:011]. The simple settling calculation does not include localised updraft, convective mixing, and advection, which the Hysplit4 model captures to extend transport distances [s:010][s:011]. The authors recommend further monitoring using separate dry and wet deposition sampling equipment to advance understanding of precipitation influence on atmospheric MP deposition and wind trajectory impact on quantity and composition [s:012]. The dataset does not support long-range transport analysis due to the sampling time-step, and MP emissions are unlikely to be limited to local sources (<100 km) due to low local population density [s:011].
