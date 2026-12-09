---
schema_version: '2.1'
id: PMC-3055791
kind: solved_problem
title: 'Mean square displacement analysis of single-particle trajectories with localization error: Brownian
  motion in an isotropic medium'
year: 2010
streams:
- mathematics
solved_by: Human
epistemic_status: replicated
distillation_status: trusted
source_tier: A
license: OA-Verified
source_sha256: d65978b4f5ca7ee3c13e06e0bafefe1fb482038cc5a4bad4ec1d3fdbddf1656e
one_sentence_insight: The best estimate of a single-particle diffusion coefficient from MSD fitting comes
  from choosing the number of fitting points optimally, dictated by the reduced localization error.
the_trick: Derive the full analytical variance of the MSD curve including localization error and inter-lag
  covariances, then propagate those errors through a least-squares fit to obtain the relative error on
  the slope as an explicit function of the number of fitting points p. This reveals a unique minimum p_min
  for every value of the reduced localization error x, turning a blind fitting choice into a solvable
  optimization.
counterfactual: Without the full variance expression and its p-dependent error curve, practitioners fit
  an arbitrary number of MSD points, which can inflate the fitted diffusion coefficient by several orders
  of magnitude, rendering the measurement essentially useless.
enabling_conditions:
- Brownian motion in an isotropic medium with constant diffusion coefficient D
- Gaussian localization uncertainty with equal standard deviation in both coordinates (sigma_x = sigma_y
  = sigma)
- Known reduced localization error x = sigma^2 / (D * Delta_t) as the governing control parameter
- Availability of the full MSD covariance matrix including inter-lag correlation terms
problem_structure:
  objects: Single-particle position trajectories sampled at discrete time intervals; mean square displacement
    (MSD) curve computed at successive time lags; linear fit parameters (intercept a = 4*sigma^2, slope
    b = 4*D).
  unknown: The optimal number of MSD points p_min that minimizes the relative error on the fitted diffusion
    coefficient D, as a function of trajectory length N and reduced localization error x.
  constraints: MSD points at different lags are statistically correlated; localization error adds a constant
    offset 4*sigma^2 to all MSD values; no closed-form variance expression existed for the MSD curve with
    localization error; MSD points are not normally distributed at large lags.
  objective: Minimize the relative error sigma_b / b on the fitted slope b = 4D by selecting the number
    of fitting points p, for given N and x.
  regime: Finite-trajectory regime with N points per trajectory; spans from low localization error (x
    << 1) to high localization error (x >> 1); validated for N = 1000 and N_S = 1000 trajectories.
  invariants: The reduced localization error x = sigma^2 / (D * Delta_t) is the single dimensionless control
    parameter governing the optimal fit; the MSD model rho_n = 4*D*n*Delta_t + 4*sigma^2 is exact for
    free Brownian motion in an isotropic medium.
failed_attempts:
- approach: Standard weighted least-squares fitting of the MSD curve using inverse-variance weights
  operator_class: prior_heuristic
  failure_class: missing_observable
  why_it_failed: Weighted least-squares requires the variance of each MSD point as an input weight, but
    no published expression existed for the variance of the MSD curve in the general case including localization
    error, making proper weighting practically impossible to implement.
  span: s:008
- approach: MSD standard deviation formula from Qian et al. (without localization error)
  operator_class: prior_heuristic
  failure_class: asymptotic_or_regime_breakdown
  why_it_failed: The prior variance formula computed by Qian et al. was derived only in the absence of
    localization error, which is insufficient when dealing with large localization errors and small diffusion
    constants where the error term dominates.
  span: s:030
- approach: Ignoring covariance terms between MSD points at different time lags
  operator_class: prior_heuristic
  failure_class: ill_conditioning
  why_it_failed: MSD points at different lags are correlated with one another, and neglecting the covariance
    terms in the error formulas leads to erroneous variance estimates and therefore incorrect optimal
    fitting strategies.
  span: s:037
