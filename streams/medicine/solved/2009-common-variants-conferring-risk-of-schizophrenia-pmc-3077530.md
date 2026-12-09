---
schema_version: '2.1'
id: PMC-3077530
kind: solved_problem
title: Common variants conferring risk of schizophrenia
year: 2009
streams:
- medicine
solved_by: Human
epistemic_status: replicated
distillation_status: trusted
source_tier: A
license: other-oa
source_sha256: a7d9d67c375498b84434af1ab0877762d530bfcc7b45b32166b1140f4804d50c
raw_observation:
  what_was_getting_in_the_way: Schizophrenia had no clear biological markers, and diagnosis rested entirely
    on signs and symptoms for over a century, making it impossible to map discrete genetic causes onto
    classical disease boundaries [s:002]. Individual genome-wide scans lacked the statistical power to
    detect the modest per-variant odds ratios (1.15–1.24) that common variants were expected to confer
    [s:004].
  what_changed: The authors combined their SGENE-plus scan (2,663 cases, 13,498 controls) with the International
    Schizophrenia Consortium and Molecular Genetics of Schizophrenia datasets, then followed up top markers
    in up to 4,999 additional cases and 15,555 controls, reaching a combined total of 12,945 cases and
    34,591 controls [s:004][s:023].
  what_moved: 'Three loci crossed genome-wide significance (P ranging from 1.1 × 10⁻⁹ to 1.4 × 10⁻¹²):
    five markers in the extended MHC region on chromosome 6p21.3–22.1, one at 11q24.2 near NRGN (P = 2.4
    × 10⁻⁹), and one at 18q21.2 near TCF4 (P = 4.1 × 10⁻⁹) [s:005][s:006][s:012][s:014].'
one_sentence_insight: Pooling large-scale GWAS across European cohorts and applying rigorous genomic control
  was sufficient to reveal that schizophrenia's common-variant architecture includes immune, synaptic-plasticity,
  and neurodevelopmental pathways.
the_trick: 'Instead of requiring any single study to reach genome-wide significance, the authors used
  a two-stage design—discovery scan followed by meta-analytic combination of top markers across independent
  cohorts—so that the combined sample size pushed modest per-variant effects past the significance threshold
  [s:004][s:022]. The key mechanism is inverse-variance-weighted Z-score combination: each study''s Z-score
  is weighted by its inverse standard error, so larger studies contribute more, and the combined Z necessarily
  exceeds any individual study''s Z, amplifying weak signals into detectable ones.'
counterfactual: Without the pooled meta-analysis, the SGENE-plus scan alone found no markers below the
  genome-wide threshold of approximately 1.6 × 10⁻⁷, and the MHC signal would have remained undetected
  [s:004]. The modest per-variant odds ratios (1.15–1.24) would have been indistinguishable from noise
  at the stringent multiple-testing correction required for 314,868 independent markers.
enabling_conditions:
- Large independent cohorts with overlapping European ancestry enabling valid meta-analytic combination
  via inverse-variance weighting
- Rigorous genomic control correction (inflation factors 1.01–1.19) applied per sub-study to prevent population
  stratification from inflating false positives
- Two-stage design separating discovery (genome-wide scan) from replication (targeted follow-up genotyping),
  preserving independent validation
- Availability of pre-existing consortium data (ISC, MGS) that could be combined with SGENE-plus to boost
  effective sample size
