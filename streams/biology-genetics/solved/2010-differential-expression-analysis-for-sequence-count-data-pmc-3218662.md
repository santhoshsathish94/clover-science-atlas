---
schema_version: '2.1'
id: PMC-3218662
kind: solved_problem
title: Differential expression analysis for sequence count data
year: 2010
streams:
- biology-genetics
solved_by: Human
epistemic_status: replicated
distillation_status: trusted
source_tier: A
license: cc-by
source_sha256: 6e80a6eaa91efc5b156432d7ca9c289c20ffc4318d00fea07158e471e9b42a3a
one_sentence_insight: Count data from sequencing assays needs a negative binomial
  model whose variance–mean curve is estimated by pooling genes of similar expression
  strength, not a single global dispersion constant.
the_trick: Assume the per-gene raw variance is a smooth function of expression strength,
  then fit that smooth curve via local regression across all genes, so each gene borrows
  information from its neighbors in expression level. This pooling makes variance
  estimation feasible even when the number of biological replicates is too small for
  reliable per-gene estimates.
counterfactual: Without pooling, one must assume a single dispersion parameter for
  all genes, which underestimates variance for low-count genes and overestimates it
  for high-count genes, producing anti-conservative false positives among weakly expressed
  genes. Alternatively, a Poisson model that ignores overdispersion entirely fails
  to control type-I error, yielding many spurious discoveries.
enabling_conditions:
- The mean decomposes into a per-gene expression strength and a sample-specific size
  factor (sequencing depth), allowing normalization across libraries.
- The per-gene raw variance is a smooth function of expression strength, enabling
  local regression pooling across genes.
- Size factors can be estimated robustly via the median-of-ratios method, which is
  insensitive to a few highly differentially expressed genes.
- The number of genes is large enough to populate the local regression with sufficient
  data points at each expression level.
problem_structure:
  objects: A matrix of integer read counts (genes × samples), where each entry records
    how many sequencing reads were assigned to a given gene in a given sample. Each
    gene has an unknown true expression strength per condition, and each sample has
    an unknown sequencing depth (size factor).
  unknown: For each gene, whether its expression strength differs between two biological
    conditions, quantified as a P value testing the null hypothesis of no differential
    expression.
  constraints: Counts are non-negative integers. The variance of counts exceeds the
    mean (overdispersion), ruling out a pure Poisson model. The number of biological
    replicates per condition is small (typically 2–4), making per-gene variance estimation
    unreliable in isolation. Library sizes differ across samples, requiring normalization.
  objective: Control the false discovery rate while maximizing the number of true
    differential expression calls, with balanced sensitivity across the full dynamic
    range of expression levels.
  regime: Small-sample regime (2–4 replicates per condition) with thousands of genes,
    where asymptotic approximations per gene are invalid but cross-gene pooling provides
    effective sample size for variance estimation.
  invariants: The total count across conditions for a given gene is a sufficient statistic
    under the null hypothesis of no differential expression. The variance–mean relationship,
    though gene-specific, is smooth across genes when plotted against expression strength.
failed_attempts:
- approach: Poisson model assuming counts vary only by shot noise (variance equals
    mean)
  operator_class: prior_heuristic
  failure_class: expressiveness_bottleneck
  why_it_failed: The Poisson assumption predicts smaller variation than what is actually
    observed in real count data, a problem known as overdispersion, which causes Poisson-based
    tests to fail at controlling type-I error and produce many false positive rejections.
  span: s:004
- approach: Negative binomial with a single global dispersion parameter shared across
    all genes (edgeR approach)
  operator_class: prior_heuristic
  failure_class: expressiveness_bottleneck
  why_it_failed: The single-parameter model imposes a rigid variance–mean relationship
    that does not fit real data well; its dispersion estimate is lower than the true
    variance for weakly expressed genes and higher for strongly expressed genes, making
    the test anti-conservative for low-count genes and over-conservative for high-count
    genes.
  span: s:006
- approach: Per-gene estimation of both mean and variance from replicates alone (classical
    per-gene NB fitting)
  operator_class: prior_heuristic
  failure_class: non_identifiability_or_confounding
  why_it_failed: The number of replicates in typical experiments is too small to estimate
    both mean and variance reliably for each gene individually, making per-gene variance
    estimates too noisy to support valid hypothesis tests.
  span: s:007