operator_interface:
  requires:
  - A linear parametric model with an additive noise offset whose variance is known or estimable
  - Correlated observations where the full covariance matrix (including off-diagonal terms) can be computed
    analytically
  - A single scalar control parameter governing the noise-to-signal ratio
  produces:
  - A data-driven optimal truncation index p_min that minimizes relative error on the fitted slope
  - Closed-form expressions for parameter variance as functions of truncation, sample size, and noise
    ratio
  conflicts_with:
  - Underlying process is non-stationary or exhibits multiple dynamical regimes within a single observation
    window
  - Observation noise is non-Gaussian or heteroscedastic across coordinates
operator_card:
  operator_class: precision_instrumentation_or_calibration
  abstract_form: 'Derive the full analytical variance (including inter-observation covariances) of a noisy
    regression curve, then calibrate the optimal number of data points to include in a fit by locating
    the unique minimum of the relative parameter error as a function of truncation depth, governed by
    a single dimensionless noise-to-signal ratio.

    '
  before_state: 'A sequence of correlated noisy observations of a linear-in-index signal with an unknown
    additive offset; no analytical expression for the observation variance or inter-observation covariance
    exists, so any choice of how many points to include in a least-squares fit is arbitrary.

    '
  obstacle: 'The variance of each observation depends on both the intrinsic noise and the additive offset,
    and observations at different lags are correlated through shared displacements; without the full covariance
    matrix, the relative error on the fitted slope cannot be computed, making it impossible to determine
    whether a given truncation is optimal or catastrophically suboptimal.

    '
  transformation: '(1) Write the full analytical covariance matrix of the observation sequence, including
    all off-diagonal covariance terms and the additive-noise offset. (2) Propagate this covariance through
    the least-squares estimator to obtain closed-form parameter variances as explicit functions of truncation
    depth p, sample size N, and the dimensionless noise-to-signal ratio x. (3) Minimize the relative error
    on the slope with respect to p to identify p_min(x), yielding a calibration curve that maps each noise
    regime to its optimal truncation.

    '
  invariant_exploited: 'The linear structure of the signal in the index guarantees that the covariance
    matrix entries are closed-form polynomials in the lag indices and N; the additive offset enters as
    a rank-one perturbation that shifts the intercept but leaves the slope-covariance structure analytically
    tractable, so the entire error budget reduces to a single scalar x.

    '
  cost_paid: 'The analytical covariance derivation is algebraically involved (requiring enumeration of
    overlapping displacement pairs); the resulting p_min depends on both N and x, so the calibration must
    be recomputed for each experimental configuration; the method assumes Gaussian, isotropic, stationary
    noise and a single linear regime.

    '
  preconditions:
  - The observation model is linear in the index with a constant additive noise offset
  - The additive noise is zero-mean, Gaussian, and homoscedastic across coordinates
  - The underlying process is stationary (single dynamical regime) over the observation window
  - The full covariance matrix of observations can be computed in closed form
  failure_modes:
  - Multiple dynamical regimes within the observation window violate the single-slope model, making any
    truncation choice meaningless
  - Non-Gaussian or anisotropic noise invalidates the derived covariance matrix, so p_min is miscalibrated
  - Very short trajectories (small N) make the asymptotic covariance approximations inaccurate, widening
    the error floor
sources:
- id: PMC-3055791
  title: 'Mean square displacement analysis of single-particle trajectories with localization error: Brownian
    motion in an isotropic medium'
  url: https://doi.org/10.1103/physreve.82.041914