problem_structure:
  objects: SNP markers (314,868 genotyped), per-study odds ratios with standard errors, Z-scores from
    case-control association tests, genomic-control inflation factors, and linkage-disequilibrium correlation
    structure across loci.
  unknown: Which SNP markers have true per-variant odds ratios large enough to cross genome-wide significance
    (P < ~1.6 × 10⁻⁷) when tested in a sufficiently large combined sample.
  constraints: Multiple-testing correction across 314,868 independent markers demands extremely stringent
    P-value thresholds. Population stratification and cryptic relatedness across multi-site European samples
    can inflate false-positive signals, requiring genomic control. Each variant's effect size is modest
    (OR 1.15–1.24), so individual studies are underpowered.
  objective: Identify SNP markers whose combined odds ratios across pooled cohorts reach genome-wide significance,
    thereby revealing common-variant loci genuinely associated with schizophrenia risk.
  regime: 'Large-sample asymptotic regime: combined N ≈ 47,536 (12,945 cases + 34,591 controls) with per-variant
    effect sizes in the range OR ≈ 1.15–1.24, requiring the central-limit-theorem approximation for Z-scores
    to hold and inverse-variance weighting to be valid.'
  invariants: The multiplicative model for risk (no gene-environment interaction or epistasis assumed)
    provided adequate fit for all three loci (P > 0.62 for MHC, P = 0.18 for NRGN, P = 0.81 for TCF4)
    [s:006][s:012][s:014]. No significant heterogeneity in odds ratios between discovery and follow-up
    cohorts (P > 0.25 for MHC markers) [s:006].
failed_attempts:
- approach: Single-cohort genome-wide scan (SGENE-plus alone, 2,663 cases, 13,498 controls, 314,868 SNPs)
  operator_class: prior_heuristic
  failure_class: asymptotic_or_regime_breakdown
  why_it_failed: The SGENE-plus genome-wide scan alone produced no markers reaching the genome-wide significance
    threshold of approximately 1.6 × 10⁻⁷, because the sample was too small to distinguish real associations
    from noise at the stringent multiple-testing correction required for 314,868 independent markers [s:004].
  span: s:004
- approach: Prior MHC association studies with modest sample sizes
  operator_class: prior_heuristic
  failure_class: asymptotic_or_regime_breakdown
  why_it_failed: Prior MHC association studies had modest sample sizes and therefore lacked the power
    to detect effects similar to those described here, where combined odds ratios ranged from 1.15 to
    1.24 [s:006][s:011].
  span: s:011
- approach: Uncorrected multi-site analyses vulnerable to population stratification and cryptic relatedness
  operator_class: prior_heuristic
  failure_class: non_identifiability_or_confounding
  why_it_failed: Population stratification and cryptic relatedness across multi-site European samples
    could inflate false-positive signals, and inflation factors across the eight SGENE-plus sub-studies
    ranged from 1.01 to 1.19, with the largest inflation in Iceland due to inclusion of close relatives,
    demonstrating that uncorrected analyses would have been unreliable [s:021].
  span: s:021
- approach: Neurotransmitter-focused pathogenesis research (dopamine hypothesis)
  operator_class: prior_heuristic
  failure_class: expressiveness_bottleneck
  why_it_failed: Research on pathogenesis had traditionally focused on neurotransmitter systems, particularly
    dopamine, but this framework could not explain the full clinical picture, and CNVs associated with
    schizophrenia were found to cross classical nosological disease boundaries, conferring risk for multiple
    psychiatric disorders rather than schizophrenia alone [s:002].
  span: s:002
operator_interface:
  requires:
  - Multiple independent cohorts measuring the same binary outcome with a common variant panel (or harmonizable
    markers)
  - Per-cohort effect estimates (log-OR or equivalent) with standard errors, plus sample sizes
  - Genomic-control or equivalent stratification correction applied within each cohort before pooling
  produces:
  - Inverse-variance-weighted combined effect estimates with reduced standard errors relative to any single
    cohort
  - A ranked marker list whose top entries can be carried forward to an independent replication cohort
  - Genome-wide significance thresholds crossed by markers whose per-cohort effects were individually
    sub-threshold
  conflicts_with:
  - Cohorts with substantially different allele frequencies or LD structures (e.g., non-overlapping ancestry)
    where inverse-variance weighting assumes a shared effect size
  - Situations where population stratification is uncorrected within individual cohorts, causing inflation
    factors to compound across pooled studies
