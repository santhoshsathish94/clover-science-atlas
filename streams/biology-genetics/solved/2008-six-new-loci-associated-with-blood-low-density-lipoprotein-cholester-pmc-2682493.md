---
schema_version: '2.1'
id: PMC-2682493
kind: solved_problem
title: Six new loci associated with blood low-density lipoprotein cholesterol, high-density
  lipoprotein cholesterol or triglycerides in humans
year: 2008
streams:
- biology-genetics
solved_by: Human
epistemic_status: replicated
distillation_status: trusted
source_tier: A
license: OA-Verified
source_sha256: bd93333d03dfbe28a4d376cf3263a13a9c6edc96db13bb63185c7b5dbab1c39f
one_sentence_insight: Six previously unknown genomic loci containing common noncoding
  DNA variants are reproducibly associated with blood LDL cholesterol, HDL cholesterol,
  or triglyceride levels at genome-wide significance.
the_trick: A three-stage pipeline—initial genome-wide scan in a modest cohort, a cross-study
  meta-analysis that pooled ~2.2 million SNPs across 8,816 individuals, and a large
  targeted replication in up to 18,554 independent participants—amassed enough statistical
  power to push modest per-allele effects past the P < 5 × 10⁻⁸ threshold. Functional
  follow-up in 60 human liver samples then linked one locus (1p13) to SORT1 transcript
  levels, providing a molecular anchor for at least one new signal.
counterfactual: Without the combined meta-analysis and large replication cohorts,
  the modest per-allele effect sizes (e.g., −0.16 s.d. for the 1p13 LDL locus) would
  likely have fallen below genome-wide significance in any single small sample, leaving
  these loci undetected. The inverse relationship between allele frequency and effect
  size (r = −0.49) means the most impactful loci tend to be the rarest and hardest
  to power for individually.
enabling_conditions:
- Large independent replication cohorts (up to 18,554 participants) enabling fixed-effects
  meta-analysis across discovery and replication stages
- Cross-study meta-analysis pooling three GWAS datasets (DGI, FUSION, SardiNIA) to
  reach ~2.2 million tested SNPs in 8,816 individuals
- Rigorous genotyping quality control (Hardy-Weinberg equilibrium filtering, call-rate
  thresholds >90%, error rate <0.7%)
- Multi-cohort design with independent ancestry-matched samples to avoid winner's-curse
  inflation
- Liver transcriptome data from 60 human samples enabling eQTL-style functional follow-up
  at lead SNPs
problem_structure:
  objects: Common single-nucleotide polymorphisms (SNPs) genotyped across the human
    genome, each associated with quantitative blood-lipid traits (LDL cholesterol,
    HDL cholesterol, triglycerides) measured in standard deviation units per minor
    allele copy.
  unknown: Which genomic loci harbor common variants that reproducibly shift lipid-trait
    means, the per-allele effect sizes in s.d. units, and—where possible—the causal
    gene and molecular mechanism at each locus.
  constraints: Genome-wide significance threshold P < 5 × 10⁻⁸ must be met; all discovery
    and replication samples are of self-reported European ancestry; each candidate
    SNP is noncoding so causal variants and genes are not directly observable; Hardy-Weinberg
    equilibrium and call-rate filters exclude low-quality markers.
  objective: Identify new loci whose minor-allele dosage produces a statistically
    significant, reproducible shift in at least one lipid trait, quantify the per-allele
    effect size, and—where feasible—link the locus to a candidate causal gene via
    expression data.
  regime: Finite-sample regime with modest per-allele effects (0.05–0.16 s.d.) requiring
    thousands of participants to achieve genome-wide significance; discovery cohorts
    of ~2,758 individuals are underpowered alone, necessitating meta-analysis and
    replication totaling ~30,000 participants.
  invariants: Allele frequencies and effect sizes are stable across independent European-ancestry
    cohorts; an inverse correlation (r = −0.49, P = 0.01) between minor-allele frequency
    and absolute effect size holds across 23 associations, consistent with evolutionary
    constraint on large-effect alleles.