solves:
- P-mean-square-displacement-analysis-of-single-particle-tra
uses:
- linear-least-squares-parameter-estimation
- covariance-propagation-through-correlated-observations
breaks_obstacle:
- missing-variance-expression-for-correlated-observations-with-additive-noise
- suboptimal-truncation-of-noisy-regression-input
depends_on: []
combines_with: []
provenance:
  memory_snapshot_sha: 67416b11467d
  domain_engineer:
    role: eng-00
    exec_on: eng-01
    box: BoxA
    port: '19001'
    tok_s: 62.42
  clarity_editor:
    role: eng-08
    exec_on: eng-08
    box: BoxC
  operator_normalizer:
    role: eng-10
    exec_on: eng-10
    box: BoxC
  intake_triage:
    role: eng-11
    exec_on: eng-11
    box: BoxC
  faithfulness_auditor:
    role: eng-18
    exec_on: eng-12
    box: BoxD
    score: 5
  blind_critic:
    role: eng-16
    exec_on: eng-16
    box: BoxE
    score: 5
---

## 0. One-Sentence Insight & The Trick
- **One-Sentence Insight:** A simple unweighted least-squares fit of the MSD curve yields the best estimate of the diffusion coefficient $D$ only when the number of MSD points used in the fit is chosen optimally, a number dictated by the reduced localization error $x = \sigma^2 / (D \Delta t)$ [s:001][s:010].
- **The Trick:** Derive the full analytical variance of the MSD curve including localization error, then compute the relative error on the fitted slope $b = 4D$ as a function of the number of fitting points $p$, revealing a unique minimum $p_{\min}$ for every value of $x$ [s:038][s:039].
- **Counterfactual:** Without this optimization, fitting too many or too few MSD points can make the fitted $D$ several orders of magnitude larger than the true value, rendering the fit essentially useless [s:041].

## 1. What Was the Problem?
Single-particle tracking experiments routinely extract a diffusion coefficient $D$ by fitting the mean square displacement (MSD) curve, but practitioners use wildly different numbers of MSD points with little justification [s:006]. The core question is: "How well can we measure the diffusion coefficient $D$ of a single trajectory?" and "What is the optimal number of MSD points to obtain the best estimate of $D$?" [s:005]. This question had not been fully addressed in the presence of localization uncertainty, which is ubiquitous in real experiments [s:006]. The variability in experimental results across labs might be largely attributed to these different, non-optimal ways MSD analysis is usually performed [s:006].

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)
Standard least-squares fitting requires two assumptions: normally distributed data points and weighting by the inverse of each point's variance [s:007]. The first assumption holds approximately for most MSD points, but the second is practically impossible to satisfy because no published expression existed for the variance of the MSD curve in the general case including localization error [s:008]. Prior work by Qian et al. computed the MSD standard deviation only in the absence of localization error, which is insufficient when dealing with large errors and small diffusion constants [s:030]. Additionally, the MSD points are correlated with one another, and neglecting covariance terms in the error formulas leads to erroneous results [s:037]. Without the full variance expression, there was no way to determine whether a given number of fitting points was optimal or suboptimal.

## 3. What Solution Worked
The authors derived a complete analytical expression for the MSD curve including localization error offset $4\sigma^2$ and finite camera exposure effects [s:023][s:015]. They then computed the full variance of the MSD curve, including covariance terms between MSD points at different time lags, yielding the relative error on fitted parameters $a = 4\sigma^2$ and $b = 4D$ as explicit functions of the number of fitting points $p$, the trajectory length $N$, and the reduced localization error $x$ [s:038]. This analysis revealed a critical control parameter $x = \sigma^2 / (D\Delta t)$: when $x \ll 1$, the best estimate uses only the first two MSD points; when $x \gg 1$, a larger number of points $p_{\min}$ is needed [s:010][s:011]. Crucially, properly weighted and unweighted fits give similar best estimates provided the correct number of MSD points is used [s:008].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)
1. **Model the MSD curve with offset.** The measured MSD at lag $n\Delta t$ is $\rho_n = 4\tilde{D}n\Delta t + 4\sigma^2$, where the $4\sigma^2$ offset arises from Gaussian localization uncertainty added to both position coordinates [s:023][s:014].
2. **Derive the MSD variance including localization error.** The full expression for $\sigma_n$ (Eq. D.13) accounts for correlations between overlapping displacements and the localization error, generalizing prior results that ignored $\sigma$ [s:030][s:031].
3. **Compute covariances between MSD points.** The covariance $\text{Cov}(\rho_n, \rho_m)$ for $m > n$ is derived analytically (Eq. F.13) and shown to be maximal for large $n$ and $m$, scaling as $N$ for small lags [s:037].
4. **Propagate errors to fitted parameters.** Using the covariance matrix, closed-form expressions for $\sigma_a$ and $\sigma_b$ are obtained for both weighted and unweighted least-squares fits as functions of $p$, $N$, and $x$ [s:038].
5. **Identify $p_{\min}$.** For each $x$, the relative error $\sigma_b / b$ has a unique minimum at $p = p_{\min}$, reflecting a trade-off: too few points amplify localization noise at short lags; too many points include poorly averaged values at long lags [s:039][s:028].
6. **Validate against simulations.** For $N_S = 1000$ trajectories of $N = 1000$ points, the theoretical predictions for $\sigma_{\bar{b}}(p)$ and $p_{\min}$ match simulation results with very good agreement [s:042].

