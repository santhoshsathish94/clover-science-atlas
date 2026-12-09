---
schema_version: '2.1'
id: ARXIV-1807.08816
kind: solved_problem
title: Multimessenger observations of a flaring blazar coincident with high-energy neutrino IceCube-170922A
year: 2018
streams:
- physics
solved_by: Human
epistemic_status: replicated
distillation_status: trusted
source_tier: A
license: OA-Verified
source_sha256: 7ea91be8667dbadc37784ac8892be1d6b9d43841580f949bc1227835e4ae41a4
raw_observation:
  what_was_getting_in_the_way: The only previously identified non-terrestrial neutrino sources were the
    Sun and SN 1987A, producing neutrinos millions of times lower in energy than the diffuse astrophysical
    flux, leaving the mechanisms and environments of high-energy cosmic neutrinos entirely unascertained
    [s:003].
  what_changed: The authors detected a ~290 TeV muon-neutrino whose arrival direction was consistent with
    the flaring γ-ray blazar TXS 0506+056, then launched an extensive multi-wavelength campaign spanning
    radio to very-high-energy γ-rays, and tested multiple statistical models of blazar–neutrino correlation
    against Fermi-LAT light curves of 2257 extragalactic sources [s:002][s:033].
  what_moved: Chance coincidence of the neutrino with the flare was disfavored at the 3σ level in any
    scenario where neutrino production is linearly correlated with γ-ray production or γ-ray flux variations,
    establishing blazars as strong candidate sources for at least a fraction of the observed astrophysical
    neutrinos [s:036][s:039].
one_sentence_insight: A single high-energy neutrino arriving in precise spatial and temporal coincidence
  with a flaring blazar, backed by broadband electromagnetic follow-up, can statistically reject chance
  coincidence and identify a source class for the diffuse cosmic.
the_trick: Combine a real-time neutrino alert with continuous all-sky γ-ray monitoring and multi-instrument
  electromagnetic follow-up, then evaluate multiple a posteriori correlation models against simulated
  alerts and real Fermi-LAT light curves to compute a chance-coincidence probability with look-elsewhere
  corrections [s:005][s:033][s:036]. The key mechanism is that no single correlation model is assumed
  a priori; instead, several physically motivated models (linear flux correlation, flux-variation correlation,
  VHE correlation) are tested simultaneously, and the chance-coincidence probability is computed under
  each, so the conclusion is robust to the unknown neutrino-production mechanism.
counterfactual: Without the real-time alert system and the broad multi-wavelength campaign, a single ~290
  TeV neutrino with 56.5% signalness could not be distinguished from atmospheric background, and no source
  identification would have been possible [s:013][s:005].
enabling_conditions:
- IceCube real-time alert system distributing automated notifications within 43 seconds of detection,
  enabling rapid electromagnetic follow-up [s:007]
- Continuous all-sky γ-ray monitoring by Fermi-LAT providing 9.5-year light curves for 2257 extragalactic
  sources to serve as the statistical background population [s:018][s:033]
- Broadband multi-instrument coverage from radio through VHE γ-rays, allowing contemporaneous spectral
  energy distribution assembly across nine orders of magnitude in photon energy [s:020][s:026][s:027][s:028][s:029]
- Multiple a posteriori correlation models tested with look-elsewhere corrections across all 10 public
  alerts and 41 archival events, preventing overfitting to a single assumed mechanism [s:033][s:036]