failed_attempts:
- approach: Single-cohort genome-wide association study (DGI alone, n = 2,758)
  operator_class: prior_heuristic
  failure_class: asymptotic_or_regime_breakdown
  why_it_failed: The DGI cohort of 2,758 individuals lacked sufficient statistical
    power to detect loci with modest per-allele effects at genome-wide significance,
    leaving many true associations below the P < 5 × 10⁻⁸ threshold.
  span: s:025
- approach: Prior GWAS evidence for LDLR, HMGCR, and LIPG loci
  operator_class: prior_heuristic
  failure_class: asymptotic_or_regime_breakdown
  why_it_failed: Three loci (LDLR, HMGCR, LIPG) had suggestive but not definitive
    evidence from earlier smaller studies, meaning they could not clear the genome-wide
    significance bar of P < 5 × 10⁻⁸ in the available sample sizes.
  span: s:004
- approach: Functional annotation of noncoding associated SNPs to causal genes
  operator_class: prior_heuristic
  failure_class: non_identifiability_or_confounding
  why_it_failed: Each of the six newly identified associated SNPs is noncoding, making
    it unclear what the causal variants or even the causal genes are; at five of six
    new loci, lipid-associated SNPs showed no effect on expression of local genes
    in 60 human liver samples (P > 0.05), leaving the molecular mechanism unidentified.
  span: s:017
operator_interface:
  requires:
  - A discovery cohort with genome-wide variant density sufficient to nominate candidate
    loci above a lenient threshold
  - At least one independent replication cohort sharing phenotype measurement scale
    but disjoint in genotype
  - A fixed-effects meta-analysis framework assuming homogeneous per-allele effect
    direction and magnitude across cohorts
  - A functional follow-up tissue or system where local transcript levels can be assayed
    for conditioning analysis
  produces:
  - A set of loci each individually verified at genome-wide significance (P < 5 ×
    10⁻⁸) via combined discovery-plus-replication evidence
  - Per-allele effect sizes in standardized units with quantified variance explained
    per locus
  - For a subset of loci, a ranked candidate causal gene identified by conditional
    transcript-level association
  conflicts_with:
  - Cohorts with substantially different ancestry or allele-frequency spectra where
    effect sizes or linkage patterns diverge, breaking the fixed-effects homogeneity
    assumption
  - Loci whose causal variants act through long-range regulatory elements far from
    the associated SNP, where local conditioning analysis cannot resolve the causal
    gene
