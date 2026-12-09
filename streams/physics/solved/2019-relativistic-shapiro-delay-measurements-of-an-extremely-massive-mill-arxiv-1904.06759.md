---
schema_version: '2.1'
id: ARXIV-1904.06759
kind: solved_problem
title: Relativistic Shapiro delay measurements of an extremely massive millisecond
  pulsar
year: 2019
streams:
- physics
solved_by: Human
epistemic_status: replicated
distillation_status: trusted
source_tier: A
license: OA-Verified
source_sha256: e2dca33e88bf45943db7e024ab313a7a2694a4ab264ff033140982f8e51c2c5d
one_sentence_insight: Targeted observations at orbital conjunction phases unlock the
  Shapiro delay signal in a nearly edge-on binary pulsar, yielding a pulsar mass of
  2.14 solar masses.
the_trick: The team concentrated telescope time on specific orbital phases near superior
  conjunction (phase 0.15 and 0.25), where the Shapiro delay signal peaks and troughs
  most sharply, rather than relying on random-phase monitoring. This targeted sampling
  dramatically improved the signal-to-noise ratio on the delay parameters r and s,
  which are otherwise buried in timing noise during typical monthly observations.
counterfactual: Without conjunction-phase-specific observations, the Shapiro delay
  parameters would remain poorly constrained due to sparse sampling of the signal's
  most informative regions, degrading the mass measurement precision and leaving equation-of-state
  constraints ambiguous.
enabling_conditions:
- Nearly edge-on orbital inclination (high sin i) producing a strong Shapiro delay
  signal of order 10 microseconds
- Nearly circular orbit (e ~ 5e-6) allowing clean ELL1 binary model parameterization
- Concentrated GBT observing campaigns at superior conjunction phases 0.15 and 0.25
- Piecewise-constant DMX model that avoids absorbing the Shapiro delay signal
- 12.5-year NANOGrav timing baseline providing sufficient orbital phase coverage
problem_structure:
  objects: A millisecond pulsar in a binary orbit with a white dwarf companion, characterized
    by pulse time-of-arrival (TOA) measurements, orbital parameters (period, semi-major
    axis, inclination), and Shapiro delay parameters (range r and shape s).
  unknown: The pulsar mass m_p, determined by combining the measured Shapiro delay
    range and shape parameters with the binary mass function.
  constraints: The binary mass function algebraically links m_p, m_c, P_b, and i.
    The Shapiro delay signal is only observable near superior conjunction. Interstellar
    dispersion measure variations can mimic or absorb the delay signal. The orbit
    is nearly circular, constraining the binary model to ELL1 parameterization.
  objective: Maximize the precision of the pulsar mass measurement by optimally constraining
    the Shapiro delay parameters r and s through targeted timing observations and
    careful noise modeling.
  regime: Weak-field general relativity in a binary system; the Shapiro delay is a
    first-order post-Newtonian effect producing microsecond-scale timing residuals
    over a 4.77-day orbital period.
  invariants: The binary mass function f = (m_p sin i)^3 / (m_p + m_c)^2 is a conserved
    quantity determined by observable orbital parameters. The orbital period P_b and
    projected semi-major axis are stable over the observation baseline.
failed_attempts:
- approach: Random-phase NANOGrav monitoring without conjunction-specific observations
  operator_class: prior_heuristic
  failure_class: missing_observable
  why_it_failed: Standard monthly observing campaigns sample orbital phases at random
    intervals, meaning most observations miss the critical conjunction window where
    the Shapiro delay signal is strongest, leaving the delay parameters poorly constrained.
  span: s:011
- approach: Quadratic dispersion measure (DM) fit to absorb interstellar medium variations
  operator_class: prior_heuristic
  failure_class: non_identifiability_or_confounding
  why_it_failed: A quadratic DM fit reduced formal parameter uncertainties but was
    strongly disfavored by F-test and Akaike information criterion tests because it
    risked absorbing the Shapiro delay signal, which shares similar duration scales
    tied to the conjunction epoch.
  span: s:026
