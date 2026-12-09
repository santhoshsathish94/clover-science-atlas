---
schema_version: '2.1'
id: PMC-4797329
kind: solved_problem
title: An atlas of genetic correlations across human diseases and traits
year: 2015
streams:
- biology-genetics
solved_by: Human
epistemic_status: replicated
distillation_status: trusted
source_tier: A
license: OA-Verified
source_sha256: 009bbca982c5c1065e001701c46a083a9180a55fbe5b3692694a0803d674f66e
one_sentence_insight: Regressing the product of two traits' GWAS z-scores on LD Score
  yields a slope proportional to genetic covariance, enabling estimation from summary
  statistics alone.
the_trick: Sample overlap inflates z-score products uniformly across all markers regardless
  of LD Score, so it shifts only the regression intercept and never biases the slope
  — the genetic correlation estimate is immune to sample overlap. By replacing χ²
  with the cross-trait z-score product z₁ⱼz₂ⱼ, the expected value becomes a linear
  function of LD Score whose slope encodes genetic covariance while confounders are
  absorbed into the intercept.
counterfactual: Without this trick, estimating genetic correlation requires individual-level
  genotype data (difficult to obtain due to informed consent limitations) or genome-wide
  significant SNPs (which capture only a small fraction of heritability for most complex
  polygenic traits). Methods relying on significant SNPs alone miss the vast majority
  of heritability distributed across thousands of small-effect variants.
enabling_conditions:
- GWAS summary statistics (z-scores, sample sizes, standard errors) are available
  for both traits without requiring individual-level genotypes.
- A reference panel with LD information (LD Scores per SNP) is available to serve
  as the regression predictor.
- Traits are polygenic, with heritability distributed across many SNPs of small individual
  effect, so that LD Score variation carries signal.
- Sample overlap between the two GWAS studies is either unknown or variable, but the
  method must remain unbiased regardless.
problem_structure:
  objects: Per-SNP z-score vectors from two GWAS studies, LD Score values from a reference
    panel, SNP-heritability estimates, and sample-size scalars for each study.
  unknown: The genetic covariance ρg between two traits, and derived genetic correlation
    rg = ρg / √(h²₁ · h²₂), estimated from summary statistics alone.
  constraints: No access to individual-level genotype data. Sample overlap between
    studies is unknown and potentially large. Population stratification and phenotypic
    correlation act as confounders that must not bias the slope estimate. LD induces
    correlation among nearby SNPs, requiring block-based variance estimation.
  objective: Recover an unbiased estimate of genetic covariance (and hence genetic
    correlation) as the regression slope of z₁ⱼz₂ⱼ on LD Score, with standard errors
    from block jackknife.
  regime: Large-scale GWAS regime with hundreds of thousands to millions of SNPs,
    sample sizes in the thousands to hundreds of thousands, and polygenic architectures
    where each SNP explains a tiny fraction of heritability.
  invariants: The intercept of the z₁ⱼz₂ⱼ regression absorbs all sample-overlap and
    phenotypic-correlation contributions regardless of their magnitude, leaving the
    slope invariant to these confounders. The slope is proportional to genetic covariance
    scaled by √(N₁N₂)/M, a deterministic function of known quantities.
failed_attempts:
- approach: Family studies measuring multiple traits on the same individuals
  operator_class: prior_heuristic
  failure_class: quadratic_or_superlinear_scaling
  why_it_failed: Family studies require measuring multiple traits on the same individuals,
    making them impractical for scaling to many traits — especially low-prevalence
    diseases that are costly to measure.
  span: s:004
- approach: Methods focusing on genome-wide significant SNPs (e.g., Mendelian randomization)
  operator_class: prior_heuristic
  failure_class: missing_observable
  why_it_failed: For most complex traits heritability is distributed over thousands
    of variants with small effects, and the proportion of heritability captured by
    genome-wide significant SNPs at current sample sizes is small, leaving the vast
    majority of genetic signal unobserved.
  span: s:005
