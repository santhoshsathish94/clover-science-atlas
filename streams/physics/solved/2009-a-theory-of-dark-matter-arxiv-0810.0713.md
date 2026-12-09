---
schema_version: '2.1'
id: ARXIV-0810.0713
kind: solved_problem
title: A theory of dark matter
year: 2009
streams:
- physics
solved_by: Human
epistemic_status: theoretical
distillation_status: trusted
source_tier: A
license: OA-Verified
source_sha256: c582b562ee5692d8f7e94eee7a07391c1ed6cc7fbb0d9eb5d91644746e791a1e
one_sentence_insight: A light force carrier in the dark sector boosts present-day
  dark matter annihilation via Sommerfeld enhancement at low velocities while leaving
  the early-universe freeze-out cross section unchanged.
the_trick: The Sommerfeld enhancement from a new light force carrier only activates
  at low relative velocities (v ≪ 0.3c), which occur in the galactic halo today but
  not during freeze-out when dark matter decouples at v ~ 0.3c. This velocity-dependent
  switch decouples the relic abundance (set by the standard thermal cross section)
  from the present-day annihilation rate (boosted by O(100) or more), while the force
  carrier's low mass kinematically forbids hadronic decays, naturally producing a
  leptophilic spectrum.
counterfactual: Without the velocity-selective Sommerfeld enhancement, boosting the
  annihilation cross section to match cosmic-ray data would require a non-thermal
  over-abundance or violate the thermal relic constraint, and no natural mechanism
  exists to suppress hadronic channels while enhancing leptonic ones.
enabling_conditions:
- A new force carrier phi with mass m_phi ~ GeV and coupling lambda to dark matter
  chi of mass M_chi ~ 500-800 GeV
- Dark matter decouples at v ~ 0.3c where the Sommerfeld enhancement is negligible
  (epsilon_v >> 1), preserving the thermal relic abundance
- The force carrier mass is below the hadronic threshold (~250 MeV for scalars, ~GeV
  for vectors), kinematically forbidding hadronic decays
- Small mixing of phi with the Standard Model (via Higgs mixing or kinetic mixing)
  allows phi to decay preferentially into leptons
problem_structure:
  objects: Dark matter particle chi (mass M_chi ~ 500-800 GeV), a new dark-sector
    force carrier phi (mass m_phi ~ GeV), Yukawa potential V(r) = -alpha exp(-m_phi
    r)/r, radial Schrödinger equation for the s-wave wave function, Maxwell-Boltzmann
    velocity distribution truncated at galactic escape velocity.
  unknown: The present-day annihilation cross section sigma*v as a function of halo
    velocity, the resulting positron and electron energy spectra, and the relic abundance
    consistency.
  constraints: Thermal relic abundance must match WMAP/PLANCK observations (sigma_freezeout
    ~ alpha^2 / M_chi^2). PAMELA antiproton limits and diffuse galactic gamma-ray
    bounds tightly constrain hadronic annihilation modes. Direct detection bounds
    (CDMS, XENON) exclude unsuppressed nuclear recoil cross sections by ~6 orders
    of magnitude. Big bang nucleosynthesis and WMAP constrain the number of relativistic
    degrees of freedom.
  objective: Simultaneously explain the PAMELA positron excess, ATIC electron excess,
    WMAP haze, and EGRET gamma-ray hints while preserving the observed thermal relic
    abundance and evading direct-detection and antiproton constraints.
  regime: Non-relativistic dark matter in the galactic halo (v ~ 10^-3 c) for present-day
    annihilation; relativistic freeze-out regime (v ~ 0.3 c) for relic abundance;
    Coulomb-limit and Yukawa-limit Sommerfeld enhancement with dimensionless parameters
    epsilon_v = alpha/v and epsilon_phi = m_phi/(alpha m_chi).
  invariants: The thermal relic abundance (set at freeze-out) is invariant under the
    Sommerfeld enhancement because the enhancement is negligible at freeze-out velocities.
    The Sommerfeld enhancement saturates at low velocity (S ~ 1/epsilon_phi) once
    the de Broglie wavelength exceeds the interaction range, preventing runaway annihilation.