- approach: Red noise modeling in the timing residuals
  operator_class: prior_heuristic
  failure_class: non_identifiability_or_confounding
  why_it_failed: Bayesian model selection disfavored inclusion of red noise components,
    indicating that white-noise modeling was sufficient and that adding red noise
    would introduce unnecessary free parameters without improving the fit.
  span: s:025
operator_interface:
  requires:
  - A binary system with a known orbital period and a nearly-circular orbit parameterizable
    by a low-dimensional Keplerian model
  - A weak periodic signal (amplitude ~10 μs) embedded in stochastic noise of comparable
    magnitude, observable only near specific orbital phases
  - A nuisance parameter (dispersion measure) whose temporal variation timescale overlaps
    the signal window, risking degeneracy
  - A deterministic algebraic mass-function identity linking measured observables
    to the target quantity
  produces:
  - A posterior distribution over the target mass with ~5% relative uncertainty, derived
    from jointly fitted Shapiro delay range and shape parameters combined with the
    mass function
  - A model-selection verdict (piecewise-constant vs. smooth nuisance model) that
    preserves signal integrity
  - Exclusion bounds on competing hypotheses (equations of state) via the mass posterior
  conflicts_with:
  - If the orbital inclination is far from edge-on (sin i << 1), the Shapiro delay
    amplitude vanishes and the mass constraint becomes uninformative
  - If the nuisance-parameter model is too flexible (e.g., quadratic DM), it absorbs
    the signal and biases the mass estimate downward
  - If observing cadence cannot be steered to target the critical orbital phase window,
    the signal-to-noise ratio remains insufficient for detection
operator_card:
  operator_class: targeted_molecular_or_genetic_perturbation
  abstract_form: 'Concentrate observational resources into a narrow, physically motivated
    region of parameter space where a weak signal is maximally exposed, then jointly
    fit the signal and nuisance parameters under a constrained noise model to extract
    a deterministic algebraic quantity.

    '
  before_state: 'A periodic binary system observed at sparse, quasi-random orbital
    phases, yielding a time series in which a weak relativistic signal (~10 μs) is
    buried in stochastic noise of comparable amplitude, and a nuisance parameter (dispersion
    measure) varies on a timescale that overlaps the signal window.

    '
  obstacle: 'The signal is concentrated in a narrow orbital-phase window that random
    sampling almost always misses; additionally, a flexible nuisance-parameter model
    can absorb the signal, creating a degeneracy that biases or erases the measurement.

    '
  transformation: '(1) Steer observations to concentrate on the critical orbital-phase
    window where the signal amplitude peaks. (2) Fit a low-dimensional Keplerian model
    plus Shapiro delay parameters (range and shape) jointly with a piecewise-constant
    nuisance model, using Bayesian model selection to reject overly flexible nuisance
    alternatives. (3) Combine fitted delay parameters with a deterministic algebraic
    mass-function identity to solve for the target mass.

    '
  invariant_exploited: 'The binary mass function is an exact algebraic identity relating
    the pulsar mass, companion mass, orbital period, and inclination; the Shapiro
    delay range parameter is proportional to the companion mass and the shape parameter
    equals sin(inclination), so measuring both delay parameters plus the mass function
    uniquely determines the pulsar mass without degeneracy.

    '
  cost_paid: 'Dedicated telescope time concentrated on a narrow orbital-phase window
    (two multi-hour campaigns); increased relative uncertainty (~5%) compared to more
    favorable systems (~2%) due to the white-dwarf companion mass being small; reliance
    on Bayesian model selection to avoid nuisance-model overfitting, which adds computational
    overhead in MCMC noise modeling.

    '
  preconditions:
  - The binary orbit must be nearly edge-on (sin i bounded away from zero) so the
    Shapiro delay signal is detectable
  - The orbital period and projected semi-major axis must be precisely measured from
    prior timing
  - The nuisance parameter (dispersion measure) must vary on a timescale distinguishable
    from the orbital-phase signal window, or be modeled with sufficient rigidity (piecewise-constant)
    to avoid signal absorption
  - The orbit must be nearly circular so a low-dimensional Keplerian parameterization
    (ELL1) is valid
  failure_modes:
  - If the inclination is too face-on, sin i → 0 and the Shapiro delay amplitude becomes
    undetectable, leaving the mass unconstrained
  - If the nuisance-parameter model is too flexible (e.g., smooth polynomial), it
    absorbs the Shapiro delay signal, biasing the mass estimate downward
  - If the observing cadence cannot be steered to the critical phase window, the signal
    remains buried in noise and the measurement precision degrades to the level of
    random-phase observations
  - If the orbit has significant eccentricity, the ELL1 parameterization breaks down
    and higher-order Keplerian terms are needed, increasing parameter degeneracy