- approach: REML and polygenic score approaches requiring individual-level genotype
    data
  operator_class: prior_heuristic
  failure_class: non_identifiability_or_confounding
  why_it_failed: Individual genotype data are difficult to obtain due to informed
    consent limitations, restricting these methods to only a few traits, and polygenic
    score methods are additionally biased in the presence of sample overlap.
  span: s:006
operator_interface:
  requires:
  - Two GWAS summary-statistics files with per-SNP z-scores for the same set of markers
  - A reference-panel LD Score for each marker (precomputed from an external haplotype
    panel)
  - Both traits must be polygenic (heritability distributed across many variants,
    not concentrated in a few)
  - Sample sizes N₁, N₂ and number of reference SNPs M must be known scalars
  produces:
  - A scalar genetic correlation r_g ∈ [−1, 1] between two traits
  - Standard errors via ratio block jackknife (200 blocks per genome)
  - Optionally, reduced SE (~30%) when intercept is constrained to its known value
  conflicts_with:
  - Recently-admixed populations where LD reference panel is mismatched
  - Traits where genome-wide significant SNPs capture a large fraction of heritability
    (significant-SNP methods are more powerful)
  - Biased sampling designs (e.g., BMI-matched case-control) that attenuate estimates
    even without sample overlap
  - Traits with very low heritability or very small sample sizes where the slope signal
    is indistinguishable from noise
operator_card:
  operator_class: orthogonalization_or_nuisance_cancellation
  abstract_form: 'Regressing the element-wise product of two noisy per-marker test
    statistics on a per-marker complexity covariate isolates the shared signal in
    the slope while confounding factors (overlap, stratification) are absorbed entirely
    into the intercept.

    '
  before_state: 'Two sets of per-marker noisy effect-size estimates (z-scores) from
    separate studies, each contaminated by study-specific confounders (sample overlap,
    population stratification) that inflate all markers uniformly, plus a per-marker
    complexity covariate (LD Score) that varies across markers.

    '
  obstacle: 'The confounding factors inflate z-score products uniformly across all
    markers regardless of the complexity covariate, making it impossible to distinguish
    shared genetic signal from confounding by inspecting raw z-score products alone;
    additionally, individual-level data needed for direct covariance estimation are
    inaccessible.

    '
  transformation: 'Form the element-wise product z₁ⱼ · z₂ⱼ for each marker j, then
    perform a weighted linear regression of this product on the complexity covariate
    ℓⱼ. The slope encodes the shared covariance signal (scaled by √(N₁N₂)/M), while
    all uniform confounders shift only the intercept. Normalize by per-study heritability
    to obtain a correlation coefficient.

    '
  invariant_exploited: 'Uniform confounders (sample overlap, phenotypic correlation)
    contribute a constant additive term to E[z₁ⱼz₂ⱼ] that is independent of ℓⱼ, hence
    they are perfectly orthogonal to the regressor and load entirely on the intercept
    — the slope is immune to these confounders by construction.

    '
  cost_paid: 'Requires an external reference panel to compute LD Scores; requires
    larger sample sizes than individual-level methods to achieve equivalent standard-error
    precision; block jackknife over 200 blocks adds computational overhead; FGLS two-step
    iteration adds a second pass; not applicable to admixed populations without a
    matched reference.

    '
  preconditions:
  - Both traits must be polygenic with heritability distributed across many markers
    (not concentrated in a few large-effect loci)
  - A reference LD panel must be available and representative of the study populations
  - Per-SNP z-scores must be available from both studies for the same set of markers
  - Sample sizes and number of reference markers must be known
  failure_modes:
  - In recently-admixed populations where the LD reference panel does not match the
    study population, LD Scores are miscalibrated and the slope is biased
  - For traits where a small number of loci capture most heritability, the polygenic
    signal-to-noise ratio is too low and significant-SNP methods dominate
  - Biased sampling designs (e.g., covariate-matched case-control) attenuate the genetic
    correlation estimate even in the absence of sample overlap
  - Very low heritability or small sample sizes cause the slope to be indistinguishable
    from zero, yielding uninformative estimates