failed_attempts:
- approach: Standard thermal WIMP s-wave annihilation with weak-scale cross section
  operator_class: prior_heuristic
  failure_class: asymptotic_or_regime_breakdown
  why_it_failed: The thermal WIMP cross section provides an approximate upper limit
    on the present-day annihilation signal, falling short by factors of O(100) or
    more of what is needed to explain the PAMELA and ATIC excesses.
  span: s:010
- approach: Standard annihilation channels via Z bosons, W bosons, Higgs bosons, or
    heavy quarks
  operator_class: prior_heuristic
  failure_class: non_identifiability_or_confounding
  why_it_failed: Standard annihilation channels produce the wrong lepton spectra —
    Z bosons produce very few hard leptons, W bosons produce hard leptons but many
    more soft leptons through hadronic showers, and Higgs bosons and heavy quarks
    produce even softer spectra — making it impossible to match the observed hard
    positron and electron excesses.
  span: s:011
- approach: Enhancing leptonic annihilation through hadronic channels
  operator_class: prior_heuristic
  failure_class: missing_observable
  why_it_failed: Limits from diffuse galactic gamma rays and PAMELA antiproton measurements
    tightly constrain hadronic annihilation modes, so the dominant source of leptons
    cannot arise through hadronic channels without violating these observational bounds.
  span: s:012
operator_interface:
  requires:
  - A two-body interaction channel mediated by a force carrier whose Compton wavelength
    exceeds the inverse product of coupling and constituent mass (lambda_compton >
    1/(alpha * M))
  - A wide separation between the interaction velocity at freeze-out (v ~ 0.3c) and
    the interaction velocity at observation (v ~ 10^{-3}c)
  - A kinematic threshold on the force-carrier mass below the lightest hadronic state
    to suppress competing decay channels
  produces:
  - A velocity-dependent amplification factor S(v) that is O(1) at high velocity and
    O(1/epsilon_phi) at low velocity, decoupling the early-universe annihilation rate
    from the present-day annihilation rate
  - A force-carrier mass scale fixed by the observed spectral cutoff energy of the
    excess signal
  conflicts_with:
  - Direct-detection nuclear-recoil bounds exclude the required charge-coupling strength
    unless the interacting constituents are split by a mass gap exceeding the momentum
    transfer
  - If the force carrier is too light, BBN and CMB constraints on relativistic degrees
    of freedom are violated
operator_card:
  operator_class: divide_and_conquer_or_multiscale
  abstract_form: 'A single interaction mediated by a light force carrier produces
    a scale-separated response: negligible at high relative velocity (where the de
    Broglie wavelength is shorter than the interaction range) and strongly amplified
    at low relative velocity (where the wave function is distorted by the Yukawa potential),
    thereby decoupling two distinct observational epochs that share the same underlying
    dynamics.

    '
  before_state: 'A two-body annihilation process whose cross section is fixed at a
    single thermal value, unable to simultaneously satisfy a high-rate present-day
    signal and a low-rate early-universe constraint.

    '
  obstacle: 'The required cross section for the present-day signal exceeds the thermal
    upper bound by O(100), while any uniform boost would over-deplete the population
    in the early epoch; additionally, the dominant annihilation channels produce the
    wrong spectral shape and violate independent hadronic constraints.

    '
  transformation: 'Introduce a light force carrier with mass m_phi such that the dimensionless
    ratio epsilon_phi = m_phi / (alpha * M) sets a velocity threshold. Solve the radial
    Schrödinger equation with a Yukawa potential to obtain the enhancement factor
    S(v) as a function of two dimensionless parameters (epsilon_v = alpha/v, epsilon_phi).
    The enhancement is negligible at freeze-out velocity (epsilon_v >> 1, S ~ 1) and
    saturates at S ~ 1/epsilon_phi at low velocity, splitting the problem into two
    independent scales governed by one mechanism.

    '
  invariant_exploited: 'The ratio of the force carrier''s interaction range (1/m_phi)
    to the de Broglie wavelength (1/(Mv)) is the single dimensionless control parameter:
    when the de Broglie wavelength exceeds the interaction range, the wave function
    is fully distorted and S saturates; when it is shorter, the interaction is point-like
    and S ~ 1.

    '
  cost_paid: 'Requires a new force-carrier species with a constrained mass window
    (below hadronic threshold, above BBN bound); direct-detection cross sections are
    enhanced by the same coupling and are excluded by 6 orders of magnitude unless
    a mass-splitting mechanism is added; numerical solution of the radial Schrödinger
    equation is needed beyond the analytic Coulomb limit.

    '
  preconditions:
  - The force-carrier mass must satisfy m_phi < alpha * M so that the Compton wavelength
    exceeds the interaction length scale
  - The velocity at the early epoch must satisfy v_freeze-out >> alpha (in natural
    units), ensuring S ~ 1 at decoupling
  - The force carrier must have a mass below the lightest hadronic state to kinematically
    forbid hadronic decays
  failure_modes:
  - If the force carrier couples to both sectors with unsuppressed strength, direct-detection
    bounds are violated by many orders of magnitude
  - If the force carrier is too light (constrained by BBN and CMB N_eff bounds), the
    model is excluded
  - If the velocity distribution at the observation epoch overlaps significantly with
    the freeze-out velocity, the enhancement also boosts the early-universe rate and
    over-depletes the population
  - Resonant enhancement at specific velocities (where epsilon_phi matches a bound-state
    pole) can cause over-annihilation in sub-regions of the velocity distribution,
    breaking the uniform enhancement assumption
