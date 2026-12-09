---
schema_version: '2.1'
id: ARXIV-2601.14559
kind: solved_problem
title: 'Dark Energy Survey year 6 results: Cosmological constraints from galaxy clustering
  and weak lensing'
year: 2026
streams:
- physics
solved_by: Human
epistemic_status: replicated
distillation_status: trusted
source_tier: A
license: OA-Verified
source_sha256: d12b7875034920577800aec433dfff4db95877a90f7f60e44d3bc7ea09e088d0
one_sentence_insight: Combining three complementary two-point correlation functions
  from 140 million galaxies over 5000 square degrees yields tight cosmological constraints
  by breaking parameter degeneracies that plague individual probes.
the_trick: The analysis jointly fits cosmic shear, galaxy clustering, and galaxy-galaxy
  lensing into a single 602-point data vector, allowing nuisance parameters like shear
  bias and photometric redshift uncertainty to be self-calibrated by cross-probe information.
  A hybrid SOMPZ+WZ redshift calibration framework combines deep-field photometry
  with clustering information to produce 100 posterior realizations per bin, while
  metadetection with synthetic shears measures the shear response factor directly
  from data.
counterfactual: Without the joint 3×2pt fit, individual probes would suffer from degenerate
  nuisance parameters—particularly multiplicative shear bias and photometric redshift
  uncertainties—that would inflate cosmological error bars and weaken dark energy
  constraints.
enabling_conditions:
- 139,881,005 source galaxies with effective number density 8.29 galaxies/arcmin²
  and shape noise 0.289
- Six disjoint lens redshift bins selected via the MagLim++ sample
- Hybrid SOMPZ+WZ redshift calibration using 1.68 million deep-field galaxies spanning
  5.88 deg²
- Metadetection shear measurement with synthetic shears to compute response factors
  directly
- 25 nuisance mode coefficients with zero-mean unit-variance priors capturing redshift
  uncertainty directions
- Blinding protocol to prevent confirmation bias during analysis development
problem_structure:
  objects: Three two-point correlation functions—cosmic shear ξ±(θ), galaxy clustering
    w(θ), and galaxy-galaxy lensing γt(θ)—measured across tomographic redshift bins
    from ~140 million source and ~9 million lens galaxies over ~5000 deg².
  unknown: Cosmological parameters S₈ ≡ σ₈(Ωₘ/0.3)^0.5 and Ωₘ in flat ΛCDM (or w in
    wCDM), marginalized over 25 nuisance parameters encoding redshift distribution
    uncertainty and multiplicative shear bias.
  constraints: Flat ΛCDM or constant-w wCDM assumed; scale cuts exclude unreliable
    small angular scales; g-band shapes excluded due to PSF modeling errors; lens
    bin 2 excluded entirely; Gaussian likelihood assumed for CosmoSIS inference.
  objective: Maximize signal-to-noise (achieved S/N = 110, a 26% improvement over
    DES Y3) while rigorously controlling systematic uncertainties in shear measurement,
    photometric redshifts, and astrophysical modeling to produce robust cosmological
    parameter posteriors.
  regime: Large-scale structure regime at redshifts z ≲ 2, probed through two-point
    statistics on ~5000 deg² of sky with 602 data points in the linear bias model
    (652 for nonlinear).
  invariants: The algebraic identity S₈ = σ₈(Ωₘ/0.3)^0.5 holds exactly; the effective
    sheared redshift distribution n_γ(z) = R(z)·n(z) couples shear response to true
    redshift distribution; consistency across individual probe subsets validates the
    joint analysis.
failed_attempts:
- approach: Individual weak lensing or clustering probes analyzed in isolation
  operator_class: prior_heuristic
  failure_class: non_identifiability_or_confounding
  why_it_failed: Individual probes suffered from degenerate dependencies on nuisance
    parameters—particularly multiplicative shear calibration biases m and uncertainties
    in photometric redshift distributions n(z)—that inflated cosmological error bars
    and limited constraining power.
  span: s:006
- approach: Using g-band shapes for shear measurement
  operator_class: prior_heuristic
  failure_class: asymptotic_or_regime_breakdown
  why_it_failed: Residual modeling errors in g-band PSF models made shapes measured
    on g-band images unsuitable for cosmology, though fluxes remained usable for photometric
    redshift estimation.
  span: s:017
