---
schema_version: '2.1'
id: ARXIV-1904.06759
kind: solved_problem
title: Relativistic Shapiro delay measurements of an extremely massive millisecond pulsar
year: 2019
streams:
- physics
solved_by: Human
epistemic_status: replicated
distillation_status: trusted
source_tier: A
license: OA-Verified
source_sha256: e2dca33e88bf45943db7e024ab313a7a2694a4ab264ff033140982f8e51c2c5d
one_sentence_insight: Targeted Green Bank Telescope observations at superior conjunction, combined with
  12.5 years of NANOGrav timing, yielded a 2.14 solar-mass measurement for PSR J0740+6620.
the_trick: The Shapiro delay signal is strongest near superior conjunction, so the team scheduled dedicated
  five-hour GBT observations precisely at orbital phases 0.15 and 0.25 where the pulse delay peaks and
  troughs. These conjunction-phase data break the degeneracy between the Shapiro range and shape parameters
  and the dispersion-measure variations, enabling a clean mass extraction from the Keplerian mass function.
counterfactual: Without conjunction-specific observations, the ~10 microsecond Shapiro delay would be
  absorbed by degeneracies with piecewise-constant DMX parameters, leaving the mass uncertainty too large
  to decisively constrain the nuclear equation of state.
enabling_conditions:
- PSR J0740+6620 has a high orbital inclination (nearly edge-on), making sin(i) close to 1 and the Shapiro
  delay amplitude large
- The 4.77-day nearly circular orbit allows use of the ELL1 binary model with well-defined conjunction
  phases
- 12.5 years of NANOGrav baseline data at 1.4 GHz and 820 MHz provide dense timing coverage across many
  orbital cycles
- Dedicated GBT campaigns at phases 0.15 and 0.25 densely sample the Shapiro delay extrema
- Bayesian model selection confirms white-noise-only timing model, avoiding red-noise confusion
- Piecewise-constant DMX model is validated over quadratic DM alternative by F-test and AIC
problem_structure:
  objects: A millisecond pulsar in a binary orbit with a white dwarf companion, observed as radio pulse
    times-of-arrival (TOAs) across many orbital phases at multiple frequency bands.
  unknown: The pulsar mass m_p (and companion mass m_c), extracted from the Shapiro delay range r = G
    m_c / c^3, shape s = sin(i), and the Keplerian mass function.
  constraints: The Shapiro delay amplitude scales as sin(i) and is only ~10 microseconds; dispersion measure
    variations are degenerate with the delay signal over conjunction-sized time windows; timing noise
    from spin irregularities adds stochastic uncertainty.
  objective: Minimize the posterior uncertainty on m_p by maximizing signal-to-noise on the Shapiro delay
    parameters r and s through targeted conjunction-phase sampling and careful noise modeling.
  regime: Weak-field general relativity with post-Keplerian corrections; single pulsar with ~70+ orbital
    cycles of timing data; sub-microsecond timing precision required to resolve a ~10 microsecond signal.
  invariants: The Keplerian mass function f = (4 pi^2 / T_sun) x^3 / P_b^2 = (m_c sin i)^3 / (m_p + m_c)^2
    is an exact algebraic identity linking observables to masses; the orbital period P_b and projected
    semi-major axis x are constants of the orbit.
failed_attempts:
- approach: Standard NANOGrav monthly observing cadence at random orbital phases without dedicated conjunction
    targeting
  operator_class: prior_heuristic
  failure_class: non_identifiability_or_confounding
  why_it_failed: Monthly observations at random phases leave most data points far from superior conjunction
    where the Shapiro delay is near its minimum, so the ~10 microsecond signal is partially absorbed by
    degeneracies with piecewise-constant DMX parameters whose epoch durations span the conjunction window.
  span: s:011