operator_card:
  operator_class: divide_and_conquer_or_multiscale
  scale_hierarchy_or_partition: 'Two-stage hierarchical partition: (1) discovery scan partitions the marker
    space by ranking all tested markers and retaining only the top-K; (2) replication stage partitions
    the sample space into independent cohorts, each contributing an effect estimate at the retained markers;
    (3) final combination stage pools all cohort estimates via inverse-variance weighting, aggregating
    evidence across the full sample partition.

    '
  abstract_form: 'Partition a large hypothesis-testing problem into a discovery stage (rank and retain
    top candidates from a noisy initial scan) and a replication stage (pool effect estimates from independent
    samples via inverse-variance weighting), so that the combined sample size pushes individually sub-threshold
    signals past a stringent multiple-testing boundary.

    '
  before_state: 'A set of N independent cohorts, each providing noisy effect estimates for M candidate
    markers, where no single cohort has sufficient sample size to push any true but modest effect past
    a genome-wide significance threshold after Bonferroni-type correction for M tests.

    '
  obstacle: 'The per-cohort signal-to-noise ratio is too low: true effects are real but their individual
    Z-statistics fall below the threshold demanded by the multiplicity of M simultaneous tests, making
    them indistinguishable from noise in any single cohort.

    '
  transformation: '(1) Rank all M markers in the discovery cohort by test statistic; retain top-K. (2)
    For each retained marker, compute an inverse-variance-weighted combined log-effect across all available
    cohorts (discovery + external + replication), yielding a combined Z whose magnitude scales with sqrt(total
    effective sample size). (3) Apply the genome-wide significance threshold to the combined Z, not to
    any individual cohort''s Z.

    '
  invariant_exploited: 'Additivity of Fisher information (inverse variance) across independent samples:
    the combined precision equals the sum of individual precisions, so the combined Z grows as sqrt(sum
    of per-cohort information), monotonically exceeding any single-cohort Z when effects are homogeneous.

    '
  cost_paid: 'Requires access to multiple independent cohorts with harmonizable markers and effect estimates;
    assumes effect-size homogeneity across cohorts (heterogeneity inflates combined variance); the two-stage
    design sacrifices power at markers that are true but fall outside the top-K of the discovery scan
    (false-negative cost of the ranking filter).

    '
  preconditions:
  - At least two independent cohorts with overlapping marker coverage and comparable ancestry (or harmonizable
    LD structure)
  - Per-cohort effect estimates accompanied by standard errors or equivalent precision measures
  - Within-cohort correction for population stratification (e.g., genomic control) applied before cross-cohort
    pooling
  - A pre-specified genome-wide significance threshold accounting for the number of markers tested
  failure_modes:
  - Substantial between-cohort heterogeneity in true effect sizes violates the inverse-variance weighting
    assumption and inflates false-positive rates
  - True effects that rank below the top-K cutoff in the discovery cohort are never carried forward, creating
    a systematic false-negative channel
  - Uncorrected population stratification in any single cohort propagates through the pooling step, compounding
    inflation across the combined sample
  - Marker harmonization failure (strand ambiguity, allele-frequency mismatch) across cohorts introduces
    systematic bias in the weighted average
sources:
- id: PMC-3077530
  title: Common variants conferring risk of schizophrenia
  url: https://doi.org/10.1038/nature08186
solves:
- P-common-variants-conferring-risk-of-schizophrenia
uses:
- genome-wide-additive-polygenic-scoring
breaks_obstacle:
- genetic-heterogeneity-masking-common-variant-signal
depends_on: []
combines_with:
- PMC-6128408
provenance:
  memory_snapshot_sha: 66d5e9d9f670
  domain_engineer:
    role: eng-14
    exec_on: eng-14
    box: BoxD
    port: '19014'
    tok_s: 65.34
  clarity_editor:
    role: eng-08
    exec_on: eng-07
    box: BoxB
  operator_normalizer:
    role: eng-10
    exec_on: eng-14
    box: BoxD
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
---

## 0. One-Sentence Insight & The Trick

