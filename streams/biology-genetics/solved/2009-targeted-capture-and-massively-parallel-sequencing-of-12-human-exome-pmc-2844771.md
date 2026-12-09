---
schema_version: '2.1'
id: PMC-2844771
kind: solved_problem
title: Targeted capture and massively parallel sequencing of 12 human exomes
year: 2009
streams:
- biology-genetics
solved_by: Human
epistemic_status: replicated
distillation_status: trusted
source_tier: A
license: OA-Verified
source_sha256: af32958da45deeb2c4e04d8a639186bfe5ad2b4cd20dffa7fdef80196d6eff7e
one_sentence_insight: Two rounds of array-based capture from just 10 µg of DNA, combined
  with a multi-step population filter, enable cost-effective exome-wide variant discovery
  and causal-gene identification.
the_trick: A second custom microarray is designed per individual to target regions
  that the first array failed to capture, exploiting the finding that capture failure
  is consistent across individuals so the same second-round probes work for everyone.
  This two-round hybridization, combined with filtering against eight HapMap exomes
  to eliminate common variants, collapses thousands of candidate genes down to a single
  causal locus.
counterfactual: Without the second custom array, roughly 4% of coding bases would
  remain uncovered, degrading sensitivity for rare variant detection. Without the
  HapMap population filter, over 2,000 candidate genes would persist even after intersecting
  four affected individuals, making causal-gene identification impossible.
enabling_conditions:
- Consistency of capture failure across individuals, enabling a shared second-round
  array design
- Availability of population reference exomes (eight HapMap samples) to filter common
  variants
- Illumina GA2 massively parallel sequencing providing sufficient throughput at low
  per-base cost
- Agilent 244K microarray platform with probe density sufficient to tile CCDS coding
  targets
- Short-read mapping and quality-recalibration pipeline (Maq, ELAND) achieving ≥8×
  coverage on 96.3% of targeted bases
problem_structure:
  objects: Protein-coding exons (~180,000 exons spanning ~30 Mb) fragmented into short
    genomic libraries; microarray probe sets; population variant frequency tables;
    per-individual genotype calls at each covered coordinate.
  unknown: The set of rare, functionally impactful coding variants (nonsynonymous
    cSNPs, splice-site disruptions, coding indels) unique to affected individuals,
    and ultimately the single causal gene among them.
  constraints: DNA input limited to 10 µg; sequencing depth must reach ≥8× with phred-like
    consensus quality ≥30 for confident variant calls; only ~1% of the genome is coding;
    short-read sequencing cannot resolve segmentally duplicated regions or structural
    variants.
  objective: Maximize fraction of coding bases covered at variant-calling quality
    while minimizing cost relative to whole genome sequencing, then minimize the candidate
    gene set to a single causal locus via population-frequency filtering.
  regime: 'Early second-generation sequencing era (~2009): per-sample sequencing cost
    is high relative to array-based capture; cohort sizes are small (single digits
    to low dozens); variant catalogs (dbSNP) are sparse; population reference panels
    are limited to a handful of samples.'
  invariants: The coding target space (~30 Mb of CCDS-annotated exons) is fixed; capture
    efficiency is a property of probe design and sequence context, not of the individual;
    concordance with orthogonal genotyping (Illumina Human1M-Duo) is ~99.9% for homozygous
    calls, establishing a reliable ground-truth ceiling.
failed_attempts:
- approach: Hodges et al. (2007) exome enrichment using 140 µg of genomic DNA and
    seven microarrays
  operator_class: prior_heuristic
  failure_class: quadratic_or_superlinear_scaling
  why_it_failed: The protocol required 140 µg of genomic DNA and seven microarrays
    per individual, making DNA input and reagent cost prohibitive for scaling to multiple
    individuals or larger cohorts.
  span: s:003
- approach: Restricting to nonsense mutations and resequencing tumor DNA to narrow
    causal candidates
  operator_class: prior_heuristic
  failure_class: missing_observable
  why_it_failed: These filters greatly limited sensitivity by excluding non-nonsense
    variant types and applied only to a subset of disease mechanisms, leaving many
    causal variants undetected.
  span: s:013
