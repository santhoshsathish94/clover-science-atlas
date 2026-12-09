---
schema_version: '2.1'
id: ARXIV-1810.07868
kind: solved_problem
title: Power-law size distributions in geoscience revisited
year: 2018
streams:
- earth-climate
solved_by: Human
epistemic_status: replicated
distillation_status: trusted
source_tier: A
license: arXiv-OA
source_sha256: 8e53d931d9166fd0242dbd9f5ce4301c265f6ba7feccda2ea81ff047cca0c824
one_sentence_insight: A maximum-likelihood fitting protocol with Kolmogorov-Smirnov
  testing objectively identifies which geoscience phenomena truly follow power-law
  tails and where those tails begin and end.
the_trick: Instead of eyeballing log-log plots, the method scans every candidate lower
  cut-off (and upper cut-off for truncated cases), fits the exponent by maximum likelihood
  on each candidate range, computes the KS distance, and assigns a p-value via synthetic
  bootstrap—thereby objectively selecting the valid power-law window. The procedure
  extends naturally to double power laws and allows likelihood-ratio comparison against
  truncated log-normal alternatives.
counterfactual: Without this protocol, researchers continue to claim power-law distributions
  based on apparent linearity in log-log space, leading to wrong exponents, missed
  truncations, and unreliable hazard assessments. The ad-hoc cut-off selection cannot
  distinguish genuine power laws from power-law-like distributions such as full-tails
  gamma.
enabling_conditions:
- Maximum-likelihood estimation of the power-law exponent has a closed-form solution
  for untruncated power laws (beta = 1 + 1/ln(g/a)) and a numerically tractable optimization
  for truncated cases.
- The Kolmogorov-Smirnov statistic provides a distribution-free goodness-of-fit measure
  whose null distribution can be calibrated by synthetic bootstrap from the fitted
  model.
- Candidate cut-off values can be exhaustively scanned because the number of distinct
  data points is finite, making the search space tractable.
problem_structure:
  objects: Empirical samples of positive-valued geoscience event sizes (earthquake
    magnitudes, wildfire areas, cyclone energies, rainfall volumes, sinkhole depths,
    fireball energies) spanning several orders of magnitude, each modeled as draws
    from a candidate heavy-tailed distribution.
  unknown: The valid power-law exponent beta, the lower cut-off a (and upper cut-off
    b for truncated cases), and the correct distributional family (untruncated power
    law, truncated power law, double power law, or truncated log-normal).
  constraints: Observables are incomplete at small x (detection threshold) and bounded
    at large x (finite system size), so any pure power law must be truncated or modified
    at both ends; the true underlying density f(x) is unknown and may deviate from
    any single parametric family.
  objective: Maximize the p-value of the KS goodness-of-fit test over all candidate
    cut-off pairs (a, b), thereby identifying the range where the power-law hypothesis
    is least rejected, then compare competing distributional families via likelihood-ratio
    tests.
  regime: Finite-sample regime with n observations spanning multiple orders of magnitude;
    the power-law regime occupies only a sub-range [a, b] of the full data, and the
    method operates in the tail region where asymptotic power-law behavior is hypothesized
    but not guaranteed.
  invariants: The maximum-likelihood exponent estimator is consistent and asymptotically
    normal with standard error sigma_beta = (beta - 1) / sqrt(n); the KS distance
    between empirical and fitted CDFs converges to zero under the true model, and
    the bootstrap p-value is uniformly distributed under the null hypothesis.
failed_attempts:
- approach: Eyeballing log-log plots of probability density or complementary cumulative
    distribution for apparent linear behavior
  operator_class: prior_heuristic
  failure_class: non_identifiability_or_confounding
  why_it_failed: Apparent linearity in log-log space is visually deceptive because
    many non-power-law distributions (e.g., log-normal, stretched exponential) can
    mimic straight-line behavior over limited ranges, leading researchers to claim
    power laws where none exist or to misidentify the valid range.
  span: s:011
- approach: Least-squares regression fitted to straight lines in log-log space
  operator_class: prior_heuristic
  failure_class: ill_conditioning
  why_it_failed: Least-squares regression applied to probability distributions in
    log-log coordinates introduces substantial biases and wrong inferences because
    it weights all data points equally in log-space, ignoring the heteroscedasticity
    inherent in tail estimation and producing systematically distorted exponent values.
  span: s:011