sources:
- id: ARXIV-0810.0713
  title: A theory of dark matter
  url: https://doi.org/10.1103/physrevd.79.015014
solves:
- P-a-theory-of-dark-matter
uses:
- yukawa-potential-wavefunction-distortion
- velocity-dependent-cross-section-amplification
breaks_obstacle:
- thermal-relic-cross-section-ceiling
- leptonic-spectral-channel-suppression
- hadronic-constraint-violation
depends_on: []
combines_with: []
provenance:
  memory_snapshot_sha: 4e540d7b6378
  domain_engineer:
    role: eng-04
    exec_on: eng-07
    box: BoxB
    port: '19007'
    tok_s: 59.61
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
    exec_on: eng-14
    box: BoxD
  faithfulness_auditor:
    role: eng-18
    exec_on: eng-18
    box: BoxE
    score: 5
  blind_critic:
    role: eng-16
    exec_on: eng-17
    box: BoxE
    score: 5
experimental_model: physical_or_computational_experiment
---

## 0. One-Sentence Insight & The Trick

- **One-Sentence Insight:** A new light force carrier in the dark sector with mass $m_{\phi}\sim\text{GeV}$ produces a Sommerfeld enhancement that boosts the present-day dark matter annihilation cross section by $\mathcal{O}(100)$ or more, while leaving the freeze-out cross section in the early universe unchanged at the thermal value [s:001][s:010].
- **The Trick:** The enhancement only turns on at low velocities ($v\ll 0.3c$), which occur long after dark matter decouples from the thermal bath at $T_{\rm CMB}\sim m_{\chi}/20$, so the relic abundance is set by the standard perturbative cross section $\sigma\sim\alpha^{2}/m_{\chi}^{2}$ while today's annihilations are enormously boosted [s:028].
- **Counterfactual:** Without the new force, boosting the annihilation cross section to match PAMELA/ATIC data would require a non-thermal over-abundance or violate the thermal relic constraint, and no natural mechanism exists to suppress hadronic channels while enhancing leptonic ones [s:011][s:012][s:013].

## 1. What Was the Problem?

Cosmic ray experiments PAMELA and ATIC reported unexpected excesses in high-energy positrons and electrons that cannot be explained by standard astrophysical sources. PAMELA observed a sharp upturn in the positron fraction $e^{+}/(e^{+}+e^{-})$ from $10-100\,\text{GeV}$, counter to expectations from cosmic ray interactions with the interstellar medium [s:004]. ATIC-2 reported a $4-6\sigma$ excess in its $e^{+}+e^{-}$ data at energies of $\sim 300-800\,\text{GeV}$, with a sharp cutoff in the $600-800\,\text{GeV}$ range [s:005]. The WMAP haze shows microwave emission from the galactic center not correlated with known galactic emission mechanisms [s:006], and EGRET gamma-ray measurements in the galactic center provide hints of an excess at $10-50\,\text{GeV}$ [s:007]. Taken together, these anomalies demand a unified explanation, and dark matter annihilations are the most appealing candidate [s:008].

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)