- approach: Requiring that a gene contain variants in multiple affected individuals
    without population-frequency filtering
  operator_class: prior_heuristic
  failure_class: combinatorial_blowup
  why_it_failed: Even after intersecting four affected individuals' exomes, over 2,000
    candidate genes remained because each human genome carries many apparently private
    mutations by chance, making the candidate set too large to resolve without a common-variant
    filter.
  span: s:014
operator_interface:
  requires:
  - A known target subset constituting a small fraction of a large search space
  - A reference coordinate system for probe design and read alignment
  - A population-level variant catalogue for common-variant filtering
  - Sufficient sample size to apply multi-sample intersection filtering
  produces:
  - High-confidence variant calls restricted to the target subset at ~20-fold cost
    reduction
  - A filtered candidate set reduced from thousands to single-digit causal loci via
    multi-sample intersection
  conflicts_with:
  - Diseases governed by recessive inheritance where single-gene intersection logic
    fails
  - Targets in segmentally duplicated or structurally complex regions inaccessible
    to short-read mapping
  - Non-coding or structural variants outside the captured target subset
operator_card:
  operator_class: divide_and_conquer_or_multiscale
  abstract_form: 'Partition a large search space into a small high-value subset via
    targeted enrichment, apply iterative probe refinement to close coverage gaps,
    then reduce the candidate solution set through multi-sample intersection filtering
    against a population reference.

    '
  before_state: 'A large unstructured search space (~300× larger than the target subset)
    with no efficient way to isolate the relevant region, and a high background of
    spurious candidate solutions that cannot be distinguished from true signals in
    any single sample.

    '
  obstacle: 'The target subset is too small and fragmented to justify exhaustive search
    of the full space, and even after enrichment, the number of apparently private
    candidate solutions per sample remains too large for causal identification without
    a principled filtering cascade.

    '
  transformation: '(1) Enrich the target subset from the full space using a two-round
    iterative capture protocol where the second round''s probe set is custom-designed
    to close coverage gaps identified in the first round, exploiting the consistency
    of capture failure across samples. (2) Apply a multi-step filtering cascade—catalogue
    removal, then population-reference intersection—to reduce the candidate solution
    set from thousands to a single locus.

    '
  invariant_exploited: 'Capture failure is consistent across individuals (the same
    regions are poorly captured in every sample), so a single custom second-round
    probe design per sample systematically closes the same structural gaps, making
    the two-round protocol a convergent refinement rather than a random retry.

    '
  cost_paid: '~4% of known heterozygous genotypes fall at coordinates with insufficient
    coverage for confident calls; structural and non-coding variants outside the target
    subset are entirely missed; segmentally duplicated regions remain inaccessible
    to short-read approaches; the multi-sample intersection filter requires autosomal
    dominant inheritance for straightforward causal identification.

    '
  preconditions:
  - A known target subset that is a small, well-defined fraction of the full search
    space
  - A reference coordinate system enabling probe design and read alignment
  - A population-level variant catalogue sufficient to filter common background signals
  - Multiple independent samples sharing the same phenotype for intersection filtering
  failure_modes:
  - Target subset is too large relative to the full space, negating the cost advantage
    of enrichment
  - Capture failure is sample-specific rather than consistent, preventing effective
    second-round probe refinement
  - Inheritance model is recessive or complex, breaking the multi-sample intersection
    logic
  - True causal signal lies in structurally complex or duplicated regions inaccessible
    to the enrichment and mapping pipeline
sources:
- id: PMC-2844771
  title: Targeted capture and massively parallel sequencing of 12 human exomes
  url: https://doi.org/10.1038/nature08250
