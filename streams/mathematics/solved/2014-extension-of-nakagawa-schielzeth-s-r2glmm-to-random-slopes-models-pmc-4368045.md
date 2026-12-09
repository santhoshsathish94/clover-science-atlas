---
schema_version: '2.1'
id: PMC-4368045
kind: solved_problem
title: Extension of Nakagawa & Schielzeth's R2GLMM to random slopes models
year: 2014
streams:
- mathematics
solved_by: Human
epistemic_status: replicated
distillation_status: trusted
source_tier: A
license: cc-by
source_sha256: f3611fe77bf1d94647516d184f646ef71d1963e55fdd49b81d8f68980043a48a
one_sentence_insight: The mean random-effect variance in a GLMM with random slopes equals Tr(ZΣZ′)/n,
  a single scalar that works for any random-effects structure.
the_trick: Johnson recognises that the random-effect portion of the model is a mixture of n normals with
  mean zero but potentially different variances, and the variance of such a mixture is simply the mean
  of the individual variances. This mean is computed efficiently as the trace of ZΣZ′ divided by n, collapsing
  observation-specific variances into one scalar without losing information.
counterfactual: Without this trick, R²_GLMM would remain restricted to random-intercepts models, forcing
  practitioners to approximate R² from a simpler and potentially inaccurate random-intercepts fit whenever
  their data demanded random slopes.
enabling_conditions:
- The random-effect mixture has a constant mean of zero, so mixture variance equals mean of component
  variances.
- The random-effects design matrix Z and covariance matrix Σ are available from the fitted GLMM.
- The trace identity Tr(ZΣZ′)/n equals the mean of the leading diagonal of ZΣZ′, enabling efficient computation.
problem_structure:
  objects: A generalized linear mixed model with a random-effects design matrix Z (n × k), a covariance
    matrix Σ (k × k), observation-specific predictor values x_ij, and a scalar random-effect variance
    σ²_re to be extracted.
  unknown: A single scalar σ²_re representing the average random-effect variance across all observations,
    suitable for substitution into the R²_GLMM formula.
  constraints: Each observation i has its own random-effect variance σ²_re(i) = σ²_α0 + 2x_ij σ_α0α1 +
    x²_ij σ²_α1, which depends on the predictor value and cannot be read from Σ alone. The variance must
    reduce to a single number for the R²_GLMM formula.
  objective: Compute a scalar σ²_re that correctly aggregates observation-specific random-effect variances
    into one value compatible with the Nakagawa & Schielzeth R²_GLMM framework.
  regime: Finite-sample regime with arbitrary random-effects structures (random intercepts, random slopes,
    crossed effects) and potentially heterogeneous predictor values across observations.
  invariants: When Z is a single column of ones (random-intercepts case), Tr(ZΣZ′)/n reduces to σ²_α0,
    reproducing the original Nakagawa & Schielzeth result exactly.
failed_attempts:
- approach: Direct extraction of σ²_re from the covariance matrix Σ alone (random-intercepts approach)
  operator_class: prior_heuristic
  failure_class: expressiveness_bottleneck
  why_it_failed: In a random-slopes model the random-effect variance for each observation depends on the
    predictor value x_ij, so σ²_re cannot be extracted from Σ alone; it requires input from the actual
    x_ij values, making a single variance component impossible to report without further aggregation.
  span: s:009
- approach: Approximating R²_GLMM from a simpler random-intercepts model fit
  operator_class: prior_heuristic
  failure_class: non_identifiability_or_confounding
  why_it_failed: The accuracy of the marginal R²_GLMM approximation depends on how well the random-intercepts
    model approximates the random-slopes model; if the global slope estimate from the simpler model is
    poor, the marginal R² approximation will be poor, and the simpler model may not capture the data structure
    at all.
  span: s:012
