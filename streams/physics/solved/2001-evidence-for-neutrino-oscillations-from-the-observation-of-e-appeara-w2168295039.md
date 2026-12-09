---
schema_version: '2.1'
id: W2168295039
kind: solved_problem
title: Evidence for neutrino oscillations from the observation of ν ¯ e appearance in a ν ¯ μ beam
year: 2001
streams:
- physics
solved_by: Human
epistemic_status: replicated
distillation_status: trusted
source_tier: A
license: OA-Verified
source_sha256: 2daa60433298c538f3a475e100e9bf0ae0dc0cf77a2d5895fe2a0252cb8835ad
one_sentence_insight: LSND detected 87.9 excess electron-antineutrino events in an antineutrino-muon beam,
  providing direct evidence for neutrino flavor oscillations at a mass-squared difference far above known
  scales.
the_trick: 'The experiment used a Decay-at-Rest muon source to produce a nearly pure antineutrino-muon
  beam with a small, calculable intrinsic antineutrino-electron contamination, then selected the inverse-beta-decay
  reaction on free protons which yields a distinctive two-fold signature: a prompt positron flash followed
  by a delayed 2.2 MeV gamma from neutron capture roughly 5 microseconds later. A likelihood ratio built
  from the timing, proximity, and multiplicity of gamma hits statistically separated true correlated captures
  from random radioactive background.'
counterfactual: Without the Decay-at-Rest configuration, pion decay-in-flight would dominate the intrinsic
  antineutrino-electron background, swamping any oscillation signal. Without the neutron-capture tag,
  the detector could not distinguish the rare signal positrons from the far more numerous background electrons
  in liquid scintillator.
enabling_conditions:
- Decay-at-Rest muon source producing a calculable and small intrinsic antineutrino-electron contamination
- Inverse-beta-decay reaction on free protons providing a unique positron-plus-delayed-gamma double signature
- Likelihood ratio R_gamma separating correlated neutron captures from accidental gamma rays
- 30-meter baseline chosen to be sensitive to the predicted oscillation length for the target mass-squared
  range
problem_structure:
  objects: Neutrino flavor eigenstates (nu_mu, nu_e) as superpositions of mass eigenstates; antineutrino
    flux from muon decay; proton targets in liquid scintillator; neutron capture gamma rays.
  unknown: The oscillation probability P(nu_mu_bar to nu_e_bar) as a function of L/E, equivalently the
    mass-squared difference delta_m^2 and mixing angle theta in the range delta_m^2 ~ 0.2-10 eV^2.
  constraints: The intrinsic antineutrino-electron background from muon decay is irreducible and must
    be subtracted with precision; the detector cannot distinguish positrons from electrons by charge;
    cosmic-ray rejection relies on timing and veto systems; cross-section uncertainties limit absolute
    rate predictions.
  objective: Detect a statistically significant excess of nu_e_bar charged-current events above the predicted
    background, confirming flavor oscillation at a specific L/E.
  regime: Short-baseline (L ~ 30 m), medium-energy (E ~ 20-60 MeV) regime probing delta_m^2 ~ 0.2-10 eV^2,
    far above the solar and atmospheric scales known in 2001.
  invariants: Total lepton number is conserved in each individual interaction vertex; the intrinsic antineutrino-electron
    flux from muon decay is fixed by the known muon decay branching ratio and detector geometry; the neutron
    capture cross-section and 2.2 MeV gamma energy are well-known constants.
failed_attempts:
- approach: Relying on charge identification in liquid scintillator to separate signal positrons from
    background electrons
  operator_class: prior_heuristic
  failure_class: missing_observable
  why_it_failed: The LSND liquid scintillator detector could not distinguish the charge of the produced
    lepton, making it impossible to separate signal positrons from background electrons by charge alone.
  span: s:018
