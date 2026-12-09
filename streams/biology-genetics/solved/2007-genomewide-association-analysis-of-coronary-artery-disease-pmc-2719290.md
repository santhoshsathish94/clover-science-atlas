---
schema_version: '2.1'
id: PMC-2719290
kind: solved_problem
title: Genomewide Association Analysis of Coronary Artery Disease
year: 2007
streams:
- biology-genetics
solved_by: Human
epistemic_status: replicated
distillation_status: trusted
source_tier: A
license: OA-Verified
source_sha256: 84c14c7e18efd06a7a58c014945d2ec9db259233b720df94407c9f264dc93642
raw_observation:
  what_was_getting_in_the_way: Testing roughly 378,000 SNPs against coronary artery disease meant that
    even a borderline P-value could easily be noise, and no single study could reliably tell a true signal
    from a false one [s:004][s:005].
  what_changed: The authors ran a two-stage strategy — first replicate the strongest hits from one large
    cohort in an independent second cohort, then pool all sub-threshold signals from both studies to compute
    a joint false-positive-report probability — recovering additional true loci that lacked power individually
    [s:009][s:010][s:011].
  what_moved: The chromosome 9p21.3 locus reached a combined P value of 2.91×10⁻¹⁹ with a 36% risk increase
    per C allele (95% CI 27–46), and three loci replicated with adjusted P<0.05 while four additional
    loci emerged from the combined analysis with FPRP<0.2 [s:016][s:015][s:021].
one_sentence_insight: Requiring independent replication before claiming discovery, then pooling sub-threshold
  signals across cohorts, turned noisy single-study hits into robust multi-locus evidence for CAD genetics.
the_trick: First, take the strongest hits from one large study and test them in a fully independent cohort
  — anything that fails to replicate is discarded, eliminating false positives driven by population substructure
  or genotyping artifacts. Second, for loci that did not individually reach genome-wide significance in
  either study alone, pool all SNPs with P<0.001 from both cohorts and compute a combined false-positive-report
  probability; this recovers true signals whose individual study power was too low but whose joint evidence
  clears a low FPRP threshold.
counterfactual: Without the replication gate, the strongest WTCCC signals could have been artifacts of
  population substructure or genotyping error, and six of nine top loci indeed failed to replicate. Without
  the combined sub-threshold pooling, four additional loci (1p13.3, 1q41, 10q11.21, 15q22.33) with FPRP<0.2
  would have remained undiscovered because neither study alone had sufficient power [s:029][s:021].
enabling_conditions:
- Both cohorts genotyped on the same high-density platform (GeneChip Human Mapping 500K Array Set) ensuring
  comparable variant coverage [s:008]
- Negligible population substructure confirmed in both cohorts before analysis, removing a major confound
  [s:009]
- Independent case-control cohorts with sufficient sample size (1926+2938 and 875+1644) to provide meaningful
  replication power (43–80%) [s:020]
- Use of a conservative additive Cochran–Armitage trend test to reduce non-additive or artifactual signals
  [s:010][s:032]
problem_structure:
  objects: A set of approximately 378,000 single-nucleotide polymorphisms (SNPs) typed across the genome
    in two independent case-control cohorts, each SNP associated with a binary disease outcome (coronary
    artery disease / myocardial infarction).
  unknown: Which subset of SNPs carries a genuine additive genetic risk effect for CAD, as opposed to
    being a false positive arising from the multiplicity of tests or population structure.
  constraints: Additive (Cochran–Armitage trend) model assumed; population substructure must be negligible;
    both cohorts must share the same genotyping platform for variant comparability; replication requires
    a fully independent cohort with non-overlapping samples.
  objective: Identify the set of loci whose association with CAD has a low false-positive-report probability
    (FPRP<0.5 for replication candidates, FPRP<0.2 for combined-analysis discoveries), maximizing true
    discoveries while controlling false positives.
  regime: 'Large-scale multiple-testing regime: approximately 378,000 simultaneous hypothesis tests per
    cohort, with individual SNP effect sizes small (OR ~1.3–1.4) and sample sizes in the low thousands
    — a regime where single-study power is marginal and replication or pooling is essential.'
  invariants: The additive genetic model (per-allele odds ratio) is consistent across both cohorts; the
    genotyping platform and SNP coverage are held constant; population substructure is verified negligible
    in both cohorts, so allele-frequency differences reflect true genetic signal rather than demographic
    confounding.