problem_structure:
  objects: A single high-energy muon-neutrino event (IceCube-170922A) with measured deposited energy and
    arrival direction; a catalog of 2257 extragalactic γ-ray sources with Fermi-LAT light curves; a set
    of simulated isotropic neutrino alerts; and a multi-wavelength electromagnetic observation campaign
    spanning radio to VHE γ-rays.
  unknown: The probability that the observed spatial and temporal coincidence between the neutrino and
    TXS 0506+056 arose by chance, evaluated under multiple correlation models between neutrino and γ-ray
    production.
  constraints: The individual neutrino event has only 56.5% signalness (probability of astrophysical origin),
    so atmospheric background cannot be excluded from neutrino data alone [s:013]. The look-elsewhere
    effect must account for all 10 public alerts and 41 archival events, not just this single event [s:033].
    The chance-coincidence probability depends on which correlation model is assumed, and a single detection
    cannot distinguish among models [s:033][s:037].
  objective: Compute the chance-coincidence probability under multiple a posteriori correlation models
    and determine whether any model allows rejection of the null hypothesis (no physical association)
    at a stated confidence level.
  regime: Single-event regime with modest signalness, large look-elsewhere correction (51 total events),
    and a background population of 2257 known γ-ray sources — a regime where individual events are weak
    but population-level statistics can still discriminate.
  invariants: The solid angle of the neutrino error region (90% containment) is fixed by IceCube's angular
    resolution at ~290 TeV. The number of extragalactic γ-ray sources and their light curves are fixed
    background. The redshift z = 0.3365 ± 0.0010 of TXS 0506+056 is independently measured and invariant
    across models [s:025].
failed_attempts:
- approach: Relying solely on the neutrino event's signalness to identify an astrophysical source
  operator_class: prior_heuristic
  failure_class: non_identifiability_or_confounding
  why_it_failed: The signalness of IceCube-170922A was only 56.5%, meaning an atmospheric origin could
    not be excluded from the neutrino data alone, making electromagnetic observations essential to assess
    possible associations [s:013].
  span: s:013
- approach: Testing a single assumed neutrino–γ-ray correlation model to compute chance coincidence
  operator_class: prior_heuristic
  failure_class: non_identifiability_or_confounding
  why_it_failed: Specific assumptions about the neutrino–γ-ray correlation impact the chance-coincidence
    probability, and a single neutrino detection does not allow probing the details of neutrino production
    models or measuring the neutrino-to-γ-ray production ratio, so any single-model result is model-dependent
    and inconclusive [s:033][s:037].
  span: s:033
- approach: Spatial cross-correlation of blazar catalogs with neutrinos without multi-wavelength follow-up
  operator_class: prior_heuristic
  failure_class: missing_observable
  why_it_failed: Prior to this event, spatial coincidences between blazar catalogs and neutrinos had been
    examined, but limited multi-wavelength coverage prevented identification of the source type or assessment
    of flaring activity needed to build a convincing case [s:038].
  span: s:038
operator_interface:
  requires:
  - A real-time detection stream with automated low-latency alerting and a spatial uncertainty region
    (solid angle Ω_err) on the sky
  - A pre-existing all-sky catalog of candidate sources with continuous multi-band monitoring light curves
  - A statistical null model (isotropic, uncorrelated background) against which spatial-temporal coincidences
    can be tested
  - Sufficient multi-instrument electromagnetic coverage to independently characterize candidate source
    states (spectral energy distribution, variability)
  produces:
  - A chance-coincidence probability with look-elsewhere corrections, evaluated across multiple a posteriori
    correlation models, yielding a significance level for physical association
  - A source-class identification for a previously unidentified population of signals, grounded in multi-band
    electromagnetic context rather than a single-channel detection
  conflicts_with:
  - When the detection signalness is too low (e.g., <50%) and no independent electromagnetic context exists,
    the operator cannot distinguish signal from background
  - When the candidate source catalog is incomplete or the monitoring cadence is too sparse to capture
    correlated variability, the statistical test loses power
