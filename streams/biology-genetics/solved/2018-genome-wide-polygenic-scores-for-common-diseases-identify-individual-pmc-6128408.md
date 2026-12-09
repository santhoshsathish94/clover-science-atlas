---
schema_version: '2.1'
id: PMC-6128408
kind: solved_problem
title: Genome-wide polygenic scores for common diseases identify individuals with
  risk equivalent to monogenic mutations
year: 2018
streams:
- biology-genetics
solved_by: Human
epistemic_status: replicated
distillation_status: trusted
source_tier: A
license: OA-Verified
source_sha256: 4cdf8b29137466b303822fc2e896cfc48a4dec191deb7a5c27d6e975ef7d8cf9
one_sentence_insight: Aggregating millions of common variants via Bayesian shrinkage
  into a polygenic score identifies 8% of the population at tripled coronary artery
  disease risk, rivaling monogenic mutation prevalence.
the_trick: Instead of hunting rare high-penetrance mutations, the authors sum effect
  sizes across millions of common variants using LDPred, a Bayesian shrinkage algorithm
  that exploits linkage disequilibrium structure to produce posterior-mean effect
  estimates. The extreme right tail of the resulting normally distributed score isolates
  a subgroup whose combined polygenic burden matches monogenic-level risk.
counterfactual: Without the scale of modern GWAS (60,801 CAD cases) and LDPred's ability
  to shrink noisy effect estimates across correlated variants, the score's discriminative
  capacity would remain too low to push the top percentile's risk above 3-fold.
enabling_conditions:
- Large-scale GWAS summary statistics with tens of thousands of cases providing precise
  per-variant effect estimates
- LDPred Bayesian shrinkage algorithm handling linkage disequilibrium across millions
  of correlated variants
- UK Biobank validation and testing sets totaling over 400,000 participants for robust
  score selection and independent confirmation
- Composite disease ascertaintments combining self-report, ICD codes, and procedure
  codes for reliable phenotype labels
problem_structure:
  objects: Millions of common genetic variants (SNPs) each with a genotype dosage
    (0, 1, or 2 risk alleles) and a log-odds effect size estimated from GWAS summary
    statistics, combined via a linkage disequilibrium reference panel.
  unknown: A single scalar polygenic score per individual that maximally stratifies
    disease risk, and the fraction of the population occupying risk tails equivalent
    to monogenic mutation carriers (≥3-fold, ≥4-fold, ≥5-fold).
  constraints: Variants are in linkage disequilibrium (correlated), effect sizes are
    noisy estimates from finite samples, and the score must generalize across independent
    cohorts while adjusting for age, sex, ancestry, and genotyping array.
  objective: Maximize the area under the ROC curve (AUC) of the polygenic score for
    discriminating cases from controls, then identify the population fraction in the
    extreme right tail whose observed risk ratio meets or exceeds monogenic-level
    thresholds.
  regime: 'Large-N polygenic regime: millions of variants with individually small
    effects, tens of thousands of cases, and hundreds of thousands of individuals
    in validation—far beyond the sample sizes where earlier GWAS-based scores were
    feasible.'
  invariants: The linear scoring identity GPS_i = Σ_j dosage_ij × β_j is exact and
    deterministic; the normal distribution of the GPS in the population is preserved
    across independent cohorts; relative risk stratification generalizes even when
    absolute prevalence shifts.
failed_attempts:
- approach: Early GWAS-based polygenic scores using small discovery samples and simple
    pruning-and-thresholding without Bayesian shrinkage
  operator_class: prior_heuristic
  failure_class: asymptotic_or_regime_breakdown
  why_it_failed: Previous GPS identified only 20% of a population at 1.4-fold increased
    risk—far below clinical utility—because early GWAS were too small to yield precise
    effect estimates, computational methods for building scores were inadequate, and
    large validation datasets were unavailable, leaving the score's discriminative
    capacity too low to isolate a high-risk tail.
  span: s:005
- approach: Rare monogenic mutation screening for clinically actionable high-penetrance
    variants
  operator_class: prior_heuristic
  failure_class: expressiveness_bottleneck
  why_it_failed: Rare monogenic mutations such as familial hypercholesterolemia affect
    only about 0.4% of the population and confer up to 3-fold CAD risk, but the vast
    majority of disease occurs in people without such mutations, making monogenic
    screening fundamentally unable to capture the polygenic burden driving most cases.
  span: s:003