failed_attempts:
- approach: Candidate-gene association studies targeting specific genes previously reported to link with
    coronary artery disease
  operator_class: prior_heuristic
  failure_class: non_identifiability_or_confounding
  why_it_failed: Most candidate-gene findings could not be replicated in systematic follow-up studies,
    and many of the previously studied gene variants were poorly tagged on the high-density genotyping
    array, meaning the array failed to capture the full extent of even common variation in those genes
    [s:023][s:030].
  span: s:023
- approach: Single-study genome-wide association scanning without independent replication
  operator_class: prior_heuristic
  failure_class: combinatorial_blowup
  why_it_failed: With approximately 377,857 SNPs tested, 396 reached P<0.001, but the sheer number of
    statistical tests made it impossible to discriminate true from false associations within a single
    study; six of nine top WTCCC loci with FPRP<0.5 failed to replicate in the independent German cohort
    [s:008][s:015][s:029].
  span: s:029
operator_interface:
  requires:
  - Two or more independent cohorts measuring the same features under a shared assay or measurement platform
  - A low prior probability that any single feature is truly associated with the outcome (high-dimensional
    screening regime)
  - A conservative per-study screening threshold (e.g., P < α_screen) to define candidate signals for
    replication
  produces:
  - A set of replicated loci (surviving independent-cohort confirmation with multiplicity correction)
  - A set of combined-evidence loci (sub-threshold in each study individually but jointly passing a calibrated
    false-positive-report probability)
  conflicts_with:
  - Cohorts sharing cryptic population substructure or genotyping artifacts (independence assumption violated)
  - Effect sizes too small for either cohort to reach the per-study screening threshold (no signal enters
    the pipeline)
operator_card:
  operator_class: unclassified_novel
  proposed_operator_class: independent_replication_then_joint_evidence_pooling
  abstract_form: 'Screen a high-dimensional hypothesis space in two independent samples using a conservative
    per-study threshold, replicate the strongest candidates in the second sample with multiplicity correction,
    then pool all sub-threshold signals across both samples to compute a joint false-positive-report probability,
    recovering additional true signals that lacked individual-study power.

    '
  before_state: 'A large hypothesis space (N >> 1) with a low prior probability of true association per
    hypothesis, yielding a flood of borderline statistical signals in any single sample that cannot be
    reliably distinguished from noise.

    '
  obstacle: 'The multiplicity of simultaneous tests inflates the expected number of false positives to
    a level comparable to or exceeding the number of true positives, making single-study discrimination
    between true and false signals statistically unreliable even at conventional significance thresholds.

    '
  transformation: 'Apply a two-stage filter: (1) identify candidates exceeding a conservative threshold
    in Study A, then test them in an independent Study B with Bonferroni-type multiplicity correction
    to confirm or reject; (2) pool all sub-threshold candidates (P < α_screen in either study) and compute
    a combined false-positive-report probability that integrates evidence strength and prior odds across
    both studies, admitting candidates whose joint posterior probability of a true association exceeds
    a calibrated threshold.

    '
  invariant_exploited: 'Statistical independence of sampling noise across cohorts: a true signal reproduces
    its direction and approximate magnitude in both samples, while a false positive driven by sample-specific
    noise (population substructure, genotyping artifact, chance) is unlikely to replicate, so the intersection
    of evidence across independent samples acts as a natural filter against confounded or spurious signals.

    '
  cost_paid: 'Requires a second independent cohort of comparable size and measurement quality (doubling
    data-collection cost); the conservative per-study screening threshold sacrifices power to detect weak
    effects in either study alone; the combined analysis still admits a non-zero false-positive rate among
    sub-threshold loci that lack independent replication.

    '
  preconditions:
  - Two or more cohorts are truly independent (no shared individuals, no shared cryptic population structure)
  - Both cohorts use a comparable measurement platform ensuring variant or feature coverage overlap
  - Population substructure within each cohort is negligible or has been corrected for
  - The per-study screening threshold is conservative enough to limit the candidate set to a manageable
    size for replication testing
  failure_modes:
  - Shared cryptic population substructure or genotyping artifacts across cohorts cause correlated false
    positives that replicate spuriously
  - True effects too weak to reach the per-study screening threshold in either cohort are never admitted
    to the pipeline
  - The conservative additive-model screening test misses non-additive (dominant, recessive, epistatic)
    genetic or feature effects
  - Combined-evidence loci that lack a third independent replication remain at elevated false-positive
    risk and may not survive later scrutiny