- approach: Redshift distribution estimation for faint galaxies without representative
    spectra
  operator_class: prior_heuristic
  failure_class: missing_observable
  why_it_failed: The redshift distribution estimation for faint galaxies lacked representative
    spectra, creating dominant uncertainty contributions for source galaxies that
    could not be resolved without the hybrid SOMPZ+WZ framework.
  span: s:026
operator_interface:
  requires:
  - Multiple complementary observable channels whose signal predictions share a common
    parameter space but whose dominant nuisance parameters differ across channels
  - A forward-modeling pipeline capable of predicting each observable given shared
    and channel-specific parameters
  - A covariance matrix estimator for the joint data vector including inter-channel
    correlations
  - At least one channel whose sensitivity to a nuisance parameter is weak enough
    to break its degeneracy with the target parameters in another channel
  produces:
  - Joint posterior over shared parameters with nuisance parameters marginalized,
    yielding tighter constraints than any single channel
  - Self-calibrated nuisance parameter posteriors informed by cross-channel consistency
  conflicts_with:
  - When two or more channels share the same dominant nuisance parameter direction,
    the joint fit does not break the degeneracy and may amplify systematic bias
  - When a nuisance parameter model (e.g., redshift distribution) is misspecified
    in a way that is degenerate with the target parameters across ALL channels simultaneously
operator_card:
  operator_class: orthogonalization_or_nuisance_cancellation
  abstract_form: 'Combine multiple measurement channels that share target parameters
    but have orthogonal nuisance-parameter degeneracy directions into a single joint
    likelihood, so that cross-channel covariance breaks degeneracies and self-calibrates
    nuisance parameters, yielding tighter posterior constraints on the shared target
    parameters than any individual channel.

    '
  before_state: 'A set of K measurement channels, each producing a data vector sensitive
    to a shared parameter vector θ but also to channel-specific nuisance parameters
    φ_k, where the degeneracy directions of θ with φ_k differ across channels. Individual
    channel posteriors on θ are inflated by marginalization over φ_k.

    '
  obstacle: 'Each channel''s likelihood surface is elongated along a distinct nuisance-parameter
    degeneracy direction in (θ, φ) space, so marginalizing over φ_k in any single
    channel inflates the posterior variance of θ. No single channel can simultaneously
    constrain both θ and its own φ_k without external information.

    '
  transformation: 'Construct a joint data vector by concatenating all K channel measurements,
    build a joint covariance matrix capturing inter-channel correlations, and perform
    a single Bayesian inference over the union parameter space (θ, {φ_k}) with informative
    priors on φ_k derived from auxiliary data. The differing degeneracy directions
    of θ with each φ_k are approximately orthogonal in the joint likelihood, so the
    cross-channel covariance terms break the degeneracy and shrink the θ posterior.

    '
  invariant_exploited: 'The algebraic identity that for a joint Gaussian likelihood,
    the marginal posterior variance of a shared parameter θ is governed by the Schur
    complement of the nuisance-parameter block of the Fisher matrix; when nuisance
    degeneracy directions are approximately orthogonal across channels, the Schur
    complement is dominated by the sum of per-channel precisions rather than the minimum,
    recovering near-optimal variance reduction.

    '
  cost_paid: 'Computational cost of evaluating K-channel theoretical predictions and
    constructing a K×K block covariance matrix (here 602 data points, S/N=110). Requires
    auxiliary calibration datasets (e.g., deep-field photometry, clustering-redshift
    samples) to construct informative priors on nuisance parameters, adding observational
    overhead. Scale cuts to exclude unreliable angular scales discard information.

    '
  preconditions:
  - Each channel must have a forward model predicting its observable as a function
    of shared parameters and channel-specific nuisance parameters
  - Nuisance degeneracy directions must differ sufficiently across channels (near-orthogonality
    in Fisher-matrix sense) for the joint fit to break degeneracies
  - A reliable covariance matrix estimator must exist for the joint data vector, including
    inter-channel covariance blocks
  - Auxiliary data or external calibrations must exist to place informative priors
    on at least the most degenerate nuisance parameters
  failure_modes:
  - If two channels share the same dominant nuisance degeneracy direction with θ,
    the joint fit does not break the degeneracy and systematic errors are amplified
    rather than suppressed
  - If a nuisance parameter model is systematically biased in a way that is degenerate
    with θ across all channels simultaneously (e.g., a shared calibration error),
    the joint fit produces a confidently wrong result
  - If the covariance matrix is underestimated (e.g., due to insufficient mock realizations),
    the joint fit over-weights the constraining power and reports artificially tight
    posteriors
  - If one channel is excluded due to unmodeled systematics (as happened with lens
    bin 2), the orthogonality structure may degrade, reducing the variance-reduction
    benefit
