---
schema_version: '2.1'
id: PMC-3068975
kind: solved_problem
title: 'pROC: an open-source package for R and S+ to analyze and compare ROC curves'
year: 2011
streams:
- mathematics
solved_by: Human
epistemic_status: replicated
distillation_status: trusted
source_tier: A
license: cc-by
source_sha256: ac15fb55d5cb9e93416b8c24022c2bf1d3dec8999f80e8139a427ccfbfd89b82
one_sentence_insight: pROC unifies ROC curve construction, partial AUC computation,
  and bootstrap-based statistical comparison into a single coherent R/S+ package with
  a standardized object-oriented interface.
the_trick: 'The key mechanism is stratified paired bootstrap resampling: both ROC
  curves are rebuilt simultaneously from the same resampled dataset, preserving the
  covariance structure between them, so the standard deviation of the AUC difference
  correctly reflects the correlation. This allows strongly correlated curves with
  small AUC gaps to be correctly identified as significantly different when their
  covariance is high.'
counterfactual: Without paired bootstrap resampling, two AUCs differing by only 0.1%
  could be incorrectly labelled as similar even when the difference is statistically
  significant due to high covariance between the curves. Independent resampling would
  inflate the variance estimate and destroy the power to detect real differences.
enabling_conditions:
- Paired sample structure where both classifiers are evaluated on the same subjects
- Ability to resample subjects (not predictions) and rebuild both curves simultaneously
- Sufficient sample size for bootstrap distribution to approximate the sampling distribution
- CRAN distribution infrastructure for accessible open-source R package delivery
problem_structure:
  objects: Empirical ROC curves (sensitivity vs. specificity step functions), binary
    classifier scores, paired subject-level predictions, trapezoidal AUC integrals,
    partial AUC regions defined by specificity or sensitivity bounds.
  unknown: Whether the difference between two (partial) AUCs is statistically significant,
    and confidence intervals for thresholds, sensitivities, and specificities at given
    operating points.
  constraints: Curves are empirical step functions from finite samples; trapezoidal
    rule underestimates true AUC for discrete clinical scores; DeLong's test is restricted
    to full AUC on unsmoothed curves; distribution-fitting smoothing assumes normality
    which may not hold.
  objective: Correctly determine statistical significance of AUC or pAUC differences
    between paired classifiers while maintaining valid Type-I error rates under the
    null hypothesis.
  regime: Finite-sample regime with moderate-to-large paired datasets; bootstrap asymptotics
    apply when N is large enough for the resampled distribution to stabilize; trapezoidal
    approximation degrades with few discrete score levels.
  invariants: Under the null hypothesis of equal AUCs, all unpaired tests produce
    uniform p-values; the paired bootstrap preserves the within-subject correlation
    structure across resamples; the trapezoidal AUC is invariant to monotone transformations
    of the predictor.
failed_attempts:
- approach: ROCR package
  operator_class: prior_heuristic
  failure_class: expressiveness_bottleneck
  why_it_failed: ROCR provided ROC plots and AUC computation but required users to
    supply their own bootstrapped curves for confidence intervals, offering no built-in
    statistical tests for comparing curves.
  span: s:006
- approach: verification package
  operator_class: prior_heuristic
  failure_class: expressiveness_bottleneck
  why_it_failed: The verification package could plot ROC curves and compute AUC but
    offered no test for comparing two ROC curves, leaving users without any statistical
    comparison mechanism.
  span: s:007
- approach: Bioconductor ROC package
  operator_class: prior_heuristic
  failure_class: expressiveness_bottleneck
  why_it_failed: The Bioconductor ROC package could only compute AUC and plot the
    curve with no additional statistical functionality for comparison or confidence
    intervals.
  span: s:007
- approach: Pcvsuite
  operator_class: prior_heuristic
  failure_class: expressiveness_bottleneck
  why_it_failed: Pcvsuite was the most advanced prior tool but was not available on
    CRAN, could only define partial AUC as a portion of specificity (not arbitrary
    ranges), and was originally designed for Stata rather than R.
  span: s:007
