---
schema_version: '2.1'
id: PMC-3115696
kind: solved_problem
title: Exome sequencing in sporadic autism spectrum disorders identifies severe de novo mutations
year: 2011
streams:
- neuroscience
solved_by: Human
epistemic_status: replicated
distillation_status: trusted
source_tier: A
license: OA-Verified
source_sha256: be9d1113f77383882fa4cc302c14adf68bf03f29e217e358629606bb9b863a8e
one_sentence_insight: Trio-based exome sequencing reveals that de novo protein-altering mutations at highly
  conserved residues substantially contribute to genetic risk in sporadic autism spectrum disorders.
the_trick: By sequencing all three members of each family trio and filtering candidate variants against
  large population databases (dbSNP, 1000 Genomes, 1490 other exomes), the team could distinguish true
  de novo mutations from undercalling artifacts in parents or false positives in probands. Evolutionary
  conservation scores (GERP) and amino-acid replacement severity (Grantham) then identified which de novo
  events were functionally impactful rather than neutral noise.
counterfactual: Without trio phasing, the expected rarity of true de novo events (less than one per trio)
  would make it impossible to separate genuine mutations from systematic calling errors, leaving the genetic
  architecture of sporadic ASD largely opaque.
enabling_conditions:
- Whole-exome sequencing of all three family members (proband and both parents) to enable direct de novo
  phasing
- Large population variant databases (dbSNP, 1000 Genomes, 1490 additional exomes) for rigorous filtering
  of common polymorphisms
- Sanger sequencing confirmation of candidate de novo calls to eliminate false positives
- Evolutionary conservation metrics (GERP) and amino-acid severity scores (Grantham) to prioritize functionally
  impactful mutations
- Sufficient exome coverage (~90% of 26.4 Mb primary target) to call variants reliably
problem_structure:
  objects: Protein-coding genomic variants (single-nucleotide changes and small indels) in exome-captured
    regions, each annotated with conservation (GERP) and amino-acid replacement severity (Grantham) scores,
    observed across parent-offspring trios.
  unknown: The set of de novo, protein-altering mutations that are genuinely absent in both parents, present
    in the proband, and functionally impactful enough to contribute causally to sporadic ASD.
  constraints: True de novo events are expected to be extremely rare (less than one per trio in the targeted
    exome), so most apparent de novo calls are artifacts from parental undercalling or proband false positives.
    Locus heterogeneity means no single gene explains all cases. Only coding-region mutations are captured;
    non-coding regulatory variants and large structural variants below exome resolution are invisible.
  objective: Identify de novo protein-altering mutations that are statistically enriched at highly conserved
    residues and disruptive amino-acid changes, distinguishing genuine causal events from sequencing noise
    and neutral background variation.
  regime: Small-sample regime (20 trios) where individual loci cannot be assessed statistically, requiring
    enrichment-based inference across mutation classes rather than per-gene significance testing.
  invariants: 'Mendelian inheritance patterns hold: a true de novo mutation must be absent in both parents''
    genotypes. Population allele frequencies are stable reference points. Evolutionary conservation at
    a given residue is a fixed property independent of the disease under study.'
failed_attempts:
- approach: Array-based comparative genomic hybridization (CGH) to detect large de novo copy number variants
  operator_class: prior_heuristic
  failure_class: missing_observable
  why_it_failed: Array-based CGH analysis of 20 screened trios failed to identify any large (>250 kbp)
    de novo CNVs, indicating that structural variants alone could not explain sporadic ASD in these families
    and that the method was blind to smaller protein-altering point mutations.
  span: s:004
- approach: Genome-wide approaches targeting individually rare events of major effect without trio phasing
  operator_class: prior_heuristic
  failure_class: non_identifiability_or_confounding
  why_it_failed: Without sequencing parents alongside probands, distinguishing genuine de novo mutations
    from inherited rare variants or sequencing artifacts was impossible, and the expected rarity of true
    de novo events meant most apparent calls would result from undercalling in parents or systematic false
    positives in the proband.
  span: s:005