operator_card:
  operator_class: divide_and_conquer_or_multiscale
  abstract_form: 'Partition a high-dimensional hypothesis-testing problem into a low-power
    discovery stage that generates candidate signals above a lenient threshold, a
    meta-analytic aggregation stage that pools evidence across independent samples
    to boost effective power, and a targeted replication stage that filters false
    positives by re-testing only the nominated candidates in fresh independent data,
    thereby decomposing an intractable single-stage detection problem into three tractable
    stages with complementary error profiles.

    '
  before_state: 'A large hypothesis space (millions of candidate markers) tested against
    a quantitative phenotype in a single sample of limited size, where true signals
    with modest per-unit effect fall below the significance threshold due to insufficient
    statistical power, and where no independent data exist to distinguish true from
    spurious associations.

    '
  obstacle: 'The per-sample statistical power to detect modest-effect signals scales
    with sample size, so any single cohort of feasible size leaves a large fraction
    of true signals below the genome-wide significance bar; simultaneously, relaxing
    the threshold to capture these signals inflates the false-positive rate, creating
    a power-versus-false-discovery tradeoff that cannot be resolved within a single
    dataset.

    '
  transformation: '(1) Run a discovery scan at a lenient threshold to nominate a candidate
    set. (2) Pool discovery results with additional independent datasets via fixed-effects
    variance-weighted meta-analysis, increasing effective sample size and thus power.
    (3) Genotype only the nominated candidates in a large independent replication
    cohort and combine evidence across all stages, applying a strict genome-wide threshold
    to the combined result. Optionally, (4) apply a conditioning analysis in a functional
    tissue to rank candidate causal elements within each confirmed locus by testing
    whether the associated marker remains significant after conditioning on neighboring
    molecular phenotypes.

    '
  invariant_exploited: 'Independence of genotype across cohorts ensures that false-positive
    signals in the discovery stage are uncorrelated with genotypes in the replication
    stage, so the probability of a spurious signal surviving both stages is the product
    of two small probabilities (multiplicative error suppression). The inverse relationship
    between allele frequency and effect size (r ≈ −0.49) provides a prior that true
    loci tend to have modest per-allele effects, justifying the multi-stage design
    over a single ultra-conservative threshold.

    '
  cost_paid: 'Requires access to multiple independent cohorts with overlapping phenotype
    measurements, multiplying the experimental and genotyping cost by the number of
    cohorts. The meta-analytic aggregation assumes effect-size homogeneity across
    cohorts; if cohorts differ in ancestry, environment, or phenotype measurement,
    the fixed-effects assumption introduces bias. The conditioning analysis for causal-gene
    identification requires a relevant tissue with sufficient sample size for transcript
    quantification, which may not be available.

    '
  preconditions:
  - A quantitative phenotype measurable consistently across all cohorts on a comparable
    scale
  - Genotype data at sufficient marker density in the discovery cohort to capture
    linkage-disequilibrium signals
  - At least one fully independent replication cohort with disjoint individuals but
    overlapping phenotype definition
  - A significance threshold calibrated to the total number of independent tests (genome-wide)
    applicable to the combined evidence
  failure_modes:
  - If all cohorts share a common confounding structure (e.g., population stratification),
    false positives replicate across stages, defeating the independence assumption
  - If the true effect size is extremely small relative to sample size, even the combined
    meta-analysis lacks power, and the locus remains undetected (missing heritability)
  - If the causal variant is in strong linkage disequilibrium with the tested marker
    but the marker itself is not causal, the conditioning analysis may incorrectly
    rank a non-causal gene as causal
  - Cross-ancestry replication may fail if allele frequencies or linkage-disequilibrium
    patterns differ substantially between cohorts, as observed when only 2 of 6 loci
    replicated in a multiethnic sample
sources:
- id: PMC-2682493
  title: Six new loci associated with blood low-density lipoprotein cholesterol, high-density
    lipoprotein cholesterol or triglycerides in humans
  url: https://doi.org/10.1038/ng.75
solves:
- P-six-new-loci-associated-with-blood-low-density-lipoprote
uses:
- independent-cohort-replication
- fixed-effects-variance-weighted-meta-analysis
- conditional-expression-quantitative-trait-locus-mapping
breaks_obstacle:
- insufficient-statistical-power-for-modest-effect-loci
- noncoding-variant-causal-gene-ambiguity
depends_on: []
combines_with: []
provenance:
  memory_snapshot_sha: f9260cba9797
  domain_engineer:
    role: eng-13
    exec_on: eng-05
    box: BoxB
    port: '19005'
    tok_s: 61.96
  clarity_editor:
    role: eng-08
    exec_on: eng-05
    box: BoxB
  operator_normalizer:
    role: eng-10
    exec_on: eng-05
    box: BoxB
  intake_triage:
    role: eng-11
    exec_on: eng-04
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

- **One-Sentence Insight:** Common DNA sequence variants at six previously unknown genomic loci are reproducibly associated with blood LDL cholesterol, HDL cholesterol, and/or triglyceride concentrations, each reaching genome-wide significance at P < 5 × 10⁻⁸ [s:002][s:005].
- **The Trick:** A three-stage discovery-plus-replication design—initial genome-wide scan in 2,758 individuals from DGI, a three-study meta-analysis (~2.2 million SNPs in 8,816 individuals), and targeted replication in up to 18,554 independent participants—provided definitive statistical evidence for each new locus [s:003][s:033][s:034].
- **Counterfactual:** Without the combined meta-analysis and large replication cohorts, the modest per-allele effect sizes (e.g., −0.16 s.d. for the 1p13 LDL locus) would likely have fallen below significance thresholds in any single small sample [s:006][s:042].