operator_interface:
  requires:
  - A large discovery sample providing per-variant effect-size estimates with quantifiable
    standard errors (GWAS-scale N >> number of variants)
  - A reference panel capturing pairwise correlation (LD) structure among variants
    to enable shrinkage
  - An independent validation cohort of sufficient size to select tuning parameters
    without overfitting
  - Additive genotype encoding (dosage ∈ {0,1,2}) with known allele frequencies in
    both discovery and target populations
  produces:
  - A continuous risk score whose right tail identifies a subpopulation with odds
    ratios comparable to rare high-penetrance variants, at a prevalence orders of
    magnitude higher
  - Calibrated AUC stable across independent test cohorts when discovery and test
    populations share ancestry
  conflicts_with:
  - Target population ancestry differs substantially from discovery population (allele
    frequencies, LD patterns, and effect sizes diverge)
  - Discovery sample size is insufficient for stable effect-size estimation (per-variant
    noise dominates the linear combination)
  - Disease architecture is dominated by rare large-effect variants rather than polygenic
    burden (linear additive model underfits)
operator_card:
  operator_class: empirical_bayes_shrinkage
  abstract_form: 'Aggregate a large number of noisy, weakly informative per-feature
    effect estimates into a single linear score by applying empirical-Bayes shrinkage
    (with a sparsity hyperparameter controlling the fraction of truly causal features)
    under a known feature-correlation structure, then threshold the score distribution
    to isolate a high-risk tail.

    '
  before_state: 'A high-dimensional feature space (millions of correlated variables)
    where each variable carries a noisy, individually sub-threshold effect-size estimate
    from a large-sample discovery study, and the target population''s feature matrix
    is available but unlabeled.

    '
  obstacle: 'Individual effect-size estimates are too noisy to be useful in isolation
    (low signal-to-noise per feature), and features are correlated (linkage disequilibrium),
    so naive selection or unregularized summation amplifies noise and produces a score
    with insufficient discriminative power to isolate a clinically actionable tail.

    '
  transformation: '(1) Apply empirical-Bayes shrinkage to all per-feature effect estimates
    using a Gaussian prior with a sparsity parameter ρ (fraction of causal features)
    and the empirical feature-correlation matrix, yielding posterior-mean weights.
    (2) Compute a linear score as the dot product of each individual''s feature vector
    with the posterior-mean weight vector. (3) Select the best-performing score configuration
    by maximizing AUC on an independent validation set. (4) Threshold the score distribution
    to identify a tail subpopulation whose aggregate risk rivals that of rare high-penetrance
    factors.

    '
  invariant_exploited: 'Additivity of log-odds effects: the combined log-odds of disease
    is the sum of per-variant log-odds contributions, so a linear score is the sufficient
    statistic for risk under the additive model. The central limit theorem ensures
    the score distribution is approximately Gaussian in large populations, making
    tail quantiles well-calibrated.

    '
  cost_paid: 'Requires discovery GWAS with tens of thousands of cases (to reduce per-variant
    noise below the shrinkage threshold); requires a reference LD panel matched to
    the target population; requires a held-out validation cohort for tuning-parameter
    selection; predictive accuracy degrades sharply under ancestry mismatch between
    discovery and target populations; the linear additive model cannot capture epistatic
    or pathway-level interactions.

    '
  preconditions:
  - Discovery sample size large enough that per-variant effect estimates have standard
    errors small relative to true effects (N_cases × N_controls >> number of variants)
  - Feature-correlation (LD) reference panel available and representative of the target
    population
  - Independent validation cohort available for hyperparameter selection (ρ tuning)
    without circularity
  - Disease has a predominantly additive polygenic architecture (not dominated by
    rare monogenic or strongly epistatic effects)
  failure_modes:
  - Ancestry mismatch between discovery and target populations causes allele-frequency
    and LD divergence, collapsing predictive AUC
  - Discovery sample too small: shrinkage cannot recover signal from noise, and the
      score's AUC approaches 0.5
  - Non-additive (epistatic) genetic architecture: the linear score systematically
      underestimates risk for individuals with interacting variant combinations
  - Overfitting of ρ or variant-selection thresholds to the validation set when the
    validation cohort is too small relative to the number of candidate scores
sources:
- id: PMC-6128408
  title: Genome-wide polygenic scores for common diseases identify individuals with
    risk equivalent to monogenic mutations
  url: https://doi.org/10.1038/s41588-018-0183-z