- approach: Original Clauset et al. method minimizing KS distance to select cut-off
    a
  operator_class: prior_heuristic
  failure_class: non_identifiability_or_confounding
  why_it_failed: The method is ad-hoc with no justification for why minimizing the
    KS distance should yield a meaningful cut-off, it cannot be extended to truncated
    power laws (only prescribed for b approaching infinity), and it fails on simulated
    data with genuine power-law tails by rejecting the true model.
  span: s:039
operator_interface:
  requires:
  - A one-dimensional non-negative sample of event sizes or magnitudes spanning potentially
    multiple orders of magnitude
  - A candidate parametric family (untruncated power law, truncated power law, double
    power law, or log-normal) specified or selectable
  - Sufficient sample size n for the MLE standard error σ_β = (β−1)/√n to be meaningful
  produces:
  - A statistically validated exponent β with confidence interval and the valid range
    [a, b] where the power law is not rejected
  - A p-value for each candidate (a, b) pair enabling objective model selection
  - A likelihood-ratio statistic for discriminating power-law vs. log-normal tail
    behavior
  conflicts_with:
  - Data whose true distribution is power-law-like (e.g., full-tails gamma) rather
    than a pure power law, where the fitted lower cut-off a merely marks where deviations
    become negligible rather than a physical threshold
  - Cases where deviations at large x are severe and the tail shape is unknown beyond
    a truncated power law
  - Situations requiring mechanistic explanation of why a distribution follows a power
    law (this operator is purely descriptive)
operator_card:
  operator_class: variational_or_energy_minimization
  abstract_form: 'Scan all candidate parameter boundaries of a parametric family,
    fit the shape parameter by maximum likelihood on each sub-range, compute a distributional
    distance (KS) between empirical and theoretical CDFs, assign a p-value via synthetic
    bootstrap, and select the sub-range that maximizes the p-value—thereby objectively
    identifying the valid regime of a candidate distribution without eyeballing or
    biased regression.

    '
  before_state: 'A one-dimensional non-negative sample whose tail behavior is suspected
    to follow a particular parametric family, but with unknown valid range boundaries
    and no objective criterion for confirming or rejecting the hypothesis.

    '
  obstacle: 'Least-squares regression on log-log plots introduces systematic biases
    in exponent estimation; ad-hoc cutoff selection lacks statistical justification;
    and prior methods cannot handle truncated or double-regime variants, leading to
    false power-law claims and wrong exponents.

    '
  transformation: 'For each candidate pair of cut-offs (a, b): (1) restrict the sample
    to [a, b], (2) estimate the shape parameter β by maximizing the per-datum log-likelihood,
    (3) compute the KS distance between the empirical CDF and the fitted theoretical
    CDF on [a, b], (4) simulate synthetic data from the fitted model and re-apply
    the procedure to obtain a bootstrap p-value, (5) select the (a, b) maximizing
    the p-value, and (6) compare the best power-law fit against a log-normal alternative
    via likelihood-ratio test.

    '
  invariant_exploited: 'The MLE of the power-law exponent depends only on the ratio
    of the geometric mean to the lower cut-off (β = 1 + 1/ln(g/a)), making the estimator
    invariant to the specific sample realization given the same tail shape; the KS
    statistic''s distribution under the null depends only on n and the fitted parameters,
    enabling exact bootstrap calibration regardless of the underlying data-generating
    process beyond the parametric family.

    '
  cost_paid: 'O(n · K · B) computational cost where K is the number of candidate cut-off
    values scanned and B is the number of bootstrap simulations per candidate; the
    method assumes the candidate parametric family is correct (model misspecification
    is undetectable); and the bootstrap p-value is approximate, depending on the number
    of synthetic replications.

    '
  preconditions:
  - The sample must be one-dimensional, non-negative, and represent event sizes or
    magnitudes (not rates or densities)
  - A candidate parametric tail family must be specified or selectable from a finite
    set
  - The sample size must be large enough that the MLE standard error is small relative
    to the exponent range of interest
  failure_modes:
  - When the true distribution is power-law-like but not a pure power law (e.g., full-tails
    gamma), the fitted lower cut-off a marks where deviations become negligible rather
    than a true physical threshold, yielding a misleadingly narrow valid range
  - When deviations at large x are severe and the tail shape is unknown beyond a truncated
    power law, the method cannot detect the true tail form
  - The method is purely descriptive and cannot resolve mechanistic origins of the
    observed distribution
  - Relations between exponents for different dimensional measures (e.g., linear vs.
    volumetric) hold only for simple geometric scaling and break down for random cross-section
    estimation
sources:
- id: ARXIV-1810.07868
  title: Power-law size distributions in geoscience revisited
  url: https://arxiv.org/abs/1810.07868