operator_interface:
  requires:
  - A family triad (affected proband + two unaffected parents) enabling Mendelian-consistency phasing
  - A sufficiently large population variant database to filter common polymorphisms
  - An evolutionary conservation metric computable per residue (e.g., multi-species alignment score)
  - Targeted capture or sequencing coverage adequate to call variants at ~90% of the target region
  produces:
  - A ranked list of de novo protein-altering mutations filtered by conservation and replacement severity
  - Statistical enrichment evidence (p-values) that candidate mutations are under stronger selection than
    background
  - Candidate gene-disease links with severity correlation for downstream functional validation
  conflicts_with:
  - Cases where parental genotypes are unavailable (no trio phasing possible)
  - Diseases driven primarily by non-coding regulatory mutations outside the captured target
  - Loci where the expected de novo rate is so low that single-trio detection is statistically meaningless
operator_card:
  operator_class: unclassified_novel
  proposed_operator_class: comparative_genomic_contrast_with_conservation_filter
  abstract_form: 'Contrast a high-noise candidate set from a target sample against both a population-frequency

    null and a family-based Mendelian-consistency null, then rank surviving candidates by an

    independent evolutionary-conservation metric to isolate functionally impactful events from

    systematic artifacts.

    '
  before_state: 'A heterogeneous set of sequence variants in a target sample, contaminated by common

    polymorphisms, sequencing artifacts, and inherited rare variants, with no ability to

    distinguish genuinely novel events from noise.

    '
  obstacle: 'The expected rate of true novel events is far below the false-positive rate of variant

    calling, making it impossible to separate signal from artifact without an independent

    reference; additionally, locus heterogeneity means no single gene is a priori suspect.

    '
  transformation: '(1) Family-based phasing: require that each candidate variant is absent in both parental

    genomes, converting a noisy variant list into a set of putative de novo events.

    (2) Population-frequency filtering: remove any variant present in large population databases.

    (3) Conservation-based ranking: score each surviving variant by evolutionary conservation

    and amino-acid replacement severity, then test for enrichment against a background null

    distribution to identify functionally impactful candidates.

    '
  invariant_exploited: 'Mendelian inheritance provides a hard constraint (a true de novo mutation must
    be absent

    in both parents), and evolutionary conservation provides an orthogonal, independent signal

    of functional importance that is uncorrelated with sequencing error profiles.

    '
  cost_paid: 'Requires sequencing three individuals per case (3× cost), large population reference

    databases, multi-species alignments for conservation scoring, and orthogonal validation

    (e.g., Sanger sequencing) for each candidate; limited to coding regions within capture

    target, missing non-coding and structural variation.

    '
  preconditions:
  - Family triad (or equivalent phasing reference) is available for each case
  - Population variant databases of sufficient size exist to filter common polymorphisms
  - Evolutionary conservation metric is computable for the target residues
  - Sequencing coverage is adequate to call variants at the target resolution
  failure_modes:
  - Without parental genotypes, de novo calls are indistinguishable from inherited rare variants or artifacts
  - Non-coding regulatory mutations outside the captured target are invisible
  - Very small sample sizes preclude locus-level statistical significance even for deleterious mutations
  - The multihit model (combining de novo and inherited variants) remains speculative without larger cohorts
sources:
- id: PMC-3115696
  title: Exome sequencing in sporadic autism spectrum disorders identifies severe de novo mutations
  url: https://doi.org/10.1038/ng.835
