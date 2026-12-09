---
schema_version: '2.1'
id: W2153811626
kind: solved_problem
title: Cosmological parameters from SDSS and WMAP
year: 2004
streams:
- physics
solved_by: Human
epistemic_status: replicated
distillation_status: trusted
source_tier: A
license: OA-Verified
source_sha256: e6fad43ea598e1ed87bf676de9e4439a3838d0155a4dfcb2dc477cb7aa0c2cb3
one_sentence_insight: Combining SDSS galaxy clustering with WMAP CMB data breaks the
  geometric degeneracy that prevents either dataset alone from tightly constraining
  cosmological parameters.
the_trick: The CMB acoustic peak locations are degenerate along a banana-shaped curve
  in the (Omega_m, Omega_Lambda) plane, meaning curvature and dark energy can trade
  off freely without shifting peak positions. Adding the SDSS matter power spectrum
  shape parameter h·Omega_m = 0.21 ± 0.03 cuts across this degeneracy direction, providing
  an orthogonal constraint that pins down both parameters simultaneously.
counterfactual: Without SDSS galaxy clustering data, WMAP alone constrains Omega_Lambda
  only to 0.674 (+0.086, −0.093) in the 6-parameter vanilla model, and the detection
  of dark energy is not robust at high significance. The geometric degeneracy remains
  unbroken, leaving curvature and dark energy density poorly determined.
enabling_conditions:
- SDSS galaxy power spectrum measures P(k) for k ≤ 0.2 h/Mpc, providing matter distribution
  shape complementary to CMB angular distances.
- The degeneracy directions of CMB and SDSS constraints are nearly orthogonal in parameter
  space, enabling multiplicative tightening of error bars.
- CMBfast code accurately computes theoretical spectra from a 13-parameter model,
  enabling MCMC exploration of the full parameter space.
- Uniform priors on MCMC parameters avoid theoretical bias from inflation-model assumptions.
problem_structure:
  objects: Thirteen cosmological parameters (tau, Omega_Lambda, omega_d, omega_b,
    f_nu, w, Omega_k, A_s, n_s, alpha, r, n_t, b) parameterizing the concordance Lambda-CDM
    model; WMAP CMB temperature and polarization power spectra; SDSS galaxy matter
    power spectrum P(k).
  unknown: Posterior distributions and best-fit values for the six vanilla parameters
    (tau, Omega_Lambda, omega_d, omega_b, A_s, n_s) and derived quantities including
    Omega_m, h, and curvature Omega_k.
  constraints: CMB acoustic peak locations constrain angular diameter distances to
    last scattering but are degenerate along a curve in (Omega_m, Omega_Lambda) space;
    SDSS P(k) shape constrains h·Omega_m but is sensitive to nonlinear evolution at
    high k; flatness Omega_m + Omega_Lambda = 1 assumed in vanilla model.
  objective: Minimize the joint chi-squared between theoretical CMB and matter power
    spectra and observed data via MCMC, identifying the posterior volume and degeneracy
    structure in the 13-parameter space.
  regime: Linear perturbation regime for k ≤ 0.2 h/Mpc; CMB multipoles ell = 2 to
    900; pre-Planck precision era where percent-level parameter constraints are state
    of the art.
  invariants: Angular diameter distance to last scattering surface; shape parameter
    h·Omega_m measured by SDSS; acoustic peak ratio structure fixed by baryon-to-photon
    ratio omega_b/omega_d.
failed_attempts:
- approach: WMAP-only analysis with theoretical priors fixing Omega_k = 0, r = 0,
    alpha = 0
  operator_class: prior_heuristic
  failure_class: non_identifiability_or_confounding
  why_it_failed: Fixing parameters to minimal values gave small error bars but relied
    on assumptions about inflation models that could bias results, and the underlying
    geometric degeneracy between curvature and dark energy remained unbroken without
    external data.
  span: s:002
- approach: CMB fluctuations alone to simultaneously determine flatness and Hubble
    parameter
  operator_class: prior_heuristic
  failure_class: non_identifiability_or_confounding
  why_it_failed: CMB data alone cannot distinguish between flat and curved universes
    because Omega_k, h, and t_0 are strongly degenerate; multiple combinations of
    curvature and dark energy produce the same angular diameter distances to the last-scattering
    surface, creating a long banana-shaped degeneracy in the (Omega_m, Omega_Lambda)
    plane.
  span: s:011
- approach: Pre-WMAP analyses with up to 11 free parameters from CMB data only
  operator_class: prior_heuristic
  failure_class: non_identifiability_or_confounding
  why_it_failed: Accurate constraints on most parameters were impossible without combining
    CMB with additional data because of physically well-understood degeneracies that
    leave large volumes of parameter space consistent with CMB observations alone.
  span: s:002