operator_card:
  operator_class: randomized_or_monte_carlo_sampling
  abstract_form: 'A single low-significance detection event is associated with a known source class by
    combining real-time alerting, broadband multi-instrument follow-up, and Monte Carlo simulation of
    isotropic coincidences against a large source catalog with look-elsewhere corrections, then testing
    multiple a posteriori correlation models via likelihood ratio to reject chance coincidence.

    '
  before_state: 'A diffuse flux of unexplained signals exists with no identified source class; individual
    detection events have modest signalness (probability of astrophysical origin ~56.5%) and angular uncertainty
    too large for unambiguous identification; only two low-energy source classes are known, leaving the
    dominant high-energy population entirely unattributed.

    '
  obstacle: 'A single detection event cannot be distinguished from background by its own signal alone
    (signalness < 60%), and the large number of candidate sources combined with the small number of alerts
    creates a severe look-elsewhere problem: any spatial-temporal coincidence could arise by chance, making
    naive association statistically meaningless without a rigorous multi-model null hypothesis test.

    '
  transformation: '(1) Distribute a real-time alert with a refined spatial uncertainty region within seconds
    of detection. (2) Trigger a coordinated multi-instrument electromagnetic campaign spanning >9 orders
    of magnitude in photon energy to independently characterize the state of the nearest cataloged source.
    (3) Construct a Monte Carlo null distribution by simulating isotropic alert positions and computing
    the probability of spatial-temporal coincidence with N_gal cataloged sources under multiple a posteriori
    correlation models (linear flux correlation, flux-variation correlation, etc.), applying look-elsewhere
    corrections across all known alerts and archival events. (4) Evaluate a likelihood ratio test between
    correlated and null models to compute a chance-coincidence p-value.

    '
  invariant_exploited: 'The Poisson probability of at least one random spatial coincidence among N_gal
    sources within an error region of solid angle Ω_err on a sphere of area 4π is P = 1 − (1 − Ω_err/4π)^{N_gal},
    which is small when Ω_err/4π ≪ 1/N_gal; this isotropic-coincidence baseline provides the null against
    which temporal correlation with source variability is tested, and the multiplicative structure of
    the binomial tail allows exact computation without approximation.

    '
  cost_paid: 'Requires a large-scale coordinated multi-instrument observational campaign (radio through
    very-high-energy γ-rays, >10 telescopes) triggered within hours; requires a pre-existing all-sky monitoring
    catalog (2257 sources) with continuous light curves; the statistical test is model-dependent — the
    3σ rejection holds only under linear-correlation scenarios and does not constrain the neutrino-to-photon
    production ratio; a single event cannot probe detailed emission models.

    '
  preconditions:
  - A real-time detection system with automated alerting latency short enough to enable electromagnetic
    follow-up (≤ minutes)
  - A pre-existing all-sky catalog of candidate sources with continuous multi-band light curves spanning
    the relevant variability timescale
  - The candidate source must be in a distinguishable activity state (e.g., flaring) at the time of detection,
    providing an independent electromagnetic signature
  - The angular uncertainty of the detection must be small enough that at least one cataloged source falls
    within the error region
  failure_modes:
  - If the detection signalness is too low and no electromagnetic counterpart is found within the error
    region, no association can be established
  - If the source is not in a flaring or distinguishable state, temporal correlation with variability
    cannot be tested, weakening the statistical case
  - The chance-coincidence significance is model-dependent; non-linear or non-monotonic correlations between
    the two messengers could evade the tested models, leaving the association inconclusive
  - A single event provides no constraint on the detailed production mechanism or the fraction of the
    total diffuse flux attributable to the identified source class
sources:
- id: ARXIV-1807.08816
  title: Multimessenger observations of a flaring blazar coincident with high-energy neutrino IceCube-170922A
  url: https://doi.org/10.1126/science.aat1378