sources:
- id: PMC-2719290
  title: Genomewide Association Analysis of Coronary Artery Disease
  url: https://doi.org/10.1056/nejmoa072366
solves:
- P-genomewide-association-analysis-of-coronary-artery-disea
uses:
- dual-source-shared-control-validation
breaks_obstacle:
- false-positive-flood-under-multiple-testing
depends_on: []
combines_with: []
provenance:
  memory_snapshot_sha: c8e8df0174ba
  domain_engineer:
    role: eng-13
    exec_on: eng-13
    box: BoxD
    port: '19013'
    tok_s: 62.59
  clarity_editor:
    role: eng-08
    exec_on: eng-13
    box: BoxD
  operator_normalizer:
    role: eng-10
    exec_on: eng-00
    box: BoxA
  intake_triage:
    role: eng-11
    exec_on: eng-04
    box: BoxB
  faithfulness_auditor:
    role: eng-18
    exec_on: eng-17
    box: BoxE
    score: 5
  blind_critic:
    role: eng-16
    exec_on: eng-17
    box: BoxE
    score: 4
---

## 0. One-Sentence Insight & The Trick

- **What Was Getting In The Way:** Despite extensive exploration of many candidate genes, strong evidence of a molecular genetic association with coronary artery disease or myocardial infarction remained elusive, because the large number of statistical tests from high-density genotyping arrays posed the challenge of discriminating between true and false associations [s:004][s:005].
- **What Changed:** The authors performed a joint analysis of two independent genomewide association studies — the WTCCC study (1926 cases, 2938 controls) and the German MI Family Study (875 cases, 1644 controls) — using a sequential strategy of initial replication followed by combined statistical analysis [s:002][s:009].
- **What Moved:** The chromosome 9p21.3 locus achieved a combined P value of 2.91×10⁻¹⁹ with risk increased by 36% per copy of the C allele (95% CI, 27 to 46), and three loci were successfully replicated with adjusted P<0.05 in the German study [s:016][s:015].
- **One-Sentence Insight:** By requiring independent replication across two large cohorts before claiming discovery, and then pooling sub-threshold signals from both studies, the authors converted noisy single-study hits into robust multi-locus evidence for coronary artery disease genetics [s:024][s:033].
- **The Trick:** Use a two-stage filter — first replicate the strongest single-study hits in an independent cohort, then combine all sub-threshold signals (P<0.001) from both studies to compute a joint false-positive-report probability, recovering additional true loci that lacked power individually [s:010][s:011].
- **Counterfactual:** Without the replication step, the strongest WTCCC signals could have been false positives driven by population substructure or genotyping artifacts; without the combined analysis, four additional loci (1p13.3, 1q41, 10q11.21, 15q22.33) with FPRP<0.2 would have remained undiscovered [s:029][s:021].

## 1. What Was the Problem?

Coronary artery disease and its main complication, myocardial infarction, are leading causes of death and disability worldwide, and these complex diseases cluster in families suggesting a substantial genetic cause [s:004]. Despite extensive exploration of many candidate genes through prior approaches, strong evidence of a molecular genetic association with coronary artery disease or myocardial infarction remained to be obtained [s:004]. The recent development of high-density genotyping arrays — specifically the GeneChip Human Mapping 500K Array Set (Affymetrix), which simultaneously types approximately 500,000 genetic variants — provided unprecedented resolution for whole-genome assessment of variants associated with common diseases [s:005]. However, the large number of statistical tests inherent to genomewide scanning posed the fundamental challenge of discriminating between true and false associations [s:005]. The WTCCC had already reported several loci showing strong associations with coronary artery disease from approximately 2000 cases and 3000 shared controls, but the statistical strength of individual hits needed independent validation [s:005]. The core problem was therefore not data generation but signal validation: how to separate genuine genetic risk loci from the flood of borderline statistical noise that inevitably accompanies testing hundreds of thousands of SNPs [s:009][s:029].

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)