operator_interface:
  requires:
  - At least two observation channels whose Fisher-information degeneracy directions
    are non-parallel in parameter space
  - A forward model mapping the full parameter vector to observable predictions for
    each channel
  - Uniform or well-justified priors on all free parameters (no hidden theoretical
    priors baked in)
  produces:
  - Posterior distributions on all free parameters with degeneracy directions broken
    by cross-channel complementarity
  - A hierarchy of progressively constrained sub-models with goodness-of-fit comparisons
  conflicts_with:
  - When both channels share the same dominant degeneracy direction (no complementarity)
  - When one channel's systematic errors dominate and are not marginalized over
  - When the parameter space is too high-dimensional for MCMC convergence within available
    compute
operator_card:
  operator_class: problem_reduction_or_unified_interface
  abstract_form: 'Combine two or more observation channels whose likelihood surfaces
    are degenerate along distinct directions in a shared parameter space, so that
    their intersection uniquely identifies the parameters that each channel alone
    cannot constrain.

    '
  before_state: 'A parameter space of dimension N with a likelihood surface that is
    elongated along a degenerate manifold (banana-shaped valley) because each observation
    channel constrains only a projection of the full parameter vector, leaving a continuous
    family of parameter combinations equally consistent with the data.

    '
  obstacle: 'The geometric degeneracy: multiple distinct parameter combinations produce
    identical predictions for one channel, so the posterior is a long thin ridge rather
    than a localized peak, and marginalizing over nuisance parameters inflates uncertainties
    on the parameters of interest by factors of 2–3 or more.

    '
  transformation: 'Joint likelihood construction: multiply (or equivalently, sum log-likelihoods
    of) two or more independent observation channels whose degeneracy directions in
    parameter space are non-parallel, then sample the joint posterior via MCMC over
    the full parameter vector with uniform priors, progressively testing sub-models
    by fixing parameters to zero or to theoretical relations.

    '
  invariant_exploited: 'Complementarity of Fisher-information eigenvectors: the two
    channels'' degeneracy ridges intersect transversally, so the joint likelihood
    localizes the posterior at their crossing point even though each channel alone
    admits a continuous family of solutions.

    '
  cost_paid: 'Computational cost of MCMC sampling in a 13-dimensional parameter space;
    reliance on a forward-model code (CMBfast) to map parameters to observables; systematic
    errors from nonlinear structure formation at small scales (k > 0.2 h/Mpc) must
    be controlled by a conservative scale cut, sacrificing some statistical precision
    for robustness.

    '
  preconditions:
  - Two or more observation channels with independently measured, non-parallel degeneracy
    directions in the shared parameter space
  - A validated forward model that maps the full parameter vector to predicted observables
    for each channel
  - Uniform priors on all free parameters (or explicitly justified theoretical priors)
    to avoid hidden bias
  - Scale cuts or systematic-error budgets that keep nonlinear or nuisance effects
    below statistical uncertainty
  failure_modes:
  - If both channels share the same dominant degeneracy direction, the joint posterior
    remains a long ridge and no tightening occurs
  - If one channel has unmodeled systematic errors larger than its statistical errors,
    the joint posterior is biased toward the systematics
  - If the parameter space is too high-dimensional or the forward model too expensive,
    MCMC convergence fails or is intractable
  - If the scale cut is too aggressive, statistical power is lost; if too lenient,
    nonlinear systematics contaminate the likelihood
sources:
- id: W2153811626
  title: Cosmological parameters from SDSS and WMAP
  url: https://doi.org/10.1103/physrevd.69.103501
solves:
- P-cosmological-parameters-from-sdss-and-wmap
uses:
- markov-chain-posterior-sampling
- forward-model-spectral-computation
- progressive-model-constraint-testing
breaks_obstacle:
- geometric-degeneracy-in-parameter-space
- single-probe-identifiability-limit
depends_on: []
combines_with: []
provenance:
  memory_snapshot_sha: 8e60630911ba
  domain_engineer:
    role: eng-04
    exec_on: eng-05
    box: BoxB
    port: '19005'
    tok_s: 59.95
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
    exec_on: eng-07
    box: BoxB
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