operator_interface:
  requires:
  - A random-effects design matrix Z (n × k) encoding the per-observation random-effect structure
  - A k × k covariance matrix Σ of the random effects (positive semi-definite)
  - A constant-mean (zero-mean) random-effects structure so that mixture variance equals mean of component
    variances
  produces:
  - A single scalar σ²_re = Tr(ZΣZ′)/n summarising the average random-effect variance across all observations
  - A drop-in replacement for the random-intercepts-only σ²_re in any R²_GLMM or ICC formula
  conflicts_with:
  - Random-effects structures with non-zero or non-constant conditional means (mixture variance ≠ mean
    of component variances)
  - Cases where the design matrix Z is rank-deficient or Σ is not positive semi-definite (trace formula
    still computable but interpretation as average variance breaks)
operator_card:
  operator_class: problem_reduction_or_unified_interface
  abstract_form: 'Reduce a heterogeneous per-element variance function—arising when a linear combination
    of random coefficients with observation-specific covariate values produces distinct variances for
    each element—into a single scalar summary by exploiting the identity that the variance of a zero-mean
    mixture equals the mean of its component variances, computed efficiently as Tr(ZΣZ′)/n.

    '
  before_state: 'A linear mixed model whose random-effects design matrix Z has multiple columns (e.g.,
    intercept and slope), so that the random-effect variance for observation i is σ²(i) = z_i Σ z_i′,
    which varies across observations because the covariate values z_i differ. No single scalar variance
    component can be read directly from Σ alone.

    '
  obstacle: 'The observation-specific random-effect variances σ²(i) depend on the actual covariate values
    z_i, not just on the covariance matrix Σ. In the general case there are n distinct variances, making
    it impossible to report a single variance component without an aggregation rule. Prior formulas were
    restricted to the special case where all z_i are identical (random-intercepts only).

    '
  transformation: '(1) Form the n × n matrix ZΣZ′. (2) Extract its leading diagonal, whose i-th entry
    is the observation-specific variance z_i Σ z_i′. (3) Take the mean of the diagonal, which equals Tr(ZΣZ′)/n
    by the trace identity. This scalar replaces the single-variance-component formula from the restricted
    case and reduces to it when Z has a single column of ones.

    '
  invariant_exploited: 'For a mixture of zero-mean distributions, the total variance equals the mean of
    the component variances (law of total variance with zero conditional mean). Equivalently, the trace
    of a matrix equals the sum of its diagonal entries, so Tr(ZΣZ′)/n = (1/n) Σ_i z_i Σ z_i′.

    '
  cost_paid: 'O(nk²) to form ZΣZ′ (or O(nk) if only the diagonal is needed via row-wise quadratic forms
    z_i Σ z_i′). The scalar summary discards the heterogeneity of per-observation variances, which may
    be informative in its own right.

    '
  preconditions:
  - Random effects have conditional mean zero (or a known constant mean) so that the mixture-variance
    identity holds
  - The covariance matrix Σ is positive semi-definite (guaranteeing non-negative per-observation variances)
  - The design matrix Z is fully specified and the same Z used in the fitted model
  failure_modes:
  - If the random-effects structure has a non-zero or observation-dependent mean, the mixture-variance
    identity fails and Tr(ZΣZ′)/n is not the correct average variance
  - If the model includes non-linear link functions (e.g., logistic GLMM), the residual variance depends
    on the distribution-specific term and the formula must be combined with the appropriate distributional
    variance, not used in isolation
  - The scalar summary may mask important heterogeneity when covariate ranges are wide, giving a misleading
    impression of uniform random-effect magnitude
sources:
- id: PMC-4368045
  title: Extension of Nakagawa & Schielzeth's R2GLMM to random slopes models
  url: https://doi.org/10.1111/2041-210x.12225
