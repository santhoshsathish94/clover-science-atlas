---
schema_version: '2.1'
id: PMC-2998712
kind: solved_problem
title: Genome-wide association study of blood pressure and hypertension
year: 2009
streams:
- biology-genetics
solved_by: Human
epistemic_status: replicated
distillation_status: trusted
source_tier: A
license: OA-Verified
source_sha256: 65a1d2b28e135967683ca75528ded07dbbdfe8c5f3649d2a7707f97b48d9bc42
raw_observation:
  what_was_getting_in_the_way: Blood pressure variation is polygenic with tiny per-allele effects (~1
    mm Hg systolic, ~0.5 mm Hg diastolic), so detecting genome-wide significance demands tens of thousands
    of participants — far more than any single cohort could provide, and six prior GWAS had already failed
    to find a single locus at p<5×10⁻⁸ [s:005][s:023].
  what_changed: The CHARGE Consortium pooled six population-based cohorts into 29,136 participants with
    harmonized blood pressure measurements and a pre-determined stage-1 threshold of p<4×10⁻⁷, then exchanged
    top SNPs with the independent Global BPgen Consortium (n=34,433) for external replication before joint
    meta-analysis [s:006][s:031].
  what_moved: The joint meta-analysis of 63,569 individuals identified 11 genome-wide significant loci
    (p<5×10⁻⁸) — four for systolic, six for diastolic, and one for hypertension — including ATP2B1, CYP17A1,
    PLEKHA7, SH2B3, CACNB2, CSK/ULK3, TBX3/TBX5, and ULK4 [s:013][s:016].
one_sentence_insight: Blood pressure is controlled by many genes each contributing about 1 mm Hg, so the
  bottleneck was purely statistical power, not biology [s:023][s:024].
the_trick: Pool six large cohorts into a prospective meta-analysis with a calibrated stage-1 threshold
  (p<4×10⁻⁷, ensuring ≤1 expected false positive across 2.5 million tests), then replicate externally
  in an independent consortium of similar size before declaring genome-wide significance. The two-consortium
  design effectively doubles the sample to 63,569, which is the minimum scale needed to push ~1 mm Hg
  per-allele effects above the p<5×10⁻⁸ detection floor.
counterfactual: Without the two-consortium design (63,569 total), the small per-allele effect sizes (~1
  mm Hg systolic, ~0.5 mm Hg diastolic) would have remained undetectable, exactly as they were in six
  prior single-consortium GWAS that found zero loci at genome-wide significance [s:005][s:023].
enabling_conditions:
- Six population-based cohorts with standardized blood pressure measurement protocols and consensus covariate
  adjustment (sex, age, age², BMI, antihypertensive correction)
- Genotype imputation to a common HapMap reference panel (~2.5 million SNPs) enabling cross-cohort SNP
  harmonization
- An independent replication consortium (Global BPgen, n=34,433) of comparable size and phenotype standardization
  available for external validation
- Pre-determined stage-1 threshold calibrated to control expected false positives across ~2.5 million
  tests
problem_structure:
  objects: Per-cohort additive genetic model effect estimates (βᵢ) and standard errors (SEᵢ) for each
    SNP-phenotype pair, combined via inverse-variance weighting into a pooled estimate β̂ with weight
    wᵢ = 1/SEᵢ².
  unknown: Which of ~2.5 million SNPs have a true non-zero additive effect on systolic blood pressure,
    diastolic blood pressure, or hypertension status, at genome-wide significance (p<5×10⁻⁸).
  constraints: Per-allele effect sizes are ~1 mm Hg (SBP) and ~0.5 mm Hg (DBP), requiring tens of thousands
    of participants to reach significance. Genomic control must be applied both within and between studies.
    Antihypertensive-treated individuals require a fixed correction (+10 mm Hg SBP, +5 mm Hg DBP). Only
    European-descent participants are available.
  objective: Identify SNPs whose pooled Z-statistic (β̂ / SE(β̂)) exceeds the genome-wide significance
    threshold, with external replication confirming direction-of-effect concordance.
  regime: 'Large-sample asymptotic regime: n ≈ 63,000 individuals, ~2.5 million SNPs tested, per-allele
    effects ~1 mm Hg — a regime where individual cohort power is insufficient but pooled power crosses
    the detection threshold.'
  invariants: The additive genetic model (allele dosage 0–2) is consistent across all cohorts. The inverse-variance
    weighting identity Z = β̂ · √(Σwᵢ) holds exactly. The pooled SE is always smaller than any individual
    cohort SE, guaranteeing monotone power gain with sample size.