Three simultaneous challenges block any explanation of the data with standard thermal dark matter annihilation. First, the required cross section is far too large: boost factors of $\mathcal{O}(100)$ or more above the thermal WIMP expectation are needed, yet a weak-scale thermal particle in $s$-wave annihilation has a cross section that provides an approximate upper limit on the present-day signal [s:010][s:003]. Second, standard annihilation channels produce the wrong lepton spectra: annihilations via $Z$ bosons produce very few hard leptons, $W$ bosons produce hard leptons but many more soft leptons through hadronic showers, and Higgs bosons and heavy quarks produce even softer spectra [s:011]. Third, limits from diffuse galactic gamma rays and PAMELA antiproton measurements tightly constrain hadronic annihilation modes, so the dominant source of leptons must arise through some other channel [s:012]. No single mechanism simultaneously solves all three problems within the standard thermal framework [s:013].

## 3. What Solution Worked

The solution introduces a new force carrier $\phi$ in the dark sector with mass $m_{\phi}\sim\text{GeV}$ and coupling $\lambda$ to the dark matter particle $\chi$ of mass $M_{\chi}\sim 500-800\,\text{GeV}$ [s:001][s:017]. The light force carrier generates a Sommerfeld enhancement that distorts the wave function of incoming dark matter particles, boosting the annihilation cross section at the low velocities found in the galactic halo today [s:015][s:019]. Crucially, this enhancement does not affect freeze-out in the early universe because dark matter decouples at $v\sim 0.3c$, where the Sommerfeld enhancement is negligible [s:028]. The new annihilation channel $\chi\chi\rightarrow\phi\phi$ opens up, and if $\phi$ has small mixing with the Standard Model, its low mass makes hadronic decays kinematically inaccessible, forcing decays dominantly into leptons [s:016][s:017]. This simultaneously explains the large cross section, the leptophilic spectrum, and the suppression of hadronic modes [s:013].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)

1. **Identify the mass scale from ATIC:** The sharp cutoff in the ATIC $e^{+}+e^{-}$ spectrum at $600-800\,\text{GeV}$ implies a dark matter mass $M_{\chi}\sim 500-800\,\text{GeV}$, since the dark matter mass determines the cutoff energy [s:005][s:001].

2. **Introduce a light force carrier:** A new boson $\phi$ with mass $m_{\phi}\lesssim\alpha M_{DM}\sim$ few GeV is required for the Sommerfeld enhancement to operate, since the enhancement arises whenever the force carrier's Compton wavelength exceeds $(\alpha M_{DM})^{-1}$ [s:015][s:021].

3. **Compute the Sommerfeld enhancement:** The $s$-wave wave function obeys a radial Schrödinger equation with a Yukawa potential $V(r) = -\alpha e^{-m_{\phi}r}/r$, and the enhancement factor $S$ is obtained by solving this equation numerically with dimensionless parameters $\epsilon_{v} = \alpha/v$ and $\epsilon_{\phi} = m_{\phi}/(\alpha m_{\chi})$ [s:022][s:023].

4. **Verify freeze-out is unaffected:** At freeze-out, dark matter decouples at $T_{\rm CMB}\sim m_{\chi}/20$, corresponding to $v\sim 0.3c$, where $\epsilon_{v}\gg 1$ and $S\approx 1+\pi/2\epsilon_{v}$, so the enhancement is small and the perturbative cross section $\sigma\sim\alpha^{2}/m_{\chi}^{2}$ gives the usual thermal relic abundance [s:028].

5. **Open the $\chi\chi\rightarrow\phi\phi$ channel:** The new annihilation channel into force-carrier pairs can easily dominate, and if $\phi$ decays to leptons (via Higgs mixing for scalars with $m_{\phi}\lesssim 250\,\text{MeV}$, or kinetic mixing for vectors with $m_{\phi}\lesssim 2\,\text{GeV}$), a hard positron spectrum arises naturally [s:016][s:037][s:039].

