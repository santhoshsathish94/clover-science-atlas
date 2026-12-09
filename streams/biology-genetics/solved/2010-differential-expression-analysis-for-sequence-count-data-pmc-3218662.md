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
one_sentence_insight: Modeling the variance-mean relationship of sequencing count data as a smooth, data-driven
  curve — rather than a single constant — yields properly calibrated differential expression tests even
  with tiny replicate numbers.
the_trick: Decompose the total variance of each gene's counts into a shot-noise (Poisson) term equal to
  the mean plus a raw biological variance term, then estimate that raw variance as a smooth function of
  the mean via gamma-family GLM local regression across all genes. This lets genes with similar expression
  levels pool information for variance estimation, so even two or three replicates suffice to calibrate
  the test.
counterfactual: Without the mean-variance trend, a Poisson model underestimates variability and floods
  results with false positives, while a single global dispersion constant over-corrects for highly expressed
  genes and under-corrects for weakly expressed ones, biasing the discovery list toward low-count genes.
enabling_conditions:
- Count data exhibits overdispersion (variance exceeds mean) consistent across genes at similar expression
  levels.
- Sequencing depth differences between samples can be captured by a single multiplicative size factor
  per sample.
- The majority of genes are not differentially expressed, allowing robust estimation of size factors via
  median-of-ratios.
- The raw biological variance is a smooth function of mean expression, enabling local regression to pool
  information across genes.
problem_structure:
  objects: Integer read counts K_ij for gene i in sample j, sample-specific size factors s_j, per-gene
    expression strengths q_i per condition, and a variance-mean function w(q) mapping expression level
    to biological variance.
  unknown: A calibrated P-value for each gene testing whether its expression differs between two conditions,
    plus the smooth variance-mean function w(q) estimated from the data.
  constraints: Counts are non-negative integers; variance must decompose as shot-noise plus biological
    term; only 2–3 biological replicates per condition are typically available; size factors must be robust
    to a minority of differentially expressed genes.
  objective: Control the false discovery rate (type-I error) while maximizing power to detect true differential
    expression across the full dynamic range of expression levels.
  regime: Small-sample regime (2–3 replicates per condition) with high-dimensional feature space (tens
    of thousands of genes), where per-gene variance estimation is inherently noisy and must borrow strength
    across genes.
  invariants: The law-of-total-variance decomposition Var(K_ij) = μ_ij + s_j² · v_i,ρ holds; the squared
    coefficient of variation decreases with increasing mean expression; size factors are invariant to
    which genes are differentially expressed (median-of-ratios robustness).
failed_attempts:
- approach: Poisson-based χ² test assuming variance equals mean
  operator_class: prior_heuristic
  failure_class: expressiveness_bottleneck
  why_it_failed: The Poisson distribution forces variance to equal the mean, which is too restrictive
    for real sequencing data that consistently shows larger variation (overdispersion), causing the empirical
    CDF of P-values to rise well above the diagonal and producing far too many false positives.
  span: s:004
- approach: Negative binomial with per-gene estimation of both mean and dispersion parameters
  operator_class: prior_heuristic
  failure_class: non_identifiability_or_confounding
  why_it_failed: With only a handful of biological replicates (often 2–3), estimating both the mean and
    the dispersion parameter per gene from the data is unreliable, making per-gene NB fitting statistically
    unstable.
  span: s:005
- approach: edgeR single global dispersion constant α in σ² = μ + αμ²
  operator_class: prior_heuristic
  failure_class: expressiveness_bottleneck
  why_it_failed: 'Assuming one global proportionality constant forces the same dispersion-to-mean relationship
    everywhere, which is wrong: the single-value dispersion estimate is too low for weakly expressed genes
    and too high for strongly expressed genes, biasing the discovery list toward low-count genes and missing
    highly expressed ones.'
  span: s:029
operator_interface:
  requires:
  - Integer count matrix (items × samples) from a counting assay with known per-sample library sizes or
    estimable size factors
  - At least two biological replicates per condition (or willingness to accept conservative no-replicate
    fallback)
  - Majority of items assumed NOT differentially expressed between conditions (for size-factor estimation)
  produces:
  - Calibrated per-item P-values from a conditional exact test under a fitted mean-variance trend
  - FDR-controlled discovery list via Benjamini-Hochberg adjustment
  - Optional variance-stabilizing monotone transformation yielding approximately constant-variance output
    for downstream clustering
  conflicts_with:
  - Between-replicate variability much smaller than between-condition variability (variance function underestimates
    true biological variation)
  - Items whose count distribution is fundamentally non-NB (e.g., zero-inflated or bimodal across replicates)
