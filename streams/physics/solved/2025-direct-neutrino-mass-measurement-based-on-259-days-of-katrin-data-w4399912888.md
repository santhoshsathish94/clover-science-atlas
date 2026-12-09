---
schema_version: '2.1'
id: W4399912888
kind: solved_problem
title: Direct neutrino-mass measurement based on 259 days of KATRIN data
year: 2025
streams:
- physics
solved_by: Human
epistemic_status: replicated
distillation_status: trusted
source_tier: A
license: cc-by
source_sha256: 199fed6cae6fc1509bb45cde4d842c97da55e77b01799e8d2dba896707a607ef
raw_observation:
  what_was_getting_in_the_way: The absolute neutrino mass scale remained unknown despite precision measurements
    of squared mass splittings, because neutrinos are at least six orders of magnitude lighter than other
    fermions, suggesting a new type of mass-generation mechanism that could involve heavy non-active neutrinos
    [s:004].
  what_changed: The authors combined the first five measurement campaigns, collecting 36 million electrons
    over 259 measurement days, which represents six times the statistics of previous data sets [s:004].
  what_moved: The squared neutrino mass best-fit value became m²ν = −0.14+0.13−0.15 eV², tightening the
    laboratory-based direct bound to mν < 0.45 eV at 90% CL [s:012].
one_sentence_insight: Increasing tritium source column density and reducing background through shifted-analyzing-plane
  configuration enabled a factor-of-two improvement in sensitivity [s:014].
the_trick: The MAC-E spectrometer principle aligns electron momenta with magnetic field lines while applying
  a precisely known electrostatic retarding potential, allowing only electrons with energy E > qU to pass
  [s:006]. By raising the tritium gas column density to 84% of the design value and switching to a shifted-analyzing-plane
  configuration that halves the background, the signal-to-noise ratio in the critical endpoint region
  was dramatically improved [s:008].
counterfactual: Without the six-fold statistics increase and background reduction, KATRIN would not have
  achieved the sub-eV constraint improvement demonstrated in this work [s:013]. The signal count rate
  of less than one count per second near the endpoint would remain buried under background, making any
  tightening of the mass bound impossible.
enabling_conditions:
- Tritium gas column density raised to 4.20 × 10²¹ m⁻² (84% of design value) [s:008]
- Shifted-analyzing-plane configuration reducing background by factor of two starting from KNM3 [s:008]
- ⁸³ᵐKr conversion-electron calibration technique for characterizing electric-potential variations [s:008]
- Combined maximum-likelihood fit across statistically independent campaigns with appropriate Gaussian
  and Poisson likelihood functions [s:011]
- High reproducibility of retarding-energy set points (standard deviation <10 mV) enabling count summation
  within campaigns [s:010]
problem_structure:
  objects: Tritium β-decay electrons near the kinematic endpoint of the energy spectrum, measured through
    a MAC-E filter spectrometer with retarding potential qU. The effective electron antineutrino mass
    m²ν = ∑i |Uei|²mi² is the physical parameter encoded in the spectral shape [s:005].
  unknown: The absolute squared effective electron antineutrino mass m²ν, or equivalently an upper bound
    on mν at a given confidence level [s:005].
  constraints: Signal count rate is less than one count per second at qU ≳ E0 − 10 eV, imposing stringent
    background requirements [s:007]. External backgrounds from gamma radiation and cosmic-ray muons are
    mitigated by magnetic shielding and electric potentials on wire electrodes [s:007]. The fit must account
    for column density, energy-loss function, time-dependent background rate, and source-potential variations
    as systematic uncertainties [s:012].
  objective: Maximize sensitivity to m²ν by collecting maximum statistics with minimum background and
    systematic uncertainty, then extract the best-fit value and confidence-level bound via combined maximum-likelihood
    fit [s:011].
  regime: Sub-eV neutrino mass regime with approximately 36 million electron events collected over 259
    measurement days, operating at 84% of design column density [s:005][s:008].
  invariants: The squared mass splittings between neutrino mass eigenstates are fixed by oscillation measurements.
    The PMNS matrix elements |Uei|² provide fixed flavor admixture weights. The tritium endpoint energy
    E0 is a known constant. The MAC-E filter transmission function is stable and reproducible [s:010].