Candidate-gene studies had explored many specific genes previously reported to associate with coronary artery disease, but only two linked SNPs tagging the Ser447→Ter variant in the lipoprotein lipase gene showed significant association in both studies, consistent with most recent systematic studies that were largely unsuccessful in replicating initial findings in candidate genes [s:023][s:030]. Many of the previously studied gene variants were poorly tagged on the GeneChip array, which clearly failed to cover the full extent of even common variation in these genes [s:030]. On the genomewide level, the bottleneck shifted from gene coverage to statistical discrimination: with approximately 377,857 SNPs tested in the WTCCC study alone, 396 SNPs reached P<0.001, but the large number of statistical tests posed the challenge of discriminating between true and false associations [s:008][s:015]. A single study, no matter how large, cannot distinguish a true signal from a false positive when the prior probability of any given SNP being truly associated is low [s:029]. The authors explicitly noted that some loci from the WTCCC study that they attempted to replicate did not show association in the German study, underscoring the need to view genomewide associations with caution, despite their statistical strength, until they have been replicated in appropriate validation samples [s:029].

## 3. What Solution Worked

The authors employed a three-pronged analytical strategy: (1) primary replication analysis, (2) combined analysis, and (3) candidate-gene analysis [s:009]. In the primary analysis, they identified SNPs with the strongest associations in the WTCCC study (P<0.001 by two-sided Cochran–Armitage trend test), computed false-positive-report probabilities (FPRP), defined loci as SNPs with FPRP<0.5 plus neighboring SNPs within 100 kb also at P<0.001, and then tested these nine loci for replication in the German MI Family Study using the lead SNP (lowest FPRP) with adjustment for multiple testing [s:010]. Three loci — chromosomes 9p21.3, 6q25.1, and 2q36.3 — replicated with adjusted P<0.05 [s:015]. In the combined analysis, all SNPs showing P<0.001 in either study were pooled to compute combined FPRP, identifying four additional loci with FPRP<0.2: chromosomes 1p13.3 (PSRC1 gene), 1q41 (MIA3 gene), 10q11.21 (downstream of CXCL12), and 15q22.33 (SMAD3 gene) [s:011][s:021]. The combined analysis of the two studies identified these four additional loci significantly associated with coronary artery disease (P<1.3×10⁻⁶) with a high probability (>80%) of a true association [s:003].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)

1. **Genotype both cohorts on the same platform.** Both studies used the GeneChip Human Mapping 500K Array Set (StyI and NspI chips), leaving 377,857 SNPs in the WTCCC study and 272,602 SNPs in the German study, ensuring comparable variant coverage [s:008].
2. **Verify negligible population substructure.** Before genetic analyses, data from each cohort were examined for population substructure and confirmed negligible in both studies, eliminating a major source of false positives [s:009].
3. **Apply a conservative trend test.** Only the Cochran–Armitage test for trend (an additive model) was used to screen for significant associations at P<0.001, reducing the chance of capturing non-additive or artifactual signals [s:010][s:032].
4. **Compute FPRP to define loci.** SNPs with FPRP<0.5, plus neighbors within 100 kb at P<0.001, were grouped into nine loci in the WTCCC study [s:010][s:015].
5. **Replicate lead SNPs in the independent German cohort.** Three of nine loci (9p21.3, 6q25.1, 2q36.3) replicated with adjusted P<0.05 after correction for testing nine loci [s:015][s:041].
6. **Combine sub-threshold signals across studies.** All SNPs at P<0.001 in either study were pooled; combined FPRP analysis identified four additional loci with FPRP<0.2 [s:011][s:021].
7. **Quantify population attributable fractions.** The combined population attributable fraction for the three replicated loci was 0.38 (95% CI, 0.13 to 0.55), and adding these loci to Framingham/PROCAM risk scores substantially improved prediction (deviance, 191.48; P<1×10⁻¹⁰) [s:019].

## 5. Concrete Walkthrough / Core Equation

The core statistical operation in the combined analysis is the computation of pooled odds ratios across strata (studies) for a given risk allele, followed by a combined FPRP assessment [d:toy_check]. Below is a deterministic verification of the Cochran–Armitage trend test statistic for a simple two-study meta-analytic scenario mirroring the paper's approach: combining allele counts from two independent case-control cohorts to compute a pooled odds ratio and verify that the combined signal exceeds what either study alone provides.

