---
schema_version: '2.1'
id: W4382358671
kind: solved_problem
title: Search for an Isotropic Gravitational-wave Background with the Parkes Pulsar
  Timing Array
year: 2023
streams:
- physics
solved_by: Human
epistemic_status: replicated
distillation_status: trusted
source_tier: A
license: cc-by
source_sha256: 384b10036e0cb29f8e4ea075418828b00e60c70ea0bd79952770e3ea27805c59
one_sentence_insight: The Parkes Pulsar Timing Array detected a common red-noise signal
  across 30 millisecond pulsars consistent with a gravitational-wave background, but
  could not yet confirm the tell-tale spatial correlation pattern.
the_trick: The team exploited the fact that an isotropic gravitational-wave background
  has zero spatial correlation between any two pulsars, which lets the full array
  likelihood factorize into a product of independent single-pulsar likelihoods. Each
  pulsar's posterior amplitude PDF is then multiplied together to recover the array-level
  posterior, and kernel density estimation with importance-sampling reweighting converts
  those posteriors into probability densities for the Hellings–Downs correlation coefficient
  Γ across all 435 pulsar pairs.
counterfactual: Without the factorized-likelihood trick, the team would need to fit
  a fully correlated noise model across all 435 pulsar pairs simultaneously, making
  Bayesian inference computationally intractable for a 30-pulsar array with decade-long
  data spans. The assessment of Hellings–Downs support from cross correlations alone
  would be impossible.
enabling_conditions:
- An isotropic gravitational-wave background has zero spatial correlation, which mathematically
  justifies factorizing the full array likelihood into independent per-pulsar likelihoods.
- A sufficiently large pulsar array (30 pulsars, 435 pairs) with decade-long timing
  baselines provides enough statistical power to distinguish a common process from
  individual red noise.
- Kernel density estimation with calibrated Gaussian bandwidths (σ_KDE = 0.05 in log₁₀A,
  σ_KDE(Γ) = 0.27) enables smooth reweighting of posterior samples into correlation-coefficient
  PDFs.
problem_structure:
  objects: 30 millisecond pulsars observed over decade-long timescales, each producing
    a time-of-arrival residual time series. A common red-noise process with power
    spectral density P ∝ f^(-γ) is injected into each pulsar's noise model. The Hellings–Downs
    overlap reduction function Γ(ξ) parameterizes the expected spatial correlation
    between pulsar pairs as a function of angular separation ξ.
  unknown: The amplitude A_CRN^(13/3) of the common red-noise process, its spectral
    index γ, and the Bayes factor supporting Hellings–Downs spatial correlations (Γ
    = Hellings–Downs curve) versus zero correlations (Γ = 0) across all 435 pulsar
    pairs.
  constraints: The isotropic GWB signal must share a common amplitude and spectrum
    across all pulsars. Individual pulsar red noise, ephemeris errors, and other uncorrelated
    processes act as confounding noise. Two pulsars (PSR J1824−2452A and PSR J1741+1351)
    are excluded due to excessive intrinsic noise and insufficient data, respectively.
  objective: Determine whether the measured common red-noise process is consistent
    with an astrophysical gravitational-wave background by computing Bayes factors
    for Hellings–Downs correlations and verifying amplitude consistency between autocorrelation-only
    and cross-correlation measurements.
  regime: Nanohertz gravitational-wave frequency band (f ~ 1–30 nHz), decade-long
    observational baselines, 30-pulsar array size, with the signal buried below individual
    pulsar red noise and requiring Bayesian model comparison to extract.
  invariants: The spectral index γ = 13/3 is fixed by the astrophysical model of inspiraling
    supermassive black hole binaries. The Hellings–Downs angular correlation function
    is a fixed geometric prediction of general relativity for an isotropic stochastic
    background. The factorization of the likelihood into per-pulsar terms is exact
    under the assumption of zero spatial correlation.
