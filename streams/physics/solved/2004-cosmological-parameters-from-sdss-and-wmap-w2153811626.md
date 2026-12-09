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
one_sentence_insight: Combining SDSS galaxy clustering with WMAP CMB data breaks the geometric degeneracy
  that prevents either dataset alone from tightly constraining cosmological parameters.
the_trick: Run a 13-parameter MCMC over CMB and galaxy power spectrum data simultaneously, then progressively
  add independent datasets (SDSS P(k), SN Ia) and theoretical priors to map which degeneracies each dataset
  breaks. The SDSS shape parameter hΩ_m cuts across the CMB degeneracy "banana" in the (Ω_m, h) plane,
  converting a long correlated ridge into tight individual constraints on curvature, dark energy, and
  the Hubble constant.
counterfactual: Without SDSS galaxy data, WMAP alone leaves a long degeneracy banana in the (Ω_m, h) plane
  where the product hΩ_m is well-measured but individual values are not, making dark energy detection
  statistically insignificant. The team's prior approach of fixing parameters to minimal values gave tight
  error bars but assumed conclusions rather than testing them.
enabling_conditions:
- WMAP delivered precise CMB temperature and polarization power spectra (899 + 449 measurements)
- SDSS galaxy redshift survey provided 19 independent P(k) measurements for k ≤ 0.2 h/Mpc sensitive to
  different parameter combinations than CMB
- MCMC framework capable of exploring a 13-parameter model space efficiently
- CMB acoustic peaks constrain angular diameter distance while SDSS constrains shape parameter, making
  the two datasets complementary
problem_structure:
  objects: Cosmological parameter vector (13 free parameters including baryon density, dark matter density,
    curvature, dark energy equation of state, Hubble constant, primordial fluctuation amplitude and spectral
    index, galaxy bias) and two observed power spectra (CMB temperature/polarization and galaxy P(k)).
  unknown: Individual values of cosmological parameters—especially Ω_m, h, Ω_Λ, Ω_k, w—constrained jointly
    from CMB and galaxy clustering likelihoods.
  constraints: Geometric degeneracy in CMB data creates a long banana-shaped ridge in (Ω_m, h) space where
    acoustic peak locations constrain only combinations of parameters; nonlinear structure formation at
    small scales (k > 0.2 h/Mpc) introduces systematic bias; galaxy bias b is a nuisance parameter coupling
    to P(k) amplitude.
  objective: Maximize posterior constraint tightness on all 13 parameters by combining complementary likelihood
    surfaces, then verify robustness by testing which constraints survive removal of each dataset or prior.
  regime: Linear and quasi-linear structure formation regime (k ≤ 0.2 h/Mpc), near-flat universe with
    dark energy dominance, post-WMAP first-year precision era with ~10% CMB temperature accuracy.
  invariants: The combination h(Ω_m/0.3)^0.35 = 0.70 ± 0.01 is preserved along the degeneracy ridge; the
    product hΩ_m is well-constrained by CMB alone; total Ω_tot = 1 is confirmed only when both datasets
    are combined.
failed_attempts:
- approach: WMAP-only analysis with all parameters free (up to 11 free parameters)
  operator_class: prior_heuristic
  failure_class: non_identifiability_or_confounding
  why_it_failed: Physically well-understood geometric degeneracies in CMB data prevented accurate constraints
    on most parameters; different combinations of Ω_k and Ω_Λ produce nearly identical acoustic peak locations,
    so CMB alone cannot distinguish a flat universe with dark energy from a curved universe without it.
  span: s:002
- approach: WMAP team's approach of applying strong theoretical priors (fixing Ω_k = 0, w = -1)
  operator_class: prior_heuristic
  failure_class: non_identifiability_or_confounding
  why_it_failed: Fixing parameters to minimal values gave tight error bars but assumed conclusions rather
    than testing them, relying on theoretical assumptions rather than observational evidence to break
    degeneracies.
  span: s:002
- approach: Dark energy detection from WMAP alone without external datasets
  operator_class: prior_heuristic
  failure_class: non_identifiability_or_confounding
  why_it_failed: The existence of dark energy Ω_Λ > 0 was only required at high significance when augmenting
    WMAP with galaxy clustering or SN Ia information; CMB alone left a long degeneracy banana where dark
    energy was not statistically significant.
  span: s:012