solves:
- P-power-law-size-distributions-in-geoscience-revisited
uses:
- maximum-likelihood-estimation
- kolmogorov-smirnov-goodness-of-fit
- synthetic-bootstrap-p-value
- likelihood-ratio-model-comparison
breaks_obstacle:
- biased-least-squares-on-log-log-plots
- ad-hoc-cutoff-selection-without-statistical-justification
- inability-to-distinguish-power-law-from-truncated-alternatives
depends_on: []
combines_with:
- PMC-3218848
provenance:
  domain_engineer:
    role: eng-07
    exec_on: eng-07
    box: BoxB
    port: '19007'
    tok_s: 52.98
  clarity_editor:
    role: eng-08
    exec_on: eng-02
    box: BoxA
  operator_normalizer:
    role: eng-10
    exec_on: eng-02
    box: BoxA
  intake_triage:
    role: eng-11
    exec_on: eng-17
    box: BoxE
  faithfulness_auditor:
    role: eng-18
    exec_on: eng-14
    box: BoxD
    score: 5
  blind_critic:
    role: eng-16
    exec_on: eng-13
    box: BoxD
    score: 5
experimental_model: physical_or_computational_experiment
---

## 0. One-Sentence Insight & The Trick
- **One-Sentence Insight:** A rigorous maximum-likelihood fitting protocol with Kolmogorov-Smirnov goodness-of-fit testing can objectively identify which geoscience phenomena truly follow power-law tails, which are better described by truncated power laws or log-normals, and where the power-law regime begins and ends [s:004][s:005].
- **The Trick:** Instead of eyeballing log-log plots or applying least-squares regression (which introduces biases), the method scans all candidate lower cut-offs $a$ (and upper cut-offs $b$ for truncated cases), fits the exponent $\beta$ by maximum likelihood on each candidate range, computes the Kolmogorov-Smirnov distance, and assigns a $p$-value via synthetic bootstrap—thereby objectively selecting the valid power-law window [s:041][s:042].
- **Counterfactual:** Without this protocol, researchers continue to claim power-law distributions based on apparent linearity in log-log space, leading to wrong exponents, missed truncations, and unreliable hazard assessments [s:011][s:004].

## 1. What Was the Problem?
Many geoscience phenomena—earthquakes, wildfires, tropical cyclones, karst sinkholes, rainfall clusters, and impact fireballs—have sizes or energies that appear to follow power-law distributions [s:003]. These distributions matter because they are used to assess long-term hazard from potentially damaging natural phenomena [s:004][s:013]. However, rigorously establishing whether a data set truly follows a power law is tricky: observables span several orders of magnitude, but the valid range is typically truncated because the smallest events are undetectable and the largest are limited by system size [s:003]. The key challenge is finding the lower cut-off $a$ that defines where the power-law regime actually begins, and determining whether the tail is truly a power law or better described by a truncated power law or log-normal [s:029][s:005].

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)
Most prior studies claimed power-law distributions based on apparent linear behavior in log-log plots of the probability density or complementary cumulative distribution [s:011]. Some fitted straight lines by least-squares regression, a procedure that leads to substantial biases and wrong inferences when applied to probability distributions [s:011]. The Clauset *et al.* method, while more rigorous, has three critical drawbacks: (1) it is ad-hoc with no justification for why minimizing the Kolmogorov-Smirnov distance should yield a meaningful cut-off $a$; (2) it cannot be extended to truncated power laws (only prescribed for $b \to \infty$); and (3) it fails on simulated data with genuine power-law tails, rejecting the true model [s:039]. Additionally, the real underlying distribution $f(x)$ is unknown in practice—real systems deviate from pure power laws at both small and large $x$ due to incompleteness effects and finite-size constraints, making these deviations difficult to parameterize [s:028][s:029].

