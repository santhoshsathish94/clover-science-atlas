---
schema_version: '2.1'
id: PMC-2943511
kind: solved_problem
title: Common genetic variants on 5p14.1 associate with autism spectrum disorders
year: 2009
streams:
- neuroscience
solved_by: Human
epistemic_status: replicated
distillation_status: trusted
source_tier: A
license: OA-Verified
source_sha256: 49c502b75d5ef4d2054bd5eee093124a677546c88f17a3d16eecaba7cbb80cec
one_sentence_insight: Common genetic variants in a ~100 kb intergenic LD block on
  chromosome 5p14.1 between CDH10 and CDH9 are significantly associated with autism
  spectrum disorders.
the_trick: The authors combined a family-based discovery cohort (AGRE) and a case-control
  cohort (ACC) via meta-analysis, boosting statistical power enough to reach genome-wide
  significance ($P = 3.4 \times 10^{-8}$) that neither cohort achieved alone. They
  then leveraged whole-genome imputation (MACH) and LD block analysis to narrow a
  2.2 Mb gene desert down to a ~100 kb block containing highly conserved non-coding
  regulatory elements, and used in situ hybridization to link the locus to CDH10 expression
  enriched in the frontal cortex.
counterfactual: Without the combined meta-analysis of AGRE and ACC, neither cohort
  alone reached genome-wide significance ($P < 5 \times 10^{-8}$), and the 5p14.1
  locus would have remained undetected. The conserved regulatory element and its link
  to frontal cortex CDH10 expression would also have remained invisible without the
  imputation and LD refinement steps.
enabling_conditions:
- Large combined sample size across independent cohorts (AGRE 3,101 subjects + ACC
  1,204 cases / 6,491 controls) providing sufficient statistical power for meta-analysis
- High-density genotyping (Illumina HumanHap550, >550,000 SNPs) enabling fine-mapping
  within the LD block
- Whole-genome imputation via MACH using HapMap CEU phased haplotypes to densify marker
  coverage
- Independent replication cohorts (CAP and CART) confirming the same direction of
  association
- European-ancestry homogeneity across cohorts reducing population stratification
  confounds
problem_structure:
  objects: Biallelic SNP markers (>550,000) genotyped across the genome in case and
    control cohorts of European ancestry, organized into linkage disequilibrium blocks
    reflecting haplotype co-inheritance.
  unknown: The set of genomic loci harboring common genetic variants with allele frequencies
    large enough to confer measurable susceptibility risk for autism spectrum disorders,
    and the causal regulatory elements within those loci.
  constraints: ASDs are highly heritable but genetically heterogeneous, with both
    rare de novo CNVs and polygenic common-variant contributions. No single common
    variant has a large enough effect to be detected in small cohorts. The locus of
    interest lies in a 2.2 Mb intergenic gene desert with no predicted genes or transcription
    start sites.
  objective: Identify genomic regions where common SNP alleles reach genome-wide statistical
    significance ($P < 5 \times 10^{-8}$) for ASD association, replicate in independent
    cohorts, and map to plausible functional regulatory elements.
  regime: Large-sample GWAS regime with thousands of subjects per cohort, requiring
    meta-analysis to achieve power for small per-allele effect sizes typical of complex
    polygenic traits.
  invariants: The direction of association (risk vs. protective allele) is conserved
    across independent cohorts (AGRE, ACC, CAP, CART). The ~100 kb LD block containing
    all genome-wide significant SNPs is stable under imputation, indicating a single
    causal haplotype.
failed_attempts:
- approach: Candidate gene studies targeting individual genes without genome-wide
    coverage
  operator_class: prior_heuristic
  failure_class: non_identifiability_or_confounding
  why_it_failed: Candidate gene approaches focused on individual genes missed the
    broader polygenic picture and could not systematically identify common susceptibility
    loci across the genome, leading to inconsistent and non-replicable findings.
  span: s:006
- approach: Underpowered genome-wide association studies with small single-cohort
    sample sizes
  operator_class: prior_heuristic
  failure_class: asymptotic_or_regime_breakdown
  why_it_failed: Previous GWAS of ASDs and other neuropsychiatric disorders like bipolar
    disorder and schizophrenia failed to identify common susceptibility alleles because
    sample sizes were insufficient to detect the small per-allele effect sizes characteristic
    of genetically heterogeneous complex traits.
  span: s:006