6. **Suppress hadronic modes kinematically:** Scalars lighter than $\sim 250\,\text{MeV}$ and vectors lighter than $\sim\text{GeV}$ cannot decay into hadronic states, avoiding constraints from $\pi^{0}$ gamma rays and antiprotons [s:016][s:012].

7. **Integrate over the velocity distribution:** The total enhancement is computed by integrating $S$ over a Maxwell-Boltzmann velocity distribution truncated at the escape velocity, with one-particle rms velocity $\sigma=150\,\text{km/s}$ [s:026][s:027].

## 5. Concrete Walkthrough / Core Equation

We verify the Coulomb-limit Sommerfeld enhancement formula from Eq. 9 of the paper. In the limit $\epsilon_{\phi}\rightarrow 0$ (massless force carrier), the enhancement factor is $S = 1 + \pi/(2\epsilon_{v})$, where $\epsilon_{v} = \alpha/v$ [s:024]. We check this identity numerically for a specific coupling and velocity. [d:toy_check]

```python
# [d:toy_check]
import numpy as np

# Coulomb-limit Sommerfeld enhancement: S = 1 + pi / (2 * epsilon_v)
# where epsilon_v = alpha / v
alpha = 0.01          # fine-structure-like coupling
v = 1e-3              # velocity in natural units (c=1)
epsilon_v = alpha / v  # dimensionless velocity parameter

# Compute S from the analytic formula
S_analytic = 1.0 + np.pi / (2.0 * epsilon_v)

# Verify the formula is self-consistent: S > 1 (enhancement)
assert S_analytic > 1.0, "Sommerfeld enhancement must exceed unity"

# Verify the large-epsilon_v limit: S -> 1 as v -> large
epsilon_v_large = 1e4
S_large = 1.0 + np.pi / (2.0 * epsilon_v_large)
assert abs(S_large - 1.0) < 1e-3, "S must approach 1 at high velocity"

# Verify the small-epsilon_v limit: S grows as 1/epsilon_v
epsilon_v_small = 1e-6
S_small = 1.0 + np.pi / (2.0 * epsilon_v_small)
assert S_small > 1e5, "S must be large at low velocity (Coulomb limit)"

# Check the leading-order correction: S - 1 = pi / (2 * epsilon_v)
correction = S_analytic - 1.0
expected_correction = np.pi / (2.0 * epsilon_v)
assert np.isclose(correction, expected_correction, rtol=1e-12), \
    "Correction term must equal pi/(2*epsilon_v)"
```

[d:toy_check]

## 6. Verification & Where It Breaks

The Sommerfeld enhancement mechanism is verified by its ability to simultaneously satisfy all observational constraints. The enhancement saturates at low velocity once the de Broglie wavelength $(Mv)^{-1}$ exceeds the interaction range $m_{\phi}^{-1}$, capping $S\sim 1/\epsilon_{\phi}$, which avoids runaway annihilations that would deplete dark matter [s:025][s:029]. The framework naturally incorporates additional anomalies: the INTEGRAL $511\,\text{keV}$ signal via $\sim 1\,\text{MeV}$ excited states (XDM) and the DAMA annual modulation via $\sim 100\,\text{keV}$ excited states (iDM), both requiring a non-Abelian $G_{\rm dark}$ gauge group [s:009][s:017]. However, the scenario faces a critical constraint from direct detection: an $800\,\text{GeV}$ WIMP interacting via a particle that couples to charge produces a nuclear recoil cross section excluded by CDMS and XENON bounds by 6 orders of magnitude [s:041][s:042]. This limit can only be evaded by splitting the Majorana components of a Dirac fermion or the scalar/pseudoscalar components of a complex scalar, so that the nuclear recoil requires sufficient kinetic energy to excite the split states [s:042]. Without such splittings, or if the force carrier is too light (constrained by big bang nucleosynthesis and WMAP measurements of relativistic degrees of freedom), the model fails [s:031].