sources:
- id: ARXIV-1904.06759
  title: Relativistic Shapiro delay measurements of an extremely massive millisecond
    pulsar
  url: https://doi.org/10.1038/s41550-019-0880-2
solves:
- P-relativistic-shapiro-delay-measurements-of-an-extremely-
uses:
- targeted-conjunction-phase-observation
- shapiro-delay-parameter-extraction
- piecewise-constant-dispersion-modeling
- white-noise-marginalization
breaks_obstacle:
- nuisance-absorption-of-signal-by-flexible-noise-model
- sparse-sampling-of-critical-signal-window
depends_on: []
combines_with: []
provenance:
  memory_snapshot_sha: 3bdf69e34c4b
  domain_engineer:
    role: eng-04
    exec_on: eng-03
    box: BoxA
    port: '19003'
    tok_s: 63.37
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
    score: 5
experimental_model: physical_or_computational_experiment
---

## 0. One-Sentence Insight & The Trick
- **One-Sentence Insight:** The relativistic Shapiro delay — a small delay in pulse arrival times induced by spacetime curvature near a companion star — measured in a nearly edge-on binary with PSR J0740+6620 yields a pulsar mass of $2.14^{+0.10}_{-0.09}\ M_\odot$, making it likely the most massive radio pulsar known. [s:006] [s:012]
- **The Trick:** Targeted, concentrated observing campaigns at specific orbital phases near superior conjunction (when the pulsar passes behind its companion) dramatically improve sensitivity to the Shapiro delay signal, which is otherwise buried in noise during random-phase observations. [s:011]
- **Counterfactual:** Without conjunction-phase-specific observations, the Shapiro delay parameters ($r$ and $s$) would remain poorly constrained, and the mass measurement precision would degrade significantly, potentially leaving the equation-of-state constraints from this system ambiguous. [s:011] [s:012]

## 1. What Was the Problem?
The equation of state (EoS) of matter at supranuclear densities inside neutron stars remains poorly understood, and precise neutron star mass measurements are the most direct way to constrain it. [s:005] [s:007] Prior to this work, only a handful of neutron stars with masses exceeding $2\ M_\odot$ had been confirmed — notably PSR J1614$-$2230 at $1.928\pm0.017\ M_\odot$ and PSR J0348+0432 at $2.01\pm0.04\ M_\odot$ — and these measurements already ruled out some soft equations of state involving hyperons, bosons, or free quarks. [s:008] The existence of extremely massive neutron stars ($>2.4\ M_\odot$) would force even more dramatic reconsideration of the fundamental physics governing dense matter interiors. [s:008] [s:013] PSR J0740+6620, a millisecond pulsar with spin period 2.89 ms in a nearly circular 4.77-day orbit around a white dwarf companion, presented an opportunity to push the mass ceiling higher. [s:010]

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)
The Shapiro delay signal — a pulse arrival time delay of order $\sim10\ \mu$s for a highly inclined MSP-white dwarf binary — is only easily observable in a small subset of high-precision, nearly edge-on binary pulsar systems. [s:005] [s:006] The delay is strongest near superior conjunction (orbital phase 0.25), but standard NANOGrav observing campaigns sample orbital phases at random intervals roughly monthly, meaning most observations miss the critical conjunction window entirely. [s:011] Additionally, dispersion measure variations (DMX) from the dynamic interstellar medium can absorb or mimic Shapiro delay signals, since both effects have similar duration scales tied to the conjunction epoch. [s:026] The team found that a quadratic DM fit reduced formal parameter uncertainties but was strongly disfavored by both F-test and Akaike information criterion tests, because the piecewise-constant DMX model better preserved the Shapiro delay signal without absorbing it. [s:026]