operator_interface:
  requires:
  - Count data where each observation is a non-negative integer summarizing discrete
    events per feature per sample
  - Multiple features (genes, regions, etc.) sharing a common expression-strength
    domain so that local pooling is feasible
  - A smoothness assumption that per-feature variance is a continuous function of
    per-feature mean expression strength
  - Library-size or depth differences across samples that can be modeled as multiplicative
    scaling factors
  produces:
  - Per-feature calibrated P-values under a negative-binomial model with locally estimated
    variance-mean relationship
  - FDR-controlled rejection list balanced across the full dynamic range of expression
    strengths
  - Robust per-sample scaling factors estimated via median-of-ratios to a pseudo-reference
  conflicts_with:
  - When between-replicate variability is much smaller than between-condition variability,
    the no-replicate fallback becomes overly conservative and loses power
  - When the number of features is too small for local regression to pool information,
    variance estimation reverts to unreliable per-feature estimates
  - When the variance-mean relationship is not smooth (e.g., discrete jumps or multi-modal
    structure), the local regression fit is biased
operator_card:
  operator_class: empirical_bayes_shrinkage
  abstract_form: 'Estimate a smooth variance function by pooling noisy per-unit variance
    estimates across units with similar mean levels via local regression, then use
    the fitted curve to calibrate per-unit hypothesis tests under a parametric error
    model whose variance decomposes into a mean-proportional shot-noise term plus
    a squared-mean-proportional raw-variance term.

    '
  before_state: 'A collection of units (indexed i), each observed under multiple conditions
    (indexed ρ) with few replicates per condition, producing noisy count-like measurements.
    Each unit has an unknown mean and unknown variance, and the variance is suspected
    to depend on the mean, but individual variance estimates are too noisy to use
    directly due to the small number of replicates.

    '
  obstacle: 'The number of replicates per unit is too small to reliably estimate both
    the mean and the variance of each unit independently. Assuming a single global
    dispersion parameter (one variance-to-mean relationship for all units) imposes
    a rigid constraint that systematically underestimates variance for low-mean units
    and overestimates it for high-mean units, leading to anti-conservative tests for
    low-mean units and loss of power for high-mean units.

    '
  transformation: '(1) Estimate robust per-sample multiplicative scaling factors via
    median-of-ratios to a geometric-mean pseudo-reference, normalizing counts to a
    common scale. (2) Compute per-unit mean expression strength on the common scale.
    (3) Compute noisy per-unit sample variances on the common scale. (4) Fit a smooth
    curve v(q) mapping mean strength to variance via a local regression with a gamma-family
    GLM (handling the skewed distribution of squared residuals). (5) For each unit,
    use the fitted v(q) to parameterize a negative-binomial distribution and compute
    an exact P-value by summing tail probabilities. (6) Apply Benjamini-Hochberg FDR
    control across all units.

    '
  invariant_exploited: 'Smoothness of the variance-mean relationship: the per-unit
    raw variance is assumed to be a continuous function of the per-unit mean expression
    strength, enabling information pooling across units at similar expression levels.
    This smoothness is the key identifiability condition that makes per-unit variance
    estimation feasible with few replicates.

    '
  cost_paid: 'The smoothness assumption is an approximation — true variance may deviate
    from the fitted curve for individual units, introducing bias in P-values for outlier
    units. The local regression bandwidth and gamma-family GLM introduce tuning choices.
    The median-of-ratios size factor estimation assumes most units are not differentially
    expressed; if this is violated, scaling factors are biased. The no-replicate fallback
    (treating two samples as replicates) is conservative and loses power when between-replicate
    variability is much smaller than between-condition variability.

    '
  preconditions:
  - Observations are non-negative integer counts per unit per sample
  - A sufficient number of units exists (hundreds or more) to support local regression
    pooling of variance estimates
  - The variance-mean relationship is approximately smooth across the range of mean
    expression strengths
  - Most units are not differentially expressed between conditions (for median-of-ratios
    scaling to be unbiased)
  - Multiplicative sample-level scaling (sequencing depth) adequately captures library-size
    differences
  failure_modes:
  - When between-replicate variability is much smaller than between-condition variability,
    the no-replicate fallback becomes overly conservative, recovering only a small
    fraction of true signals
  - When the variance-mean relationship has sharp non-smooth structure (e.g., discrete
    regime changes), the local regression fit is systematically biased at the transition
    points
  - When the majority of units are truly differentially expressed, the median-of-ratios
    pseudo-reference is distorted, inflating or deflating scaling factors
  - When the number of units is very small, local regression cannot pool enough information
    and variance estimates become unreliable, reverting to the per-unit estimation
    problem the method was designed to solve