solves:
- P-exome-sequencing-in-sporadic-autism-spectrum-disorders-i
uses:
- trio-based-family-phasing
- population-database-frequency-filtering
- evolutionary-conservation-scoring
- amino-acid-replacement-severity-scoring
- sanger-sequencing-validation
breaks_obstacle:
- de-novo-mutation-vs-artifact-confound
- locus-heterogeneity-in-sporadic-disease
- array-resolution-blind-spot-for-point-mutations
depends_on: []
combines_with:
- PMC-7334197
provenance:
  domain_engineer:
    role: eng-15
    exec_on: eng-01
    box: BoxA
    port: '19001'
    tok_s: 62.89
  clarity_editor:
    role: eng-08
    exec_on: eng-06
    box: BoxB
  operator_normalizer:
    role: eng-10
    exec_on: eng-05
    box: BoxB
  intake_triage:
    role: eng-11
    exec_on: eng-12
    box: BoxD
  faithfulness_auditor:
    role: eng-18
    exec_on: eng-03
    box: BoxA
    score: 5
  blind_critic:
    role: eng-16
    exec_on: eng-16
    box: BoxE
    score: 5
---

## 0. One-Sentence Insight & The Trick
- **One-Sentence Insight:** Trio-based exome sequencing of sporadic ASD cases reveals that de novo protein-altering mutations at highly conserved residues substantially contribute to genetic risk, with potentially causative events found in 4/20 probands, particularly among more severely affected individuals [s:002].
- **The Trick:** By sequencing all three members of each family trio and filtering against large population databases (dbSNP, 1000 Genomes, 1490 other exomes), the team could distinguish true de novo mutations from undercalling artifacts in parents or false positives in probands, then use evolutionary conservation scores (GERP) and amino-acid replacement severity (Grantham) to identify functionally impactful events [s:005][s:008].
- **Counterfactual:** Without trio phasing, the expected rarity of true de novo events (<1/trio) would make it impossible to separate genuine mutations from systematic calling errors, leaving the genetic architecture of sporadic ASD largely opaque [s:005].

## 1. What Was the Problem?
Autism spectrum disorders have a strong genetic component complicated by substantial locus heterogeneity, meaning many different genes can contribute to risk [s:002]. The genetic basis for the vast majority of sporadic ASD cases—those without multiple affected family members—remained unknown [s:003]. Evidence suggested that sporadic cases might differ from multiplex families, being more likely to result from de novo mutation events rather than inherited variants [s:003]. Array-based analysis could detect large de novo copy number variants (CNVs) but missed smaller, protein-altering point mutations [s:003]. The challenge was to identify the specific genes and mutations driving sporadic ASD, requiring a method sensitive enough to find rare, individually impactful events across a heterogeneous genetic landscape [s:002][s:003].

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)
Array-based CGH analysis of large de novo CNVs failed to identify large (>250 kbp) de novo CNVs in the 20 screened trios, indicating that structural variants alone could not explain sporadic ASD in these families [s:004]. The bottleneck was twofold: first, the expected rarity of true de novo events in the targeted exome (<1/trio) meant that most apparently de novo variants would result from undercalling in parents or systematic false positive calls in the proband [s:005]. Second, without sequencing parents alongside probands, distinguishing genuine de novo mutations from inherited rare variants or sequencing artifacts was impossible [s:005]. Prior genome-wide approaches discovered individually rare events of major effect but could not systematically identify the protein-altering point mutations that might underlie sporadic cases [s:003].