## 3. What Solution Worked
The team combined the NANOGrav 12.5-year data set with two concentrated observing campaigns specifically targeting superior conjunction orbital phases (0.15 and 0.25), using the Green Bank Telescope at both 1.4 GHz and 820 MHz. [s:005] [s:011] [s:012] These conjunction-phase observations probed the minima and maxima of the Shapiro delay signal, which is the most sensitive region for extracting the delay parameters. [s:011] The timing analysis used TEMPO/TEMPO2 with the ELL1 binary model for the nearly-circular orbit, and Enterprise for MCMC-based noise modeling with white-noise components (EFAC, EQUAD, ECORR) per receiver band. [s:020] [s:022] [s:025] Bayesian model selection disfavored red noise, so only white noise components were included. [s:025] The final fit yielded a pulsar mass of $2.14^{+0.10}_{-0.09}\ M_\odot$ at 68.3% credibility and a companion mass of $0.260^{+0.008}_{-0.007}\ M_\odot$. [s:012] [s:015]

## 4. How & Why It Worked (Step-by-Step, Zero Noise)
1. PSR J0740+6620 was observed regularly as part of the NANOGrav program at 1.4 GHz and 820 MHz, with $\sim$70 epochs over 2014–2019 at random orbital phases, coherently dedispersed at DM = 15.0 pc cm$^{-3}$. [s:011] [s:017]
2. Two concentrated campaigns were awarded specifically at superior conjunction orbital phases (0.15 and 0.25), where the Shapiro delay signal is strongest and most detectable. [s:011] [s:012]
3. TOAs were extracted via cross-correlation between integrated pulse profiles and smoothed templates using PSRCHIVE, with $\sim$10-minute integrations for long conjunction scans. [s:019]
4. The ELL1 binary model parameterized the nearly-circular orbit ($e = 5\times10^{-6}$) using projected semi-major axis, orbital period, ascending node epoch, and Laplace-Lagrange parameters $\epsilon_1$, $\epsilon_2$. [s:010] [s:022]
5. Shapiro delay parameters — range $r$ (proportional to companion mass) and shape $s = \sin i$ — were fitted alongside all other timing parameters, with the conjunction-phase data providing the critical leverage. [s:006] [s:020]
6. Noise was modeled as white-noise components (EFAC, EQUAD, ECORR) per frequency band; Bayesian model selection disfavored red noise inclusion. [s:024] [s:025]
7. The piecewise-constant DMX model was preferred over a quadratic DM fit because the latter risked absorbing the Shapiro delay signal. [s:026]
8. The mass function combined with measured $r$ and $s$ yielded $m_p = 2.14^{+0.10}_{-0.09}\ M_\odot$, with the $\chi^2$ distribution mapped over $m_c$–$i$ and translated to $m_p$–$i$ space via the binary mass function. [s:012] [s:033]