solves:
- P-targeted-capture-and-massively-parallel-sequencing-of-12
uses: []
breaks_obstacle:
- noisy-per-unit-variance-from-few-replicates
depends_on: []
combines_with:
- PMC-4851738
- W2168909179
provenance:
  memory_snapshot_sha: 0d6c9390d500
  domain_engineer:
    role: eng-13
    exec_on: eng-13
    box: BoxD
    port: '19013'
    tok_s: 57.92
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
    exec_on: eng-17
    box: BoxE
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

- **One-Sentence Insight:** By hybridizing shotgun genomic libraries to two Agilent 244K microarrays targeting CCDS coding regions and sequencing on Illumina GA2, one can identify rare and common variants across 307 Mb of coding sequence from twelve human exomes at 20-fold lower cost than whole genome sequencing [s:002][s:018].
- **The Trick:** Two rounds of array-based capture—first against CCDS20070227, then a custom second array targeting poorly captured regions—combined with a second-array design strategy that exploits the consistency of capture failure across individuals, enabling 99.7% of targeted bases to be covered at least once and 96.3% (25.6 Mb) to reach variant-calling quality at ≥8× coverage and phred-like consensus quality ≥30 [s:004][s:028].
- **Counterfactual:** Without the second custom array and without the eight HapMap exomes as a common-variant filter, the FSS candidate gene list would have remained above 2,000 genes even after intersecting four affected individuals, making causal-gene identification impossible [s:014].

## 1. What Was the Problem?

Protein-coding regions constitute ~1% of the human genome (~30 Mb) split across ~180,000 exons, yet whole genome sequencing remains far too expensive for large cohorts [s:002][s:003]. Genome-wide association studies suggest common variants explain only a small fraction of heritable risk, raising the question of whether rare, highly penetrant coding variants account for unexplained heritability [s:002]. The bottleneck was twofold: (1) efficiently isolating this fragmentary genomic subset from 10 µg of DNA at scale, and (2) distinguishing the causal variant among the large number of apparently private mutations present by chance in any single human genome [s:003][s:013]. Hodges et al. (2007) had demonstrated exome enrichment using 140 µg of genomic DNA and seven microarrays, but this was impractical for routine use [s:003]. The challenge was to develop a protocol that reduced DNA input and array count while maintaining sensitivity and specificity for variant discovery across protein-coding regions [s:002][s:003].

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)

The Hodges et al. (2007) protocol required 140 µg of genomic DNA and seven microarrays, making it impractical for scaling to multiple individuals [s:003]. Brute-force exome sequencing with conventional technology was expensive relative to what second-generation platforms could achieve [s:003]. Even with improved capture, a fundamental analytical bottleneck remained: the large number of apparently private mutations in any single genome makes it difficult to identify which variant is causal, even when restricting to nonsynonymous variants alone [s:013]. Simply requiring that a gene contain variants in multiple affected individuals was insufficient—over 2,000 candidate genes remained after intersecting four FSS exomes [s:014]. Prior approaches to this filtering problem, such as restricting to nonsense mutations and resequencing tumor DNA, greatly limited sensitivity and applied only to a subset of disease mechanisms [s:013].

## 3. What Solution Worked

The team developed a two-array hybridization capture protocol starting from only 10 µg of genomic DNA [s:003]. The first array (common to all individuals) contained 241,071 probes designed against CCDS20070227 targets; the second array was custom-designed per individual against regions poorly captured by the first array plus CCDS20080902 updates [s:028]. After hybridization to Agilent 244K arrays, post-enrichment libraries were sequenced as single-end 76 bp reads on Illumina Genome Analyzer II, generating on average 6.4 Gb of mappable sequence per individual—20-fold less than whole genome sequencing [s:004][s:033]. For disease gene identification, the team applied a multi-step filtering cascade: removing dbSNP-catalogued variants, then filtering against eight HapMap exomes, which together narrowed candidates to a single gene (MYH3) [s:014]. The approach achieved 99.7% of targeted bases covered at least once, with 96.3% (25.6 Mb) covered at ≥8× and phred-like consensus quality ≥30 [s:004].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)