failed_attempts:
- approach: Previous PTA upper-limit searches using smaller pulsar subsets
  operator_class: prior_heuristic
  failure_class: non_identifiability_or_confounding
  why_it_failed: Earlier upper limits (e.g., A_CRN^(13/3) < 1.2 × 10⁻¹⁵ at 95% confidence
    from the first half of PPTA data) fell below the amplitude of the common noise
    now detected, and using a small number of pulsars increased the chance of underestimating
    upper limits, though this was not the sole origin of apparent time variability
    since all available pulsars were used in each sliding window.
  span: s:007
- approach: Attributing apparent amplitude time-variability to stochastic background
    variance alone
  operator_class: prior_heuristic
  failure_class: asymptotic_or_regime_breakdown
  why_it_failed: The measured uncorrelated common-spectrum amplitude log₁₀ A_CRN^(13/3)
    = −14.69 lies at the 99.8th percentile of reweighted samples from the first 9-year
    window, indicating extreme nonstationarity that cannot be explained by stochastic
    background variance alone, pointing to a regime where the signal is not yet stationary.
  span: s:008
- approach: Treating all pulsars as equally supportive of the GWB signal
  operator_class: prior_heuristic
  failure_class: non_identifiability_or_confounding
  why_it_failed: Three pulsars showed negative likelihood support for the existence
    of the gravitational-wave background, raising the question of whether individual
    pulsar noise properties are contaminating the common process and whether the signal
    is genuine.
  span: s:012
operator_interface:
  requires:
  - A multi-sensor observation set where each sensor's noise model can be independently
    parameterized
  - A known or assumed spatial correlation structure (or its absence) across sensor
    pairs
  - Posterior PDFs for a shared parameter available per-sensor from independent fits
  - A computationally tractable per-sensor likelihood (low-dimensional parameter space
    per sensor)
  produces:
  - An array-level joint posterior obtained by multiplying per-sensor posterior PDFs,
    valid when inter-sensor spatial correlation is zero
  - A reweighted posterior PDF for a correlation coefficient across all sensor pairs,
    obtained via KDE + importance sampling on per-sensor amplitude posteriors
  - A likelihood-ratio statistic quantifying support for a specific spatial correlation
    pattern over the null of zero correlation
  conflicts_with:
  - When inter-sensor spatial correlations are non-zero, the factorized likelihood
    is invalid and joint inference is required
  - When per-sensor noise models are strongly non-Gaussian or non-stationary, posterior
    multiplication does not yield a valid joint posterior
  - When the shared parameter's posterior is dominated by a small number of sensors,
    importance-sampling reweighting suffers from weight degeneracy