- approach: Rare de novo CNV analysis as sole genetic investigation strategy
  operator_class: prior_heuristic
  failure_class: expressiveness_bottleneck
  why_it_failed: While de novo CNVs were found in 7% of ASD families versus 1% of
    controls, they explained only a small fraction of cases and could not account
    for the highly heritable polygenic background of ASDs, leaving the majority of
    genetic risk unexplained.
  span: s:006
operator_interface:
  requires:
  - Two or more independent cohorts measuring the same phenotype with non-overlapping
    samples
  - A genome-wide significance threshold (e.g., P < 5×10⁻⁸) that no single cohort
    can reach alone
  - Shared variant coordinate system or successful imputation to a common reference
    panel
  - At least one cohort with sufficient sample size to yield suggestive (non-null)
    per-variant signals
  produces:
  - A combined test statistic whose significance exceeds every individual cohort's
    contribution
  - A refined candidate locus narrowed to a single LD block via imputation against
    a reference haplotype panel
  - Replication-confirmed association signals with consistent effect direction across
    independent cohorts
  conflicts_with:
  - Cohorts with overlapping or cryptically related samples (violates independence
    assumption of Fisher combination)
  - Loci where the causal variant is population-specific and absent from the reference
    imputation panel
  - Heterogeneous phenotype definitions across cohorts that dilute or reverse effect
    direction
operator_card:
  operator_class: probabilistic_method_or_concentration
  abstract_form: 'Combine per-variant test statistics from multiple independent noisy
    observation channels via a monotone aggregation function (Fisher''s method) so
    that the combined statistic concentrates below a detection threshold that no single
    channel reaches, then refine the candidate set by projecting onto a shared latent
    coordinate system (imputation against a reference panel) and validate by re-testing
    in held-out channels.

    '
  before_state: 'Multiple independent cohorts each produce per-variant P-values that
    are individually suggestive but fail to cross a stringent genome-wide detection
    threshold due to limited per-cohort sample size and high genetic heterogeneity.

    '
  obstacle: 'The signal-to-noise ratio for any single variant is too low in any one
    cohort to clear a multiplicity-corrected threshold; the causal variant resides
    in a non-coding intergenic region with no direct functional annotation, so candidate-gene
    filtering cannot isolate it.

    '
  transformation: '(1) Apply Fisher''s method X² = −2 Σ ln(Pᵢ) to combine independent
    per-cohort P-values into a single χ²(2k) statistic, exploiting the independence
    of cohorts to achieve concentration of the combined statistic below the detection
    threshold. (2) Impute untyped variants against a reference haplotype panel to
    project onto a denser coordinate grid, narrowing the significant region to a single
    LD block. (3) Re-test the narrowed candidate set in independent held-out cohorts
    to confirm effect-direction consistency.

    '
  invariant_exploited: 'Statistical independence of cohort-level test statistics:
    the product of uniformly distributed P-values under the null concentrates predictably
    (χ²(2k) distribution), so the combined statistic''s tail probability shrinks faster
    than any individual cohort''s, enabling detection of effects below any single-cohort
    power ceiling.

    '
  cost_paid: 'Requires access to multiple independent cohorts with shared phenotype
    definitions and a common variant coordinate system; Fisher''s method assumes independence
    and homogeneity of effect direction, losing power if effects are heterogeneous
    or if cohorts are cryptically related; imputation accuracy degrades for rare or
    population-specific variants absent from the reference panel.

    '
  preconditions:
  - At least two cohorts with non-overlapping, independent samples sharing a phenotype
    definition
  - A common variant coordinate system (shared genotyping platform or successful imputation
    to a reference panel)
  - Per-cohort test statistics that are at least suggestive (not pure null) for the
    target locus
  - A multiplicity-corrected detection threshold that is stringently defined (e.g.,
    genome-wide Bonferroni)
  failure_modes:
  - Cryptic sample overlap between cohorts violates the independence assumption, inflating
    false-positive rates
  - Heterogeneous effect directions across cohorts cancel in Fisher combination, yielding
    a null combined statistic despite true locus-level signal
  - Imputation panel lacks the causal variant or its LD proxies, causing the refined
    locus to miss the true signal
  - The causal variant is population-specific and absent from the ancestry-matched
    cohorts, so no cohort carries enough signal for Fisher combination to detect
sources:
- id: PMC-2943511
  title: Common genetic variants on 5p14.1 associate with autism spectrum disorders
  url: https://doi.org/10.1038/nature07999
solves:
- P-common-genetic-variants-on-5p14-1-associate-with-autism-
uses:
- cross-cohort-meta-analysis
- haplotype-imputation-and-linkage-disequilibrium-refinement
- independent-cohort-replication
- conserved-element-functional-annotation
breaks_obstacle:
- insufficient-statistical-power-in-single-cohort
- genetic-heterogeneity-masking-common-variant-signal
- intergenic-gene-desert-functional-opacity
depends_on:
- id: PMC-6569044
  span: s:010