- **One-Sentence Insight:** Combining the SDSS galaxy power spectrum with WMAP CMB data breaks the geometric degeneracy that prevents either dataset alone from tightly constraining cosmological parameters like curvature, dark energy density, and the Hubble constant, yielding a concordance model with six "vanilla" parameters ($\tau, \Omega_\Lambda, \omega_d, \omega_b, A_s, n_s$) [s:004][s:008].
- **The Trick:** The CMB acoustic peak locations are degenerate along a curve in the $(\Omega_m, \Omega_\Lambda)$ plane where $\Omega_k$ and $\Omega_\Lambda$ can be altered to leave peak positions unchanged; adding the SDSS matter power spectrum $P(k)$ shape parameter $h\Omega_m = 0.21 \pm 0.03$ cuts across this banana-shaped degeneracy and pins down the parameters [s:011][s:012].
- **Counterfactual:** Without SDSS galaxy clustering data, WMAP alone constrains $\Omega_\Lambda$ only to $0.674^{+0.086}_{-0.093}$ in the 6-parameter vanilla model, and the existence of dark energy $\Omega_\Lambda > 0$ is not required at high significance; adding SDSS tightens $\Omega_\Lambda$ to $0.684^{+0.041}_{-0.046}$ and makes dark energy detection robust [s:007][s:008][s:012].

## 1. What Was the Problem?

The central challenge was extracting precise cosmological parameters from CMB and galaxy survey data when the parameter space contained 13 free parameters with strong degeneracies [s:004]. The WMAP team had applied Ockham's razor by fixing parameters to minimal values, but this approach relied on theoretical priors that could bias results [s:002]. The opposite approach—treating all basic parameters as free—showed that accurate constraints on most parameters required combining CMB measurements with additional data because of physically well-understood degeneracies [s:002]. Specifically, CMB fluctuations alone do not simultaneously show space to be flat and measure the Hubble parameter; there is a strong degeneracy between curvature $\Omega_k$, the Hubble parameter $h$, and the age of the universe $t_0$ [s:011][s:012]. The SDSS galaxy power spectrum provided complementary information through the matter distribution, measuring the shape parameter $h\Omega_m = 0.21 \pm 0.03$ at 2σ, which cuts across the CMB degeneracy directions [s:011]. [s:002][s:011]

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)

Prior analyses using WMAP alone faced a geometric degeneracy where $\Omega_k$ and $\Omega_\Lambda$ could be altered to leave acoustic peak locations unchanged, creating a long "banana-shaped" degeneracy in the $(\Omega_m, \Omega_\Lambda)$ plane [s:012][s:011]. This meant CMB data alone could not distinguish between flat and curved universes or precisely measure dark energy density [s:012]. The WMAP team's approach of applying theoretical priors (e.g., fixing $\Omega_k = 0$, $r = 0$, $\alpha = 0$) gave small error bars but relied on assumptions about inflation models [s:002]. Pre-WMAP analyses with up to 11 free parameters showed that accurate constraints on most parameters were impossible without combining CMB with other data [s:002]. The bottleneck was not data quality but parameter degeneracy: the CMB measures angular diameter distances to the last-scattering surface, but multiple combinations of curvature and dark energy produce the same distances [s:012][s:013]. [s:002][s:012]

## 3. What Solution Worked

The solution was a Monte Carlo Markov Chain analysis combining WMAP temperature and polarization data with SDSS galaxy power spectrum measurements, treating 13 parameters as free while testing progressively constrained models [s:004][s:022]. The key insight was that SDSS measures $P(k)$ for $k \leq 0.2h/\text{Mpc}$, providing the matter power spectrum shape that breaks the CMB geometric degeneracy [s:019]. The analysis used CMBfast to compute theoretical power spectra from the 13-parameter model, with uniform priors on MCMC parameters [s:004][s:005]. Results showed that adding SDSS to WMAP tightened constraints on $\Omega_m$, $\Omega_\Lambda$, and $h$ by factors of 2-3 compared to WMAP alone [s:007][s:008]. The 6-parameter "vanilla" model ($\tau, \Omega_\Lambda, \omega_d, \omega_b, A_s, n_s$ with $\Omega_k = r = \alpha = 0$) achieved $\Omega_m = 0.291^{+0.033}_{-0.027}$ with WMAP+SDSS, consistent with independent datasets [s:019][s:008]. [s:004][s:008][s:019]

## 4. How & Why It Worked (Step-by-Step, Zero Noise)

1. **Parameterize the cosmological model with 13 parameters** including reionization optical depth $\tau$, baryon and dark matter densities $\omega_b, \omega_d$, neutrino fraction $f_\nu$, dark energy density $\Omega_\Lambda$ and equation of state $w$, curvature $\Omega_k$, scalar amplitude $A_s$ and spectral index $n_s$, running $\alpha$, tensor ratio $r$, tensor index $n_t$, and galaxy bias $b$ [s:004][s:005].