## 1. What Was the Problem?

Blood concentrations of lipoproteins and lipids are heritable risk factors for cardiovascular disease, yet prior to this study only nine loci had compelling evidence for association between common variants and lipoprotein or lipid concentrations—those of APOB, APOE-APOC1-APOC4-APOC2, PCSK9, ABCA1, APOA1-APOC3-APOA4-APOA5, CETP, LIPC, LPL, and ANGPTL4 [s:004]. Three additional loci (LDLR, HMGCR, LIPG) had suggestive but not definitive evidence [s:004]. The central problem was identifying new common-variant loci that reproducibly influence LDL cholesterol, HDL cholesterol, and triglyceride levels, and then characterizing their effect sizes, genomic locations, and potential functional mechanisms [s:002][s:005]. The DGI genome-wide association study analyzed 389,878 markers in 2,758 individuals and selected an initial 196 SNPs for replication based on statistical strength [s:003].

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)

Prior genome-wide association studies for lipid traits were limited by sample size and the absence of large independent replication cohorts [s:003]. Individual studies like DGI (n = 2,758) could detect only the strongest signals, leaving many true loci underpowered [s:025]. Three loci—LDLR, HMGCR, and LIPG—had suggestive but not definitive evidence from earlier work, meaning they could not clear the genome-wide significance bar of P < 5 × 10⁻⁸ in smaller samples [s:004]. Additionally, each of the six newly identified associated SNPs is noncoding, making it unclear what the causal variants or even the causal genes are at these new loci [s:017]. The bottleneck was therefore twofold: statistical power to detect modest-effect loci, and functional annotation to move from a linked genomic interval to a causal gene and mechanism [s:017][s:019].

## 3. What Solution Worked

The solution combined three elements. First, a collaborative meta-analysis of three genome-wide association studies (DGI, FUSION, and SardiNIA) covering ~2.2 million SNPs in 8,816 individuals boosted discovery power [s:033]. Second, a large targeted replication effort tested 226 selected SNPs in up to 18,554 independent participants across three cohorts (Malmö Diet and Cancer Study cardiovascular cohort, FINRISK97, and NORDIL) [s:003][s:034]. Third, functional follow-up in 60 human liver samples examined whether lipid-associated SNPs correlated with local mRNA transcript levels, revealing that SNP rs646776 at the 1p13 locus was strongly associated with transcript concentrations of SORT1 (P = 3 × 10⁻²⁶), CELSR2 (P = 2 × 10⁻¹²), and PSRC1 (P = 3 × 10⁻¹²) [s:019][s:020]. This multi-tier strategy yielded six new loci, each with P < 5 × 10⁻⁸, plus confirmation of three previously suggestive loci (LDLR, HMGCR, LIPG) [s:004][s:005].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)

1. **Discovery scan:** DGI genotyped 389,878 markers in 2,758 individuals and selected 196 SNPs representing the top 40 independent loci for replication [s:032].
2. **Meta-analysis:** DGI results were combined with FUSION and SardiNIA data, testing ~2.2 million SNPs in 8,816 individuals, and 30 additional SNPs with P < 10⁻⁴ were selected for replication [s:033][s:034].
3. **Replication genotyping:** All 226 SNPs were genotyped in up to 18,554 participants from three independent cohorts using Sequenom MassARRAY or ABI 7900 allelic discrimination, with genotyping call rates exceeding 97% and error rate <0.7% [s:034][s:035].
4. **Fixed-effects meta-analysis:** Association evidence was summarized across discovery and replication cohorts using a fixed-effects variance-weighted meta-analysis, yielding combined P-values ranging from P = 3 × 10⁻⁸ to P = 5 × 10⁻⁴² for the six new loci [s:005][s:039].
5. **Effect-size quantification:** Each new locus showed a reproducible per-allele effect—for example, each copy of the minor allele at rs646776 (1p13) decreased LDL cholesterol by ~5–8 mg/dl, and each copy of the minor allele at rs17145738 (7q11) increased triglycerides by ~8 mg/dl [s:006][s:010].
6. **Pleiotropy detection:** Four of the six new loci were associated with multiple lipid traits, revealing patterns such as rs4846914 (GALNT2) being associated with both lower HDL and higher triglycerides, similar to the LPL S447X nonsense mutation pattern [s:011][s:013].
7. **Functional follow-up:** In 60 human liver samples, SNP rs646776 at 1p13 explained 86% of inter-individual variability in SORT1 transcript concentration, and conditioning analysis showed rs646776 remained associated with SORT1 (P = 1 × 10⁻⁵) after accounting for CELSR2 or PSRC1 transcript levels, suggesting SORT1 as the primary causal gene at that locus [s:019][s:020].
8. **Cross-ethnicity pilot:** Two of six new loci (1p13 for LDL cholesterol; 7q11 for triglycerides) replicated in a multiethnic Singapore sample of 4,259 Chinese, Indian, and Malay participants [s:023].