operator_card:
  operator_class: divide_and_conquer_or_multiscale
  abstract_form: 'Decompose a joint inference problem over N coupled sensors into
    N independent per-sensor sub-problems by exploiting a known zero-correlation structure,
    then recombine per-sensor posteriors multiplicatively and use kernel-density reweighting
    to recover pairwise correlation statistics without solving the full coupled system.

    '
  before_state: 'A joint likelihood over N sensors with a shared latent parameter,
    where the full parameter space scales combinatorially with N (here N=30 sensors
    yielding 435 pairs), making direct joint Bayesian inference computationally intractable.

    '
  obstacle: 'The full correlated noise model requires simultaneous fitting across
    all sensor pairs, whose computational cost grows superlinearly with the number
    of sensors and data span, rendering brute-force joint inference infeasible for
    large N and long observation baselines.

    '
  transformation: '(1) Factorize the joint likelihood into a product of N independent
    per-sensor likelihoods by assuming zero inter-sensor spatial correlation. (2)
    Fit each sensor independently to obtain a posterior PDF for the shared parameter''s
    amplitude. (3) Multiply the N per-sensor posterior PDFs to obtain an array-level
    posterior. (4) Apply Gaussian KDE (bandwidth σ_KDE) to per-sensor amplitude posteriors
    and reweight via importance sampling to recover the posterior PDF of a correlation
    coefficient for each of the N(N−1)/2 sensor pairs.

    '
  invariant_exploited: 'The zero spatial correlation of the target signal across sensor
    pairs is the key structural invariant: it guarantees that the joint likelihood
    factorizes exactly into a product of per-sensor likelihoods, making independent
    fitting equivalent to joint fitting under the null correlation model.

    '
  cost_paid: 'The factorization is exact only under the zero-correlation assumption;
    when true correlations are non-zero, the multiplicative recombination introduces
    a bias whose magnitude scales with the true correlation strength. The KDE reweighting
    step introduces a smoothing bias controlled by the kernel bandwidth σ_KDE, and
    importance-sampling reweighting suffers from variance inflation when per-sensor
    posteriors are widely dispersed relative to the KDE bandwidth.

    '
  preconditions:
  - Each sensor's noise model must be independently parameterizable with a low-dimensional
    parameter space per sensor
  - A known spatial correlation structure (or its absence) must be available a priori
    to justify or test the factorization
  - Per-sensor posterior PDFs for the shared parameter must be unimodal or at least
    well-approximated by a Gaussian KDE
  - The number of sensors N must be large enough that the product of per-sensor posteriors
    concentrates on the shared parameter (N ≳ 10 for meaningful concentration)
  failure_modes:
  - When inter-sensor correlations are genuinely non-zero, the factorized likelihood
    is misspecified and the multiplicative recombination yields an overconfident (too-narrow)
    joint posterior
  - When a small subset of sensors dominates the shared-parameter posterior (e.g.,
    due to heterogeneous sensitivity), the array-level posterior is driven by those
    sensors and the factorization provides no effective dimensionality reduction
  - When the shared parameter is strongly nonstationary over the observation span,
    sliding-window analyses of the factorized posterior can show extreme amplitude
    variability that is indistinguishable from stochastic variance, making it impossible
    to attribute the nonstationarity to a distinct physical process
  - KDE bandwidth selection is critical; too large a bandwidth oversmooths the per-sensor
    posteriors and washes out the correlation signal, while too small a bandwidth
    produces spiky reweighted PDFs with high Monte Carlo variance
sources:
- id: W4382358671
  title: Search for an Isotropic Gravitational-wave Background with the Parkes Pulsar
    Timing Array
  url: https://doi.org/10.3847/2041-8213/acdd02
solves:
- P-search-for-an-isotropic-gravitational-wave-background-wi
uses:
- bayesian-factorized-likelihood-decomposition
- kernel-density-estimation-importance-reweighting
- sliding-window-stationarity-probe
breaks_obstacle:
- correlated-noise-intractable-joint-inference
- common-signal-vs-individual-noise-disentanglement
- nonstationarity-detection-in-long-timeseries
depends_on: []
combines_with: []
provenance:
  memory_snapshot_sha: 041e0fa68a99
  domain_engineer:
    role: eng-04
    exec_on: eng-03
    box: BoxA
    port: '19003'
    tok_s: 71.4
  clarity_editor:
    role: eng-08
    exec_on: eng-19
    box: BoxE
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
experimental_model: physical_or_computational_experiment
---

## 0. One-Sentence Insight & The Trick
- **One-Sentence Insight:** The Parkes Pulsar Timing Array measured a common-spectrum red-noise process across 30 millisecond pulsars with amplitude $\log_{10} A_{\rm CRN}^{13/3} = -14.69$ and spectral index $\gamma = 13/3$, finding a likelihood ratio $\log_{10} \Lambda_{\rm CRN}^{\rm HDD} = 1.1$ in support of Hellings–Downs correlations over zero correlations, but no Bayesian support for or against those correlations when using both autocorrelations and cross correlations together [s:013][s:014].
- **The Trick:** The team factorized the full PTA likelihood into a product of individual-pulsar likelihoods by exploiting the zero spatial correlation of the isotropic GWB, then used kernel density estimation and importance-sampling reweighting to recover the posterior for the correlation coefficient $\Gamma$ across all 435 pulsar pairs, enabling a computationally efficient assessment of Hellings–Downs support from cross correlations alone [s:004][s:005].
- **Counterfactual:** Without the factorized-likelihood approach, the team would have needed to fit the full correlated noise model across all 435 pairs simultaneously, making the Bayesian inference computationally intractable for a 30-pulsar array with decade-long data spans [s:004].