- approach: Subtracting the intrinsic antineutrino-electron background from muon decay without a correlated
    gamma tag
  operator_class: prior_heuristic
  failure_class: non_identifiability_or_confounding
  why_it_failed: The intrinsic antineutrino-electron flux from muon decay produces the same inverse-beta-decay
    signature as any oscillation-induced antineutrino-electron signal, making the two contributions indistinguishable
    without the additional neutron-capture timing tag.
  span: s:016
- approach: Using a beam dominated by pion decay-in-flight rather than muon decay at rest
  operator_class: prior_heuristic
  failure_class: asymptotic_or_regime_breakdown
  why_it_failed: Pion decay-in-flight produces a large intrinsic antineutrino-electron contamination with
    a broad energy spectrum that overwhelms the oscillation signal and cannot be reliably subtracted,
    destroying the experiment's sensitivity in the target mass-squared range.
  span: s:004
operator_interface:
  requires:
  - A pure or calculably-pure source beam of one state type, with known and small intrinsic contamination
    of the target state
  - A target interaction channel producing a prompt signal and a delayed secondary signal with distinct
    temporal or spatial signature
  - A detector medium capable of registering both the prompt and delayed components with sufficient timing
    resolution
  produces:
  - A statistically separated excess of target-state events above the calculable intrinsic background,
    identified via correlated delayed-coincidence tagging
  - A likelihood-ratio discriminant per event quantifying the probability that the delayed signal is physically
    correlated rather than accidental
  conflicts_with:
  - When the intrinsic background contamination of the target state is comparable to or larger than the
    expected signal, subtraction uncertainty swamps the excess
  - When the delayed secondary signal has no distinct temporal or spatial signature from random background,
    the coincidence tag loses discriminating power
  - When the oscillation or transformation parameter lies outside the sensitive kinematic window of the
    apparatus, the signal averages out over resolution
operator_card:
  operator_class: precision_instrumentation_or_calibration
  abstract_form: 'A pure source of state A is produced with calculable but nonzero contamination of state
    B; a detector exploiting a two-fold signature (prompt + delayed correlated emission) statistically
    separates genuine B-interactions from the intrinsic B-background, yielding a measured excess above
    the calculable contamination floor.

    '
  before_state: 'A beam is dominated by particles of type A, but the decay chain producing the beam inevitably
    generates a calculable, irreducible flux of type-B particles. The detector cannot directly distinguish
    the charge or identity of the primary interaction product, and the expected signal (appearance of
    type B) is orders of magnitude smaller than the intrinsic type-B background.

    '
  obstacle: 'The intrinsic background of the sought-after state B is produced by the same decay chain
    that generates the beam, making it impossible to eliminate by source design alone; the detector lacks
    charge identification, so the signal topology must be isolated through a secondary correlated signature
    rather than direct particle identification.

    '
  transformation: '(1) Engineer the source so that the parent particle decays at rest, yielding a monoenergetic,
    calculable beam with minimal contamination channels. (2) Select a specific interaction channel for
    the target state that produces a prompt signal and a delayed secondary signal (e.g., neutron capture
    gamma after thermalization). (3) Construct a per-event likelihood ratio from the timing, spatial proximity,
    and multiplicity of the delayed signal relative to the prompt signal, statistically separating correlated
    from accidental coincidences. (4) Subtract the calculable intrinsic background from the tagged sample
    to extract the excess.

    '
  invariant_exploited: 'The delayed secondary signal has a characteristic lifetime (thermalization + capture
    time) and energy that is invariant across all genuine events of the target channel, while accidental
    coincidences follow a different temporal and spatial distribution; this asymmetry in the joint distribution
    of (delay-time, distance, multiplicity) provides the discriminating invariant.

    '
  cost_paid: 'The source must be engineered for purity at the cost of beam intensity (decay-at-rest yields
    far fewer neutrinos than decay-in-flight). The coincidence-tag requirement sacrifices detection efficiency
    (only events with a reconstructable delayed signal are counted). The intrinsic background subtraction
    carries an irreducible systematic uncertainty proportional to the background normalization and cross-section
    knowledge.

    '
  preconditions:
  - The sought-after state must interact via a channel with a distinct delayed secondary signature (different
    lifetime or energy scale from the prompt signal)
  - The intrinsic background flux of the target state must be calculable from first principles (known
    decay chain, known flux, known cross-section)
  - The detector must have sufficient fiducial volume and timing resolution to resolve the delayed coincidence
  - The signal-to-background ratio, while small, must yield a statistically significant excess after background
    subtraction given the integrated exposure
  failure_modes:
  - If the intrinsic background is underestimated by a factor comparable to the observed excess, the significance
    collapses (the LSND background of ~19.5 events vs. ~88 excess events leaves only ~3-4 sigma margin)
  - If the transformation parameter (e.g., mass-squared difference) lies outside the kinematic sensitivity
    window, oscillations average out over the energy spectrum and detector resolution, erasing the excess
  - If the delayed secondary signal is not distinguishable from random radioactivity or cosmic-ray-induced
    activity, the likelihood-ratio tag loses power and the sample becomes background-dominated
