---
schema_version: '2.1'
id: PMC-4626285
kind: solved_problem
title: Partitioning heritability by functional annotation using genome-wide association summary statistics
year: 2015
streams:
- biology-genetics
solved_by: Human
epistemic_status: replicated
distillation_status: trusted
source_tier: A
license: OA-Verified
source_sha256: 8112ae762ab10a03cd18553abf3a7c9a5ae589a6341b2cd05f1fbe7d59d32767
raw_observation:
  what_was_getting_in_the_way: Prior methods for partitioning heritability either required individual-level
    genotype data—computationally intractable at sample sizes in the tens of thousands across many functional
    categories—or used only genome-wide significant SNPs without accounting for linkage disequilibrium
    between markers [s:004][s:003].
  what_changed: The authors introduced stratified LD score regression, which regresses each SNP's χ² association
    statistic against its LD score computed with respect to each functional category, requiring only GWAS
    summary statistics and an external LD reference panel [s:006][s:008].
  what_moved: The method enabled estimation of per-SNP heritability for 53 overlapping functional categories
    from summary statistics alone, identifying conserved regions explaining an estimated 35% of SNP-heritability
    from just 2.6% of SNPs, and FANTOM5 enhancers explaining an estimated 15% of heritability in immunological
    diseases from 0.4% of SNPs [s:023].
one_sentence_insight: A SNP's χ² statistic is inflated by LD to causal variants, so if a functional category
  is enriched for heritability, SNPs with high LD to that category will show systematically higher χ²
  statistics than.
the_trick: Partition the genome into functional categories, compute each SNP's LD score with respect to
  each category, and run a multiple regression of χ² on these category-specific LD scores—the coefficient
  τ_C directly estimates per-SNP heritability in category C [s:008]. The key insight is that a SNP's χ²
  statistic aggregates the effects of all SNPs it tags through LD, so regressing χ² on category-specific
  LD scores cleanly separates the contribution of each functional category without needing individual-level
  genotypes.
counterfactual: Without this approach, identifying cell-type-specific enrichments (e.g., CNS enrichment
  for educational attainment) would have required individual-level genotypes for samples of ~74,000 individuals
  across 53+ categories, which was computationally intractable with REML at the time [s:004][s:014]. Methods
  using only genome-wide significant loci would miss the vast majority of heritability that lies in sub-threshold
  SNPs [s:003].
enabling_conditions:
- GWAS summary statistics (χ² or z-scores) are available for all SNPs genome-wide, not just significant
  hits
- An external LD reference panel matched to the study population (e.g., 1000 Genomes Europeans) is available
  to compute category-specific LD scores
- The trait has sufficient heritability signal (N·h² large enough) for the χ² inflation to be detectable
  above noise
- A polygenic architecture holds, so that many SNPs contribute small effects and the linear regression
  model for E[χ²] is appropriate
- A comprehensive baseline model of many functional categories is included to absorb model misspecification
  and prevent biased estimates
problem_structure:
  objects: A set of SNPs indexed by j, each assigned to one or more overlapping functional categories
    C. For each SNP j and category C, the LD score ℓ(j,C) = Σ_{k∈C} r²_{jk} measures how much category
    C's variants are correlated with SNP j. The observed χ² statistic for each SNP is the primary data
    object.
  unknown: The per-SNP heritability τ_C for each functional category C—the proportion of total SNP-heritability
    attributable to a single SNP in category C.
  constraints: Only summary statistics (χ²) are available, not individual-level genotypes. LD between
    SNPs must be explicitly modeled. The relationship E[χ²_j] = N·Σ_C τ_C·ℓ(j,C) + Na + 1 is linear in
    τ_C given known LD scores, but the LD scores themselves are estimated from a reference panel that
    may not perfectly match the study population. Categories overlap, so the regression must handle collinearity
    among LD score columns.
  objective: Estimate τ_C for each category C via multiple regression of observed χ² on category-specific
    LD scores, then compute enrichment as (proportion of heritability in C) / (proportion of SNPs in C),
    testing significance via block jackknife standard errors.
  regime: Polygenic architecture with many causal SNPs of small effect; sample sizes in the tens of thousands
    (N·h² ≳ 4,500 for reliable detection); additive genetic model without epistasis; European populations
    with matched LD reference panels.
  invariants: The expected χ² statistic of SNP j is a linear function of its LD scores with respect to
    all functional categories, with coefficients equal to per-SNP heritabilities. This linearity holds
    regardless of how many causal SNPs exist or how they are distributed across categories, as long as
    the polygenic model applies. The total heritability explained by all categories sums to the genome-wide
    SNP-heritability estimate.