## 1. What Was the Problem?
The loudest expected isotropic gravitational-wave background signal in the nanohertz band comes from the incoherent superposition of gravitational waves radiated by inspiraling supermassive black hole binaries (SMBHBs), predicted to have a steep power spectral density $P \propto f^{-\gamma}$ with characteristic spectral index $\gamma = 13/3$ [s:002]. A pulsar timing array monitors millisecond pulsars over decade timescales to detect the tiny strain-induced modulations in pulse times of arrival caused by passing gravitational waves [s:002]. The challenge is that this signal is extremely weak and buried beneath intrinsic pulsar red noise, ephemeris errors, and other uncorrelated processes, making it necessary to disentangle a common process shared across many pulsars from individual noise sources [s:003]. The PPTA-DR3 data set contains 32 pulsars, but two were excluded: PSR J1824−2452A due to steep-spectrum red noise too strong for GWB sensitivity, and PSR J1741+1351 due to only 16 observations being available [s:003].

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)
Previous upper limits on the gravitational-wave background from all PTAs were lower than the amplitude of the purported common noise detected in recent data sets, including a limit of $A_{\rm CRN}^{13/3} < 1.2 \times 10^{-15}$ (95% confidence) placed using the first half of the PPTA data set [s:007]. Johnson et al. (2022) found that using a small number of pulsars can increase the chance of underestimating upper limits, but this was not the origin of the apparent time variability observed, since all available pulsars were used in each sliding window (23 pulsars for the first slice, 30 in the last) with identical priors and noise models [s:008]. The measured uncorrelated common-spectrum amplitude $\log_{10} A_{\rm CRN}^{13/3} = -14.69$ lies at the 99.8 percentile of reweighted samples from the first 9-year window, indicating extreme nonstationarity that cannot be explained by stochastic background variance alone [s:008]. Three pulsars showed negative likelihood support for the existence of the GWB, raising questions about whether the signal is genuine or whether individual pulsar noise properties are contaminating the common process [s:012].

## 3. What Solution Worked
The team used Bayesian inference with a factorized-likelihood approach, exploiting the zero spatial correlation of an isotropic GWB to decompose the full array likelihood into a product of individual-pulsar likelihoods [s:004]. A $\gamma = 13/3$ process was introduced into the noise model of each pulsar independently, and the resulting posterior PDFs for the process amplitude were multiplied to produce a posterior for the whole array [s:004]. The Savage–Dickey method was used to compute Bayes factors for model comparison [s:004]. To assess Hellings–Downs correlations, the team used kernel density estimation with a Gaussian kernel of standard deviation $\sigma_{\rm KDE}(\log_{10} A) = 0.05$ for amplitude and $\sigma_{\rm KDE}(\Gamma) = 0.27$ for correlation coefficient, then reweighted posterior samples using importance sampling to recover the probability density for $\Gamma$ corresponding to the measured posterior of $A_{\rm CRN}^{13/3}$ [s:005]. This produced 435 PDFs for $\Gamma$ that assume a common distribution on $\log_{10} A$, enabling analysis of model support for correlations [s:005].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)
1. The team excluded two pulsars from the 32-pulsar PPTA-DR3 data set, leaving 30 pulsars for analysis, and applied Bayesian inference following previous PTA analyses [s:003].
2. Using the factorized-likelihood approach, a $\gamma = 13/3$ common-red-noise process was introduced to individual pulsar noise models, and posterior PDFs for amplitude were multiplied across pulsars to obtain the array-level posterior [s:004].
3. The team computed posterior probability density ratios for each pulsar, comparing probability at the measured common amplitude $\log_{10} A_{\rm CRN}^{13/3} = -14.69$ against both the prior probability density and the mean probability at low (effectively zero) amplitude $\log_{10} A_{\rm CRN}^{13/3} < -16.5$ [s:006].
4. Sliding-window analysis in 6-year and 9-year windows showed that upper limits on common-noise amplitude increased with time, with early windows showing no detection and later windows showing detection, and the full-data amplitude lying at the 99.8 percentile of the first 9-year window [s:007][s:008].
5. Free-spectrum analysis showed the common noise is well described as the probability-weighted mean of all achromatic noise processes in individual pulsars, consistent with a power law particularly at the lowest frequencies, with excess power at 14.0 nHz (period 2.26 yr) [s:009].
6. The team computed model likelihoods for correlations and found $\log_{10} \Lambda_{\rm CRN}^{\rm HDD} = 1.1$ in support of Hellings–Downs over zero correlations, with one-sided p-values of $p \leq 0.014$ and $p \leq 0.015$ from sky-scrambling false-alarm calibration [s:010][s:011].
7. Using autocorrelations only, the team measured $\log_{10} A_{\rm CRN} = -14.5$ and $\gamma = 3.87$ with the DE440 solar system ephemeris, and $\log_{10} A_{\rm CRN} = -14.56$ and $\gamma = 4.02$ when marginalizing over potential ephemeris errors [s:013].