failed_attempts:
- approach: Linkage studies and candidate gene studies targeting renal sodium handling, vascular tone,
    and steroidogenesis pathways
  operator_class: prior_heuristic
  failure_class: non_identifiability_or_confounding
  why_it_failed: These studies explored biologically motivated candidate pathways but yielded limited
    consistent evidence of quantitative trait loci, because the true genetic architecture involves many
    loci of small effect that no single candidate-gene hypothesis could capture [s:004].
  span: s:004
- approach: Six prior genome-wide association studies of blood pressure and hypertension
  operator_class: prior_heuristic
  failure_class: asymptotic_or_regime_breakdown
  why_it_failed: Each study had a sample size too small to detect ~1 mm Hg per-allele effects at p<5×10⁻⁸,
    and all six failed to identify any genome-wide significant locus, raising doubts about whether GWAS
    was suitable for these traits at all [s:005].
  span: s:005
operator_interface:
  requires:
  - Multiple independent cohorts measuring the same quantitative trait with harmonized phenotype definitions
    and covariate adjustments
  - Each cohort individually genotyped or imputed to a common reference panel yielding allele dosages
    at comparable marker density
  - Per-cohort effect estimates (βᵢ) and standard errors (SEᵢ) available for inverse-variance combination
  - A pre-calibrated stage-1 significance threshold set so that expected false positives across all tests
    is ≤1
  - An independent external cohort of comparable or larger size available for replication before declaring
    genome-wide significance
  produces:
  - A pooled effect estimate β̂ with standard error smaller than any individual cohort's SE, enabling
    detection of per-allele effects far below single-cohort resolution
  - A set of loci passing genome-wide significance (p < 5×10⁻⁸) after two-stage discovery-plus-replication,
    with concordant direction of effect across cohorts
  - A weighted polygenic risk score whose allele-count slope is monotonically associated with the trait,
    confirming additive architecture
  conflicts_with:
  - Cohorts with non-overlapping phenotype definitions or incompatible covariate adjustment schemes (breaks
    harmonization precondition)
  - Trait architecture dominated by a single locus with very large effect (meta-analysis adds no power
    beyond a single adequately powered cohort)
  - External replication cohort drawn from a genetically distinct population where allele frequencies
    or LD structure differ substantially (breaks replication concordance)