operator_interface:
  requires:
  - Binary class labels paired with a continuous or ordinal predictor score
  - Paired-sample structure (same subjects scored by both classifiers) for covariance-aware
    comparison
  - Sufficient sample size per class for stable bootstrap resampling
  produces:
  - Empirical ROC curve as a discrete (specificity, sensitivity) point set
  - Full or partial AUC with confidence intervals
  - Z-statistic and p-value for paired AUC/pAUC difference tests
  - Smoothed ROC curve via binormal, kernel, or distribution-fitting methods
  conflicts_with:
  - Unpaired samples invalidate the stratified paired bootstrap covariance correction
  - DeLong's fast test cannot accept partial-AUC or smoothed-curve inputs
  - Distribution-fitting smoothing on non-normal data produces misleadingly biased
    AUC estimates
operator_card:
  operator_class: problem_reduction_or_unified_interface
  abstract_form: 'Unify fragmented, mutually incompatible sub-tools for empirical
    curve construction, region-restricted

    integration, and hypothesis testing into a single coherent pipeline with a shared
    object interface,

    where paired bootstrap resampling simultaneously rebuilds both curves to capture
    inter-curve covariance.

    '
  before_state: 'A set of discrete, mutually incompatible tools each handling one
    sub-task (plotting, AUC computation,

    confidence intervals, comparison tests) with no shared data representation, no
    built-in statistical

    testing, and no ability to restrict analysis to a sub-region of the curve.

    '
  obstacle: 'No single tool provides valid, standardized statistical tests for comparing
    two empirical curves

    over arbitrary sub-regions; existing tools are fragmented across plotting, AUC,
    and testing with

    incompatible interfaces, and none exploit paired-sample covariance to detect significant
    differences

    between highly correlated curves with small AUC gaps.

    '
  transformation: '(1) Construct empirical curve from binary labels and ordinal predictor
    via trapezoidal integration.

    (2) Restrict integration domain to an arbitrary sub-interval [t0, t1] with linear-interpolated

    partial trapezoids at boundaries, yielding a region-restricted scalar (partial
    AUC).

    (3) For comparison, draw N stratified paired bootstrap replicates, rebuild both
    curves in each

    replicate, compute the distribution of AUC differences D, and form Z = (θ₁ − θ₂)
    / sd(D) as a

    test statistic approximately following a normal distribution under the null.

    '
  invariant_exploited: 'Paired stratified resampling preserves the within-sample covariance
    between two curves evaluated

    on the same subjects, so sd(D) correctly shrinks when curves are highly correlated,
    enabling

    detection of small but statistically significant differences that unpaired methods
    would miss.

    '
  cost_paid: 'N bootstrap replicates (default 2000) each requiring full curve reconstruction,
    yielding O(N · n log n)

    computational cost; trapezoidal rule systematically underestimates true AUC for
    curves with few

    discrete support points; multiple-comparison correction is not automated and must
    be applied externally.

    '
  preconditions:
  - Binary class labels and a continuous or ordinal predictor score for each subject
  - Paired-sample design (same subjects scored by both classifiers) for covariance-aware
    comparison
  - Sufficient sample size per class to support stable bootstrap resampling
  failure_modes:
  - DeLong's fast U-statistics test cannot handle partial-AUC or smoothed-curve inputs
  - Distribution-fitting smoothing on non-normal data produces misleadingly low AUC
    estimates
  - Trapezoidal rule underestimates true AUC when the empirical curve has few discrete
    points
  - Unpaired samples invalidate the stratified paired bootstrap and its covariance
    correction
sources:
- id: PMC-3068975
  title: 'pROC: an open-source package for R and S+ to analyze and compare ROC curves'
  url: https://doi.org/10.1186/1471-2105-12-77