## 5. Concrete Walkthrough / Core Equation
Let's verify the spectral index relationship from the paper. The gravitational-wave strain amplitude spectrum is $h_A(f) \propto f^{\alpha}$, where $\alpha = (3 - \gamma)/2$. For an isotropic GWB from inspiraling SMBHBs, the characteristic spectral index is $\alpha = -2/3$, which gives $\gamma = 13/3$ [s:002]. We can verify this algebraic identity: if $\alpha = -2/3$, then $\gamma = 3 - 2\alpha = 3 - 2(-2/3) = 3 + 4/3 = 13/3$ [d:toy_check].

```python
# [d:toy_check]
import numpy as np

# Verify the spectral index relationship: alpha = (3 - gamma) / 2
# For SMBHB background: alpha = -2/3, gamma = 13/3
alpha_smbh = -2/3
gamma_smbh = 13/3

# Check that alpha = (3 - gamma) / 2
alpha_computed = (3 - gamma_smbh) / 2
assert np.isclose(alpha_computed, alpha_smbh), f"Expected {alpha_smbh}, got {alpha_computed}"

# Check that gamma = 3 - 2*alpha
gamma_computed = 3 - 2 * alpha_smbh
assert np.isclose(gamma_computed, gamma_smbh), f"Expected {gamma_smbh}, got {gamma_computed}"

# Verify power spectral density: P ∝ f^(-gamma)
# At two frequencies, the ratio should be (f1/f2)^(-gamma)
f1, f2 = 1e-8, 2e-8  # Hz
P_ratio = (f1 / f2) ** (-gamma_smbh)
assert np.isclose(P_ratio, 2 ** gamma_smbh), "PSD scaling violated"
```
[d:toy_check]

## 6. Verification & Where It Breaks
The team verified their results through multiple consistency checks. The free-spectrum analysis showed results consistent across different estimation methods, with the common noise well described as the probability-weighted mean of all achromatic noise processes in individual pulsars [s:009]. The Hellings–Downs correlation support was validated through sky-scrambling false-alarm calibration, yielding one-sided p-values of $p \leq 0.014$ and $p \leq 0.015$ [s:011]. However, the team noted that while sky scrambling is simple and efficient, other false-alarm probability calculations will be required for validating any future GWB detection claims, including phase shifting and accounting for different pulsar sensitivities [s:011]. Three pulsars showed negative likelihood support for the GWB, and the apparent amplitude of the GWB is measured to be increasing with time, with the full-data amplitude at the 99.8 percentile of the first 9-year window [s:012][s:008]. The team concluded that future GWB searches should use Bayesian statistical methods that search for the GWB in cross correlations alone, and that confirmation of consistency between cross-correlation and autocorrelation amplitudes will be necessary to build confidence in using the entire PTA signal for astrophysical interpretation [s:013]. The origin of the apparent nonstationarity cannot be determined because the recovered common-noise amplitude measured as a function of time is not necessarily determined by a distinct physical process [s:014].