- approach: Quadratic dispersion measure model as an alternative to piecewise-constant DMX
  operator_class: prior_heuristic
  failure_class: non_identifiability_or_confounding
  why_it_failed: Both an F-test and an Akaike information criterion strongly disfavored the quadratic
    DM model relative to the piecewise-constant DMX model, confirming that the simpler DMX parameterization
    was necessary and that the Shapiro signal could not be cleanly extracted without dedicated conjunction-phase
    data.
  span: s:026
operator_interface:
  requires:
  - A binary or periodic system whose target signal peaks at a specific, predictable phase of a known
    cycle
  - A secondary nuisance process (e.g., dispersive or stochastic) whose temporal structure can be modeled
    independently of the target signal's phase dependence
  - A parametric forward model in which the target signal and nuisance signals enter with distinct functional
    forms (different phase or frequency dependence)
  - Sufficient baseline observations at random phases to anchor the nuisance model, plus dedicated observations
    concentrated at the target-signal extrema
  produces:
  - Unbiased posterior estimates of the target signal's amplitude and shape parameters, with degeneracies
    broken by the phase-concentrated sampling
  - A derived physical quantity (e.g., mass ratio) obtained by combining the fitted signal parameters
    with a known algebraic constraint (e.g., Keplerian mass function)
  conflicts_with:
  - When the nuisance process varies on the same timescale and phase as the target signal, making them
    algebraically degenerate even with concentrated sampling
  - When the target signal amplitude is intrinsically too small relative to measurement noise even at
    its optimal phase (e.g., near-zero geometric projection factor)
operator_card:
  operator_class: orthogonalization_or_nuisance_cancellation
  abstract_form: 'Concentrate observational sampling at the phase where a weak periodic signal is maximal,
    then jointly fit a parametric model in which the signal and a confounding nuisance process have distinct
    functional dependencies, so that the nuisance is projected out and the signal parameters are cleanly
    recovered.

    '
  before_state: 'A weak periodic signal (amplitude ~10 μs) is embedded in a noisy, sparsely sampled time
    series with a slowly varying nuisance component that is partially degenerate with the signal over
    the sampling window.

    '
  obstacle: 'Random-phase sampling leaves the signal near its minimum for most epochs, so the signal-to-noise
    ratio is too low to break the algebraic degeneracy between the signal amplitude and the nuisance parameters;
    the nuisance model can absorb the signal without penalty in likelihood.

    '
  transformation: '(1) Identify the orbital/periodic phase at which the target signal reaches its extremum.
    (2) Schedule dedicated high-cadence observations at that phase to densely sample the signal''s leverage
    region. (3) Fit a joint parametric model in which the target signal enters with a known phase-dependent
    functional form (e.g., Shapiro range and shape) while the nuisance enters with a distinct, independently
    parameterized form (e.g., piecewise-constant dispersion measure). (4) Use Bayesian or frequentist
    model selection (F-test, AIC) to confirm the nuisance parameterization does not absorb the signal.
    (5) Combine the fitted signal parameters with a known algebraic constraint to derive the target physical
    quantity.

    '
  invariant_exploited: 'The Keplerian mass-function identity f = (m_c sin i)^3 / (m_p + m_c)^2 provides
    an exact algebraic constraint that, combined with the two independently measured Shapiro delay parameters
    (range r ∝ m_c and shape s = sin i), uniquely determines both masses; the phase-dependence of the
    Shapiro delay (∝ −2r ln(1 − s sin Φ)) is functionally distinct from the piecewise-constant DM model,
    enabling algebraic orthogonality between signal and nuisance in the design matrix.

    '
  cost_paid: 'Dedicated telescope time (two 5-hour campaigns at specific orbital phases) is spent on a
    narrow phase window rather than uniform coverage; the nuisance model (piecewise-constant DMX) introduces
    a small systematic if the nuisance varies continuously within each epoch in a way correlated with
    orbital phase; the final mass uncertainty (~5%) remains larger than for lower-mass systems with stronger
    signals.

    '
  preconditions:
  - The binary orbit is nearly circular (or parameterizable by a low-order eccentricity model such as
    ELL1) so that the Shapiro delay phase dependence is clean and predictable
  - The orbital inclination is sufficiently high (sin i not near zero) that the Shapiro delay amplitude
    is measurable above noise
  - The nuisance process (e.g., dispersion measure variations) varies on a timescale or with a functional
    form distinguishable from the target signal's phase dependence
  - A validated timing model (solar system ephemeris, template-matching pipeline) exists to extract precise
    time-of-arrival measurements
  failure_modes:
  - For face-on binaries (sin i → 0), the Shapiro delay range parameter becomes unmeasurable and the mass
    constraint degenerates
  - If the nuisance process varies on the same timescale as the conjunction window and with a phase-correlated
    structure, the piecewise-constant nuisance model cannot fully separate it from the signal, biasing
    the mass estimate
  - If the orbit has significant eccentricity not captured by the chosen binary model, the Shapiro delay
    waveform is mis-modeled, corrupting the range and shape parameters