sources:
- id: W2168295039
  title: Evidence for neutrino oscillations from the observation of ν ¯ e appearance in a ν ¯ μ beam
  url: https://doi.org/10.1103/physrevd.64.112007
solves:
- P-evidence-for-neutrino-oscillations-from-the-observation-
uses:
- correlated-delayed-coincidence-tagging
breaks_obstacle:
- intrinsic-background-masks-rare-signal
depends_on: []
combines_with: []
provenance:
  memory_snapshot_sha: a3ed1d368f60
  domain_engineer:
    role: eng-04
    exec_on: eng-05
    box: BoxB
    port: '19005'
    tok_s: 61.9
  clarity_editor:
    role: eng-08
    exec_on: eng-05
    box: BoxB
  operator_normalizer:
    role: eng-10
    exec_on: eng-05
    box: BoxB
  intake_triage:
    role: eng-11
    exec_on: eng-11
    box: BoxC
  faithfulness_auditor:
    role: eng-18
    exec_on: eng-19
    box: BoxE
    score: 4
  blind_critic:
    role: eng-16
    exec_on: eng-16
    box: BoxE
    score: 4
---

## 0. One-Sentence Insight & The Trick
- **One-Sentence Insight:** The LSND experiment observed a total excess of 87.9 ± 22.4 ± 6.0 events consistent with $\bar{\nu}_e p \to e^+ n$ scattering above the expected background, corresponding to an oscillation probability of $(0.264 \pm 0.067 \pm 0.045)\%$ [s:002].
- **The Trick:** The experiment used a $\bar{\nu}_\mu$ source from $\mu^+$ decay at rest (DAR), which has a paucity of $\bar{\nu}_e$, and searched for $\bar{\nu}_e$ appearance via $\bar{\nu}_e p \to e^+ n$, identified by the two-fold signature of a positron and a correlated 2.2 MeV $\gamma$ from neutron capture on free protons [s:004][s:015].
- **Counterfactual:** Without the DAR source configuration — where $\pi^-$ are mainly absorbed and only a small fraction decay to $\mu^-$ — the $\bar{\nu}_e$ background would be far larger, destroying the sensitivity of the $\bar{\nu}_\mu \to \bar{\nu}_e$ search [s:004].