operator_interface:
  requires:
  - At least two independent observational datasets whose likelihood surfaces are elongated along different
    directions in the shared parameter space
  - A forward model that maps the full parameter vector to predicted observables for each dataset
  - A parameterization in which the degeneracy directions of each dataset are non-parallel (i.e., the
    Fisher matrices of the individual datasets are not proportional)
  produces:
  - Posterior constraints on individual parameters (not just degenerate combinations) at the precision
    set by the intersection of the independent likelihood ridges
  - A quantified map of which parameters remain degenerate and which are resolved, as a function of which
    datasets are included
  conflicts_with:
  - When systematic errors in one dataset are correlated with the other (e.g., shared calibration errors),
    the independence assumption fails and the intersection does not tighten constraints
  - When the shared parameter space is so large that MCMC mixing fails, the joint posterior cannot be
    reliably sampled
operator_card:
  operator_class: orthogonalization_or_nuisance_cancellation
  abstract_form: 'Combine two or more likelihood surfaces whose degeneracy ridges are non-parallel in
    a shared parameter space, so that their intersection (orthogonalization of the constraining directions)
    resolves individual parameters that each surface alone constrains only along degenerate combinations.

    '
  before_state: 'A single likelihood surface constrains only a low-dimensional projection of a high-dimensional
    parameter space; the posterior is an elongated ridge (or banana) along which many parameter combinations
    are equally likely.

    '
  obstacle: 'Geometric degeneracy: distinct parameter vectors produce nearly identical predictions for
    the available observable, creating a long, curved degeneracy valley in the posterior that prevents
    individual parameter identification.

    '
  transformation: 'Augment the single likelihood with a second, independent likelihood whose degeneracy
    ridge cuts across (is approximately orthogonal to) the first ridge in the shared parameter subspace;
    the joint posterior is then concentrated near the intersection, resolving previously degenerate directions.

    '
  invariant_exploited: 'The shape parameter (a specific nonlinear combination of two degenerate parameters)
    is measured precisely by the second dataset and is invariant along the degeneracy ridge of the first
    dataset, so intersecting the two ridges pins down both parameters individually.

    '
  cost_paid: 'Computational cost of MCMC sampling in a higher-dimensional (13-parameter) space; systematic-error
    risk from assuming dataset independence; sensitivity to the scale cut on the second dataset (nonlinear
    regime introduces bias).

    '
  preconditions:
  - Two or more datasets with independently measured systematic errors
  - Degeneracy ridges of the datasets must be non-parallel in the shared parameter subspace
  - A forward model capable of predicting observables for all datasets from the same parameter vector
  failure_modes:
  - If the two datasets share a dominant systematic error, their ridges become correlated and the intersection
    does not tighten constraints
  - If the second dataset's constraining direction is nearly parallel to the first, the intersection remains
    a long valley (near-degenerate)
  - If the parameter space is too high-dimensional, MCMC convergence fails and the joint posterior is
    unreliable
sources:
- id: W2153811626
  title: Cosmological parameters from SDSS and WMAP
  url: https://doi.org/10.1103/physrevd.69.103501
solves:
- P-cosmological-parameters-from-sdss-and-wmap
uses:
- markov-chain-monte-carlo-posterior-sampling
- progressive-dataset-stacking-for-degeneracy-breaking
- nuisance-parameter-marginalization
breaks_obstacle:
- geometric-degeneracy-in-cmb-acoustic-peak-space
- collinearity-degeneracy-in-parameter-posterior
depends_on:
- id: W2118265220
  span: s:004
  reason: The MCMC analysis is run over the WMAP CMB temperature and polarization power spectra as the
    primary dataset; the 13-parameter model extends the six-parameter flat ΛCDM baseline established in
    W2118265220.
combines_with:
- W1853767801
provenance:
  domain_engineer:
    role: eng-04
    exec_on: eng-16
    box: BoxE
    port: '19016'
    tok_s: 55.18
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
---

## 0. One-Sentence Insight & The Trick
- **One-Sentence Insight:** Combining the SDSS galaxy power spectrum with WMAP CMB data breaks the geometric degeneracy that prevents either dataset alone from tightly constraining cosmological parameters like curvature, dark energy density, and the Hubble constant [s:003][s:012].
- **The Trick:** Use a Monte Carlo Markov Chain over a 13-parameter cosmological model, then systematically add independent datasets (SDSS galaxy clustering, SN Ia) and theoretical priors to progressively break parameter degeneracies, showing which constraints survive and which collapse [s:004][s:009].
- **Counterfactual:** Without SDSS galaxy data, WMAP alone leaves a long degeneracy "banana" in the $(\Omega_m, h)$ plane and cannot simultaneously show space to be flat and measure the Hubble parameter, making dark energy detection statistically insignificant [s:011][s:012].