sources:
- id: PMC-4797329
  title: An atlas of genetic correlations across human diseases and traits
  url: https://doi.org/10.1038/ng.3406
solves:
- P-an-atlas-of-genetic-correlations-across-human-diseases-a
uses:
- gwas-summary-statistics-as-sufficient-statistic
- ld-score-as-local-polygenicity-proxy
- cross-product-of-z-scores
- block-jackknife-variance-estimation
breaks_obstacle:
- individual-level-genotype-data-access-barrier
- sample-overlap-induced-spurious-correlation
- genome-wide-significant-snp-only-capture
- polygenic-trait-heritability-diffuse-across-many-variants
depends_on: []
combines_with: []
provenance:
  memory_snapshot_sha: 67950a874830
  domain_engineer:
    role: eng-13
    exec_on: eng-13
    box: BoxD
    port: '19013'
    tok_s: 60.39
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
    exec_on: eng-18
    box: BoxE
    score: 5
  blind_critic:
    role: eng-16
    exec_on: eng-16
    box: BoxE
    score: 5
experimental_model: human_clinical
---

## 0. One-Sentence Insight & The Trick

- **One-Sentence Insight:** The product of GWAS z-scores from two traits regressed on LD Score yields a slope proportional to genetic covariance, enabling estimation of genetic correlation from summary statistics alone without individual-level genotype data [s:008][s:009].
- **The Trick:** Sample overlap inflates z-score products uniformly across all markers regardless of LD Score, so it shifts only the regression intercept and never biases the slope — the genetic correlation estimate is immune to sample overlap [s:010].
- **Counterfactual:** Without this trick, estimating genetic correlation requires individual genotype data (difficult to obtain due to informed consent limitations) or genome-wide significant SNPs (which capture only a small fraction of heritability for most complex polygenic traits) [s:006][s:005].

## 1. What Was the Problem?

Understanding relationships among human traits and diseases is a fundamental epidemiological goal, but cross-sectional correlation studies suffer from confounding and reverse causation that can produce spurious associations [s:003]. Genetics can help because inherited risks cannot be subject to reverse causation and are correlated with fewer confounders [s:003]. However, estimating genetic correlation from GWAS data faced two major obstacles: individual genotype data are difficult to obtain due to informed consent limitations, and widespread sample overlap among meta-analyses creates spurious correlations [s:002][s:006]. Existing methods like REML and polygenic scores require individual-level genotype data, restricting their application to only a few traits [s:006]. The authors needed a method that works with only summary statistics, is robust to sample overlap, and scales to thousands of trait pairs [s:007][s:022].

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)

Family studies were the first approach but require measuring multiple traits on the same individuals, making them impractical for scaling to many traits — especially low-prevalence diseases that are costly to measure [s:004]. Methods focusing on genome-wide significant SNPs (like Mendelian randomization) work only when significant SNPs account for a substantial fraction of heritability, but for most complex traits heritability is distributed over thousands of variants with small effects, and the proportion captured by significant SNPs at current sample sizes is small [s:005]. REML and polygenic score approaches require individual genotype data, which are difficult to obtain due to informed consent limitations [s:006]. These methods have only been applied to a few traits because of this data-access bottleneck [s:006]. Additionally, polygenic score methods are biased in the presence of sample overlap [s:013].

## 3. What Solution Worked

Cross-trait LD Score regression estimates genetic correlation using only GWAS summary statistics and is not biased by sample overlap [s:007][s:002]. The method exploits the fact that GWAS effect-size estimates for a given SNP incorporate effects of all SNPs in linkage disequilibrium with that SNP — so SNPs with high LD have higher χ² statistics on average for polygenic traits [s:008]. By replacing χ² with the product of z-scores from two studies, the expected value of z₁ⱼz₂ⱼ becomes a linear function of LD Score whose slope encodes genetic covariance [s:008][s:009]. The method requires no individual genotypes, no genome-wide significant SNPs, no LD-pruning, and is computationally fast — approximately 15 seconds per pair of phenotypes [s:022][s:042]. It scales easily to studies of thousands of trait pairs without requiring multiple traits measured on the same individuals [s:022].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)