- **What Was Getting In The Way:** Schizophrenia had no clear biological markers, and diagnosis rested entirely on signs and symptoms for over a century, making it impossible to map discrete genetic causes onto classical disease boundaries [s:002]. Individual genome-wide scans lacked the statistical power to detect the modest per-variant odds ratios (1.15–1.24) that common variants were expected to confer [s:004].
- **What Changed:** The authors combined their SGENE-plus scan (2,663 cases, 13,498 controls) with the International Schizophrenia Consortium and Molecular Genetics of Schizophrenia datasets, then followed up top markers in up to 4,999 additional cases and 15,555 controls, reaching a combined total of 12,945 cases and 34,591 controls [s:004][s:023].
- **What Moved:** Three loci crossed genome-wide significance (P ranging from 1.1 × 10⁻⁹ to 1.4 × 10⁻¹²): five markers in the extended MHC region on chromosome 6p21.3–22.1, one at 11q24.2 near NRGN (P = 2.4 × 10⁻⁹), and one at 18q21.2 near TCF4 (P = 4.1 × 10⁻⁹) [s:005][s:006][s:012][s:014].
- **One-Sentence Insight:** Pooling large-scale GWAS across European cohorts and applying rigorous genomic control was sufficient to reveal that schizophrenia's common-variant architecture includes immune (MHC), synaptic-plasticity (NRGN), and neurodevelopmental (TCF4) pathways [s:005][s:016].
- **The Trick:** Instead of requiring any single study to reach genome-wide significance, the authors used a two-stage design—discovery scan followed by meta-analytic combination of top markers across independent cohorts—so that the combined sample size pushed modest per-variant effects past the significance threshold [s:004][s:022].
- **Counterfactual:** Without the pooled meta-analysis, the SGENE-plus scan alone found no markers below the genome-wide threshold of approximately 1.6 × 10⁻⁷, and the MHC signal would have remained undetected [s:004].

## 1. What Was the Problem?

Schizophrenia is a complex disorder caused by both genetic and environmental factors, and for over a century its diagnosis has been based solely on signs and symptoms because no clear biological markers exist [s:002]. Research on pathogenesis had traditionally focused on neurotransmitter systems, particularly dopamine, but this framework could not explain the full clinical picture [s:002]. Copy number variations (CNVs) associated with schizophrenia were found to cross classical nosological disease boundaries, conferring risk for multiple psychiatric disorders rather than schizophrenia alone, which complicated any attempt to map genes to a single disease entity [s:002]. The fundamental challenge was that SNP-based genome-wide association studies needed to identify individual genes contributing to a disorder whose genetic basis did not conform to classical disease categories [s:002]. Prior to this work, the MHC region had long been postulated to harbour risk variants based on linkage evidence and the suggested involvement of infection, but existing association studies had modest sample sizes and lacked the power to detect effects of the magnitude now demonstrated [s:011]. The problem was therefore both statistical—detecting small per-variant odds ratios in a polygenic architecture—and conceptual—reconciling genetic findings with a disorder defined by symptoms rather than biology [s:002][s:011].

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)

The core bottleneck was statistical power. The SGENE-plus genome-wide scan alone, covering 2,663 cases and 13,498 controls across 314,868 SNPs, produced no markers reaching the genome-wide significance threshold of approximately 1.6 × 10⁻⁷ [s:004]. This meant that even if real associations existed, the sample was too small to distinguish them from noise at the stringent multiple-testing correction required for 314,868 independent markers [s:004]. Prior MHC association studies had modest sample sizes and therefore lacked the power to detect effects similar to those described here, where combined odds ratios ranged from 1.15 to 1.24 [s:006][s:011]. Additionally, population stratification and cryptic relatedness across multi-site European samples could inflate false-positive signals, requiring careful genomic control correction [s:003][s:021]. The inflation factors across the eight SGENE-plus sub-studies ranged from 1.01 to 1.19, with the largest inflation in Iceland due to inclusion of close relatives, demonstrating that uncorrected analyses would have been unreliable [s:021]. Without both sufficient sample size and rigorous correction for confounding structure, the modest per-variant effects of common risk alleles were simply invisible [s:004][s:011].