operator_card:
  operator_class: empirical_bayes_shrinkage
  abstract_form: 'Estimate a smooth, data-driven variance-mean relationship by pooling information across
    items via local regression, then use the fitted curve to calibrate per-item statistical tests under
    a two-parameter exponential-family model, enabling reliable inference even when per-item sample sizes
    are too small for direct parameter estimation.

    '
  before_state: 'A matrix of integer counts (items × samples) exhibiting overdispersion — variance exceeding
    the mean — where each item has too few replicates (2–3) to reliably estimate its own dispersion parameter,
    and a naive Poisson model produces badly inflated false positives.

    '
  obstacle: 'The variance-mean relationship is heterogeneous across items (low-count items are dominated
    by shot noise; high-count items by biological variability), so a single global dispersion constant
    either under-corrects or over-corrects depending on expression level, biasing the discovery list toward
    one regime.

    '
  transformation: '(1) Normalize samples by a robust median-of-ratios size factor to remove library-depth
    confound. (2) Compute per-item raw variance estimates on the common scale. (3) Fit a smooth curve
    (gamma-family GLM local regression) mapping mean → variance across all items, pooling information
    from items at similar expression levels. (4) Test each item via a conditional exact test under the
    negative binomial distribution parameterized by the fitted curve, conditioning on the total count
    to eliminate the nuisance mean parameter.

    '
  invariant_exploited: 'Law of total variance decomposition: Var = shot-noise (mean) + biological variance
    (smooth function of mean). The smoothness assumption across items at similar expression levels is
    the key pooling invariant — it reduces a per-item two-parameter estimation problem to a single shared
    curve plus a per-item evaluation, analogous to shrinkage toward a fitted prior.

    '
  cost_paid: 'Requires the assumption that the majority of items are not differentially expressed (for
    size-factor estimation); requires sufficient items to fit the smooth curve (hundreds to thousands);
    the local regression introduces a bandwidth/smoothing choice; the conditional exact test is conservative
    when between-replicate variance is much smaller than between-condition variance.

    '
  preconditions:
  - Count data from a sampling assay where shot noise follows Poisson statistics
  - Majority of items assumed not differentially expressed between conditions
  - Sufficient number of items (hundreds+) to fit the variance-mean curve
  - At least two replicates per condition for variance estimation (or accept conservative fallback)
  failure_modes:
  - Between-replicate variability much smaller than between-condition variability causes the variance
    function to underestimate true biological variation, inflating false positives
  - Very few items (tens) makes the local regression unstable and the pooled variance curve unreliable
  - Items with fundamentally non-NB distributions (zero-inflated, bimodal) violate the variance decomposition
    assumption
  - No-replicate mode is conservative and recovers only a fraction of true discoveries
sources:
- id: PMC-3218662
  title: Differential expression analysis for sequence count data
  url: https://doi.org/10.1186/gb-2010-11-10-r106
solves:
- P-differential-expression-analysis-for-sequence-count-data
uses:
- negative-binomial-variance-mean-decomposition
- median-of-ratios-size-factor-normalization
- gamma-family-glm-local-regression-variance-smoothing
- conditional-exact-test-conditioned-on-total-count
breaks_obstacle:
- overdispersion-defeats-poisson-type-I-error-control
- per-gene-parameter-estimation-infeasible-with-few-replicates
- global-dispersion-constant-biases-discovery-list
depends_on: []
combines_with:
- PMC-4287950
provenance:
  domain_engineer:
    role: eng-13
    exec_on: eng-13
    box: BoxD
    port: '19013'
    tok_s: 59.71
  clarity_editor:
    role: eng-08
    exec_on: eng-09
    box: BoxC
  operator_normalizer:
    role: eng-10
    exec_on: eng-13
    box: BoxD
  intake_triage:
    role: eng-11
    exec_on: eng-15
    box: BoxD
  faithfulness_auditor:
    role: eng-18
    exec_on: eng-19
    box: BoxE
    score: 5
  blind_critic:
    role: eng-16
    exec_on: eng-06
    box: BoxB
    score: 5
---