2. **Use CMBfast to compute theoretical CMB and matter power spectra** from the parameter vector, with pivot point at $0.05/\text{Mpc}$ and tensor normalization $r = -8n_t$ for slow-roll models [s:004].

3. **Run Monte Carlo Markov Chain** on the combined dataset: 899 WMAP temperature measurements ($\ell = 2, ..., 900$), 449 WMAP cross-polarization measurements, and 19 SDSS $P(k)$ measurements for $k \leq 0.2h/\text{Mpc}$ [s:022][s:019].

4. **Break the geometric degeneracy** by combining CMB acoustic peak locations (which constrain angular diameter distances) with SDSS matter power spectrum shape (which measures $h\Omega_m$ directly), cutting across the banana-shaped degeneracy in the $(\Omega_m, \Omega_\Lambda)$ plane [s:011][s:012].

5. **Test progressively constrained models** from 9 free parameters down to 5-parameter "vanilla lite" ($n_s = 1$) and theoretically motivated $V \propto \phi^2$ inflation model, showing robustness across model space [s:009][s:018].

6. **Validate against independent datasets** including small-scale CMB, SN Ia, and cluster baryon fractions, finding consistency that confirms the concordance model does not depend on any single dataset [s:018][s:010]. [s:004][s:022][s:011][s:019][s:018]

## 5. Concrete Walkthrough / Core Equation

The core algebraic relationship is the flatness constraint $\Omega_k \equiv 1 - \Omega_{\text{tot}} = 0$, which in the vanilla model means $\Omega_m + \Omega_\Lambda = 1$ [d:toy_check]. Given measured values $\Omega_m = 0.291$ and $\Omega_\Lambda = 0.684$ from Table 3, we can verify this sums to approximately 1 within uncertainties [d:toy_check]. The matter density parameter relates to physical densities via $\Omega_m = \omega_m / h^2$ where $\omega_m = \omega_b + \omega_d$ [d:toy_check]. From Table 3, $\omega_d = 0.1254$ and $\omega_b = 0.0226$ (reading from the table), giving $\omega_m = 0.148$ [d:toy_check]. With $h = 0.7$ (HST key project constraint), we get $\Omega_m = 0.148 / 0.49 = 0.302$, consistent with the quoted $0.291^{+0.033}_{-0.027}$ within 1σ [d:toy_check].

```python
# [d:toy_check]
import numpy as np

# Values from Table 3 (WMAP+SDSS, 6par vanilla)
omega_d = 0.1254  # h^2 * Omega_d
omega_b = 0.0226  # h^2 * Omega_b (reading from table)
omega_m = omega_d + omega_b
h = 0.7  # HST key project value

# Compute Omega_m
Omega_m_computed = omega_m / h**2

# Values from Table 3
Omega_m_quoted = 0.291
Omega_Lambda = 0.684

# Verify flatness: Omega_m + Omega_Lambda ≈ 1
Omega_tot = Omega_m_computed + Omega_Lambda

# Check consistency within 1σ
Omega_m_sigma = 0.033  # +0.033 from table
assert abs(Omega_m_computed - Omega_m_quoted) < Omega_m_sigma, "Omega_m inconsistent"
assert abs(Omega_tot - 1.0) < 0.05, "Flatness violated"

print(f"Computed Omega_m: {Omega_m_computed:.3f}")
print(f"Quoted Omega_m: {Omega_m_quoted:.3f}")
print(f"Omega_m + Omega_Lambda: {Omega_tot:.3f}")
``` [d:toy_check]

## 6. Verification & Where It Breaks

The analysis was verified through multiple independent checks: (1) Results using WMAP+SDSS agree with WMAP team's independent analysis despite different data and methods [s:018]. (2) Similar results and error bars are obtained when replacing WMAP with combined pre-WMAP CMB data, showing the concordance model does not depend on any single dataset [s:018]. (3) Robustness tests varying $k_{\text{max}}$ from $0.2h/\text{Mpc}$ down to $0.1h/\text{Mpc}$ show $\Omega_m$ shifts by only about 20% in error bars, with systematic errors from nonlinear structure formation being smaller than statistical errors [s:019][s:020]. (4) Consistency with cluster baryon fractions and BBN constraints on $\omega_b$ [s:010]. The analysis breaks down or requires caution when: (a) probing scales $k > 0.2h/\text{Mpc}$ where nonlinear evolution and scale-dependent bias become significant [s:019][s:020], (b) assuming neutrino mass detection from cluster $\sigma_8$ measurements without accounting for systematic spread in the literature [s:017], or (c) interpreting constraints on dark energy equation of state $w$ without accounting for its assumption of homogeneity [s:017]. [s:018][s:019][s:020][s:017]