sources:
- id: ARXIV-2601.14559
  title: 'Dark Energy Survey year 6 results: Cosmological constraints from galaxy
    clustering and weak lensing'
  url: https://doi.org/10.1103/nnlj-gyr2
solves:
- P-dark-energy-survey-year-6-results-cosmological-constrain
uses:
- multi-probe-joint-inference
- nuisance-parameter-marginalization
breaks_obstacle:
- degenerate-nuisance-parameter-inflation
- single-probe-constraining-power-limit
depends_on: []
combines_with: []
provenance:
  memory_snapshot_sha: e857de125849
  domain_engineer:
    role: eng-04
    exec_on: eng-19
    box: BoxE
    port: '19019'
    tok_s: 55.9
  clarity_editor:
    role: eng-08
    exec_on: eng-05
    box: BoxB
  operator_normalizer:
    role: eng-10
    exec_on: eng-12
    box: BoxD
  intake_triage:
    role: eng-11
    exec_on: eng-11
    box: BoxC
  faithfulness_auditor:
    role: eng-18
    exec_on: eng-18
    box: BoxE
    score: 5
  blind_critic:
    role: eng-16
    exec_on: eng-13
    box: BoxD
    score: 4
experimental_model: physical_or_computational_experiment
---

## 0. One-Sentence Insight & The Trick
- **One-Sentence Insight:** The DES Y6 analysis combines three two-point correlation functions—cosmic shear, galaxy clustering auto-correlations, and galaxy-galaxy lensing—measured over ~5000 deg² of sky from 140 million source galaxies and 9 million lens galaxies, to yield $S_{8}=0.789^{+0.012}_{-0.012}$ and $\Omega_{\rm m}=0.333^{+0.023}_{-0.028}$ in flat $\Lambda$CDM [s:002].
- **The Trick:** Jointly analyzing all three probes allows the data to self-calibrate astrophysical and nuisance parameters, producing tighter and more robust cosmological constraints than any single probe alone [s:006].
- **Counterfactual:** Without the 3×2pt joint fit, individual probes would suffer from degenerate nuisance parameters—particularly multiplicative shear bias and photometric redshift uncertainties—that would inflate cosmological error bars and weaken dark energy constraints [s:006].

## 1. What Was the Problem?
The concordance model of cosmology posits that the universe is composed of ~5% baryons, ~25% cold dark matter, and ~70% dark energy, yet the nature of dark energy remains largely unconstrained beyond assuming it is either a cosmological constant ($\Lambda$) or an effective fluid with equation of state parameter $w$ [s:003]. The DES collaboration was developed specifically to test the $\Lambda$CDM paradigm and probe the nature of dark energy through a combination of cosmological probes [s:004]. The challenge was to extract precise cosmological constraints from weak gravitational lensing and galaxy clustering measurements across ~5000 deg² of sky, using data extending to redshift range $z\lesssim 2$, while rigorously controlling systematic uncertainties in shear measurement, photometric redshifts, and astrophysical modeling [s:002].

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)
Previous analyses of data in the context of $\Lambda$CDM and $w$CDM models had found results consistent with $w=-1$, but individual probes suffered from parameter degeneracies that limited constraining power [s:003]. The major bottleneck was that weak lensing alone and clustering alone each carry degenerate dependencies on nuisance parameters—particularly multiplicative shear calibration biases $m$ and uncertainties in photometric redshift distributions $n(z)$—that inflate cosmological error bars [s:006]. Additionally, residual modeling errors in $g$-band PSF models made shapes measured on $g$-band images unsuitable for cosmology, though fluxes remained usable [s:017]. The redshift distribution estimation for faint galaxies lacked representative spectra, creating dominant uncertainty contributions for source galaxies [s:026].