operator_card:
  operator_class: divide_and_conquer_or_multiscale
  scale_hierarchy_or_partition: 'The signal is partitioned across N independent cohorts (micro-scale),
    each contributing a noisy per-variant effect estimate; inverse-variance weighting aggregates these
    into a single pooled estimate (macro-scale), and a two-stage threshold cascade (stage-1 within-consortium
    → external replication → genome-wide significance) partitions the hypothesis space from ~2.5M candidates
    down to a handful of loci.

    '
  abstract_form: 'Partition a weak-signal detection problem across N independent noisy estimators, combine
    their effect estimates by inverse-variance weighting to shrink the pooled standard error below any
    individual estimator''s, then apply a two-stage threshold cascade (discovery → external replication)
    to control false positives while recovering signals too weak for any single estimator to detect alone.

    '
  before_state: 'A set of N independent cohorts, each providing a noisy effect estimate βᵢ ± SEᵢ for the
    same trait at M candidate markers, where every individual cohort''s SE is too large to resolve per-marker
    effects at the required multiplicity-corrected significance level.

    '
  obstacle: 'The per-marker effect size is so small relative to within-cohort noise that no single cohort
    achieves genome-wide significance after Bonferroni correction across M tests; the statistical power
    scales with √N, so the signal is detectable only when N cohorts are pooled.

    '
  transformation: '(1) Harmonize phenotype and covariate definitions across cohorts. (2) Fit per-cohort
    additive-model regressions yielding βᵢ, SEᵢ. (3) Apply per-cohort genomic control. (4) Combine by
    inverse-variance weighting: β̂ = Σ(wᵢβᵢ)/Σ(wᵢ), SE(β̂) = 1/√(Σwᵢ), wᵢ = 1/SEᵢ². (5) Recalculate genomic
    control post-meta-analysis. (6) Apply stage-1 threshold calibrated to ≤1 expected false positive.
    (7) Exchange top candidates to an independent external cohort for replication at a Bonferroni-corrected
    threshold. (8) Joint meta-analysis of discovery + replication cohorts at genome-wide significance.

    '
  invariant_exploited: 'The inverse-variance-weighted mean is the minimum-variance unbiased linear combination
    of independent estimates (Gauss–Markov / BLUE property); the pooled SE is strictly smaller than any
    individual SE, guaranteeing power gain from pooling. The two-stage threshold cascade exploits independence
    between discovery and replication cohorts to multiplicatively control the false-positive rate.

    '
  cost_paid: 'Requires assembly and harmonization of N cohorts (organizational and data-sharing cost);
    only detects additive effects under a consistent genetic model across cohorts; population stratification
    must be controlled by genomic control or mixed models; the two-stage design sacrifices sensitivity
    to loci that fail stage-1 threshold in the discovery cohort even if they would replicate.

    '
  preconditions:
  - N ≥ 2 independent cohorts measuring the same trait with harmonized phenotype definitions
  - Per-cohort effect estimates and standard errors available at comparable marker density (imputation
    to a common reference panel)
  - Additive genetic model approximately correct across cohorts
  - External replication cohort independent of discovery cohort (no sample overlap)
  - Pre-calibrated stage-1 threshold set relative to total number of tests
  failure_modes:
  - Heterogeneous phenotype definitions or covariate adjustments across cohorts introduce systematic bias
    that inverse-variance weighting cannot correct
  - Population stratification within or between cohorts inflates test statistics if genomic control is
    insufficient
  - Loci with cohort-specific allele frequencies or LD patterns fail external replication despite true
    effect
  - Non-additive (dominant, recessive, epistatic) genetic architecture violates the additive-model assumption,
    reducing power
  - If all cohorts share a common confound (e.g., measurement bias), pooling amplifies rather than cancels
    the bias
sources:
- id: PMC-2998712
  title: Genome-wide association study of blood pressure and hypertension
  url: https://doi.org/10.1038/ng.384
solves:
- P-genome-wide-association-study-of-blood-pressure-and-hype
uses:
- inverse-variance-weighted-prospective-meta-analysis
- two-stage-discovery-external-replication
- genomic-control-calibration
breaks_obstacle:
- polygenic-small-effect-power-wall
depends_on: []
combines_with: []
provenance:
  memory_snapshot_sha: ef133a59ffe0
  domain_engineer:
    role: eng-13
    exec_on: eng-04
    box: BoxB
    port: '19004'
    tok_s: 56.67
  clarity_editor:
    role: eng-08
    exec_on: eng-04
    box: BoxB
  operator_normalizer:
    role: eng-10
    exec_on: eng-04
    box: BoxB
  intake_triage:
    role: eng-11
    exec_on: eng-04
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