failed_attempts:
- approach: REML-based partitioning (GCTA) requiring individual-level genotype data
  operator_class: prior_heuristic
  failure_class: quadratic_or_superlinear_scaling
  why_it_failed: REML requires individual-level genotypes, which are unavailable for many of the largest
    GWAS analyses conducted through meta-analysis, and even when genotypes are available, REML with 53
    categories did not converge at sample sizes in the tens of thousands [s:004][s:014].
  span: s:004
- approach: Using only genome-wide significant SNPs without modeling LD
  operator_class: prior_heuristic
  failure_class: non_identifiability_or_confounding
  why_it_failed: Approaches using only genome-wide significant loci miss the vast majority of heritability
    that lies in sub-threshold SNPs, and methods that do not account for LD cannot distinguish whether
    a SNP is causal or merely tagging a causal variant through correlation [s:003].
  span: s:003
- approach: Two-category estimators without a comprehensive baseline model
  operator_class: prior_heuristic
  failure_class: non_identifiability_or_confounding
  why_it_failed: Simulations showed that two-category estimators were not robust to model misspecification
    and consistently gave biased estimates, while the full baseline model with 53 categories remained
    robust across a wide variety of enrichment patterns [s:016][s:017].
  span: s:017
operator_interface:
  requires:
  - Per-element test statistic whose expectation is a linear function of element-level latent contributions
    weighted by a known pairwise-correlation profile
  - A partition of elements into overlapping categories with known membership indicators
  - An external reference panel from which pairwise-correlation profiles can be computed, matched to the
    population of the test statistic
  - Sufficient aggregate signal-to-noise ratio (N·h² above a detectability threshold) for regression coefficients
    to be identifiable
  produces:
  - Per-category latent contribution estimates (coefficients) from aggregate summary statistics alone,
    without individual-level data
  - Enrichment ratios (category contribution / category element count) with block-jackknife standard errors
  - Robustness to model misspecification when a comprehensive baseline of many categories is included
  conflicts_with:
  - When the reference-panel correlation structure does not match the population of the test statistics
    (population stratification or ancestry mismatch)
  - When the generative model is non-additive (epistatic or other non-additive interactions violate the
    linear expectation identity)
  - When the number of categories is small and the true causal model is misspecified (two-category estimators
    are not robust; a comprehensive baseline is required)
  - When elements are not on a standard genotyping array (e.g., custom arrays with non-standard element
    sets)