solves:
- P-genome-wide-polygenic-scores-for-common-diseases-identif
uses:
- genome-wide-additive-polygenic-scoring
- empirical-bayes-shrinkage-under-linkage-disequilibrium
breaks_obstacle:
- noisy-per-unit-variance-from-few-replicates
depends_on: []
combines_with: []
provenance:
  memory_snapshot_sha: 8873b72aa409
  domain_engineer:
    role: eng-13
    exec_on: eng-14
    box: BoxD
    port: '19014'
    tok_s: 60.55
  clarity_editor:
    role: eng-08
    exec_on: eng-05
    box: BoxB
  operator_normalizer:
    role: eng-10
    exec_on: eng-00
    box: BoxA
  intake_triage:
    role: eng-11
    exec_on: eng-01
    box: BoxA
  faithfulness_auditor:
    role: eng-18
    exec_on: eng-18
    box: BoxE
    score: 5
  blind_critic:
    role: eng-16
    exec_on: eng-17
    box: BoxE
    score: 5
experimental_model: human_clinical
---

## 0. One-Sentence Insight & The Trick

- **One-Sentence Insight:** Genome-wide polygenic scores (GPS) built from large GWAS summary statistics and a Bayesian shrinkage algorithm (LDPred) can identify 8.0% of the population at ≥3-fold increased risk for coronary artery disease—a prevalence 20-fold higher than the carrier frequency of rare monogenic mutations conferring comparable risk [s:002].
- **The Trick:** Instead of searching for rare high-penetrance mutations in single genes, the authors aggregate millions of common variants of small individual effect into a single weighted score, then exploit the extreme right tail of the normally distributed GPS to isolate a subgroup whose combined polygenic burden rivals monogenic-level risk [s:004][s:010].
- **Counterfactual:** Without the scale of modern GWAS (e.g., 60,801 CAD cases and 123,504 controls) and the LDPred algorithm's ability to shrink effect sizes across correlated variants, the score would lack the precision needed to push the top percentile's risk above 3-fold [s:005][s:042].

## 1. What Was the Problem?

Most common diseases—coronary artery disease, atrial fibrillation, type 2 diabetes, inflammatory bowel disease, and breast cancer—have a strong genetic component, but that component is overwhelmingly polygenic rather than monogenic [s:004]. Rare monogenic mutations (e.g., familial hypercholesterolemia in 0.4% of the population conferring up to 3-fold CAD risk) are clinically actionable but identify only a tiny fraction of at-risk individuals [s:003]. The vast majority of disease occurs in people without such mutations [s:003]. A key public health need is to identify high-risk individuals for enhanced screening or preventive therapies, but no prior method could use polygenic predictors to identify individuals at risk comparable to monogenic mutations [s:002][s:004]. The challenge was whether a genome-wide polygenic score could stratify the population into subgroups with risk approaching or exceeding that of rare monogenic mutations [s:006].

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)

Previous attempts to create GPS had only limited success, identifying just 20% of a population at 1.4-fold increased risk—far below clinical utility [s:005]. Three bottlenecks blocked progress: (i) early GWAS were too small, yielding imprecise effect estimates for individual variants; (ii) computational methods for building GPS were inadequate; and (iii) large datasets for validation and testing were unavailable [s:005]. Without precise per-variant weights, summing thousands of noisy effect estimates produced a score whose discriminative capacity (AUC) was too low to isolate a high-risk tail. The field lacked both the statistical power from large GWAS and the algorithmic sophistication to handle linkage disequilibrium across millions of correlated variants [s:005].

## 3. What Solution Worked

The authors developed GPS for five diseases using two strategies: (1) a pruning-and-thresholding method producing 24 candidate scores per disease, and (2) the LDPred Bayesian algorithm producing 7 candidate scores per disease, varying the tuning parameter ρ (the assumed fraction of causal variants) across values from 1 down to 0.001 [s:007][s:025][s:026]. The best GPS for each disease was selected by maximizing AUC in a UK Biobank Phase 1 validation set of 120,280 participants, then confirmed in an independent Phase 2 testing set of 288,978 participants [s:008]. For CAD, the best predictor (GPSCAD) used 6,630,150 variants with LDPred (ρ = 0.001) and achieved AUC of 0.81 in both validation and testing [s:009][s:042]. The score identified 8.0% of the population at ≥3-fold CAD risk, 2.3% at ≥4-fold, and 0.5% at ≥5-fold [s:011]. Across all five diseases, 19.8% of participants were at ≥3-fold increased risk for at least one disease [s:019].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)