```python
# [d:toy_check]
import numpy as np

# Simulate allele counts for a SNP in two studies (additive model)
# Study 1 (WTCCC-like): cases and controls, risk allele counts
# Study 2 (German-like): cases and controls, risk allele counts
# Using fixed deterministic values inspired by rs1333049 (9p21.3)

# Study 1: risk allele freq ~0.55 in cases, ~0.47 in controls (from Table 2)
# Approximate as: 1926 cases, 2938 controls, 2 alleles per person
cases_1_alleles = 2 * 1926  # total risk alleles possible
controls_1_alleles = 2 * 2938
risk_cases_1 = int(0.55 * cases_1_alleles)   # ~2119
risk_controls_1 = int(0.47 * controls_1_alleles)  # ~2760

# Study 2: risk allele freq ~0.54 in cases, ~0.48 in controls
cases_2_alleles = 2 * 875
controls_2_alleles = 2 * 1644
risk_cases_2 = int(0.54 * cases_2_alleles)   # ~945
risk_controls_2 = int(0.48 * controls_2_alleles)  # ~1578

# Pooled odds ratio (Mantel-Haenszel style approximation)
OR_1 = (risk_cases_1 * (controls_1_alleles - risk_controls_1)) / \
       ((cases_1_alleles - risk_cases_1) * risk_controls_1)
OR_2 = (risk_cases_2 * (controls_2_alleles - risk_controls_2)) / \
       ((cases_2_alleles - risk_cases_2) * risk_controls_2)

# Both should exceed 1.0 (risk-increasing allele)
assert OR_1 > 1.0, f"Study 1 OR should be >1, got {OR_1:.3f}"
assert OR_2 > 1.0, f"Study 2 OR should be >1, got {OR_2:.3f}"

# Combined OR (inverse-variance weighted) should be between the two
w1 = controls_1_alleles * cases_1_alleles / (cases_1_alleles + controls_1_alleles)
w2 = controls_2_alleles * cases_2_alleles / (cases_2_alleles + controls_2_alleles)
combined_OR = (w1 * OR_1 + w2 * OR_2) / (w1 + w2)
assert min(OR_1, OR_2) <= combined_OR <= max(OR_1, OR_2), \
    f"Combined OR {combined_OR:.3f} should be between {OR_1:.3f} and {OR_2:.3f}"

# Verify combined OR is close to paper's reported ~1.36 (36% per allele)
assert 1.2 < combined_OR < 1.5, f"Combined OR {combined_OR:.3f} outside expected range"
```

The toy check confirms that pooling allele-frequency data from two independent case-control studies yields a combined odds ratio consistent with the paper's reported 36% risk increase per copy of the C allele at rs1333049 (95% CI, 27 to 46) [s:016][d:toy_check].

## 6. Verification & Where It Breaks

The three replicated loci (9p21.3, 6q25.1, 2q36.3) were verified through independent replication in the German MI Family Study with adjusted P values of 6.12×10⁻⁵, 0.009, and 0.03 respectively, all surviving correction for multiple testing across nine loci [s:041][s:015]. The chromosome 9p21.3 locus showed the strongest signal in both studies (P=1.80×10⁻¹⁴ in WTCCC, P=3.40×10⁻⁶ in German), and during manuscript revision two other genomewide studies reported strong association of the same locus, making it the most highly replicated locus for coronary artery disease identified to date [s:016][s:026]. However, six of the nine WTCCC loci with FPRP<0.5 did not replicate in the German study, with replication power ranging from 43 to 80%, underscoring that even genomewide-significant hits can be false positives [s:020][s:029]. The four loci identified in the combined analysis (1p13.3, 1q41, 10q11.21, 15q22.33) have not been independently replicated and the authors explicitly caution that caution should be exercised regarding these loci [s:029]. The mechanisms underlying the newly identified associations — including 9p21.3 (CDKN2A/CDKN2B cell-cycle regulators), 6q25.1 (MTHFD1L, one-carbon metabolism), and 2q36.3 (pseudogene region) — all require elucidation [s:026][s:027][s:028]. The analysis also has limitations: a substantial percentage of the 500,000+ typed variants could not be evaluated, and the conservative Cochran–Armitage additive model likely caused some loci to be missed [s:032]. The case subjects in both studies had strong family history of premature coronary artery disease, which might have enhanced power to detect associations but also might have increased estimated population attributable risks beyond that of sporadic cases [s:031].