operator_card:
  operator_class: partialling_out
  abstract_form: 'Regress a noisy per-element aggregate statistic on category-specific correlation-weighted
    covariates to recover per-category latent contributions, where each covariate aggregates the pairwise-correlation
    profile of an element with all members of a given category.

    '
  before_state: 'A set of elements, each associated with a noisy aggregate test statistic whose expectation
    is inflated by correlations with other elements carrying latent effects. Elements belong to overlapping
    categories. Individual-level data are unavailable; only aggregate statistics and an external correlation
    reference are accessible.

    '
  obstacle: 'The per-element statistic conflates direct effects with indirect effects mediated by correlation
    with other elements in the same or different categories. Without individual-level data, joint estimation
    of all category contributions via full likelihood is computationally intractable at scale.

    '
  transformation: 'For each element j and each category C, compute a category-specific covariate ℓ(j,C)
    = Σ_{k∈C} r²_{jk} (the sum of squared pairwise correlations between element j and all members of category
    C). Then run a multiple linear regression of the observed statistic on all category-specific covariates
    simultaneously, recovering per-category coefficients τ_C.

    '
  invariant_exploited: 'Under a polygenic additive model, the expected value of the per-element statistic
    is exactly linear in the category-specific correlation-weighted covariates: E[stat_j] = N · Σ_C τ_C
    · ℓ(j,C) + baseline. This linearity identity allows OLS to recover the latent per-category contributions
    without modeling individual elements.

    '
  cost_paid: 'Requires an external reference panel matched to the study population; variance inflation
    follows Frisch–Waugh–Lovell logic when categories are highly correlated (1/sin²θ between collinear
    category covariates); the linear-additive expectation identity is an approximation that degrades under
    non-additive architectures; block-jackknife standard errors are needed because elements are spatially
    correlated.

    '
  preconditions:
  - Per-element aggregate statistic whose expectation is linear in correlation-weighted category covariates
    (additive polygenic model)
  - External reference panel with correlation structure matched to the population of the test statistics
  - Aggregate signal-to-noise ratio above a detectability threshold (N·h² sufficiently large)
  - A comprehensive baseline of many categories included to guard against model misspecification
  failure_modes:
  - Population mismatch between reference panel and test-statistic cohort inflates or deflates category-specific
    covariates
  - Non-additive (epistatic) generative model violates the linear expectation identity, biasing all coefficient
    estimates
  - Too few categories in the baseline model leads to biased estimates when the true causal model is misspecified
  - Highly correlated categories cause severe variance inflation in coefficient estimates (collinearity)
  - Elements not present in the reference panel (e.g., custom array elements) cannot be scored
sources:
- id: PMC-4626285
  title: Partitioning heritability by functional annotation using genome-wide association summary statistics
  url: https://doi.org/10.1038/ng.3404
solves:
- P-partitioning-heritability-by-functional-annotation-using
uses:
- conserved-element-functional-annotation
- genome-wide-continuous-enrichment-via-set-mean-permutation
breaks_obstacle:
- intergenic-gene-desert-functional-opacity
- lossy-binarization-of-continuous-genome-wide-input
depends_on: []
combines_with: []
provenance:
  memory_snapshot_sha: 5ff49c90bf32
  domain_engineer:
    role: eng-13
    exec_on: eng-07
    box: BoxB
    port: '19007'
    tok_s: 59.13
  clarity_editor:
    role: eng-08
    exec_on: eng-06
    box: BoxB
  operator_normalizer:
    role: eng-10
    exec_on: eng-04
    box: BoxB
  intake_triage:
    role: eng-11
    exec_on: eng-07
    box: BoxB
  faithfulness_auditor:
    role: eng-18
    exec_on: eng-04
    box: BoxB
    score: 5
  blind_critic:
    role: eng-16
    exec_on: eng-04
    box: BoxB
    score: 5
---

## 0. One-Sentence Insight & The Trick

- **What Was Getting In The Way:** Prior methods for partitioning heritability either required individual-level genotype data (making them computationally intractable at sample sizes in the tens of thousands when analyzing many functional categories) or used only genome-wide significant SNPs without accounting for linkage disequilibrium (LD) between markers [s:004][s:003].
- **What Changed:** The authors introduced stratified LD score regression, which regresses the χ² association statistic of each SNP against its LD score computed with respect to each functional category, requiring only GWAS summary statistics and an external LD reference panel [s:006][s:008].
- **What Moved:** The method enabled estimation of per-SNP heritability for 53 overlapping functional categories from summary statistics alone, identifying large enrichments such as conserved regions explaining an estimated 35% of SNP-heritability from just 2.6% of SNPs, and FANTOM5 enhancers explaining an estimated 15% of heritability in immunological diseases from 0.4% of SNPs [s:023].
- **One-Sentence Insight:** A SNP's χ² statistic is inflated by LD to causal variants, so if a functional category is enriched for heritability, SNPs with high LD to that category will show systematically higher χ² statistics than expected [s:006].
- **The Trick:** Partition the genome into functional categories, compute each SNP's LD score with respect to each category, and run a multiple regression of χ² on these category-specific LD scores—the coefficient τ_C directly estimates per-SNP heritability in category C [s:008].
- **Counterfactual:** Without this approach, identifying cell-type-specific enrichments (e.g., CNS enrichment for educational attainment) would have required individual-level genotypes for samples of ~74,000 individuals across 53+ categories, which was computationally intractable with REML at the time [s:004][s:014].