solves:
- P-proc-an-open-source-package-for-r-and-s-to-analyze-and-c
uses:
- stratified-paired-bootstrap-resampling
- trapezoidal-integration-over-discrete-curve
- normal-quantile-linearization
breaks_obstacle:
- fragmented-statistical-toolchain-no-unified-test
- partial-region-performance-blindness
- unpaired-resampling-ignores-covariance
depends_on: []
combines_with:
- PMC-8454663
provenance:
  domain_engineer:
    role: eng-00
    exec_on: eng-12
    box: BoxD
    port: '19012'
    tok_s: 60.33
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
    exec_on: eng-01
    box: BoxA
  faithfulness_auditor:
    role: eng-18
    exec_on: eng-11
    box: BoxC
    score: 5
  blind_critic:
    role: eng-16
    exec_on: eng-16
    box: BoxE
    score: 5
experimental_model: mathematical_proof_or_derivation
---

## 0. One-Sentence Insight & The Trick
- **One-Sentence Insight:** pROC solves the problem of statistically rigorous ROC curve comparison by implementing a unified, object-oriented interface in R/S+ that bundles empirical curve construction, partial AUC computation over arbitrary specificity/sensitivity ranges, bootstrap-based hypothesis testing, and multiple smoothing methods into a single coherent package [s:001][s:010].
- **The Trick:** The key design trick is computing the standard deviation of the difference between two (partial) AUCs via stratified bootstrap resampling—resampling both curves simultaneously from the same paired sample—so that strongly correlated ROC curves with similar AUCs are correctly identified as significantly different when their covariance is high [s:013][s:015].
- **Counterfactual:** Without paired bootstrap resampling, two AUCs that differ by only 0.1% could be incorrectly labelled as similar even when the difference is statistically significant due to high covariance between the curves [s:005].

## 1. What Was the Problem?
Researchers in biomedical and bioinformatics fields routinely use ROC curves to evaluate binary classifiers, but conclusions about which classifier performs better are often reached through inconsistent or insufficient statistical analysis [s:001]. The area under the curve (AUC) is the standard performance metric, yet comparisons between AUCs are frequently performed without proper statistical testing [s:005]. Small differences in AUCs can be significant when ROC curves are strongly correlated, and without testing, two AUCs can be incorrectly labelled as similar [s:005]. Furthermore, evaluating a classifier by total AUC alone is unsuitable when performance assessment only matters in high-specificity or high-sensitivity regions—a common situation in clinical decision-making where a test must be highly specific [s:005][s:023].

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)
Four existing R packages each had critical gaps. ROCR provided ROC plots and AUCs but required users to supply their own bootstrapped curves for confidence intervals, with no built-in statistical tests [s:006]. The verification package could plot ROC curves and compute AUC but offered no test for comparing two ROC curves [s:007]. The Bioconductor ROC package could only compute AUC and plot the curve—nothing more [s:007]. Pcvsuite was the most advanced, supporting covariate adjustment and ROC regression, but it was not available on CRAN, could only define partial AUC as a portion of specificity, and was originally designed for Stata [s:007][s:008]. No existing tool provided valid, standardized statistical tests with good data import and plot functions in a single accessible package [s:006].

## 3. What Solution Worked
pROC delivers a comprehensive, CRAN-distributed package under the GNU GPL that covers the full ROC analysis pipeline [s:003]. It builds empirical ROC curves, computes full or partial AUC over any range of specificity or sensitivity (not just anchored at 100% specificity), and standardizes pAUC using McClish's formula [s:011]. It implements multiple statistical comparison tests: a bootstrap test for AUC/pAUC differences following Hanley and McNeil, DeLong's U-statistics test for AUCs, Venkatraman's permutation test for ROC curve shape, and a Pepe-style bootstrap test at a given specificity or sensitivity level [s:013][s:015][s:016][s:017]. It also provides confidence intervals via DeLong's method for AUCs and bootstrap for pAUCs, plus three smoothing methods: binormal, kernel density, and distribution fitting [s:018][s:019][s:020].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)
1. **Build empirical ROC curve:** The `roc()` function constructs the curve in sensitivity-specificity space from a binary response and a continuous or ordinal predictor [s:004][s:011].
2. **Compute AUC or pAUC:** AUCs are computed with trapezoids; pAUC extends this by ignoring trapezoids outside the partial range and adding partial trapezoids with linear interpolation when necessary, allowing any section pAUC(t0, t1) to be analyzed [s:011].
3. **Bootstrap comparison test:** For paired curves, N (default 2000) bootstrap replicates are drawn with replacement, stratified by class label; both curves are rebuilt in each replicate, and the standard deviation of the AUC differences yields a Z-statistic approximately following a normal distribution [s:013][s:014].
4. **DeLong's fast test:** For AUC-only comparisons without bootstrapping, DeLong's U-statistics method runs significantly faster but cannot handle pAUC or smoothed curves [s:015].
5. **Shape comparison:** Venkatraman's test evaluates the integrated absolute difference between two ROC curves using rank-based permutations [s:016].
6. **Smoothing:** Binormal smoothing fits a linear regression between normal quantile values of sensitivities and specificities, providing a smoothed curve even when the empirical curve has few points [s:019][s:030].
7. **Confidence intervals:** CIs for thresholds, sensitivities, and specificities are computed via stratified bootstrap resampling, with patients resampled and the modified curve rebuilt before computing statistics [s:018].