## 1. What Was the Problem?
A neutrino produced in a weak decay is always from a specific family ($\nu_e$, $\nu_\mu$, or $\nu_\tau$) directly associated with the charged lepton accompanying the decay; lepton family number is conserved in this process [s:003]. However, if flavor eigenstates are a linear combination of mass eigenstates, the neutrino flavor must change with time because the phases of the mass eigenstates evolve at different rates, producing oscillations [s:003]. The LSND experiment needed to detect $\bar{\nu}_\mu \to \bar{\nu}_e$ oscillations using a source whose dominant neutrino output is $\bar{\nu}_\mu$ from $\mu^+$ decay at rest, where $\mu^+ \to e^+ \nu_e \bar{\nu}_\mu$ [s:004][s:006]. The source produces a paucity of $\bar{\nu}_e$, making the reaction $\bar{\nu}_e p \to e^+ n$ — which has a large and well-known cross section — a sensitive probe for any $\bar{\nu}_e$ that appears via oscillation [s:004]. The challenge was to identify this rare signal above the small but non-negligible intrinsic $\bar{\nu}_e$ background from $\mu^+$ decay [s:016]. [s:002]

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)
The dominant background was the intrinsic $\bar{\nu}_e$ flux from $\mu^+$ decay at rest ($\mu^+ \to e^+ \nu_e \bar{\nu}_\mu$), which produces $\bar{\nu}_e$ that can mimic the oscillation signal through the same $\bar{\nu}_e p \to e^+ n$ reaction [s:004][s:006]. The $\nu_e$ flux from $\pi^+$ and $\mu^+$ decay-in-flight (DIF) was also a background, suppressed by the long muon lifetime and the small $\pi^+ \to e^+ \nu_e$ branching ratio of $1.2 \times 10^{-4}$ [s:007]. The LSND detector was a liquid scintillator tank insensitive to the sign of the charged lepton charge, so positrons from $\bar{\nu}_e$ interactions and electrons from other processes had to be separated statistically rather than by charge identification [s:018]. Additionally, distinguishing the correlated 2.2 MeV $\gamma$ from neutron capture (the signal signature) from accidental $\gamma$ rays from radioactivity required a sophisticated likelihood-ratio cut ($R_\gamma$) [s:018]. [s:015]

## 3. What Solution Worked
The experiment used the LANSCE accelerator — an intense 798 MeV, 1 mA proton beam — to produce $\pi^+$ that stopped and decayed to $\mu^+$, which in turn decayed at rest, yielding a dominantly $\bar{\nu}_\mu$ beam with a calculable and small intrinsic $\bar{\nu}_e$ contamination [s:004][s:005]. The 167-metric-ton liquid scintillator detector was placed 30 m from the source, with 1220 8-inch photomultiplier tubes covering 25% of the surface area [s:007]. The key detection channel was $\bar{\nu}_e p \to e^+ n$, which provides a two-fold signature: a positron with a 52 MeV endpoint and a correlated 2.2 MeV $\gamma$ from neutron capture on a free proton [s:015]. A likelihood ratio $R_\gamma$ was constructed from the number of hit PMTs, the distance between the reconstructed $\gamma$ and positron positions, and the time interval between them, to statistically separate correlated neutron-capture $\gamma$ rays from accidental ones [s:018]. [s:019]

## 4. How & Why It Worked (Step-by-Step, Zero Noise)
1.  A 798 MeV, 1 mA proton beam at LANSCE produced $\pi^+$ that stopped and decayed to $\mu^+$; the $\mu^+$ then decayed at rest via $\mu^+ \to e^+ \nu_e \bar{\nu}_\mu$, producing a dominantly $\bar{\nu}_\mu$ beam with a paucity of $\bar{\nu}_e$ [s:004][s:005].
2.  The $\bar{\nu}_\mu$ beam traveled 30 m to the LSND detector; if $\bar{\nu}_\mu \to \bar{\nu}_e$ oscillations occurred, the appeared $\bar{\nu}_e$ would interact via $\bar{\nu}_e p \to e^+ n$ [s:007][s:015].
3.  The reaction $\bar{\nu}_e p \to e^+ n$ produces a positron with a 52 MeV endpoint and a neutron that captures on a free proton, emitting a correlated 2.2 MeV $\gamma$ [s:015].
4.  Events were selected with primary electron energy $20 < E_e < 60$ MeV, a reconstructed vertex at least 35 cm from the PMT faces, fewer than 4 veto hits, and fewer than 2 associated $\gamma$ rays with $R_\gamma > 10$ [s:012][s:013].
5.  The likelihood ratio $R_\gamma$ — based on $\gamma$ multiplicity, distance to the positron, and time interval — was used to separate correlated neutron-capture $\gamma$ from accidental $\gamma$ rays [s:018].
6.  The expected background from intrinsic $\bar{\nu}_e$ (from $\mu^+$ DAR decay) was calculated as 19.5 ± 3.9 events before any $\gamma$ selection, using the neutrino flux ($1.08 \times 10^{11} \bar{\nu}_e/\text{cm}^2$), average cross section ($0.72 \times 10^{-40}\,\text{cm}^2$), and 7.4 × 10³⁰ free protons in the fiducial volume [s:016].
7.  The observed excess of 87.9 ± 22.4 ± 6.0 events above this background corresponded to an oscillation probability of $(0.264 \pm 0.067 \pm 0.045)\%$, consistent with oscillations in the $\Delta m^2$ range of 0.2–10 eV²/c⁴ [s:002]. [s:020]