failed_attempts:
- approach: Previous Mainz and Troitsk experiments using less sensitive spectrometers
  operator_class: prior_heuristic
  failure_class: asymptotic_or_regime_breakdown
  why_it_failed: The long-standing bounds on neutrino mass obtained by the previous Mainz and Troitsk
    experiments were improved by a factor of two by KATRIN's first campaign, indicating those experiments
    lacked the statistical power and background suppression to reach sub-eV sensitivity [s:005].
  span: s:005
- approach: KATRIN first measurement campaign alone (KNM1)
  operator_class: prior_heuristic
  failure_class: asymptotic_or_regime_breakdown
  why_it_failed: The first campaign improved bounds by a factor of two over Mainz and Troitsk but operated
    at only ρd = 1.08 × 10²¹ m⁻² column density, far below the design value, leaving insufficient statistics
    to reach sub-eV sensitivity [s:008].
  span: s:008
- approach: KATRIN second campaign alone (KNM2)
  operator_class: prior_heuristic
  failure_class: asymptotic_or_regime_breakdown
  why_it_failed: The second campaign achieved the world's first sub-eV constraint of mν < 0.8 eV at 90%
    CL based on six million electron events, but the limited statistics and unmitigated background in
    the nominal-analyzing-plane configuration left room for a factor-of-two improvement [s:005].
  span: s:005
operator_interface:
  requires:
  - A kinematic endpoint in a decay or emission spectrum whose shape is sensitive to a sub-threshold mass-like
    parameter
  - A retarding-potential or equivalent threshold filter that transmits only particles above a precisely
    tunable energy cut
  - A stable, reproducible set-point system enabling coherent combination of data taken across multiple
    campaigns
  - A calibration source with known spectral lines co-circulated or injected to track systematic drifts
    in the effective potential
  produces:
  - A tightened upper bound on the sub-threshold mass-like parameter at a stated confidence level
  - A best-fit point estimate (possibly negative due to statistical fluctuation) with a goodness-of-fit
    p-value confirming model adequacy
  - A decomposition of total uncertainty into dominant statistical and sub-dominant systematic contributions
  conflicts_with:
  - When the signal count rate drops so low that Poisson statistics dominate all measurement bins, the
    Gaussian likelihood approximation for high-count campaigns becomes invalid and must be replaced, degrading
    combined sensitivity
  - When the retarding potential drifts by more than the sub-eV energy scale of interest, the kinematic
    endpoint region is smeared and the mass sensitivity is lost
operator_card:
  operator_class: precision_instrumentation_or_calibration
  abstract_form: 'A precision threshold-filtering instrument, calibrated against known spectral lines
    and operated across multiple campaigns with progressively increased throughput and reduced background,
    accumulates statistics near a kinematic endpoint to tighten an upper bound on a sub-threshold mass-like
    parameter via combined maximum-likelihood fitting.

    '
  before_state: 'A decay spectrum with a kinematic endpoint whose shape encodes a sub-threshold mass-like
    parameter; the signal count rate near the endpoint is less than one event per second, buried under
    external backgrounds; prior campaigns have accumulated limited statistics yielding only a loose upper
    bound.

    '
  obstacle: 'The signal rate near the spectral endpoint is orders of magnitude below the background rate,
    and the parameter of interest shifts the spectral shape by less than the energy resolution, so direct
    observation requires simultaneously maximizing signal throughput, minimizing background, and controlling
    systematic drifts in the effective potential to sub-parameter precision.

    '
  transformation: '(1) Increase the source column density toward design value to raise signal rate proportionally.
    (2) Shift the analyzing-plane configuration to suppress background by a factor of two while preserving
    signal acceptance. (3) Introduce a co-circulated calibration source with known conversion-electron
    lines to track and correct time-dependent potential drifts. (4) Combine all campaigns via a joint
    maximum-likelihood fit using Gaussian likelihood for high-count data and Poisson likelihood for low-count
    data, summing negative log-likelihoods across statistically independent data sets.

    '
  invariant_exploited: 'The MAC-E filter principle conserves the adiabatic invariant (magnetic moment),
    aligning particle momenta with field lines so that transmission depends only on the total energy relative
    to a precisely known retarding potential; the spectral endpoint shape depends on the mass-like parameter
    in a fixed, calculable way independent of absolute normalization, enabling a shape-only fit.

    '
  cost_paid: 'The shifted-analyzing-plane configuration reduces the count rate per detector patch by a
    factor of 14, forcing Poisson statistics in those bins and increasing per-bin variance; the combined
    fit must marginalize over column density, energy-loss function, time-dependent background, and source-potential
    variations as nuisance parameters, inflating the total uncertainty beyond the purely statistical floor.

    '
  preconditions:
  - A decay or emission process with a well-defined kinematic endpoint whose spectral shape is sensitive
    to the target parameter
  - A retarding-potential or equivalent energy-threshold filter with sub-parameter-level stability and
    reproducibility
  - A calibration source emitting known-energy lines that can be co-circulated or injected to monitor
    systematic drifts
  - Multiple statistically independent data campaigns with reproducible set-points enabling coherent combination
  failure_modes:
  - If the retarding potential drifts by more than the sub-parameter energy scale, the endpoint region
    is smeared and the mass sensitivity is irrecoverably lost
  - If the source column density is too low, the signal rate remains below one event per second and the
    measurement becomes background-dominated regardless of background suppression
  - If systematic uncertainties (column density, energy loss, potential drift) are not independently constrained,
    they dominate the total error budget and the statistical improvement from added data yields diminishing
    returns
  - If the goodness-of-fit degrades (p-value drops), the spectral model or background model is inadequate
    and the extracted bound is unreliable