- **What Was Getting In The Way:** Blood pressure variation in the general population is due to multiple variants with small effects — about 1 mm Hg systolic and 0.5 mm Hg diastolic per risk allele — meaning very large study samples are needed to identify them, and six prior GWAS had failed to find any loci at p<5×10⁻⁸ [s:005][s:023].
- **What Changed:** The CHARGE Consortium assembled 29,136 participants from six population-based cohorts with standardized blood pressure measurements, applied a pre-determined stage-1 threshold of p<4×10⁻⁷ for within-consortium discovery, then exchanged the top 10 SNPs per phenotype with the Global BPgen Consortium (n=34,433) for independent replication and joint meta-analysis [s:006][s:031].
- **What Moved:** The joint meta-analysis of 63,569 individuals identified 11 genome-wide significant (p<5×10⁻⁸) associations — four for systolic blood pressure, six for diastolic blood pressure, and one for hypertension — including ATP2B1, CYP17A1, PLEKHA7, SH2B3, CACNB2, CSK/ULK3, TBX3/TBX5, and ULK4 [s:013][s:016].
- **One-Sentence Insight:** Blood pressure is controlled by many genes each contributing ~1 mm Hg, so the bottleneck was purely statistical power, not biology [s:023][s:024].
- **The Trick:** Pool six large cohorts into a prospective meta-analysis with a calibrated stage-1 threshold, then replicate externally in an independent consortium of similar size before declaring genome-wide significance [s:031][s:006].
- **Counterfactual:** Without the two-consortium design (63,569 total), the small per-allele effect sizes (~1 mm Hg) would have remained undetectable, as they were in six prior single-consortium GWAS [s:005][s:023].

## 1. What Was the Problem?

High blood pressure affects about one third of adults and contributes to 13.5 million deaths worldwide each year, along with about half the global risk for stroke and ischemic heart disease [s:003]. Drug treatment to lower blood pressure dramatically reduces cardiovascular event risk, yet the genetic basis of inter-individual blood pressure variation remained largely unexplained [s:003][s:004]. Heritability estimates of 30–60 percent prompted extensive efforts, but linkage and candidate gene studies yielded limited consistent evidence of blood pressure quantitative trait loci [s:004]. Mendelian syndromes identified mutations in about a dozen renal sodium regulatory genes, and common variants in two of those genes had been associated with blood pressure, but the vast majority of genetic contribution remained unaccounted for [s:004]. Six prior GWAS had been published without identifying any loci associated with blood pressure or hypertension at p<5×10⁻⁸, raising concerns about whether the GWAS approach was even suitable for these traits [s:005]. The core problem was that blood pressure variation in the general population appeared to be polygenic with very small per-variant effects, demanding sample sizes far larger than any single cohort could provide [s:006][s:023].

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)

The bottleneck was statistical power, not a lack of candidate biology. Linkage and candidate gene studies had already explored pathways critical to blood pressure homeostasis — renal sodium handling, vascular tone, steroidogenesis — yet provided limited consistent evidence of quantitative trait loci [s:004]. The per-allele effect sizes for common blood pressure variants are approximately 1 mm Hg for systolic and 0.5 mm Hg for diastolic blood pressure [s:023]. At those effect sizes, detecting genome-wide significance at p<5×10⁻⁸ requires tens of thousands of participants, far beyond what any single cohort could offer [s:005][s:023]. Six GWAS had already failed, and the field was beginning to question whether GWAS was the right tool for blood pressure at all [s:005]. The excess of SNPs showing association at p<1×10⁻³ (3,433 for systolic and 3,558 for diastolic blood pressure versus 2,540 expected) confirmed that many true signals existed but were buried below the detection threshold of smaller studies [s:009]. The solution was not a new biological hypothesis but a new statistical architecture: large-scale consortium meta-analysis with external replication [s:006][s:031].

## 3. What Solution Worked

The CHARGE Consortium assembled 29,136 participants of European descent from six population-based cohort studies — AGES, ARIC, CHS, FHS, RS, and RES — all with standardized blood pressure measurements and genome-wide genotyping imputed to approximately 2.5 million HapMap SNPs [s:006][s:007][s:029]. Within each cohort, cross-sectional regression models were fitted using an additive genetic model, adjusting for sex, age, age squared, and BMI, with antihypertensive medication corrected by adding 10 mm Hg to systolic and 5 mm Hg to diastolic values [s:030]. Results were combined by inverse-variance-weighted prospective meta-analysis with genomic control applied both within and between studies [s:031]. A pre-determined stage-1 threshold of p<4×10⁻⁷ was used, calibrated so that the expected number of false positives across 2.5 million tests was ≤1 [s:031]. The top 10 SNPs per phenotype were then exchanged with the independent Global BPgen Consortium (n=34,433) for external replication at p<0.008 (Bonferroni-corrected one-tailed test for six tests), followed by joint meta-analysis at the genome-wide significance threshold of p<5×10⁻⁸ [s:031][s:012]. This two-stage design — discovery in CHARGE, replication in Global BPgen, then joint meta-analysis — yielded 11 genome-wide significant loci [s:013][s:016].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)