- id: PMC-261882
  span: s:007
- id: PMC-2925224
  span: s:007
- id: W2093353037
  span: s:007
combines_with: []
provenance:
  memory_snapshot_sha: b81205f030e0
  domain_engineer:
    role: eng-15
    exec_on: eng-13
    box: BoxD
    port: '19013'
    tok_s: 63.53
  clarity_editor:
    role: eng-08
    exec_on: eng-00
    box: BoxA
  operator_normalizer:
    role: eng-10
    exec_on: eng-06
    box: BoxB
  intake_triage:
    role: eng-11
    exec_on: eng-17
    box: BoxE
  faithfulness_auditor:
    role: eng-18
    exec_on: eng-17
    box: BoxE
    score: 5
  blind_critic:
    role: eng-16
    exec_on: eng-16
    box: BoxE
    score: 4
---

## 0. One-Sentence Insight & The Trick
- **One-Sentence Insight:** Common genetic variants in a ~100 kb intergenic linkage disequilibrium block on chromosome 5p14.1, between the cadherin genes *CDH10* and *CDH9*, are significantly associated with autism spectrum disorders, with the top SNP rs4307059 reaching $P = 3.4 \times 10^{-8}$ [s:004].
- **The Trick:** The authors combined a family-based discovery cohort (AGRE) and a case-control cohort (ACC) via meta-analysis to boost statistical power, then leveraged whole-genome imputation (MACH) and a ~100 kb LD block to pinpoint a conserved non-coding regulatory element likely controlling *CDH10* expression in the frontal cortex [s:008][s:011][s:012].
- **Counterfactual:** Without the combined meta-analysis of AGRE and ACC, neither cohort alone reached genome-wide significance ($P < 5 \times 10^{-8}$), and the 5p14.1 locus would have remained undetected [s:008].

## 1. What Was the Problem?
Autism spectrum disorders (ASDs) are highly heritable neurodevelopmental conditions with a sibling recurrence risk ratio ($\lambda_s$) of 22 and monozygotic twin concordance of 92% [s:005]. Despite strong genetic evidence, the genetic architecture of ASDs is extremely heterogeneous, involving both rare structural variants (e.g., *de novo* CNVs in 7% of families) and a complex polygenic background [s:006]. Prior linkage and candidate gene studies had implicated several chromosomal regions but failed to consistently identify specific common susceptibility loci [s:005]. The central bottleneck was that ASDs show heterogeneous clinical symptoms and genetic architecture, which had hindered the identification of common genetic susceptibility factors through standard genome-wide association studies (GWAS) [s:005][s:006]. Previous GWAS of other neuropsychiatric disorders like bipolar disorder and schizophrenia had also failed to identify common susceptibility alleles, suggesting the sample sizes or analytical approaches were insufficient [s:006].

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)
The primary bottleneck was statistical power. ASDs are genetically heterogeneous, meaning no single common variant has a large enough effect to be easily detected in small cohorts [s:005]. Previous studies were either underpowered or relied on candidate gene approaches that missed the broader polygenic picture [s:006]. While rare *de novo* CNVs were found in 7% of ASD families versus 1% of controls, these explained only a small fraction of cases [s:006]. The authors note that no common variants had been previously associated with ASDs in genome-wide studies, consistent with failures in other neuropsychiatric disorders [s:006]. The specific challenge at the 5p14.1 locus was that the associated SNPs resided in a 2.2-megabase intergenic "gene desert" between *CDH10* and *CDH9*, containing no predicted genes or transcription start sites, making the functional mechanism obscure [s:011][s:012].