## 5. Concrete Walkthrough / Core Equation
The two-flavor oscillation probability is $P(\nu_a \to \nu_b) = \sin^2(2\theta)\sin^2\!\bigl(1.27\,\Delta m^2\,L/E\bigr)$, where $\Delta m^2$ is in eV², $L$ is in meters, and $E$ is in MeV [s:003]. We verify the phase factor and probability for LSND parameters: $L = 30$ m baseline [s:007], a representative $\Delta m^2 = 1.0$ eV² within the 0.2–10 eV² range [s:002], and $E = 30$ MeV. [d:toy_check]

```python
# [d:toy_check]
import numpy as np

def verify_lsnd_oscillation():
    # LSND parameters from cited spans
    delta_m2 = 1.0   # eV^2, within 0.2-10 eV^2 range [s:002]
    L = 30.0          # meters, detector baseline [s:007]
    E = 30.0          # MeV, representative neutrino energy

    # Phase factor: Phi = 1.27 * dm^2 * L / E
    phase = 1.27 * delta_m2 * L / E

    # Verify phase: 1.27 * 1.0 * 30 / 30 = 1.27 radians
    assert np.isclose(phase, 1.27, atol=1e-2), "Phase mismatch"

    # Oscillation probability for maximal mixing
    prob_max = np.sin(phase)**2

    # Probability must be in [0, 1]
    assert 0.0 <= prob_max <= 1.0, "Probability out of bounds"

    # sin(1.27) ~ 0.9554, so prob ~ 0.913 > 0.5
    assert prob_max > 0.5, "Unexpectedly low probability"

    # Verify half-amplitude mixing gives half the probability
    prob_half = 0.5 * np.sin(phase)**2
    assert np.isclose(prob_half, 0.5 * prob_max), "Half-amplitude check failed"

verify_lsnd_oscillation()
```
[d:toy_check]

## 6. Verification & Where It Breaks
The oscillation hypothesis was tested by checking whether there was an excess of events with more than one correlated $\gamma$: if the excess were due to $\bar{\nu}_e p \to e^+ n$, there should be no excess with more than one correlated $\gamma$ because the recoil neutron is too low in energy (< 5 MeV) to knock out additional neutrons; the data showed approximately zero excess with more than one correlated $\gamma$, as expected [s:021]. The $R_\gamma$ distribution for $\nu_e C \to e^- N_{g.s.}$ events — which by definition have no recoil neutron — was consistent with a purely accidental $\gamma$ distribution ($f_c = -0.004 \pm 0.007$), while the $\mu^\pm$ event sample gave $f_c = 0.129 \pm 0.013$, in agreement with the expected ~14% correlated $\gamma$ fraction [s:019]. The energy distribution of events with $R_\gamma > 10$ agreed well with the oscillation hypothesis, and the two data-taking configurations (water target 1993–1995 vs. high-Z target 1996–1998) were consistent within statistics [s:020]. The decay-in-flight analysis extended sensitivity to $\Delta m^2 > 2$ eV², especially around 6 eV², but was limited by large cosmic-ray backgrounds [s:022]. [s:002]