sources:
- id: W4399912888
  title: Direct neutrino-mass measurement based on 259 days of KATRIN data
  url: https://doi.org/10.1126/science.adq9592
solves:
- P-direct-neutrino-mass-measurement-based-on-259-days-of-ka
uses:
- precision-retarding-potential-threshold-filtering
- combined-maximum-likelihood-heteroscedastic-fit
breaks_obstacle:
- sub-unit-signal-rate-buried-in-background
depends_on: []
combines_with: []
provenance:
  memory_snapshot_sha: 3e5cf77ba2da
  domain_engineer:
    role: eng-04
    exec_on: eng-12
    box: BoxD
    port: '19012'
    tok_s: 66.58
  clarity_editor:
    role: eng-08
    exec_on: eng-12
    box: BoxD
  operator_normalizer:
    role: eng-10
    exec_on: eng-19
    box: BoxE
  intake_triage:
    role: eng-11
    exec_on: eng-17
    box: BoxE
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
- **What Was Getting In The Way:** The absolute neutrino mass scale remained unknown despite precision measurements of squared mass splittings, because neutrinos are at least six orders of magnitude lighter than other fermions, suggesting a new type of mass-generation mechanism that could involve heavy non-active neutrinos [s:004].
- **What Changed:** The authors combined the first five measurement campaigns, collecting 36 million electrons over 259 measurement days, which represents six times the statistics of previous data sets [s:004].
- **What Moved:** The squared neutrino mass best-fit value became m²ν = −0.14+0.13−0.15 eV², tightening the laboratory-based direct bound to mν < 0.45 eV at 90% CL [s:012].
- **One-Sentence Insight:** Increasing tritium source column density and reducing background through shifted-analyzing-plane configuration enabled a factor-of-two improvement in sensitivity [s:014].
- **The Trick:** The MAC-E spectrometer principle aligns electron momenta with magnetic field lines while applying a precisely known electrostatic retarding potential, allowing only electrons with energy E > qU to pass [s:006].
- **Counterfactual:** Without the six-fold statistics increase and background reduction, KATRIN would not have achieved the sub-eV constraint improvement demonstrated in this work [s:013].

## 1. What Was the Problem?
The discovery of neutrino flavor oscillations implies the existence of different mass states and contradicts the hypothesis of massless neutrinos in the Standard Model of elementary particles [s:004]. While the squared mass splittings are measured with ever-increasing precision, the absolute neutrino mass scale remains unknown [s:004]. Neutrinos come in three flavors νl, named according to their corresponding charged-lepton partners, l ∈ {e, µ, τ} [s:004]. Neutrino flavor oscillations identify them as superpositions of individual mass states, νi, i ∈ {1, 2, 3}, with mass values mi [s:004]. The squared effective electron antineutrino mass, m²ν = ∑i |Uei|²mi², is probed through the phase space available for electron emission near the kinematic endpoint of the β-decay energy spectrum [s:005]. This approach is independent of both the cosmological model and the neutrino nature [s:005].

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)
The KArlsruhe TRItium Neutrino experiment (KATRIN) leads the direct neutrino mass exploration [s:005]. Based on the first measurement campaign, long-standing bounds on the neutrino mass obtained by the previous Mainz and Troitsk experiments were improved by a factor of two [s:005]. The addition of the second campaign resulted in the world's first sub-eV constraint of mν < 0.8 eV at 90% CL, which was based on six million electron events in the analysis region [s:005]. The signal count rate is less than one count per second (cps) at qU ≳ E0 − 10 eV, which puts stringent requirements on the background rate [s:007]. External backgrounds due to gamma radiation and cosmic-ray muons are mitigated by the magnetic shielding and the electric potential on the wire electrode system of the MAC-E spectrometers [s:007].