solves:
- P-multimessenger-observations-of-a-flaring-blazar-coincide
uses:
- randomized_or_monte_carlo_sampling
breaks_obstacle:
- unidentified-high-energy-neutrino-source
depends_on: []
combines_with: []
provenance:
  memory_snapshot_sha: 33b53c0e9036
  domain_engineer:
    role: eng-04
    exec_on: eng-03
    box: BoxA
    port: '19003'
    tok_s: 57.92
  clarity_editor:
    role: eng-08
    exec_on: eng-00
    box: BoxA
  operator_normalizer:
    role: eng-10
    exec_on: eng-00
    box: BoxA
  intake_triage:
    role: eng-11
    exec_on: eng-06
    box: BoxB
  faithfulness_auditor:
    role: eng-18
    exec_on: eng-05
    box: BoxB
    score: 5
  blind_critic:
    role: eng-16
    exec_on: eng-06
    box: BoxB
    score: 5
---

## 0. One-Sentence Insight & The Trick
- **What Was Getting In The Way:** The only previously identified non-terrestrial neutrino sources were the Sun and SN 1987A, producing neutrinos millions of times lower in energy than the diffuse astrophysical flux, leaving the mechanisms and environments of high-energy cosmic neutrinos entirely unascertained [s:003].
- **What Changed:** The authors detected a ~290 TeV muon-neutrino whose arrival direction was consistent with the flaring γ-ray blazar TXS 0506+056, then launched an extensive multi-wavelength campaign spanning radio to very-high-energy γ-rays, and tested multiple statistical models of blazar–neutrino correlation against Fermi-LAT light curves of 2257 extragalactic sources [s:002][s:033].
- **What Moved:** Chance coincidence of the neutrino with the flare was disfavored at the 3σ level in any scenario where neutrino production is linearly correlated with γ-ray production or γ-ray flux variations, establishing blazars as strong candidate sources for at least a fraction of the observed astrophysical neutrinos [s:036][s:039].
- **One-Sentence Insight:** A single high-energy neutrino arriving in precise spatial and temporal coincidence with a flaring blazar, backed by broadband electromagnetic follow-up, can statistically reject chance coincidence and identify a source class for the diffuse cosmic neutrino flux [s:002][s:039].
- **The Trick:** Combine a real-time neutrino alert with continuous all-sky γ-ray monitoring and multi-instrument electromagnetic follow-up, then evaluate multiple a posteriori correlation models against simulated alerts and real Fermi-LAT light curves to compute a chance-coincidence probability with look-elsewhere corrections [s:005][s:033][s:036].
- **Counterfactual:** Without the real-time alert system and the broad multi-wavelength campaign, a single ~290 TeV neutrino with 56.5% signalness could not be distinguished from atmospheric background, and no source identification would have been possible [s:013][s:005].

## 1. What Was the Problem?
Since the discovery of a diffuse flux of high-energy astrophysical neutrinos, IceCube had searched for their sources, but the only non-terrestrial neutrino sources previously identified were the Sun and SN 1987A, producing neutrinos millions of times lower in energy than the diffuse flux [s:003]. Active Galactic Nuclei, particularly radio-loud blazars, were among the most prominent candidate source types, because their central supermassive black holes convert gravitational or rotational energy into relativistic jets where particles can be accelerated to high energies [s:003]. If protons or nuclei in these jets interact with radiation fields or matter near the source, they produce high-energy pions that decay into both photons and neutrinos [s:003]. Neutrinos travel largely unhindered by matter and radiation, unlike high-energy photons which can be absorbed by intrinsic absorption or by interactions with the extragalactic background light, so neutrinos may escape and reach Earth unimpeded [s:004]. The core problem was that individual neutrino detections at several hundred TeV cannot robustly exclude an atmospheric origin, making electromagnetic observations essential to assess possible associations [s:013].

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)
The bottleneck was twofold. First, IceCube's angular resolution for individual track-like events at several hundred TeV is modest, and the signalness — the probability that a given event is astrophysical rather than atmospheric — was only 56.5% for IceCube-170922A, meaning an atmospheric origin could not be excluded from the neutrino data alone [s:013]. Second, even with a precise direction, chance coincidence with a known γ-ray source must be statistically evaluated against the large number of known γ-ray emitters and the modest number of neutrino alerts, requiring a rigorous multi-model framework [s:032]. Prior to this event, spatial coincidences between blazar catalogs and neutrinos had been examined, and one track-like event (IceCube-160731) had been connected to a flaring γ-ray source, but limited multi-wavelength coverage prevented identification of the source type [s:038]. Without a real-time alert triggering a coordinated, multi-instrument electromagnetic campaign, a single neutrino event could not be placed in the context of source variability, spectral state, or flaring activity needed to build a convincing case [s:005][s:038].