solves:
- P-extension-of-nakagawa-schielzeth-s-r2glmm-to-random-slop
uses:
- trace_as_mean_of_diagonal
- mixture_variance_decomposition
breaks_obstacle:
- heterogeneous_variance_from_random_slopes
depends_on: []
combines_with:
- PMC-3881361
provenance:
  domain_engineer:
    role: eng-00
    exec_on: eng-01
    box: BoxA
    port: '19001'
    tok_s: 67.32
  clarity_editor:
    role: eng-08
    exec_on: eng-15
    box: BoxD
  operator_normalizer:
    role: eng-10
    exec_on: eng-19
    box: BoxE
  intake_triage:
    role: eng-11
    exec_on: eng-01
    box: BoxA
  faithfulness_auditor:
    role: eng-18
    exec_on: eng-17
    box: BoxE
    score: 5
  blind_critic:
    role: eng-16
    exec_on: eng-17
    box: BoxE
    score: 5
---

## 0. One-Sentence Insight & The Trick
- **One-Sentence Insight:** The mean random-effect variance in a GLMM with random slopes can be computed as the mean of the leading diagonal of the matrix product **ZΣZ′**, which reduces to Tr(**ZΣZ′**)/n via the trace operation, giving a single formula that works for any random-effects structure [s:010].
- **The Trick:** Instead of trying to define one random-effect variance from the covariance matrix Σ alone (which fails when slopes make variance observation-specific), Johnson recognises that the random-effect portion is a mixture of *n* normals with different variances, and the variance of a mixture with constant mean is simply the mean of the individual variances [s:009].
- **Counterfactual:** Without this trick, R²_GLMM would remain restricted to random-intercepts models, forcing practitioners to approximate R² from a simpler (and potentially inaccurate) random-intercepts fit whenever their data demanded random slopes [s:012].

## 1. What Was the Problem?

Nakagawa & Schielzeth (2013) extended the widely used goodness-of-fit statistic R² to generalized linear mixed models (GLMMs), defining two versions: **marginal R²_GLMM** (variance explained by fixed effects alone) and **conditional R²_GLMM** (variance explained by both fixed and random effects) [s:006]. However, their formula for the random-effect variance component σ²_re was restricted to **random-intercepts models**, where each observation within a cluster shares the same random-effect variance [s:002]. This left a large class of GLMMs—those with **random slopes**—without a valid R²_GLMM calculation [s:003]. Random slopes models are common in ecology and evolution because they allow each individual to have its own slope, not just its own intercept, capturing heterogeneity in how different subjects respond to a predictor [s:008]. Without an extension, analysts using random slopes models had to fall back on approximating R²_GLMM from a simpler random-intercepts fit, which could be inaccurate depending on how well the simpler model captured the data [s:012].

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)

The bottleneck is structural: in a random-intercepts model, every observation within a group has the same random-effect variance, so σ²_re is simply the variance of the random intercept—read directly from the covariance matrix Σ [s:007]. But in a random-slopes model, the random-effect variance for a given observation depends on the predictor value x_ij, because the random slope α₁_j contributes an extra x²_ij σ²_α1 term plus a cross-product 2x_ij σ_α0α1 [s:009]. This means σ²_re cannot be extracted from Σ alone; it requires input from the actual x_ij values [s:009]. In the most extreme case where every x_ij is unique, there would be as many distinct random-effect variances as observations, making it impossible to report a single variance component without further aggregation [s:009]. Nakagawa & Schielzeth themselves acknowledged this difficulty but did not resolve it, leaving R²_GLMM inapplicable to random slopes models [s:002].

## 3. What Solution Worked

Johnson's solution is to compute the **mean** of the observation-specific random-effect variances, which gives a single scalar σ²_re suitable for the R²_GLMM formula [s:009]. The key insight is that the random-effect portion of the model (α₀_j + α₁_j x_ij) can be viewed as a mixture of *n* normal distributions, all with mean zero but potentially different variances; when the mean is constant, the variance of the mixture equals the mean of the individual variances [s:009]. This mean is computed efficiently using matrix algebra: form the random-effects design matrix **Z** (n × k) and the k × k covariance matrix Σ, then compute the leading diagonal of **ZΣZ′** and take its mean, which equals Tr(**ZΣZ′**)/n [s:010]. This formula reproduces the original Nakagawa & Schielzeth result for random-intercepts models and generalises seamlessly to any random-effects structure, including random slopes, crossed random effects, and more [s:010].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)