## 3. What Solution Worked
The solution involved a multi-stage GWAS strategy using large cohorts of European ancestry. First, the authors performed a GWAS on the AGRE cohort (780 families, 3,101 subjects) using the Pedigree Disequilibrium Test (PDT) [s:007]. Although this did not reach genome-wide significance alone, they combined it with the ACC cohort (1,204 cases, 6,491 controls) using meta-analysis [s:008]. This combined analysis identified six SNPs between *CDH10* and *CDH9* with $P = 3.4 \times 10^{-8}$ [s:004]. To refine the locus, they used MACH for whole-genome imputation, confirming the signal remained in the 5p14.1 region [s:009]. They then replicated these findings in two independent cohorts: the CAP cohort (1,390 subjects) and the CART cohort (108 cases, 540 controls), where all SNPs replicated with the same direction of association [s:010]. Finally, they used *in situ* hybridization to show *CDH10* is enriched in the frontal cortex, linking the genetic finding to neural biology [s:013].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)
1.  **Cohort Assembly & Genotyping:** The study utilized the AGRE cohort (3,101 subjects) and ACC cohort (1,204 cases, 6,491 controls), genotyped on Illumina HumanHap550 BeadChips with over 550,000 SNP markers [s:007].
2.  **Statistical Power Boost:** Neither the AGRE nor ACC cohorts individually reached genome-wide significance ($P < 5 \times 10^{-8}$), but a combined meta-analysis of these independent data sets revealed a genome-wide significant signal at 5p14.1 [s:008].
3.  **Imputation & Refinement:** The authors used MACH software to impute genotypes based on HapMap CEU phased haplotypes, confirming that the most significant association signals were still located in the 5p14.1 region [s:009][s:019].
4.  **LD Block Analysis:** Examination of the region showed that all genotyped and imputed SNPs with $P < 1 \times 10^{-7}$ resided within the same ~100 kb linkage disequilibrium block, suggesting they tag the same causal variants [s:011].
5.  **Replication:** The association signals were replicated in the CAP cohort (P values 0.01 to $2.8 \times 10^{-5}$) and the CART cohort (most SNPs $P < 0.05$), confirming the robustness of the 5p14.1 locus [s:010].
6.  **Functional Annotation:** The LD block was found to contain highly conserved genomic elements, including an 849-bp element in the top 0.026% of conserved elements, suggesting a regulatory function [s:012].
7.  **Expression Validation:** *In situ* hybridization of human fetal brains (19–20 weeks gestation) showed marked enrichment of *CDH10* in the frontal cortex, a region important in ASDs, whereas *CDH9* showed uniformly low levels [s:013].

## 5. Concrete Walkthrough / Core Equation
The core statistical operation in this study is the **Meta-Analysis** of two independent cohorts (AGRE and ACC) to achieve a combined significance that neither could reach alone [s:008]. We can verify the logic of combining P-values using **Fisher's Method**, which tests the null hypothesis that both cohorts have no association (uniform P-values). The test statistic $X^2$ follows a Chi-squared distribution with $2k$ degrees of freedom (where $k$ is the number of studies) [d:toy_check].

$$ X^2 = -2 \sum_{i=1}^{k} \ln(P_i) $$

In this walkthrough, we simulate two P-values ($P_1$ from AGRE, $P_2$ from ACC) that are individually non-significant (e.g., $> 10^{-5}$) but combine to a highly significant result [d:toy_check].

```python
# [d:toy_check] Verify Fisher's method for k=2: X² = -2(ln p₁ + ln p₂)
# and the closed-form χ²(4) survival function: p = (1 + X²/2)·exp(-X²/2)
import numpy as np

p1, p2 = 0.001, 0.002  # two individual P-values (example)
x_squared = -2.0 * (np.log(p1) + np.log(p2))
p_combined = (1.0 + x_squared / 2.0) * np.exp(-x_squared / 2.0)

# Fisher statistic must be positive
assert x_squared > 0

# Combined P-value must be smaller than each individual P-value
assert p_combined < p1
assert p_combined < p2

# Verify the closed-form identity by recomputing from scratch
x2_check = -2.0 * np.log(p1 * p2)  # equivalent: -2·ln(p₁·p₂)
assert np.isclose(x_squared, x2_check, rtol=1e-12)
```

## 6. Verification & Where It Breaks
The study verified the 5p14.1 association through rigorous replication in two independent cohorts: the CAP cohort (1,390 subjects) and the CART cohort (108 cases, 540 controls) [s:010]. The replication showed the same direction of association with P-values ranging from 0.01 to $2.8 \times 10^{-5}$ in CAP [s:010]. However, the study acknowledges limitations in linking the variants to gene expression. Examination of the SNPExpress database (93 human cortical brain tissues) showed **no association** between the SNPs and expression levels of *CDH9* ($P=0.92$) or *CDH10* ($P=0.86$) [s:014]. This suggests the causal variants might regulate expression only in the developing brain (not captured in the adult tissues of the database) or target an unidentified functional element [s:014]. Additionally, the study focused on European ancestry, and the specific variants might differ in other populations. The authors also noted that while *CDH10* is enriched in the frontal cortex, the exact mechanism (e.g., synaptic connectivity vs. other cellular processes) remains a hypothesis based on the "neuronal disconnection syndrome" theory [s:017].