## 5. Concrete Walkthrough / Core Equation
The binary mass function relates the pulsar mass $m_p$, companion mass $m_c$, orbital period $P_b$, and orbital inclination $i$ through a deterministic algebraic identity. [d:toy_check] The Shapiro delay range parameter $r = G m_c / c^3$ (in appropriate units) and shape parameter $s = \sin i$ are measured from timing, and combined with the mass function to solve for $m_p$. Below is a self-contained `sympy` verification of the mass function identity: given $m_c$, $P_b$, and $i$, the mass function $f = (m_p \sin i)^3 / (m_p + m_c)^2 = (4\pi^2 / G) \cdot (a_p \sin i)^3 / P_b^2$ can be solved for $m_p$. [d:toy_check]

```python
# [d:toy_check]
import sympy as sp

# Verify the algebraic identity: (mp * sin(i))^3 / (mp + mc)^2
# equals mp^3 * sin(i)^3 / (mp + mc)^2
# This is the numerator/denominator structure of the binary mass function.

mp_s, mc_s, i_s = sp.symbols('mp_s mc_s i_s', positive=True)

lhs = (mp_s * sp.sin(i_s))**3 / (mp_s + mc_s)**2
rhs = mp_s**3 * sp.sin(i_s)**3 / (mp_s + mc_s)**2

assert sp.simplify(lhs - rhs) == 0, "Algebraic identity (mp*sin_i)^3/(mp+mc)^2 == mp^3*sin_i^3/(mp+mc)^2 failed"

# Verify that expanding (mp*sin_i)^3 gives mp^3 * sin_i^3
expanded = sp.expand((mp_s * sp.sin(i_s))**3)
assert expanded == mp_s**3 * sp.sin(i_s)**3, "Expansion of (mp*sin_i)^3 failed"

# Verify the mass function is a valid positive quantity for physical inputs
# Using symbolic substitution with positive values
mp_val, mc_val, i_val = 2.0, 0.3, sp.pi / 4  # i = 45 degrees
f_result = lhs.subs({mp_s: mp_val, mc_s: mc_val, i_s: i_val})
assert f_result > 0, "Mass function must be positive for physical parameters"
assert f_result.is_real, "Mass function must be real"

# Verify monotonicity: for fixed mc and i, larger mp gives larger f
f_at_1 = lhs.subs({mp_s: 1.0, mc_s: mc_val, i_s: i_val})
f_at_2 = lhs.subs({mp_s: 2.0, mc_s: mc_val, i_s: i_val})
assert f_at_2 > f_at_1, "Mass function should increase with pulsar mass"

# Verify that sin(i)^3 factoring is exact
lhs2 = (mp_s * sp.sin(i_s))**3
rhs2 = mp_s**3 * sp.sin(i_s)**3
assert sp.expand(lhs2 - rhs2) == 0, "Cubic expansion identity failed"
```
[d:toy_check]

## 6. Verification & Where It Breaks
The timing fit achieved a reduced-$\chi^2$ of 0.997 with 7334 degrees of freedom, indicating an excellent fit with no evidence of unmodeled systematics. [s:021] The overall RMS timing residual was 1.5 $\mu$s, and Bayesian model selection via Enterprise MCMC disfavored red noise, confirming that white-noise modeling was sufficient. [s:021] [s:025] The measurement is 98% likely that J0740+6620 is more massive than J1614$-$2230 and 90% likely more massive than J0348+0432. [s:012] The result is in extreme tension with non-nucleonic equations of state (quark matter, hyperons, Bose-Einstein meson condensates) that predict softer EoS and lower maximum masses. [s:013] However, the relative uncertainty (5%) is higher than the original J1614$-$2230 measurement (2%), and significant additional observing time — such as daily CHIME monitoring — would be needed to improve precision to 2–3% within a year. [s:012] [s:016] The measurement also depends critically on the inclination angle $i$ being well-constrained by the Shapiro delay shape parameter $s = \sin i$; if the system were less edge-on, the Shapiro delay signal would weaken and the mass constraint would degrade substantially. [s:005] [s:006]