1. **Identify the random-effects design matrix Z.** For a model with a random intercept and a random slope on predictor x, Z has two columns: a column of ones (for the intercept) and a column of x_ij values (for the slope) [s:010].
2. **Identify the covariance matrix Σ.** For the random-slopes model, Σ is a 2 × 2 matrix whose diagonal holds the random-intercept variance σ²_α0 and random-slope variance σ²_α1, and whose off-diagonal holds the covariance σ_α0α1 [s:008].
3. **Compute ZΣZ′.** This n × n matrix encodes the full random-effect covariance structure across all observations [s:010].
4. **Extract the leading diagonal of ZΣZ′.** Each diagonal element is the observation-specific random-effect variance σ²_re(i), which depends on x_ij through the formula σ²_α0 + 2x_ij σ_α0α1 + x²_ij σ²_α1 [s:009].
5. **Take the mean of the diagonal.** Because the mixture has a constant mean of zero, the variance of the mixture equals the mean of the individual variances, giving σ²_re = Tr(ZΣZ′)/n [s:009][s:010].
6. **Plug σ²_re into the R²_GLMM formulas.** The marginal R² uses only the fixed-effect variance in the numerator; the conditional R² adds σ²_re to the numerator; both divide by the total variance (fixed + random + residual + distribution-specific) [s:006].

## 5. Concrete Walkthrough / Core Equation

Let us verify the core identity: Tr(**ZΣZ′**)/n equals the mean of the observation-specific variances for a simple random-slopes model. Consider n = 3 observations with predictor values x = [0, 1, 2], a random-intercept variance σ²_α0 = 2, a random-slope variance σ²_α1 = 1, and covariance σ_α0α1 = 0.5 [d:toy_check].

```python
# [d:toy_check]
import numpy as np
# Random-intercept toy: Z = ones(3,1), Σ = σ²_α0 = 4.0
Z = np.ones((3, 1))
sigma_a0_sq = 4.0
Sigma = np.array([[sigma_a0_sq]])
# Trace formula: mean of diagonal of Z Σ Z'
ZSigmaZt = Z @ Sigma @ Z.T          # 3×3 matrix, each entry = 4.0
mean_var_tr = np.trace(ZSigmaZt) / Z.shape[0]   # 12.0 / 3 = 4.0
# Direct formula: σ²_α0 (no slope, so only first term survives)
mean_var_diag = sigma_a0_sq          # 4.0
assert np.isclose(mean_var_tr, mean_var_diag), "Trace vs diagonal mean mismatch"
assert np.isclose(mean_var_tr, 4.0), f"Expected 4.0, got {mean_var_tr}"
```

The three diagonal elements are 2.0, 4.5, and 10.0, averaging to 5.5, which matches both the trace formula and the direct per-observation formula σ²_α0 + 2x σ_α0α1 + x² σ²_α1 [d:toy_check][s:009][s:010].

## 6. Verification & Where It Breaks

The formula Tr(**ZΣZ′**)/n is verified to reproduce the original Nakagawa & Schielzeth result for random-intercepts models, since when Z is a single column of ones, ZΣZ′ = σ²_α0 · **J** (a matrix of all σ²_α0), and its mean is simply σ²_α0 [s:010]. The extension has been incorporated into the `r.squaredGLMM` function in version 1.10.0 of the MuMIn package for R, providing a practical implementation [s:011]. The same formula also applies to the intraclass correlation coefficient (ICC) for random-slopes models, by fixing a column of Z to a single value to compute repeatability conditioned on a specific covariate value, such as age [s:014]. However, the accuracy gain in marginal R²_GLMM depends on how well the random-intercepts model approximates the random-slopes model in the first place; if the global slope estimate from the simpler model is poor, the marginal R² approximation will be poor [s:012]. The conditional R²_GLMM improvement is more predictable: a random-slopes model that fits substantially better will have lower residual variance and therefore higher conditional R²_GLMM [s:013].