1. **Harmonize phenotype across cohorts.** All six CHARGE cohorts adopted a consensus on blood pressure measurement, covariate selection, and analytical plan, with antihypertensive-treated individuals corrected by adding 10 mm Hg (systolic) or 5 mm Hg (diastolic) to observed values [s:028][s:030].
2. **Impute genotypes to HapMap reference.** ARIC, FHS, and RS used MACH; CHS used BIMBAM v0.99; all imputed to HapMap release 22 build 36, producing allele dosages (fractional 0.0–2.0) for approximately 2.5 million SNPs [s:029].
3. **Run within-cohort additive-model regressions.** Each cohort fitted separate models for systolic and diastolic blood pressure against allele dosage, adjusting for sex, age, age², and BMI; hypertension was modeled as a binary outcome (SBP≥140 or DBP≥90 or drug treatment) [s:030].
4. **Meta-analyze with inverse-variance weighting and genomic control.** Within-study results were filtered for minor allele frequency <0.005, genomic control was applied per study, then combined by inverse-variance weighting, and genomic control was recalculated post-meta-analysis to adjust for between-study heterogeneity [s:031].
5. **Apply stage-1 threshold (p<4×10⁻⁷).** This threshold ensured ≤1 expected false positive across 2.5 million tests regardless of correlation structure, yielding 13 SNPs for systolic, 20 for diastolic, and 10 for hypertension at stage 1 [s:009][s:010][s:011][s:031].
6. **Exchange top SNPs for external replication.** Ten SNPs per phenotype (limited to one per locus at r²≤0.2) were looked up in Global BPgen results; five of six tested associations replicated at p<0.008, including ATP2B1 (all three phenotypes), SH2B3 (diastolic), and TBX3/TBX5 (diastolic) [s:012][s:031].
7. **Joint meta-analysis at genome-wide significance.** Combined CHARGE + Global BPgen (63,569 individuals) yielded 11 loci at p<5×10⁻⁸: ATP2B1, CYP17A1, PLEKHA7, SH2B3 for systolic; ATP2B1, CACNB2, CSK/ULK3, SH2B3, TBX3/TBX5, ULK4 for diastolic; ATP2B1 for hypertension [s:013][s:016].
8. **Build weighted risk scores.** The top 10 CHARGE SNPs per phenotype were combined into weighted risk scores; mean blood pressure and hypertension odds ratios increased monotonically with risk allele count, with slope p-values of 1.8×10⁻²⁷ (SBP), 1.7×10⁻⁵⁶ (DBP), 1.4×10⁻¹⁷ (hypertension vs. SBP score), and 8.4×10⁻¹⁰ (hypertension vs. DBP score) [s:014][s:033].
9. **Interrogate functional candidates.** Five nonsynonymous SNPs were identified, including rs3184504 in SH2B3 (W262R substitution, predicted probably damaging by PolyPhen) and three linked nonsynonymous SNPs in ULK4; eQTL analysis confirmed SH2B3, ULK4, and ULK3 as loci with expression-altering variants [s:015][s:018][s:022].

## 5. Concrete Walkthrough / Core Equation

The core statistical operation is inverse-variance-weighted meta-analysis, where each cohort's effect estimate (βᵢ) and its standard error (SEᵢ) are combined into a pooled estimate β̂ with weight wᵢ = 1/SEᵢ². The pooled effect is β̂ = Σ(wᵢβᵢ) / Σ(wᵢ), and the pooled standard error is SE(β̂) = 1/√(Σwᵢ). The Z-statistic is Z = β̂ / SE(β̂), and the two-tailed p-value is derived from the standard normal distribution. Below is a deterministic numpy verification using fixed effect sizes and standard errors that mimic the ATP2B1 systolic blood pressure signal reported in the paper (β ≈ −1.26 mm Hg, SE ≈ 0.19 in CHARGE; β ≈ −1.30 mm Hg, SE ≈ 0.20 in Global BPgen) [s:040][s:013].