## 3. What Solution Worked
The solution combined three elements. First, IceCube's real-time alert system distributed an automated notification 43 seconds after detection, providing an initial direction estimate that was refined to a 90% containment region centered on RA 77.43° and Dec +5.72°, placing the known γ-ray blazar TXS 0506+056 within 0.1° of the neutrino arrival direction [s:007][s:008]. Second, an extensive multi-wavelength follow-up campaign was launched, covering radio (VLA, OVRO), optical (ASAS-SN, Kanata, Kiso, Liverpool, SALT, Subaru, VLT), X-ray (Swift XRT, NuSTAR, MAXI, INTEGRAL), and γ-ray (Fermi-LAT, AGILE, MAGIC, H.E.S.S., VERITAS, HAWC) bands, revealing that TXS 0506+056 was in a high γ-ray emission state with strong variability across all bands [s:020][s:026][s:027][s:028]. Third, the authors tested multiple a posteriori correlation models — linear correlation with γ-ray energy flux, correlation with γ-ray flux variations, and correlation with VHE γ-ray flux — using simulated neutrino alerts and 28-day binned light curves from 2257 extragalactic Fermi-LAT sources, with look-elsewhere corrections for all 10 public alerts and 41 archival events [s:033][s:036]. The result disfavored chance coincidence at the 3σ level in any scenario where neutrino production is linearly correlated with γ-ray production or flux variations [s:036].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)
1. IceCube detected a high-energy muon-neutrino-induced track event on 22 September 2017 at 20:54:30.43 UTC, with a deposited energy of 23.7 ± 2.8 TeV and a most probable parent neutrino energy of 290 TeV (90% C.L. lower limit 183 TeV), assuming a power-law spectrum with index −2.13 [s:007][s:012].
2. An automated alert was distributed 43 seconds after detection, and a refined GCN Circular issued ~4 hours later gave a best-fitting position offset by 0.14° from the initial direction, with a 90% containment region placing TXS 0506+056 within 0.1° of the neutrino arrival direction [s:007][s:008].
3. Fermi-LAT confirmed that TXS 0506+056 was in a state of enhanced γ-ray emission, with the highest 7-day flux of (5.3 ± 0.6) × 10⁻⁷ cm⁻² s⁻¹ measured in the week 4–11 July 2017, compared to a 9.5-year average of (7.6 ± 0.2) × 10⁻⁸ cm⁻² s⁻¹ [s:018].
4. MAGIC detected a significant VHE γ-ray signal of 374 ± 62 excess photons (6.2σ over background) with energies up to ~400 GeV during 13 hours of observations from 28 September to 4 October 2017, with a spectral index of −3.9 ± 0.3 [s:024].
5. The broadband spectral energy distribution from 0.3 keV to 400 GeV — more than nine orders of magnitude in photon energy — was assembled from contemporaneous observations, showing a soft X-ray component (index −2.8 ± 0.3), a hard X-ray component (index −1.4 ± 0.3) connecting smoothly to the Fermi-LAT plateau (index −2) and the MAGIC VHE component [s:029].
6. The redshift was measured as z = 0.3365 ± 0.0010, consistent with upper limits inferred from VHE γ-ray attenuation by the extragalactic background light (0.61–0.98 at 95% C.L.) [s:025][s:027].
7. Chance coincidence was evaluated using a likelihood ratio test across multiple correlation models, with 2257 extragalactic Fermi-LAT sources and all 10 public alerts plus 41 archival events, disfavoring chance at 3σ in linear-correlation scenarios [s:033][s:036].
8. The observed γ-ray luminosity at z = 0.3365 was 1.3 × 10⁴⁷ erg s⁻¹ (0.1–100 GeV) during the ±2 weeks around the neutrino arrival, and the implied muon-neutrino fluence for one expected event over 7.5 years of IceCube observations was 2.8 × 10⁻³ erg cm⁻² [s:040][s:041].