## 5. Concrete Walkthrough / Core Equation

The paper reports an inverse relationship between allele frequency and effect size across 23 associations from 18 common alleles: r = −0.49, P = 0.01 [s:015]. This means that lower-frequency alleles tend to have larger per-allele effects on lipid traits, consistent with the prediction that alleles perturbing physiology are deleterious during evolution and would not rise to high frequency [s:015]. Below is a deterministic numpy check verifying this inverse correlation using the exact effect sizes and allele frequencies reported in Table 2 of the paper for a representative subset of loci [d:toy_check].

```python
# [d:toy_check]
import numpy as np

# Allele frequencies and effect sizes (in s.d. units) from Table 2 [s:042]
# Format: (minor_allele_freq, effect_size_sd)
loci = [
    (0.24, -0.16),  # rs646776, 1p13, LDL
    (0.10, -0.10),  # rs16996148, 19p13, LDL
    (0.40, -0.07),  # rs4846914, 1q42, HDL
    (0.13, -0.14),  # rs17145738, 7q11, TG
    (0.49, -0.08),  # rs17321515, 8q24, TG
    (0.22, -0.11),  # rs12130333, 1p31, TG
    (0.48,  0.12),  # rs693, APOB, LDL
]

freqs = np.array([loc[0] for loc in loci])
effects = np.array([abs(loc[1]) for loc in loci])

# Compute Pearson correlation
r = np.corrcoef(freqs, effects)[0, 1]

# The paper reports r = -0.49 for all 23 associations [s:015]
# Our subset of 7 should show a negative correlation
assert r < 0, f"Expected negative correlation, got r={r:.4f}"
print(f"Subset Pearson r = {r:.4f} (negative, consistent with inverse relationship)")
```

[d:toy_check]

## 6. Verification & Where It Breaks

The six new loci were verified through a rigorous multi-cohort replication design: initial discovery in DGI (n = 2,758), combined meta-analysis with FUSION and SardiNIA (n = 8,816), and targeted replication in up to 18,554 independent participants, all of self-reported European ancestry [s:003][s:028][s:034]. Genotyping quality was controlled with Hardy-Weinberg equilibrium filtering (P < 0.001 exclusion), call-rate thresholds (>90%), and an estimated error rate <0.7% [s:035]. However, several limitations remain. First, all participants in the discovery and replication studies were of European ancestry, and only two of six new loci (1p13 and 7q11) replicated in a multiethnic Singapore pilot sample of 4,259 individuals [s:023][s:029]. Second, each of the six associated SNPs is noncoding, and the causal variants or causal genes remain unidentified at most new loci [s:017]. Third, at five of the six new loci, lipid-associated SNPs showed no effect on expression of local genes in 60 human liver samples (P > 0.05), leaving the molecular mechanism unclear except at 1p13 where SORT1 expression was strongly linked [s:019][s:020]. Finally, the variance explained by all identified SNPs combined was modest—5.7% for LDL, 5.2% for HDL, and 4.5% for triglycerides—suggesting substantial missing heritability [s:016].