## 5. Concrete Walkthrough / Core Equation
Consider the bootstrap test for comparing two paired AUCs. The core statistic is Z = (θ₁ − θ₂) / sd(D), where D = θ₁,ᵣ − θ₂,ᵣ across bootstrap replicates [s:013]. We construct a tiny deterministic example: suppose we have two AUC estimates θ₁ = 0.85 and θ₂ = 0.80, and from a fixed set of bootstrap differences we compute sd(D) = 0.02. Then Z = (0.85 − 0.80) / 0.02 = 2.5, which exceeds the two-tailed critical value of 1.96, so the difference is significant [d:toy_check]. We verify the Z-statistic formula and the trapezoidal AUC computation on a minimal ROC curve with three points.

```python
# [d:toy_check]
import numpy as np

# Minimal ROC curve: three (specificity, sensitivity) points
# sorted by decreasing specificity (standard ROC ordering)
sp = np.array([1.0, 0.6, 0.0])
sens = np.array([0.0, 0.7, 1.0])

# Trapezoidal AUC: sum of (sp[i] - sp[i+1]) * (sens[i] + sens[i+1]) / 2
auc = np.sum((sp[:-1] - sp[1:]) * (sens[:-1] + sens[1:]) / 2)
# Manual: (1.0-0.6)*(0.0+0.7)/2 + (0.6-0.0)*(0.7+1.0)/2
#       = 0.4*0.35 + 0.6*0.85 = 0.14 + 0.51 = 0.65
assert np.isclose(auc, 0.65), f"Trapezoidal AUC should be 0.65, got {auc}"

# Bootstrap Z-statistic verification (deterministic sd)
theta1, theta2 = 0.85, 0.80
sd_D = 0.02
Z = (theta1 - theta2) / sd_D
assert np.isclose(Z, 2.5), f"Z should be 2.5, got {Z}"
assert abs(Z) > 1.96, "Z=2.5 exceeds two-tailed 1.96 threshold"
```

## 6. Verification & Where It Breaks
The paper validates its comparison tests through simulation: all unpaired tests produce uniform p-values under the null hypothesis, and there is very good correlation between DeLong's and bootstrap tests [s:021]. In the aSAH case study, the bootstrap test correctly identified that the pAUC difference between WFNS (3.1%) and S100β (3.0%) in the high-specificity region was not significant (p = 0.8), while Venkatraman's test over the total ROC curve detected a shape difference (p = 0.004) [s:028]. The method breaks down in specific scenarios: DeLong's test cannot handle pAUC or smoothed ROC curves [s:015]. Distribution-fitting smoothing can produce misleadingly low AUC estimates when the underlying data is non-normal, as shown with WFNS where normal fitting gave a significantly lower AUC (Δ = −5.1, p = 0.0006) [s:030]. The trapezoidal rule consistently underestimates true AUC for ROC curves with few discrete points, such as clinical scores [s:030]. Multiple testing is not automatically accounted for—users must apply corrections themselves when running several comparisons [s:029].