## 0. One-Sentence Insight & The Trick
- **One-Sentence Insight:** RNA-Seq and similar high-throughput sequencing assays produce count data whose variance exceeds the mean (overdispersion), and modeling that variance-mean relationship with a smooth, data-driven function — rather than a single global constant — yields properly calibrated statistical tests for differential expression [s:001][s:006].
- **The Trick:** Decompose the variance into a shot-noise (Poisson) term plus a raw biological variance term, then estimate the raw variance as a smooth function of the mean via local regression (gamma-family GLM), so that genes with similar expression strength pool information for variance estimation even when replicate numbers are tiny [s:008][s:009][s:014].
- **Counterfactual:** Without this mean-variance trend, a Poisson model underestimates variability and floods results with false positives; a single global dispersion constant (as in edgeR) over-corrects for highly expressed genes and under-corrects for weakly expressed ones, biasing the discovery list toward low-count genes [s:004][s:029][s:030].

## 1. What Was the Problem?
High-throughput sequencing assays — RNA-Seq, ChIP-Seq, barcode counting — produce quantitative readouts as integer counts of reads assigned to each gene or genomic region [s:002]. The central statistical task is deciding whether an observed difference in read counts between two biological conditions is real or just random noise [s:003]. If reads were independently sampled from a fixed population, counts would follow a multinomial distribution, approximable by a Poisson distribution where variance equals the mean [s:003]. However, real data consistently show greater variability than the Poisson predicts — a phenomenon called overdispersion [s:004]. This means a Poisson-based test does not control type-I error (false discovery rate) as advertised, producing far too many false positives [s:004][s:025]. The challenge is to build an error model that captures the true, larger variability of count data while remaining estimable from the small number of biological replicates (often just 2–3) typical of sequencing experiments [s:005][s:007].

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)
The Poisson distribution has a single parameter: its mean. Its variance is forced to equal the mean, which is too restrictive for real sequencing data that consistently shows larger variation [s:004]. Using a Poisson-based χ² test leads to a dramatic failure of type-I error control — the empirical CDF of P-values rises well above the diagonal, meaning many false rejections of the null hypothesis [s:025][s:026]. The negative binomial (NB) distribution was proposed as a fix because it has two parameters (mean μ and variance σ²), allowing overdispersion [s:005]. But with only a handful of replicates, estimating both parameters per gene is unreliable [s:005]. The edgeR package addressed this by assuming a single global proportionality constant α in σ² = μ + αμ², so only one parameter needed estimation per gene [s:005]. This works on average but forces the same dispersion-to-mean relationship everywhere, which is wrong: edgeR's single-value dispersion estimate is too low for weakly expressed genes and too high for strongly expressed genes [s:029]. The result is a biased discovery list that over-represents weakly expressed genes and misses highly expressed ones [s:030].

## 3. What Solution Worked
DESeq extends the NB model by allowing the variance-mean relationship to be a smooth, data-driven function rather than a single constant [s:006]. The method rests on three assumptions: (1) the mean μ_ij factors into a per-gene expression strength q_i,ρ and a sample-specific size factor s_j that captures sequencing depth [s:008]; (2) the variance decomposes into a shot-noise (Poisson) term plus a raw biological variance term v_i,ρ [s:008]; and (3) the raw variance v_i,ρ is a smooth function of the mean q_i,ρ, estimated by local regression across all genes [s:008][s:009]. Size factors are estimated robustly as the median of ratios of each sample's counts to a pseudo-reference (geometric mean across samples), avoiding distortion from a few highly differentially expressed genes [s:012][s:013]. The smooth variance function is fit using a gamma-family GLM via the locfit package, which handles the skewed residual distribution of squared random variables [s:014][s:015]. Differential expression is then tested by computing exact P-values from the NB distribution, conditioning on the total count across conditions, analogous to Fisher's exact test [s:016][s:017].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)
1. **Estimate size factors.** For each sample j, compute the median of ratios k_ij / (geometric mean across samples), making counts comparable across libraries sequenced to different depths [s:012][s:013].
2. **Estimate per-gene mean.** For each condition ρ, compute q_i,ρ as the average of size-factor-normalized counts across replicates of that condition [s:013][s:014].
3. **Estimate raw variance per gene.** Compute sample variances w_iρ on the common scale; subtract the squared mean to get an unbiased but noisy estimate of the raw variance v_iρ [s:014].
4. **Fit a smooth variance-mean curve.** Apply a gamma-family GLM local regression to plot w_iρ against q_iρ, producing a smooth function w_ρ(q) that pools information across genes with similar expression levels [s:014][s:015].
5. **Test differential expression.** For each gene, compute the total counts in each condition, then compute exact P-values by summing NB probabilities p(a,b) for all outcomes at least as extreme as the observed pair, conditioned on the total count k_iS [s:016][s:017][s:018].
6. **Apply multiple-testing correction.** Use Benjamini-Hochberg adjustment to control false discovery rate across all genes [s:027].
7. **Optional: variance-stabilizing transformation.** Apply a monotone transformation derived from w(q) so that transformed values have approximately constant variance across the dynamic range, enabling straightforward clustering and visualization [s:036][s:037].