## 3. What Solution Worked
The authors present the result of the first five measurement campaigns with 36 million electrons collected over 259 measurement days [s:005]. Key configuration changes include raising the tritium gas column density from ρd = 1.08 × 10²¹ m⁻² in KNM1 to 4.20 × 10²¹ m⁻² in KNM2, corresponding to 84% of the design value [s:008]. Starting from KNM3, the background was reduced by a factor of two using the shifted-analyzing-plane setting [s:008]. A powerful technique to characterize the electric-potential variations in the source with ⁸³ᵐKr conversion electrons was introduced after KNM3 [s:008]. The simultaneous fit of the first five measurement campaigns yields a squared neutrino mass m²ν = −0.14+0.13−0.15 eV² with an excellent goodness-of-fit [s:012].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)
1. The tritium gas column density was raised from ρd = 1.08 × 10²¹ m⁻² in KNM1 to 4.20 × 10²¹ m⁻² in KNM2, corresponding to 84% of the design value [s:008].
2. Starting from KNM3, the background was reduced by a factor of two using the shifted-analyzing-plane setting, validated by β-spectrum scans in both shifted and nominal symmetrical configurations [s:008].
3. The ⁸³ᵐKr calibration technique with co-circulation mode of krypton with tritium at high column density of ρd was introduced after KNM3 to characterize electric-potential variations [s:008].
4. The parameter inference is performed by a combined maximum-likelihood fit to statistically independent data sets, minimizing the sum of the negative logarithm of the likelihoods [s:011].
5. For campaigns operated in the nominal-analyzing-plane configuration, the standard normal likelihood function is used, assuming a Gaussian distribution of the measured counts [s:011].
6. For campaigns in the shifted analyzing plane configuration, where the subdivision of data into detector patches leads to a 14-times-lower count rate, the Poisson likelihood function is used [s:011].
7. The total uncertainty is dominated by the statistical error, followed by the uncertainties of the column density, the energy-loss function, the time-dependent background rate, and the source-potential variations [s:012].

## 5. Concrete Walkthrough / Core Equation
The squared effective electron antineutrino mass is defined as m²ν = ∑i |Uei|²mi², where Uei are the PMNS matrix elements and mi are the individual neutrino mass eigenstates [s:005]. This formula represents the incoherent sum of mass states weighted by their electron-flavor admixture [d:toy_check].

```python
# [d:toy_check]
import numpy as np

# Toy example: three neutrino mass states with typical values
m_squared = np.array([0.0, 8.6e-5, 2.5e-3])  # eV² (approximate splittings)
U_e_squared = np.array([0.67, 0.22, 0.11])   # |Ue1|², |Ue2|², |Ue3|² (toy values)

# Calculate effective mass squared
m_nu_squared = np.sum(U_e_squared * m_squared)

# Verify the formula structure
assert m_nu_squared >= 0, "Effective mass squared must be non-negative"
assert np.allclose(m_nu_squared, 0.67*0.0 + 0.22*8.6e-5 + 0.11*2.5e-3), "Formula verification failed"
```

## 6. Verification & Where It Breaks
The simultaneous fit of the first five measurement campaigns yields a squared neutrino mass m²ν = −0.14+0.13−0.15 eV² with an excellent goodness-of-fit, where the corresponding p-value is 0.84 [s:012]. Negative m²ν estimates due to statistical fluctuations are allowed by the spectrum model [s:012]. Both analysis teams obtain the same result within 4% of the total m²ν uncertainty [s:012]. The high reproducibility of the retarding-energy set points (with a standard deviation of <10 mV) and the stability of the operational parameters allows the combination of the β-spectrum scans within one campaign by summing the counts recorded at a given set point [s:010]. KATRIN aims to reach 1000 measurement days by the end of 2025, which will correspond to about five times the statistics of the work presented here [s:014]. Based on the current operational conditions, they expect to reach a final sensitivity of better than 0.3 eV at 90% CL [s:014].