## 1. What Was the Problem?

In GWAS of complex traits, much of the heritability lies in SNPs that do not reach genome-wide significance at current sample sizes [s:003]. Prior approaches that leveraged functional information used only SNPs in genome-wide significant loci, assumed only one causal SNP per locus, or did not account for linkage disequilibrium [s:003]. The goal was to estimate the proportion of genome-wide SNP-heritability attributable to various functional categories using information from all SNPs while explicitly modeling LD [s:003]. Previous partitioning methods used REML as implemented in GCTA, which requires individual genotypes—unavailable for many of the largest GWAS analyses conducted through meta-analysis [s:004]. Even when individual genotypes were available, using REML to analyze multiple functional categories became computationally intractable at sample sizes in the tens of thousands [s:004]. The authors applied their method to 17 complex diseases and traits with an average sample size of 73,599 [s:005].

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)

REML-based partitioning requires individual-level genotype data, but many of the largest GWAS analyses are conducted through meta-analysis where only summary statistics are available [s:004]. Even with individual genotypes, REML with 53 categories did not converge at the sample sizes tested and would be computationally intractable at sample sizes in the tens of thousands [s:014]. Approaches using only genome-wide significant loci miss the vast majority of heritability that lies in sub-threshold SNPs [s:003]. Methods that do not account for LD cannot distinguish whether a SNP is causal or merely tagging a causal variant through correlation [s:003]. The fundamental bottleneck was the combination of three constraints: the need for genome-wide information from all SNPs, the need to model LD between markers, and the unavailability of individual-level genotypes for the largest studies [s:004][s:006].

## 3. What Solution Worked

Stratified LD score regression exploits the fact that the χ² association statistic for a given SNP includes the effects of all SNPs that it tags through LD [s:006]. Under a polygenic model, the expected χ² statistic of SNP j equals N·Σ_C τ_C·ℓ(j,C) + Na + 1, where ℓ(j,C) = Σ_{k∈C} r²_{jk} is the LD score of SNP j with respect to category C, τ_C is the per-SNP heritability in category C, and a measures confounding bias [s:008]. This equation allows estimation of τ_C via a computationally simple multiple regression of χ² against ℓ(j,C) [s:008]. The method requires only GWAS summary statistics and LD information from an external reference panel matched to the population studied [s:004]. The authors created a "full baseline model" from 24 main annotations (expanded to 53 categories with windows), enabling robust estimation even under model misspecification [s:009][s:017].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)

1. **Compute LD scores per category:** For each SNP j and each functional category C, calculate ℓ(j,C) = Σ_{k∈C} r²_{jk} using an external reference panel (1000 Genomes Europeans) [s:008][s:034].
2. **Run multiple regression:** Regress the χ² statistic of each SNP on the LD scores for all 53 categories simultaneously; the regression coefficient τ_C estimates per-SNP heritability in category C [s:008][s:033].
3. **Build a comprehensive baseline model:** Include 24 main annotations (coding, UTR, promoter, intron, histone marks, DHS, conserved regions, super-enhancers, FANTOM5 enhancers, etc.) plus 500bp windows around each, plus all-SNPs category, yielding 53 categories [s:009][s:039].
4. **Test enrichment:** Define enrichment as (proportion of SNP-heritability in category) / (proportion of SNPs in category); test significance using block jackknife standard errors over 200 equally-sized blocks of adjacent SNPs [s:008][s:035].
5. **Cell-type-specific analysis:** Add each of 220 cell-type-specific annotations individually to the 53-category baseline model, creating 220 separate models each with 54 annotations, and rank by the P-value of the cell-type coefficient [s:010].
6. **Control for model misspecification:** Including many categories in the baseline model gives flexibility to adapt to the unknown causal model, making estimates robust to a wide variety of enrichment patterns [s:017].