## 3. What Solution Worked
The improved method combines maximum-likelihood estimation with a Kolmogorov-Smirnov goodness-of-fit test in a fully objective procedure [s:040]. For each candidate pair of cut-offs $(a, b)$, one fits a truncated power law by maximizing the per-datum log-likelihood $\mathcal{L}_{tpl}(\beta)$, computes the KS distance between the empirical and theoretical distributions restricted to $[a, b]$, and assigns a $p$-value by simulating synthetic truncated power laws with the fitted $\beta$ and re-applying the procedure [s:041][s:042]. The method also extends to double power laws (two regimes separated by a crossover point $\theta$) and allows comparison with truncated log-normal tails via a likelihood-ratio test [s:035][s:015]. Applying this protocol, the authors found that Californian earthquakes and impact fireballs show untruncated power-law behavior, global earthquakes follow a double power law, rainfall and tropical cyclones show truncated power-law regimes, and karst sinkholes and wildfires are better described by truncated log-normals [s:005].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)
1. **Define candidate distributions.** The untruncated power law has density $f_{pl}(x) = \frac{\beta-1}{a}(a/x)^\beta$ for $x \ge a$; the truncated power law adds an upper cut-off $b$; the double power law joins two regimes at a crossover $\theta$ [s:018][s:031][s:035].
2. **Estimate $\beta$ by maximum likelihood.** For an untruncated power law, $\beta_{pl} = 1 + 1/\ln(g/a)$ where $g$ is the geometric mean of the sample; for a truncated power law, $\beta$ is found by numerical maximization of $\mathcal{L}_{tpl}(\beta)$ [s:025][s:033].
3. **Scan cut-offs.** Pick each candidate value of $a$ (and $b$ for truncated cases), fit $\beta$ on the restricted range, and compute the Kolmogorov-Smirnov distance between the empirical CDF and the fitted theoretical CDF [s:041].
4. **Assign $p$-values via synthetic bootstrap.** Simulate many synthetic data sets from the fitted truncated power law with the same $n$ and range $[a,b]$, re-fit $\beta$ and re-compute the KS distance for each, then define the $p$-value as the probability that the synthetic KS distance exceeds the empirical one [s:041][s:042].
5. **Select the best fit.** Choose the $(a, b)$ pair that maximizes the $p$-value (i.e., the range where the power law is least rejected), then compare power-law vs. log-normal tails using a likelihood-ratio test [s:015][s:041].
6. **Report exponent and range.** The selected $\beta$ and cut-offs define the valid power-law window; for double power laws, report both exponents $\beta_1, \beta_2$ and the crossover $\theta$ [s:005][s:035].

## 5. Concrete Walkthrough / Core Equation
Consider a toy data set of $n=500$ synthetic events drawn from an untruncated power law with true exponent $\beta=2.5$ and lower cut-off $a=1.0$ [d:toy_check]. The maximum-likelihood estimator gives $\hat{\beta} = 1 + 1/\ln(g/a)$, where $g$ is the geometric mean of the sample [s:025]. For a pure power law with $\beta=2.5$, the complementary CDF is $S(x) = (a/x)^{\beta-1} = (1/x)^{1.5}$ [s:019]. We verify that the MLE recovers $\beta$ within one standard error $\sigma_\beta = (\beta-1)/\sqrt{n}$ [s:025].

```python
# [d:toy_check]
import numpy as np

np.random.seed(42)
n = 500
beta_true = 2.5
a_true = 1.0

# Generate power-law samples via inverse CDF: S(x) = (a/x)^(beta-1)
u = np.random.uniform(0, 1, n)
x = a_true * u**(-1.0 / (beta_true - 1.0))

# MLE estimate of beta
g = np.exp(np.mean(np.log(x)))  # geometric mean
a_hat = np.min(x)               # MLE of lower cut-off
beta_hat = 1.0 + 1.0 / np.log(g / a_hat)

# Standard error
sigma_beta = (beta_true - 1.0) / np.sqrt(n)

# Verify MLE is within 2 standard errors of true value
assert abs(beta_hat - beta_true) < 2 * sigma_beta, f"MLE beta={beta_hat:.4f} too far from true {beta_true}"
print(f"True beta={beta_true}, Estimated beta={beta_hat:.4f}, sigma={sigma_beta:.4f}")
```

## 6. Verification & Where It Breaks
The method was validated by applying it to six diverse geoscience data sets and finding that each yields a statistically defensible fit or rejection [s:005]. The $p$-value procedure guards against false positives by testing whether the KS distance is consistent with what one would expect from genuine power-law data [s:042]. However, the method has limitations: it only applies to the analyzed data sets and cannot resolve mechanistic origins of power laws [s:005][s:014]. When the true distribution is a power-law-like distribution (e.g., full-tails gamma) rather than a pure power law, the fitted $a$ merely marks where small-$x$ deviations become negligible rather than a true physical threshold [s:029]. The method also cannot handle cases where deviations at large $x$ are severe and the tail shape is unknown beyond a truncated power law [s:031]. Finally, the relation between exponents for linear vs. volumetric size measures ($z = (\beta_L - 1)/(\beta_V - 1)$) holds only for simple geometric relations $V \propto L^z$ and breaks down when volumes must be estimated from random cross sections [s:036].