## 1. What Was the Problem?
Cosmologists needed to determine fundamental parameters of the universe—dark energy density, spatial curvature, the Hubble constant, baryon and dark matter densities, and primordial fluctuation properties—from observational data [s:004]. The WMAP satellite had delivered precise CMB temperature and polarization measurements, but CMB data alone suffered from well-known parameter degeneracies: the acoustic peak locations in the CMB power spectrum constrain combinations of parameters rather than individual values [s:002][s:012]. The WMAP team applied Ockham's razor, fixing many parameters to minimal values to obtain tight constraints, but this approach relied on theoretical assumptions [s:002]. The alternative—treating all parameters as free—showed that accurate constraints on most parameters required combining CMB measurements with independent data [s:002]. The SDSS galaxy redshift survey provided an independent measurement of the matter power spectrum $P(k)$, offering a complementary dataset sensitive to different combinations of the same parameters [s:003].

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)
The core bottleneck was the **geometric degeneracy** in CMB data: different combinations of $\Omega_k$ (curvature) and $\Omega_\Lambda$ (dark energy) produce nearly identical acoustic peak locations, so CMB alone cannot distinguish a flat universe with dark energy from a curved universe without it [s:012][s:013]. WMAP alone constrains a long degeneracy "banana" in the $(\Omega_m, h)$ plane, where the product $h\Omega_m$ is well-measured but individual values are not [s:011]. Pre-WMAP analyses with up to 11 free parameters showed that physically well-understood degeneracies prevented accurate constraints on most parameters without external data [s:002]. The WMAP team's approach of applying strong theoretical priors (e.g., $\Omega_k = 0$, $w = -1$) gave tight error bars but assumed conclusions rather than testing them [s:002]. Without an independent dataset to break these degeneracies, the existence of dark energy $\Omega_\Lambda > 0$ was only required at high significance when augmenting WMAP with galaxy clustering or SN Ia information [s:012].

## 3. What Solution Worked
The solution was a joint analysis of WMAP CMB temperature and polarization data combined with the SDSS galaxy power spectrum $P(k)$, using a Monte Carlo Markov Chain (MCMC) over a 13-parameter model space [s:004][s:022]. The team parameterized the model with 13 free parameters $(\tau, \omega_b, \omega_d, f_\nu, \Omega_\Lambda, w, \Omega_k, A_s, n_s, \alpha, r, n_t, b)$ and then systematically tested which parameters to fix and which to free [s:004][s:005]. By progressively adding SDSS galaxy clustering data, SN Ia data, and theoretical priors, they mapped how each dataset broke specific degeneracies [s:009]. The key result: adding SDSS information to WMAP broke the geometric degeneracy, yielding $\Omega_{\text{tot}} = 1 \pm 0.02$ and confirming flat space, while simultaneously tightening constraints on $h$, $\Omega_m$, and $\Omega_\Lambda$ [s:011][s:012]. The concordance model emerged as robust—results held even when replacing WMAP with pre-WMAP CMB data or dropping SDSS, demonstrating no single dataset was solely responsible [s:018].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)
1. **Parameterize the cosmological model** with 13 parameters including baryon density $\omega_b$, dark matter density $\omega_d$, reionization optical depth $\tau$, scalar amplitude $A_s$, spectral index $n_s$, running $\alpha$, tensor ratio $r$, and galaxy bias $b$, all defined via CMBfast conventions [s:004][s:005].
2. **Run MCMC chains** over the full parameter space using WMAP temperature and polarization power spectra (899 + 449 measurements) and 19 SDSS $P(k)$ measurements for $k \leq 0.2\,h/\text{Mpc}$ [s:022][s:019].
3. **Progressively add priors and datasets**: start with 9 free parameters (fixing $f_\nu = 0$, $w = -1$), then add $r = \alpha = 0$, then add SDSS, then SN Ia, then $\tau < 0.3$, mapping how each step tightens constraints [s:009].
4. **Break the geometric degeneracy** by combining CMB acoustic peak locations (sensitive to angular diameter distance) with SDSS $P(k)$ shape parameter $h\Omega_m = 0.21 \pm 0.03$ at $2\sigma$, which cuts across the CMB degeneracy banana [s:011][s:012].
5. **Test inflation models** in the $(n_s, r)$ plane: $V \propto \phi^4$ is on the verge of exclusion, $V \propto \phi^2$ (eternal stochastic inflation predicting $r = 0.15$, $n_s = 0.96$) remains allowed, and $V \propto \phi^6$ is ruled out by CMB alone [s:014][s:015].
6. **Verify robustness** by showing results are stable under changes to $k_{\max}$, bias corrections, and linear vs. nonlinear $P(k)$ modeling, and by confirming agreement with pre-WMAP CMB data alone [s:018][s:019].