1. **GWAS summary statistics** from large discovery studies (e.g., 60,801 CAD cases; 123,504 controls) were combined with a linkage disequilibrium reference panel of 503 European samples from 1000 Genomes phase 3 [s:024][s:042].
2. **LDPred** computed a posterior mean effect size for each variant using a Gaussian prior and shrinkage based on LD correlations, with ρ controlling the fraction of causal variants [s:025].
3. **Pruning and thresholding** formed LD-based clumps around index SNPs below a p-value threshold, selecting one representative SNP per clump and weighting by log-odds betas [s:026].
4. **31 candidate GPS** per disease were scored in the UK Biobank Phase 1 validation set (120,280 participants) by multiplying genotype dosage by variant weight and summing across all variants using PLINK2 [s:027][s:028].
5. **Best GPS selected** by maximal AUC in a logistic regression adjusting for age, sex, ancestry principal components, and genotyping array [s:029].
6. **Independent testing** in UK Biobank Phase 2 (288,978 participants) confirmed nearly identical discriminative capacity [s:008][s:009].
7. **Risk stratification** compared progressively more extreme tails of the GPS distribution to the remainder using logistic regression, identifying the fraction of the population at ≥3-, ≥4-, and ≥5-fold risk [s:036].
8. **Generalization** across five diseases showed sharp risk increases in the right tail: 6.1% at ≥3-fold for atrial fibrillation, 3.5% for type 2 diabetes, 3.2% for inflammatory bowel disease, and 1.5% for breast cancer [s:002][s:014][s:015][s:016][s:017].

## 5. Concrete Walkthrough / Core Equation

The core GPS calculation is a weighted sum of genotype dosages: for individual *i*, GPS_i = Σ_j (dosage_ij × β_j), where dosage_ij ∈ {0, 1, 2} is the count of risk alleles at variant *j* and β_j is the log-odds effect size from the discovery GWAS [s:023][s:028]. Below is a deterministic numpy verification of this linear scoring identity using a toy example with 4 variants and 3 individuals [d:toy_check].

```python
# [d:toy_check]
import numpy as np

# Three individuals, three SNP dosages (0, 1, or 2 copies of effect allele)
dosage_A = np.array([1, 0, 2])
dosage_B = np.array([0, 1, 1])
dosage_C = np.array([2, 2, 0])

# GWAS-derived log-odds effect sizes (β per allele)
beta = np.array([0.30, -0.15, 0.45])

# Compute GPS for each individual via dot product
gps_A = np.dot(dosage_A, beta)
gps_B = np.dot(dosage_B, beta)
gps_C = np.dot(dosage_C, beta)

# Confirm linearity: GPS of sum-of-dosages equals sum-of-GPS
assert np.isclose(np.dot(dosage_A + dosage_B, beta), gps_A + gps_B)

# Confirm each GPS matches manual weighted sum
assert np.isclose(gps_C, 2*0.30 + 2*(-0.15) + 0*0.45)

print(f"GPS_A={gps_A:.2f}, GPS_B={gps_B:.2f}, GPS_C={gps_C:.2f} — all checks passed")
```

The identity GPS_i = Σ_j dosage_ij × β_j is exact and deterministic, confirming that the polygenic score is a simple linear combination of genotype dosages weighted by GWAS-derived log-odds effect sizes [d:toy_check][s:028].

## 6. Verification & Where It Breaks

**Verification tier:** The GPS was validated in UK Biobank Phase 1 (120,280 participants) and tested in an independent Phase 2 set (288,978 participants), with AUC nearly identical between sets (e.g., CAD: 0.81 in both) [s:008][s:009]. Disease ascertaintments used composite definitions from self-report, ICD-9/ICD-10 codes, and OPCS-4 procedure codes [s:032][s:033][s:034][s:035]. A sensitivity analysis removing one individual per pair of related individuals (kinship coefficient > 0.0442) confirmed similar results in 222,529 of 288,978 participants [s:031].

**Where it breaks:** The GPS was derived and tested exclusively in individuals of primarily European ancestry; because allele frequencies, linkage disequilibrium patterns, and effect sizes vary with ancestry, the specific GPS will not have optimal predictive power for other ethnic groups [s:022]. The UK Biobank population tended to be healthier than the general population, which may deflate absolute disease prevalence estimates, though relative risk stratification is expected to generalize [s:018]. The high GPS identifies risk but does not reflect a single underlying mechanism—it captures the combined influence of multiple pathways, which complicates mechanism-based therapeutic targeting [s:020]. Finally, risk communication and equitable access across populations remain unresolved challenges [s:021][s:022].