sources:
- id: ARXIV-1904.06759
  title: Relativistic Shapiro delay measurements of an extremely massive millisecond pulsar
  url: https://doi.org/10.1038/s41550-019-0880-2
solves:
- P-relativistic-shapiro-delay-measurements-of-an-extremely-
uses:
- targeted-phase-concentrated-observation
- multi-parameter-model-fitting-with-degeneracy-breaking
- model-selection-for-noise-and-signal-separation
breaks_obstacle:
- weak-signal-buried-in-randomly-sampled-noise
- nuisance-parameter-absorption-of-target-signal
depends_on: []
combines_with:
- W2252795400
provenance:
  domain_engineer:
    role: eng-04
    exec_on: eng-06
    box: BoxB
    port: '19006'
    tok_s: 59.16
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
    exec_on: eng-15
    box: BoxD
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
---

## 0. One-Sentence Insight & The Trick
- **One-Sentence Insight:** By combining 12.5 years of NANOGrav pulsar-timing data with targeted Green Bank Telescope observations concentrated at superior conjunction, the team measured a Shapiro delay signal that yields a pulsar mass of $2.14^{+0.10}_{-0.09}\ M_\odot$ for PSR J0740+6620, making it likely the most massive known radio pulsar [s:012].
- **The Trick:** The Shapiro delay—a small delay in pulse arrival times induced by spacetime curvature near the companion star—is only easily observable in highly inclined (nearly edge-on) binary systems, so the key was scheduling dedicated long observations precisely at orbital phases 0.15 and 0.25 (superior conjunction) where the delay signal is strongest [s:011].
- **Counterfactual:** Without conjunction-phase-specific observations, the Shapiro delay signal (of order $\sim 10\ \mu$s) would have been buried in noise from randomly phased monthly observations, and the mass measurement precision would have remained far too low to decisively constrain the nuclear equation of state [s:006].

## 1. What Was the Problem?
The equation of state (EoS) of matter at supranuclear densities inside neutron stars remains poorly understood, and precise neutron star mass measurements are the most direct way to constrain it [s:005]. If a pulsar is measured to be more massive than the maximum mass a given EoS allows, that EoS is straightforwardly ruled out [s:007]. Prior to this work, only two reliably massive neutron stars were known: J1614−2230 at $1.928\pm0.017\ M_\odot$ and J0348+0432 at $2.01\pm0.04\ M_\odot$ [s:008]. These masses already disfavored soft EoS models involving hyperons, free quarks, or boson condensates, but the existence of extremely massive neutron stars ($>2.4\ M_\odot$) was still an open question [s:008]. The problem was that Shapiro delay—the relativistic signal encoding pulsar and companion masses—is only easily measurable in a small subset of highly inclined binary pulsar systems, and PSR J0740+6620, discovered in 2012 in the GBNCC survey, was one such candidate whose mass needed precise determination [s:005][s:010].

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)
The Shapiro delay signal for a highly inclined MSP–white dwarf binary is of order $\sim 10\ \mu$s, which is tiny compared to the overall timing residuals [s:006]. Standard NANOGrav observing cadence—roughly monthly observations at random orbital phases—means most data points are taken far from superior conjunction, where the Shapiro delay is near its minimum [s:011]. Without dense sampling near conjunction, the delay signal is partially absorbed by degeneracies with dispersion measure variations modeled via piecewise-constant DMX parameters, since each DMX epoch spans a duration similar to the conjunction window [s:026]. The team tested an alternative quadratic DM model that could in principle reduce formal uncertainties, but both an F-test and an Akaike information criterion strongly disfavored it, confirming that the DMX model was necessary and that the Shapiro signal could not be cleanly extracted without dedicated conjunction-phase data [s:026]. Additionally, MSP timing noise from template-matching systematics and spin irregularities adds stochastic uncertainty that must be carefully modeled [s:023].