## 5. Concrete Walkthrough / Core Equation
The key statistical quantity is the chance-coincidence probability: given N_sim simulated neutrino alerts scattered isotropically and N_gal γ-ray sources with known light curves, what fraction of simulations produce a spatial and temporal match at least as good as the observed one? The likelihood ratio test compares models where neutrino flux is linearly proportional to γ-ray flux versus a null model of no correlation [s:034]. Below is a deterministic toy check verifying the isotropic coincidence probability formula: for a neutrino error region of solid angle Ω_err on a sphere of total solid angle 4π, the probability of a random positional coincidence with one of N_gal sources is P = 1 − (1 − Ω_err / 4π)^{N_gal}. We verify this with sympy for a concrete case: Ω_err corresponding to a 0.1° radius circle and N_gal = 2257 sources [d:toy_check].

```python
# [d:toy_check]
import sympy as sp

# Solid angle of a cone with half-angle theta (in radians)
theta = sp.Rational(1, 10) * sp.pi / 180  # 0.1 degrees in radians
omega_err = 2 * sp.pi * (1 - sp.cos(theta))  # exact solid angle of cone
omega_sky = 4 * sp.pi

N_gal = 2257  # number of extragalactic Fermi-LAT sources [s:033]

# Probability of at least one random coincidence
p_single = omega_err / omega_sky
p_at_least_one = 1 - (1 - p_single)**N_gal

# Verify p_single is small and p_at_least_one is meaningful
assert p_single > 0, "Single-source coincidence probability must be positive"
assert p_at_least_one > p_single, "Multiple-source probability must exceed single-source"
assert p_at_least_one < 1, "Probability must be less than 1"

# Verify the identity: 1 - (1-p)^N expands correctly for N=1
p_check = 1 - (1 - p_single)**1
assert sp.simplify(p_check - p_single) == 0, "N=1 identity must hold exactly"

# Verify monotonicity: more sources => higher coincidence probability
p_100 = 1 - (1 - p_single)**100
p_1000 = 1 - (1 - p_single)**1000
assert p_100 < p_1000 < p_at_least_one, "Probability must increase with N_gal"
```
[d:toy_check]

## 6. Verification & Where It Breaks
The 3σ chance-coincidence rejection holds only in scenarios where neutrino production is linearly correlated with γ-ray production or γ-ray flux variations [s:036]. The authors explicitly note that testing multiple models matters because specific assumptions about the neutrino–γ-ray correlation impact the chance-coincidence probability, and a single neutrino detection does not allow probing the details of neutrino production models or measuring the neutrino-to-γ-ray production ratio [s:033][s:037]. The signalness of the individual event was only 56.5%, meaning an atmospheric origin cannot be excluded from the neutrino data alone — the electromagnetic context is essential [s:013]. Earlier studies of cross-correlation between IceCube events and the γ-ray blazar population demonstrated that blazars can only produce a fraction of the observed astrophysical neutrino flux above 10 TeV, so this single association does not resolve the full diffuse neutrino background [s:039]. The companion paper found indications at the 3σ level of high-energy neutrino emission from the direction of TXS 0506+056 in pre-2017 data, but no additional excess was found near the time of the alert itself, leaving open whether the 2017 flare represents a rare or recurring neutrino-production episode [s:014]. Further observations are needed to unambiguously establish a correlation between high-energy neutrinos and blazars and to understand the emission and acceleration mechanism [s:037].