## 5. Concrete Walkthrough / Core Equation
The core geometric relation that enables degeneracy breaking is the constraint on the shape parameter $h\Omega_m$ measured by SDSS, which cuts across the CMB degeneracy banana in the $(\Omega_m, h)$ plane [s:011]. The paper reports the fit $h = 0.7(\Omega_m/0.3)^{-0.35}$, which explains the accurate constraint $h(\Omega_m/0.3)^{0.35} = 0.70 \pm 0.01$ at $1\sigma$ [s:011]. We verify this algebraic identity with a toy check: given $\Omega_m = 0.3$, the formula should yield $h = 0.7$ exactly, and for any $\Omega_m$, the combination $h(\Omega_m/0.3)^{0.35}$ should equal 0.70. [d:toy_check]

```python
# [d:toy_check]
import numpy as np

# Verify the fit relation h = 0.7 * (Omega_m / 0.3)^(-0.35) from [s:011]
# and the equivalent constraint h * (Omega_m / 0.3)^0.35 = 0.70

def h_from_omega_m(omega_m):
    """Fit relation from Tegmark et al. 2004, Fig. 5 caption."""
    return 0.7 * (omega_m / 0.3) ** (-0.35)

# Test at Omega_m = 0.3: should give h = 0.7 exactly
assert np.isclose(h_from_omega_m(0.3), 0.70, atol=1e-10), "h(0.3) should be 0.70"

# Test the invariant: h * (Omega_m/0.3)^0.35 = 0.70 for any Omega_m
for om in [0.1, 0.2, 0.3, 0.4, 0.5]:
    h = h_from_omega_m(om)
    invariant = h * (om / 0.3) ** 0.35
    assert np.isclose(invariant, 0.70, atol=1e-10), f"Invariant failed at Omega_m={om}"

# Verify monotonicity: larger Omega_m => smaller h along the degeneracy
assert h_from_omega_m(0.4) < h_from_omega_m(0.2), "h should decrease with Omega_m"

# Verify the reported Omega_m value from Table 7 baseline
omega_m_baseline = 0.291
h_baseline = h_from_omega_m(omega_m_baseline)
assert np.isclose(h_baseline, 0.7 * (0.291 / 0.3) ** (-0.35), atol=1e-10)
print(f"h(Omega_m=0.291) = {h_baseline:.4f}")
```

## 6. Verification & Where It Breaks
The analysis was verified through multiple robustness checks: cutting $k_{\max}$ from $0.2\,h/\text{Mpc}$ to $0.15\,h/\text{Mpc}$ had essentially no effect on $\Omega_m$ and increased error bars by about 20%, while cutting to $0.1\,h/\text{Mpc}$ shifted $\Omega_m$ more significantly [s:019]. The most sensitive parameter to nonlinear corrections was $\omega_m$, justifying the $k_{\max}$ cut [s:020]. The neutrino mass constraint $M_\nu < 1.7\,\text{eV}$ (95% upper limit) was shown to hinge on cluster $\sigma_8$ measurements; expanding the cluster $\sigma_8$ uncertainty to $\sigma_8 = 0.8 \pm 0.2$ made the evidence for a neutrino mass detection go away entirely [s:017][s:021]. The reionization measurement $\tau = 0.12^{+0.08}_{-0.06}$ depended crucially on WMAP polarization data—using only unpolarized data preferred $\tau = 0$ [s:021]. The approach breaks down when systematic effects in galaxy bias or nonlinear structure formation dominate at small scales ($k > 0.2\,h/\text{Mpc}$), and the Fisher matrix estimate was found to be somewhat overly pessimistic for $\Omega_m$ [s:020].