## 5. Concrete Walkthrough / Core Equation
Consider a tiny toy example with two genes and two conditions, each with two replicates. We verify the variance decomposition from Equation (3): the total variance of a count K_ij equals the shot-noise term (the mean μ_ij) plus the raw variance term (s_j² · v_i,ρ) [s:008][s:010]. Specifically, if the raw variance v_i,ρ is modeled as a smooth function of the mean, we can check that for a given gene, the fitted variance function w(q) evaluated at the gene's mean correctly decomposes into Poisson + biological components. [d:toy_check]

```python
# [d:toy_check]
import numpy as np

# Toy setup: gene i, condition A, two replicates
# Size factors (sequencing depths)
s = np.array([1.0, 1.2])

# True expression strength (common scale)
q = 50.0  # mean on common scale

# Raw biological variance as a function of mean (toy: v(q) = 0.05*q)
v = 0.05 * q

# Mean of counts for each replicate
mu = s * q  # [1.0*50, 1.2*50] = [50, 60]

# Variance decomposition per replicate:
# Var(K_ij) = mu_ij (shot noise) + s_j^2 * v (raw variance)
shot_noise = mu
raw_var = s**2 * v
total_var = shot_noise + raw_var

# Verify: for replicate j=0, s=1.0
# Var = 50 + 1.0^2 * (0.05*50) = 50 + 2.5 = 52.5
assert np.isclose(total_var[0], 52.5), f"Expected 52.5, got {total_var[0]}"

# For replicate j=1, s=1.2
# Var = 60 + 1.44 * 2.5 = 60 + 3.6 = 63.6
assert np.isclose(total_var[1], 63.6), f"Expected 63.6, got {total_var[1]}"

# Verify SCV (squared coefficient of variation) decreases with mean
# SCV = Var / mu^2 = (mu + s^2*v) / mu^2
# For larger q, shot noise term mu dominates less relative to mu^2
scv_q50 = total_var[0] / mu[0]**2   # 52.5 / 2500 = 0.021
q2 = 200.0
v2 = 0.05 * q2
mu2 = 1.0 * q2
scv_q200 = (mu2 + 1.0**2 * v2) / mu2**2  # (200+10)/40000 = 0.00525
assert scv_q200 < scv_q50, "SCV should decrease with higher mean"
```

The key identity verified is Var(K_ij) = μ_ij + s_j² · v_i,ρ, which is the law-of-total-variance decomposition underlying the NB model [s:008][s:010]. The SCV check confirms that the biological noise contribution shrinks relative to the mean at higher expression levels — exactly the mean-variance trend that the local regression captures [s:022][s:023].

## 6. Verification & Where It Breaks
DESeq was validated on four real datasets: fly embryo RNA-Seq, neural stem cell Tag-Seq, yeast RNA-Seq, and human ChIP-Seq [s:020][s:021]. Type-I error control was confirmed by comparing replicates within the same condition — the ECDF of P-values stayed below the diagonal, unlike the Poisson χ² test which failed badly [s:025][s:026]. In the fly data, DESeq reported 864 hits versus edgeR's 1,127 at 10% FDR, but DESeq's discoveries were more balanced across the dynamic range, while edgeR over-represented weakly expressed genes [s:030][s:031]. In ChIP-Seq analysis, DESeq found no significant differential binding between replicates of the same individual (correctly controlling type-I error), while a Poisson GLM approach showed strong enrichment of small P-values even for within-individual comparisons [s:039][s:040][s:041]. The method also works without replicates by assuming most genes are not differentially expressed and treating the two samples as pseudo-replicates, though this is conservative and recovers fewer hits — only 11% of DESeq hits were recovered in the fly data when replicates were removed [s:032][s:033][s:035]. The approach breaks down when between-replicate variability is much smaller than between-condition variability, because the variance function estimated from replicates underestimates the true biological variation across conditions [s:035].