## 3. What Solution Worked
The solution was a 3×2pt analysis combining three complementary two-point correlation functions: cosmic shear $\xi_{\pm}^{ij}(\theta)$ measuring correlations among source galaxy shapes, galaxy clustering auto-correlations $w^{ij}(\theta)$ of lens galaxy positions, and galaxy-galaxy lensing $\gamma_{\mathrm{t}}^{ij}(\theta)$ capturing the cross-correlation between lens positions and source shapes [s:002]. The analysis used 139,881,005 source galaxies with effective number density $n_{\rm eff}=8.29$ galaxies/arcmin² and shape noise $\sigma_{\mathrm{e}}=0.289$ [s:016], and six disjoint lens redshift bins selected via the MagLim++ sample [s:019]. Redshift distributions were estimated using a hybrid SOMPZ+WZ framework combining photometry from 1.68 million deep-field galaxies with clustering information [s:024], [s:023]. The final data vector consisted of 602 data points for the linear galaxy bias model, achieving total signal-to-noise S/N = 110, a 26% improvement over DES Y3 [s:037], [s:038].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)
1. **Shear measurement via metadetection:** Five shear catalogs per coadd cell were produced—one unsheared and four with synthetic shears applied in $\pm e_1, \pm e_2$—to calculate the response factor $\langle R\rangle$ of the nominal estimator to $\gamma$ in each tomographic bin [s:015].
2. **Redshift distribution calibration:** A hybrid SOMPZ+WZ framework combined deep-field photometry (1.68 million galaxies spanning 5.88 deg²) with clustering redshift information, yielding 100 $n(z)$ reconstructions per bin drawn from the posterior [s:024], [s:029].
3. **Nuisance parameter marginalization:** Seven mode coefficients $u^{\beta}$ per source bin and three per lens bin (25 total) captured directions of largest cosmological impact in redshift uncertainty, with priors of zero mean and unit variance [s:031].
4. **Multiplicative shear bias coupling:** The effective sheared redshift distribution $n^{i}_{\gamma}:=R^{i}(z)\,n^{i}(z)$ incorporated blending effects, with mean-$z$ shifts of $-0.013, -0.021, -0.002, -0.034$ for the four source bins [s:027], [s:028].
5. **Joint 3×2pt inference:** CosmoSIS performed parameter inference assuming a Gaussian likelihood, combining $w(\theta)$, $\gamma_{\mathrm{t}}(\theta)$, and $\xi_{\pm}(\theta)$ into a single data vector with predicted covariance matrix [s:041], [s:042].

## 5. Concrete Walkthrough / Core Equation
The core observable is the matter density contrast parameter $S_8 \equiv \sigma_8(\Omega_{\rm m}/0.3)^{0.5}$, which combines the amplitude of matter fluctuations $\sigma_8$ with the matter density $\Omega_{\rm m}$ to break degeneracies between structure growth and geometry [s:002]. Below is a deterministic verification of this algebraic identity using the DES Y6 central values:

```python
# [d:toy_check]
import numpy as np

# Exact DES Y6 central values from [s:002]
S8 = 0.789
Omega_m = 0.333

# Verify the identity S8 = sigma8 * (Omega_m / 0.3)^0.5
# Solve for sigma8: sigma8 = S8 / (Omega_m / 0.3)^0.5
sigma8 = S8 / (Omega_m / 0.3)**0.5

# Reconstruct S8 from recovered sigma8
S8_reconstructed = sigma8 * (Omega_m / 0.3)**0.5

# Exact algebraic identity must hold to floating-point precision
assert np.isclose(S8_reconstructed, S8, rtol=1e-14), f"S8 identity failed: {S8_reconstructed} != {S8}"

# Verify the inverse: given sigma8, recover S8
sigma8_test = 0.818
S8_from_test = sigma8_test * (Omega_m / 0.3)**0.5
sigma8_recovered = S8_from_test / (Omega_m / 0.3)**0.5

assert np.isclose(sigma8_recovered, sigma8_test, rtol=1e-14), f"sigma8 round-trip failed: {sigma8_recovered} != {sigma8_test}"
```
[d:toy_check]

## 6. Verification & Where It Breaks
The analysis was validated through a rigorous blinding protocol to prevent confirmation biases [s:002], and consistent cosmological results were found from subsets of the three two-point correlation functions [s:002]. The redshift calibration was cross-validated using the shear ratio (SR) test, which takes the ratio of galaxy-galaxy lensing using the same lens and different source bins, finding consistency with SOMPZ+WZ+blending [s:033]. However, lens bin 2 was entirely excluded from the fiducial analysis [s:029], [s:039], and residual modeling errors in $g$-band PSF models prevented using $g$-band shapes for cosmology [s:017]. The analysis assumes flat $\Lambda$CDM or constant-$w$ $w$CDM cosmologies [s:002], and future work will explore alternative cosmological models such as modified gravity and evolving dark energy [s:009]. Scale cuts were applied to exclude unreliable small angular scales, with the final data vector containing 602 (652) data points for the linear (nonlinear) galaxy bias model [s:037].