1. **Library preparation:** 10 µg genomic DNA was sonicated, end-repaired, A-tailed, and ligated with adaptors SLXA_1 and SLXA_2, then size-selected for 150–250 bp fragments and bulk-PCR amplified [s:024][s:025][s:026].
2. **Two-round hybridization capture:** Each library was hybridized to two Agilent 244K arrays (66 hrs at 65°C with rotation), washed, eluted at 95°C, and re-amplified by 30-cycle PCR [s:029][s:030][s:031][s:032].
3. **Sequencing and mapping:** Post-enrichment libraries were sequenced as single-end 76 bp reads on Illumina GA2; reads were quality-recalibrated by ELAND alignment to hg18, then mapped with Maq v0.7.1 [s:033][s:034].
4. **Variant calling:** Duplicate reads were removed; only coordinates with ≥8× coverage and phred-like consensus quality ≥30 were used for downstream analysis [s:036].
5. **Quality validation:** Concordance with array-based genotyping reached 99.94% for homozygous (n = 219,077) and 99.57% for heterozygous (n = 43,070) genotypes [s:005].
6. **Disease gene identification:** Filtering by removing dbSNP variants and intersecting with eight HapMap exomes narrowed FSS candidates to MYH3—the only gene where at least one nonsynonymous cSNP, splice-site disruption, or coding indel was observed in all four affected individuals [s:014].

## 5. Concrete Walkthrough / Core Equation

The paper extrapolates observed variant counts to a genome-wide estimate by scaling from the callable target (26.6 Mb) to an estimated exome size of exactly 30 Mb, using a multiplicative factor of 30/26.6 = 1.13 [s:041]. This simple ratio accounts for regions excluded due to poor mappability. We verify this extrapolation identity with a deterministic numpy check [d:toy_check].

```python
# [d:toy_check]
import numpy as np

# Target size after mappability filtering (from [s:035])
target_bp = 26_553_795  # bp remaining after removing poorly mappable regions

# Estimated exome size used for extrapolation (from [s:041])
exome_estimate_bp = 30_000_000

# Scaling factor stated in [s:041]: 30 / 26.6 = 1.13
# Using the paper's rounded Mb values:
scaling_factor = 30.0 / 26.6  # = 1.1278...

# Verify the factor rounds to 1.13 as stated
assert np.isclose(round(scaling_factor, 2), 1.13), "Scaling factor mismatch"

# Example: if 17,272 cSNPs were called per individual on average [s:007],
# the extrapolated genome-wide estimate would be:
observed_cSNPs = 17_272
extrapolated_cSNPs = observed_cSNPs * scaling_factor
# Should be ~19,479 — consistent with paper's Table 2b estimates
assert extrapolated_cSNPs > observed_cSNPs, "Extrapolation must increase count"
assert np.isclose(extrapolated_cSNPs, 19479.3, atol=1.0), "Extrapolation value off"
```

## 6. Verification & Where It Breaks

**Verification:** Concordance with Illumina Human1M-Duo array genotypes was 99.94% for homozygous calls (n = 219,077) and 99.57% for heterozygous calls (n = 43,070) [s:005]. Comparison to MIP capture data showed 99.9% of all cSNPs (n = 4,620) and 100% of novel cSNPs (n = 334) were concordant [s:005]. For coding indels, 20 of 21 successful PCR/Sanger assays verified novel calls (1 false positive) [s:010]. The average probability of detecting a mutation in all four FSS individuals across all genes was 86% [s:015].

**Where it breaks:** Sensitivity was limited in that ~4% of known heterozygous genotypes were at coordinates with insufficient coverage for a confident call [s:006]. Exome sequencing does not identify structural and non-coding variants found by whole genome sequencing [s:017]. Detection of mutations in segmentally duplicated regions remains challenging with short-read sequencing [s:015]. The approach relies on autosomal dominant inheritance for straightforward causal-gene identification; recessive diseases require different filtering logic [s:016]. Additionally, the catalogue of common nonsense mutations remains incomplete, meaning genome-wide estimates of rare nonsense mutations (10 for non-Africans, 20 for Yoruba) are likely overestimates [s:009].