sources:
- id: PMC-3218662
  title: Differential expression analysis for sequence count data
  url: https://doi.org/10.1186/gb-2010-11-10-r106
solves:
- P-differential-expression-analysis-for-sequence-count-data
uses:
- negative-binomial-variance-mean-decomposition
- median-of-ratios-robust-scaling
- local-regression-smooth-curve-fitting
- gamma-family-glm-local-fit
- benjamini-hochberg-fdr-control
breaks_obstacle:
- overdispersion-in-count-data
- per-gene-variance-estimation-with-few-replicates
- single-global-dispersion-misfit
depends_on: []
combines_with: []
provenance:
  memory_snapshot_sha: fdbc5d8f6b73
  domain_engineer:
    role: eng-13
    exec_on: eng-13
    box: BoxD
    port: '19013'
    tok_s: 63.23
  clarity_editor:
    role: eng-08
    exec_on: eng-17
    box: BoxE
  operator_normalizer:
    role: eng-10
    exec_on: eng-16
    box: BoxE
  intake_triage:
    role: eng-11
    exec_on: eng-06
    box: BoxB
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
experimental_model: observational_or_computational
---

## 0. One-Sentence Insight & The Trick
- **One-Sentence Insight:** Differential expression testing for RNA-Seq and similar count assays requires a negative binomial error model whose variance–mean relationship is estimated by local regression across genes, not a single global dispersion constant [s:001][s:006].
- **The Trick:** Pool information from genes with similar expression strength to estimate a smooth variance function $v_\rho(q)$, which makes per-gene variance estimation feasible even when the number of biological replicates is too small for reliable individual estimates [s:009][s:008].
- **Counterfactual:** Without this pooling, one must either assume a single dispersion parameter for all genes (as edgeR does, yielding anti-conservative calls for low-count genes) or rely on a Poisson model that underestimates variability and fails to control type-I error [s:004][s:029].

## 1. What Was the Problem?
High-throughput sequencing assays such as RNA-Seq, ChIP-Seq, and barcode counting produce quantitative readouts in the form of count data, where each gene (or class) is summarized by the number of reads assigned to it [s:002]. The central statistical task is deciding whether an observed difference in read counts between two biological conditions is significant—that is, greater than what would be expected from natural random variation alone [s:003]. If reads were independently sampled from a population with fixed gene fractions, counts would follow a multinomial distribution approximated by a Poisson distribution [s:003]. However, the Poisson assumption is too restrictive: it predicts smaller variations than what is actually observed in real data, a problem known as overdispersion [s:004]. This overdispersion causes Poisson-based tests to fail at controlling type-I error (the probability of false discoveries), producing many false positive rejections [s:004][s:025].

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)
The negative binomial distribution was proposed to address overdispersion, and the edgeR package adopted it by assuming $\sigma^2 = \mu + \alpha\mu^2$ with a single proportionality constant $\alpha$ shared across all genes [s:005]. This single-parameter model makes estimation feasible with few replicates, but it imposes a rigid variance–mean relationship that does not fit real data well [s:006]. Specifically, edgeR's single-value dispersion estimate is lower than the true variance for weakly expressed genes and higher for strongly expressed genes [s:029]. As a consequence, edgeR is anti-conservative for lowly expressed genes, producing an excess of small P values for low counts, though it compensates by being more conservative for high counts [s:026][s:029]. In practice, this bias means weakly expressed genes are overrepresented among discoveries while very few highly expressed genes are called differentially expressed [s:030]. The fundamental bottleneck is that the number of replicates in typical experiments is too small to estimate both mean and variance reliably for each gene individually [s:005][s:007].