## 3. What Solution Worked

The authors employed a two-stage discovery-plus-follow-up design with meta-analytic pooling. Stage one was a genome-wide scan of 2,663 cases and 13,498 controls from eight European locations using Illumina HumanHap300 and HumanHap550 BeadChips, testing 314,868 SNPs with genomic control applied to each study group [s:003][s:017]. The top 1,500 markers from this scan were then combined with results from the International Schizophrenia Consortium (2,602 cases, 2,885 controls) and the European-American portion of the Molecular Genetics of Schizophrenia study (2,681 cases, 2,653 controls) by computing weighted averages of Z scores [s:004][s:022]. Twenty-five of the top 1,500 markers (eighteen counting very strongly correlated markers only once) achieved P values below 1 × 10⁻⁵ in the combined results [s:004]. Stage two followed up these top markers in up to 4,999 cases and 15,555 controls from twelve additional European locations [s:004][s:017]. The final combined analysis encompassed 12,945 cases and 34,591 controls, and three loci reached genome-wide significance: five markers in the MHC region on chromosome 6p21.3–22.1, one at 11q24.2 upstream of NRGN, and one at 18q21.2 near TCF4 [s:005][s:023].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)

1. **Genome-wide scan with genomic control.** The SGENE-plus study genotyped 314,868 SNPs in 2,663 cases and 13,498 controls across eight European sites, applying genomic control to correct for relatedness and population stratification in each sub-study [s:003][s:021]. Inflation factors ranged from 1.01 to 1.19, confirming that correction was necessary and effective [s:021].
2. **Meta-analytic combination of top markers.** The top 1,500 markers were combined with ISC and MGS data by summing Z scores weighted by inverse standard errors, producing combined P values that accounted for differences in sample composition across studies [s:022]. This yielded 25 markers (18 after collapsing highly correlated markers at r² > 0.8) with P < 1 × 10⁻⁵ [s:004].
3. **Independent follow-up replication.** The top markers were genotyped in up to 4,999 additional cases and 15,555 controls from twelve European locations, providing an independent replication cohort [s:004][s:017][s:020].
4. **Final combined analysis reaches significance.** Merging SGENE-plus, follow-up, ISC, and MGS data (12,945 cases, 34,591 controls) pushed three loci past genome-wide significance: MHC markers with P from 1.1 × 10⁻⁹ to 1.4 × 10⁻¹², rs12807809 at 11q24.2 with P = 2.4 × 10⁻⁹, and rs9960767 at 18q21.2 with P = 4.1 × 10⁻⁹ [s:005][s:006][s:012][s:014].
5. **Biological interpretation of MHC signal.** The most significant MHC marker, rs6932590, could not fully account for all five significant markers; conditional on rs6932590, rs3131296 retained P = 3.4 × 10⁻⁶, suggesting a second susceptibility variant [s:007]. Only rs3131296 showed substantial correlation with classical HLA alleles (r² = 0.86 with DRB1\*03, r² = 0.81 with HLA-B\*08), and the protective allele for schizophrenia was associated with the at-risk allele for autoimmune diseases like type I diabetes [s:008][s:009].
6. **Biological interpretation of NRGN and TCF4.** The 11q24.2 marker rs12807809 lies 3,457 bases upstream of NRGN, a brain-specific calmodulin reservoir involved in NMDA-receptor signalling and synaptic plasticity [s:012][s:013]. The 18q21.2 marker rs9960767 maps near TCF4, essential for normal brain development and mutated in Pitt–Hopkins syndrome [s:014].

## 5. Concrete Walkthrough / Core Equation