## 3. What Solution Worked
The team sequenced exomes of 20 sporadic ASD trios (60 individuals total), using in-solution hybrid capture and Illumina sequencing on whole-blood derived genomic DNA [s:005]. They obtained sufficient coverage to call variants for ~90% of the primary target (26.4 Mb) [s:005]. Variants were filtered against dbSNP, 1000 Genomes Pilot Project data, and 1490 other exomes, then confirmed by Sanger sequencing [s:005]. They identified 21 de novo mutations, of which 11 were protein-altering [s:002]. Protein-altering mutations were significantly enriched for changes at highly conserved residues (GERP: p<0.001) and disruptive amino acid mutations (Grantham: p=0.015) compared to common control SNVs [s:008]. Potentially causative de novo events were identified in 4/20 probands in FOXP1, GRIN2B, SCN1A, and LAMC3, all among the most severely affected individuals [s:002][s:009].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)
1. **Trio sequencing and coverage:** All 60 individuals (20 trios) were sequenced separately, achieving ~90% coverage of the 26.4 Mb primary target with 99.7% genotype concordance with SNP microarray data [s:005].
2. **Rigorous filtering:** Variants were filtered against dbSNP, 1000 Genomes, and 1490 other exomes to eliminate common polymorphisms, then Sanger sequencing confirmed candidate de novo events [s:005].
3. **Mutation rate validation:** The observed protein-coding de novo rate (0.9 events/trio) was slightly higher than expected (0.59 events/trio), suggesting identification of the majority of de novo events [s:006].
4. **Conservation-based enrichment:** De novo protein-altering mutations showed significantly higher GERP scores (mean 4.349, p<0.001 vs. common controls) and Grantham scores (mean 104.3, p=0.015), indicating stronger selection and functional impact [s:008][s:016].
5. **Severity correlation:** The four probands with potentially causative de novo mutations (FOXP1, GRIN2B, SCN1A, LAMC3) were among the most severely affected based on IQ and calibrated severity score (CSS) [s:009].
6. **Multihit model demonstration:** Proband 12817 carried both a de novo FOXP1 frameshift and an inherited CNTNAP2 missense variant, with functional assays showing wild-type FOXP1 reduced CNTNAP2 expression (p=0.0005) while the truncated protein increased it three-fold (p=0.0056) [s:013].

## 5. Concrete Walkthrough / Core Equation
Consider a simplified enrichment test: we have 10 de novo protein-altering mutations from ASD probands with GERP scores, and we want to test whether their mean GERP score is significantly higher than expected under a null distribution built from control variants [d:toy_check]. The paper reports a proband mean GERP of 4.349 [s:016]. We simulate 1000 trials of 10 randomly selected control SNVs, compute the mean GERP for each trial, and calculate the empirical p-value as the fraction of trials where the control mean equals or exceeds 4.349 [d:toy_check].

```python
# [d:toy_check]
import numpy as np

# Simulate null distribution of mean GERP from 10 random control SNVs
np.random.seed(42)
n_trials = 1000
n_snvs_per_trial = 10
# Assume control GERP scores follow a distribution centered lower than proband mean
control_gerp_pool = np.random.normal(loc=2.0, scale=1.5, size=10000)
proband_mean_gerp = 4.349  # From paper [s:016]

# Build null distribution
null_means = np.array([
    np.mean(np.random.choice(control_gerp_pool, size=n_snvs_per_trial, replace=False))
    for _ in range(n_trials)
])

# Empirical p-value: fraction of null means >= observed proband mean
p_value = np.mean(null_means >= proband_mean_gerp)

# Verify p-value is small (paper reports p<0.001)
assert p_value < 0.01, f"p-value {p_value} should be small"
print(f"Empirical p-value: {p_value:.4f}")
```
[d:toy_check]

## 6. Verification & Where It Breaks
The approach was verified through Sanger sequencing confirmation of de novo calls [s:005], high genotype concordance (99.7%) with SNP microarray data [s:005], and a de novo mutation rate (0.9 events/trio) consistent with expectations [s:006]. The enrichment of conservation scores (GERP p<0.001) and amino-acid disruption (Grantham p=0.015) provided independent statistical validation [s:008]. However, the study's small sample size (20 trios) precluded statistical assessment for any specific locus despite the deleterious nature of mutations [s:007]. The multihit model hypothesis—combining de novo and inherited variants—remains speculative and requires exploration in much larger numbers of affected/unaffected sibling pairs [s:014]. Additionally, distinguishing primary from secondary effects will require better understanding of underlying biology and identification of interacting genetic and environmental factors [s:015]. The approach may also miss non-coding regulatory mutations or structural variants below the exome capture resolution [s:003][s:004].