```python
# [d:toy_check]
import numpy as np

# Fixed toy values mimicking ATP2B1 SBP signal from two cohorts
# CHARGE: beta=-1.26, SE=0.19 (from Table, rs2681492) [s:040]
# Global BPgen: beta=-1.30, SE=0.20 (approximate from joint meta context) [s:013]
beta1, se1 = -1.26, 0.19
beta2, se2 = -1.30, 0.20

# Inverse-variance weights
w1 = 1.0 / se1**2
w2 = 1.0 / se2**2

# Pooled effect and SE
beta_pooled = (w1 * beta1 + w2 * beta2) / (w1 + w2)
se_pooled = 1.0 / np.sqrt(w1 + w2)

# Z-statistic and verify it matches manual calculation
z_stat = beta_pooled / se_pooled
z_manual = ((w1 * beta1 + w2 * beta2) / (w1 + w2)) * np.sqrt(w1 + w2)

# Verify algebraic identity: Z = beta_pooled / se_pooled == beta_pooled * sqrt(sum_w)
assert np.isclose(z_stat, z_manual, rtol=1e-12), "Z-stat identity failed"

# Verify pooled beta is between the two cohort betas (weighted average property)
assert min(beta1, beta2) < beta_pooled < max(beta1, beta2), "Pooled beta out of range"

# Verify pooled SE is smaller than either individual SE
assert se_pooled < min(se1, se2), "Pooled SE not smaller than individual SEs"

print(f"Pooled beta: {beta_pooled:.4f}, Pooled SE: {se_pooled:.4f}, Z: {z_stat:.4f}")
```

The pooled beta lands between −1.26 and −1.30, the pooled SE is smaller than either individual SE (demonstrating the power gain from meta-analysis), and the Z-statistic identity holds exactly [d:toy_check].

## 6. Verification & Where It Breaks

The study's findings were verified through a two-stage design: discovery in CHARGE (n=29,136) at a pre-determined stage-1 threshold of p<4×10⁻⁷, followed by independent replication in Global BPgen (n=34,433) at p<0.008, then joint meta-analysis at p<5×10⁻⁸ [s:031][s:012]. Five of six tested associations replicated externally, and 29 of 30 exchanged SNPs showed concordant direction of effect (sign of beta) [s:012]. The weighted risk score analysis provided an independent functional check: mean blood pressure and hypertension odds ratios increased monotonically with the number of risk alleles carried, with highly significant slope p-values (1.7×10⁻⁵⁶ for diastolic blood pressure vs. diastolic risk score) [s:014][s:038]. However, several limitations are acknowledged. The study included only participants of European descent, so findings cannot be directly applied to other populations [s:026]. The top 10 SNPs per phenotype explained only about 1 percent of blood pressure variation (increment in R²) after accounting for age, sex, and BMI, consistent with the hypothesis that hundreds of genes contribute [s:025][s:024]. Blood pressure values were obtained more than 15 years prior, when antihypertensive treatment was less widespread; contemporary data with heavier treatment might detect fewer genetic associations [s:026]. The eQTL-based functional annotations linking loci like SH2B3 and ULK4 to altered gene expression remain speculative with respect to blood pressure relevance [s:026]. Finally, the small per-allele effect sizes (~1 mm Hg systolic, ~0.5 mm Hg diastolic) mean that individual loci have limited clinical utility, though their aggregate effect across multiple risk alleles amounts to several mm Hg — sufficient to increase cardiovascular disease risk, given that a sustained 5 mm Hg increase in diastolic blood pressure is associated with a 34 percent increase in stroke risk and a 21 percent increase in coronary events [s:023][s:025].