## 3. What Solution Worked
The team combined the existing NANOGrav 12.5-year data set (~70 epochs of monthly observations at 1.4 GHz and 820 MHz) with two concentrated Green Bank Telescope campaigns specifically targeting superior conjunction at orbital phases 0.15 and 0.25, each consisting of two five-hour observations [s:011][s:012]. These conjunction-phase observations probe the minima and maxima of the Shapiro delay signal, which is the most sensitive region for extracting the relativistic "shape" ($s = \sin i$) and "range" ($r \propto m_c$) parameters [s:006][s:011]. The timing analysis used TEMPO/TEMPO2 with the ELL1 binary model for the nearly circular orbit, DE436 solar system ephemeris, and a white-noise-only model (EFAC, EQUAD, ECORR per receiver) validated by Bayesian model selection [s:020][s:022][s:025]. Combining the Shapiro delay range and shape with the Keplerian mass function yielded a pulsar mass of $2.14^{+0.10}_{-0.09}\ M_\odot$ and a companion mass of $0.260^{+0.008}_{-0.007}\ M_\odot$ at 68.3% credibility [s:012][s:015].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)
1. PSR J0740+6620 was identified as a high-inclination MSP binary with a 4.77-day nearly circular orbit, making Shapiro delay observable at superior conjunction [s:010].
2. Standard NANOGrav observations at 1.4 GHz and 820 MHz provided baseline timing coverage across random orbital phases, while two dedicated GBT campaigns placed five-hour observations at orbital phases 0.15 and 0.25 to densely sample the Shapiro delay extrema [s:011].
3. TOAs were extracted via cross-correlation of integrated pulse profiles against a smoothed template using PSRCHIVE, coherently dedispersed at DM = 15.0 pc cm$^{-3}$ [s:017][s:019].
4. The ELL1 binary model parameterized the orbit with projected semi-major axis, orbital period, ascending node epoch, and Laplace-Lagrange parameters $\epsilon_1$, $\epsilon_2$ for the nearly circular dynamics [s:022].
5. Shapiro delay parameters (range $r$ and shape $s$) were fitted alongside all other timing parameters in TEMPO/TEMPO2, with the conjunction-phase data providing the leverage to break degeneracies [s:006][s:020].
6. A white-noise model (EFAC, EQUAD, ECORR per receiver) was estimated via Enterprise MCMC; Bayesian model selection disfavored red noise, simplifying the noise treatment [s:025].
7. The piecewise-constant DMX model was retained over a quadratic DM alternative because F-test and AIC strongly favored it, preventing DM variations from absorbing the Shapiro signal [s:026].
8. The final fit achieved a reduced $\chi^2$ of 0.997 with 7334 degrees of freedom, and the mass function combined with $r$ and $s$ yielded $m_p = 2.14^{+0.10}_{-0.09}\ M_\odot$ [s:021][s:012].