1. For each SNP *j*, compute z-scores from both GWAS studies and form the product z₁ⱼz₂ⱼ [s:008].
2. Regress z₁ⱼz₂ⱼ on LD Score ℓⱼ (scaled by sample sizes N₁ⱼ, N₂ⱼ) — the slope is proportional to genetic covariance ρg, while sample overlap and population stratification affect only the intercept [s:009][s:010].
3. Normalize genetic covariance by SNP-heritabilities from each study to obtain genetic correlation rg = ρg / √(h²₁ · h²₂), which ranges between −1 and 1 [s:011].
4. Use feasible generalized least squares (FGLS) with heteroskedasticity weights multiplied by 1/ℓⱼ to downweight overcounted SNPs, computed in two steps: first with initial heritability estimates, then with refined ρNs and ρg estimates [s:032][s:033].
5. Estimate standard errors via block jackknife over 200 blocks per genome to account for LD-induced correlation among SNPs, using a ratio block jackknife for genetic correlation [s:035].
6. Optionally constrain the intercept to its known value (from sample overlap and phenotypic correlation) to reduce standard errors by as much as 30% [s:010][s:030].

## 5. Concrete Walkthrough / Core Equation

Consider a toy example with 5 SNPs where we know LD Scores, sample sizes, and true genetic covariance, then verify that the regression slope recovers the expected relationship [d:toy_check]. The core equation is: E[z₁ⱼz₂ⱼ] = (√(N₁N₂) · ρg / M) · ℓⱼ + Ns·ρ + 1, where the slope times M/√(N₁N₂) gives genetic covariance ρg [s:009][s:029]. Below is a deterministic numpy verification of the slope-intercept decomposition:

```python
# [d:toy_check]
import numpy as np

# Toy setup: 5 SNPs with known LD Scores and sample sizes
ld_scores = np.array([1.0, 1.5, 2.0, 3.0, 4.5])
N1, N2 = 10000, 8000
M = 1000000  # number of SNPs in reference panel
rho_g_true = 0.3  # true genetic covariance
Ns, rho_pheno = 500, 0.1  # overlap and phenotypic correlation

# Expected z1*z2 per equation: slope * ld_score + intercept
slope = np.sqrt(N1 * N2) * rho_g_true / M
intercept = Ns * rho_pheno + 1.0
expected_z1z2 = slope * ld_scores + intercept

# Verify: regress expected_z1z2 on ld_scores, recover slope and intercept
A = np.vstack([ld_scores, np.ones_like(ld_scores)]).T
coeffs, _, _, _ = np.linalg.lstsq(A, expected_z1z2, rcond=None)
recovered_slope, recovered_intercept = coeffs

# Check algebraic identity: recovered slope matches theoretical slope
assert np.allclose(recovered_slope, slope, rtol=1e-10)
assert np.allclose(recovered_intercept, intercept, rtol=1e-10)
# Verify genetic covariance recovery: slope * M / sqrt(N1*N2) == rho_g
rho_g_recovered = recovered_slope * M / np.sqrt(N1 * N2)
assert np.allclose(rho_g_recovered, rho_g_true, rtol=1e-10)
```

## 6. Verification & Where It Breaks

Simulations with 1,000 replicates of quantitative traits (2,062 individuals, ~600,000 SNPs on chromosome 2, completely overlapping samples) confirmed that cross-trait LD Score regression yields accurate estimates of true genetic correlation and that standard errors match the standard deviation across simulations [s:013]. The method replicated psychiatric disorder genetic correlations obtained with individual genotypes and REML, with constrained-intercept standard errors only slightly larger than REML [s:015]. However, the method requires larger sample sizes than individual-genotype methods to achieve equivalent standard error [s:024]. It is not currently applicable to recently-admixed populations [s:024]. Biased sampling (e.g., BMI-matched case/control studies) can attenuate genetic correlation estimates even without sample overlap [s:038][s:040]. For traits where significant SNPs account for a sizable proportion of heritability, analyzing only those SNPs can be more powerful than polygenic methods [s:024].