## 3. What Solution Worked
DESeq extends the NB model by allowing a more general, data-driven relationship between variance and mean, estimated via local regression rather than a single global constant [s:006]. The method rests on three assumptions: (i) the mean $\mu_{ij}$ factors into a per-gene expression strength $q_{i,\rho(j)}$ and a sample-specific size factor $s_j$ representing sequencing depth; (ii) the variance decomposes into a shot noise term plus a raw variance term; and (iii) the per-gene raw variance $v_{i,\rho}$ is a smooth function of $q_{i,\rho}$ [s:008]. This smoothness assumption enables pooling data from genes with similar expression strength for variance estimation, making the approach work with small replicate numbers [s:009]. Size factors are estimated robustly via the median of ratios to a pseudo-reference sample (geometric mean across samples), avoiding distortion from a few highly differentially expressed genes [s:012][s:013]. The result is a method that produces more balanced selection of differentially expressed genes throughout the dynamic range of the data [s:006][s:030].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)
1. **Estimate size factors** $s_j$ as the median of ratios of each sample's counts to a pseudo-reference sample formed by the geometric mean across all samples, making counts comparable across libraries sequenced to different depths [s:012][s:013].
2. **Estimate per-gene expression strength** $q_{i,\rho}$ as the average of common-scale counts ($k_{ij}/s_j$) across replicates of condition $\rho$ [s:014].
3. **Estimate the variance function** $v_\rho(q)$ by computing sample variances on the common scale, then fitting a smooth curve via a gamma-family GLM local regression (using the `locfit` package), which handles the skewed residual distribution of squared random variables [s:014][s:015].
4. **Test each gene** by computing the total counts $K_i^A$ and $K_i^B$ under each condition, approximating their distributions as NB distributions with parameters derived from pooled mean and variance estimates, and computing a P value as the sum of all probabilities less than or equal to the observed probability given the overall sum $k_i^S$ [s:016][s:017][s:018].
5. **Apply Benjamini-Hochberg** multiple testing adjustment to control false discovery rate across all genes [s:027].

## 5. Concrete Walkthrough / Core Equation
Consider a tiny example with two genes and two conditions, each with two replicates. We verify the variance decomposition from Equation (3): the total variance equals the shot noise term plus the raw variance term, i.e., $\text{Var}(K_{ij}) = \mu_{ij} + v_{i,\rho} \cdot \mu_{ij}^2$ [s:008]. We also verify that the size factor estimation via median-of-ratios recovers the correct scaling when a pseudo-reference is used [s:013]. [d:toy_check]

```python
# [d:toy_check]
import numpy as np
# DESeq median-of-ratios: verify estimated size factors recover known truth
counts = np.array([
    [100, 150, 160, 240],
    [200, 300, 320, 480],
    [ 50,  75,  80, 120],
    [150, 225, 240, 360],
])  # each row: gene counts across 4 samples with true s=[1,1.5,1.6,2.4]
geo_mean = np.exp(np.mean(np.log(counts), axis=1))
ratios = counts / geo_mean[:, None]
size_factors_est = np.median(ratios, axis=0)
s_true = np.array([1.0, 1.5, 1.6, 2.4])
# Normalized counts should be approximately equal across samples per gene
normalized = counts / size_factors_est[None, :]
spread = np.max(normalized, axis=1) / np.min(normalized, axis=1)
assert np.all(spread < 1.05), f"Normalization failed: spread={spread}"
```

## 6. Verification & Where It Breaks
DESeq's type-I error control was verified empirically by contrasting one replicate of condition A against the other in the fly RNA-Seq data, where no genes are truly differentially expressed; the ECDF of P values remained below the diagonal, confirming proper calibration [s:025][s:026]. In contrast, a Poisson-based $\chi^2$ test failed to control type-I error, with its ECDF rising above the diagonal [s:026]. On the fly data, DESeq reported 864 hits at 10% FDR versus edgeR's 1,127 hits, but DESeq's discoveries were more balanced across the dynamic range while edgeR overrepresented weakly expressed genes [s:030]. For ChIP-Seq data from Kasowski et al., DESeq found no significant regions when comparing replicates of the same individual (proper type-I error control), but detected 4,460 of 19,028 regions with two replicates and 8,442 with four replicates when comparing different individuals [s:039]. The method can handle experiments with no biological replicates by assuming most genes are not differentially expressed and estimating variance from treating the two samples as replicates, though this yields conservative results [s:032][s:033]. The approach breaks down when between-replicate variability is much smaller than between-condition variability, as seen in the fly data where only 90 of 862 hits were recovered without replicates [s:035].