## 5. Concrete Walkthrough / Core Equation

Consider a toy example with 3 SNPs and 2 functional categories to verify the core identity E[χ²_j] = N·Σ_C τ_C·ℓ(j,C) + 1 [d:toy_check].

```python
# [d:toy_check]
import numpy as np

# 3 SNPs, 2 categories (disjoint partition of genome)
# LD matrix (r^2 between SNPs, diagonal = 1)
R2 = np.array([
    [1.0, 0.4, 0.1],
    [0.4, 1.0, 0.3],
    [0.1, 0.3, 1.0]
])

# Category assignment: SNP1 in cat A, SNP2 in cat B, SNP3 in cat A
cat_A = [0, 2]  # indices of SNPs in category A
cat_B = [1]     # indices of SNPs in category B

# LD scores: l(j,C) = sum_{k in C} r^2_{jk}
# l(1,A) = R2[0,0] + R2[0,2] = 1.0 + 0.1 = 1.1
# l(1,B) = R2[0,1] = 0.4
# l(2,A) = R2[1,0] + R2[1,2] = 0.4 + 0.3 = 0.7
# l(2,B) = R2[1,1] = 1.0
# l(3,A) = R2[2,0] + R2[2,2] = 0.1 + 1.0 = 1.1
# l(3,B) = R2[2,1] = 0.3
ld_scores = np.array([
    [1.1, 0.4],  # SNP1: l(.,A), l(.,B)
    [0.7, 1.0],  # SNP2
    [1.1, 0.3]   # SNP3
])

# True per-SNP heritability: tau_A = 0.01, tau_B = 0.005
tau = np.array([0.01, 0.005])
N = 10000  # sample size

# Expected chi-squared: E[chi2_j] = N * sum_C tau_C * l(j,C) + 1
expected_chi2 = N * (ld_scores @ tau) + 1.0

# Verify: E[chi2_1] = 10000*(0.01*1.1 + 0.005*0.4) + 1 = 10000*0.013 + 1 = 131
assert np.isclose(expected_chi2[0], 131.0), f"Got {expected_chi2[0]}"
# Verify: E[chi2_2] = 10000*(0.01*0.7 + 0.005*1.0) + 1 = 10000*0.012 + 1 = 121
assert np.isclose(expected_chi2[1], 121.0), f"Got {expected_chi2[1]}"
# Verify: E[chi2_3] = 10000*(0.01*1.1 + 0.005*0.3) + 1 = 10000*0.0125 + 1 = 126
assert np.isclose(expected_chi2[2], 126.0), f"Got {expected_chi2[2]}"
```

The key identity is that E[χ²_j] = N·Σ_C τ_C·ℓ(j,C) + 1 [s:008][s:032]. The regression of observed χ² on LD scores recovers τ_C, which directly gives per-SNP heritability for each category [s:033].

## 6. Verification & Where It Breaks

Simulations demonstrated well-calibrated type 1 error at all settings of h², N, and p_causal tested [s:012]. Power depends on N·h² and increases as N·h² increases and as p_causal increases [s:012]. The authors restricted analysis to traits with a heritability z-score above 7, corresponding to N·h² of roughly 4,500 for very polygenic traits [s:012]. Simulations comparing stratified LD score regression to REML showed that two-category estimators were not robust to model misspecification and consistently gave biased estimates, while the full baseline model remained robust [s:016][s:017]. The method requires an LD reference panel matched to the population studied; all results used European datasets with 1000G Europeans as reference [s:029]. The method is currently not applicable to studies using custom genotyping arrays (e.g., Metabochip) [s:029]. It is based on an additive model and does not consider epistatic or other non-additive effects, nor does it model causal contributions of SNPs not in the reference panel [s:029]. For cell-type-specific analysis, the top cell type was the simulated causal cell type in 78% of simulations at realistic enrichment levels, with highly correlated cell types often appearing as top hits [s:019][s:020].