The core statistical operation for combining results across independent studies is the inverse-variance-weighted meta-analysis of log odds ratios, and the Z-score combination used to merge SGENE-plus, ISC, and MGS data [d:toy_check]. The paper states that combined ORs were calculated by summing log ORs with each log OR weighted by the inverse of its variance, and combined P values were calculated by summing Z scores with each group's Z score multiplied by the inverse of that group's standard error divided by the square root of the sum of the squared inverse standard errors [s:022]. Below is a deterministic verification of this inverse-variance-weighted combination identity using fixed toy numbers that mirror the structure of the paper's meta-analysis. [d:toy_check]

```python
# [d:toy_check]
import numpy as np
from math import erfc, sqrt

# Toy log-ORs and standard errors from three hypothetical studies
# (mirrors the inverse-variance-weighted meta-analysis structure in [s:022])
log_ors = np.array([0.12, 0.15, 0.10])   # toy log(OR) values
se      = np.array([0.04, 0.035, 0.05])  # toy standard errors

# Inverse-variance weights
w = 1.0 / se**2

# Combined log-OR = sum(w_i * logOR_i) / sum(w_i)
combined_log_or = np.sum(w * log_ors) / np.sum(w)

# Combined SE = 1 / sqrt(sum(w_i))
combined_se = 1.0 / np.sqrt(np.sum(w))

# Combined Z
combined_z = combined_log_or / combined_se

# Two-sided P via complementary error function (math.erfc, not np.erfc)
combined_p = erfc(abs(combined_z) / sqrt(2.0))

# Individual Z and P for comparison
individual_z = log_ors / se
individual_p = np.array([erfc(abs(z) / sqrt(2.0)) for z in individual_z])

# Verify: combined log-OR lies between min and max of individual log-ORs
assert np.min(log_ors) <= combined_log_or <= np.max(log_ors), "Combined log-OR out of range"

# Verify: combined SE is smaller than every individual SE
assert combined_se < np.min(se), "Combined SE should be smaller than all individual SEs"

# Verify: combined Z exceeds each individual Z (power gain from pooling)
assert np.all(combined_z > individual_z), "Combined Z should exceed each individual Z"

# Verify: combined P is smaller than each individual P
assert np.all(combined_p < individual_p), "Combined P should be smaller than each individual P"

print(f"Combined log-OR: {combined_log_or:.4f}, SE: {combined_se:.4f}, Z: {combined_z:.2f}, P: {combined_p:.2e}")
```

This demonstrates that pooling studies via inverse-variance weighting necessarily increases the combined Z-statistic beyond any individual study's Z-statistic, which is exactly why the authors' multi-cohort design could push modest per-variant effects past genome-wide significance [s:022][s:004].

## 6. Verification & Where It Breaks

The genome-wide significance of the three loci was verified through independent replication: the SGENE-plus discovery cohort and the follow-up cohort showed no significant heterogeneity in odds ratios (P > 0.25 for MHC markers, P = 0.74 for rs12807809, P = 0.34 for rs9960767), and the multiplicative model for risk provided an adequate fit for all three loci (P > 0.62 for MHC, P = 0.18 for NRGN, P = 0.81 for TCF4) [s:006][s:012][s:014]. Genomic control inflation factors were modest across all sub-studies (1.01–1.19), confirming that population stratification was adequately controlled [s:021]. However, several limitations are apparent. The MHC signal is complex: five markers spanning about 5 Mb cover only about 1.4 cM with substantial linkage disequilibrium, and conditional analysis shows that rs6932590 cannot fully account for the signal at rs3131296, meaning the true causal variant(s) remain unidentified [s:007]. The MHC association supports but does not prove a role for infection in schizophrenia pathogenesis, because many non-immune genes also reside in the extended MHC region, and no significant difference in top MHC SNP frequencies by season of birth was found (P > 0.29) [s:010]. The study was restricted to European-ancestry populations, so generalizability to other populations is untested [s:017]. Finally, the combined odds ratios are modest (1.15–1.24), meaning these common variants confer small individual risk and cannot serve as standalone diagnostic markers [s:006][s:023].