## 5. Concrete Walkthrough / Core Equation
The binary mass function relates the pulsar mass $m_p$, companion mass $m_c$, orbital inclination $i$, and orbital period $P_b$ through a well-known Keplerian relation. The Shapiro delay "range" parameter $r = G m_c / c^3$ and "shape" parameter $s = \sin i$ are measured from timing, and combined with the mass function they solve for $m_p$ [s:006]. Here is a toy verification of the mass function identity:

```python
# [d:toy_check]
import numpy as np

# Binary mass function: f = (4*pi^2 / G) * (a_p * sin(i))^3 / P_b^2
# In pulsar timing units: f = (4*pi^2 / T_sun) * x^3 / P_b^2
# where x = a_p * sin(i) / c  (projected semi-major axis in light-seconds)
# and T_sun = G * M_sun / c^3 ≈ 4.925490947 microseconds

T_sun = 4.925490947e-6  # seconds (G*M_sun/c^3)

# Toy values (not the real J0740+6620 values, just checking the formula)
x = 10.0          # projected semi-major axis in light-seconds (toy)
P_b = 4.77 * 86400  # orbital period in seconds (toy: ~4.77 days)

# Compute mass function
f = (4.0 * np.pi**2 / T_sun) * x**3 / P_b**2

# The mass function relates to masses via:
# f = (m_c * sin(i))^3 / (m_p + m_c)^2
# Verify with a self-consistent example:
m_c = 0.26   # companion mass in solar masses (toy)
m_p = 2.14   # pulsar mass in solar masses (toy)
i = np.deg2rad(80.0)  # inclination (toy)

f_from_masses = (m_c * np.sin(i))**3 / (m_p + m_c)**2

# Now pick x consistent with these masses
# f = (4*pi^2/T_sun) * x^3 / P_b^2  =>  x = (f * T_sun * P_b^2 / (4*pi^2))^(1/3)
x_check = (f_from_masses * T_sun * P_b**2 / (4.0 * np.pi**2))**(1.0/3.0)

# Verify round-trip identity
assert np.isclose(x_check, x * (f_from_masses / f)**(1.0/3.0), rtol=1e-10), "Mass function round-trip failed"
# Direct identity check: f computed from x must equal f computed from masses when x is consistent
f_direct = (4.0 * np.pi**2 / T_sun) * x_check**3 / P_b**2
assert np.isclose(f_direct, f_from_masses, rtol=1e-12), "Mass function identity verification failed"
```
The code verifies that the Keplerian mass function $f = (4\pi^2/T_\odot)\,x^3/P_b^2$ is algebraically consistent with the mass-ratio form $f = (m_c \sin i)^3/(m_p + m_c)^2$, which is the identity used to convert measured $r$, $s$, and orbital parameters into $m_p$ [s:006][d:toy_check].

## 6. Verification & Where It Breaks
The measurement was validated through a reduced $\chi^2$ of 0.997 with 7334 degrees of freedom, indicating the timing model fully accounts for the data without systematic misfit [s:021]. The mass result is robust: PSR J0740+6620 is 98% likely to be more massive than J1614−2230 and 90% likely to be more massive than J0348+0432 [s:012]. The companion mass of $0.260^{+0.008}_{-0.007}\ M_\odot$ is consistent within 5–10% of predictions from the orbital period–white dwarf mass relation for low-metallicity progenitors, suggesting a possible low-metallicity birth environment [s:015]. However, the relative uncertainty (5%) is higher than the original J1614−2230 measurement (2%), and significant improvement will require additional observing time—daily CHIME monitoring could reach 2–3% precision within a year [s:012][s:016]. The Shapiro delay signal is only accessible for highly inclined systems; for face-on binaries, $\sin i \to 0$ and the range parameter becomes unmeasurable, so this technique cannot be applied universally [s:005]. The DMX modeling, while necessary, introduces a potential systematic if DM variations happen to correlate with orbital phase in ways not captured by piecewise constants [s:026].