## 5. Concrete Walkthrough / Core Equation
Consider a toy case: a trajectory with $N = 100$ points, frame duration $\Delta t = 1$, true diffusion coefficient $\tilde{D} = 1$, and localization error $\sigma = 0.5$. The reduced localization error is $x = \sigma^2 / (\tilde{D}\Delta t) = 0.25$. The MSD model is $\rho_n = 4\tilde{D}n + 4\sigma^2 = 4n + 1$. We verify that a linear fit of $\rho_n = a + bn$ recovers $a = 4\sigma^2 = 1$ and $b = 4\tilde{D} = 4$ exactly when the data are noise-free, confirming the algebraic identity underlying the method [d:toy_check].

```python
# [d:toy_check]
import numpy as np

# Parameters
D_true = 1.0
sigma = 0.5
dt = 1.0
N = 100

# True MSD values (noise-free)
n = np.arange(1, N)
rho_true = 4.0 * D_true * n * dt + 4.0 * sigma**2

# Linear fit: rho_n = a + b*n
A = np.vstack([np.ones_like(n, dtype=float), n]).T
coeffs, _, _, _ = np.linalg.lstsq(A, rho_true, rcond=None)
a_fit, b_fit = coeffs

# Verify recovered parameters
assert np.isclose(a_fit, 4.0 * sigma**2), f"a_fit={a_fit}, expected={4.0*sigma**2}"
assert np.isclose(b_fit, 4.0 * D_true), f"b_fit={b_fit}, expected={4.0*D_true}"
print(f"a_fit = {a_fit:.6f} (expected {4.0*sigma**2:.6f})")
print(f"b_fit = {b_fit:.6f} (expected {4.0*D_true:.6f})")
```
[d:toy_check]

## 6. Verification & Where It Breaks
The theoretical predictions for the relative error on $b = 4D$ and the optimal $p_{\min}$ were validated against simulations of $N_S = 1000$ trajectories each with $N = 1000$ points, showing very good agreement [s:042]. For $N = 1000$ and large $x$, the relative error on $4\sigma^2$ is practically always smaller than 10% (for $x > 10$), whereas the relative error on $D$ can reach several orders of magnitude if the proper number of fitting points is not used [s:040]. The method breaks down when: (1) the molecule undergoes multiple diffusion regimes during the trajectory, since only an averaged $D$ is extracted [s:004]; (2) the medium is non-isotropic or non-Newtonian, which requires alternative treatments beyond the linear MSD model [s:003]; and (3) the number of fitting points is chosen poorly, which can inflate the fitted $D$ by orders of magnitude [s:041]. The approach also assumes Gaussian localization uncertainty with $\sigma_x = \sigma_y = \sigma$, though extension to asymmetric PSFs is straightforward [s:016].
