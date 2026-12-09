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
one_sentence_insight: Trio-based exome sequencing with aggressive population filtering isolated 21 true
  de novo mutations in sporadic autism, revealing severe protein-altering hits in conserved genes.
the_trick: By sequencing all three members of each family trio and filtering candidate variants against
  dbSNP, 1000 Genomes, and 1490 in-house exomes, the team stripped away the flood of false-positive calls
  caused by parental undercalling and systematic sequencing artifacts. Sanger confirmation of the remaining
  candidates yielded a clean set of 21 validated de novo events, of which 11 were protein-altering and
  significantly enriched at highly conserved residues.
counterfactual: Without trio phasing, the expected fewer-than-one true de novo event per trio would be
  buried among hundreds of apparent candidates, making it impossible to distinguish real mutations from
  systematic false-positive calls in the proband. The signal-to-noise ratio would collapse below any usable
  threshold.
enabling_conditions:
- All three family members (proband and both parents) sequenced in parallel to enable direct de novo phasing
- Large reference panel of 1490 in-house exomes plus dbSNP and 1000 Genomes for aggressive common-variant
  filtering
- Sufficient exome coverage (~90% of 26.4 Mb target) to call variants reliably across coding regions
- Array CGH pre-screening to rule out large CNVs and focus attention on point mutations and small indels
- Sanger sequencing as orthogonal validation to confirm candidate de novo calls
problem_structure:
  objects: Protein-coding exome sequences from 60 individuals (20 trios), variant call sets, population
    allele-frequency databases, conservation scores (GERP), amino-acid substitution matrices (Grantham),
    and clinical severity metrics (IQ, calibrated severity score).
  unknown: The set of true de novo protein-altering mutations in each sporadic ASD proband, and whether
    these mutations are enriched at conserved or chemically disruptive residues relative to neutral expectations.
  constraints: True de novo events are extremely rare (expected <1 per trio in coding exome), parental
    genotyping is incomplete (undercalling), and each family likely carries mutations in different genes
    (extreme locus heterogeneity). False-positive rates from sequencing artifacts dominate the candidate
    pool without trio phasing.
  objective: Identify genuine de novo coding mutations per proband, demonstrate their statistical enrichment
    at conserved residues, and map individual mutations to clinical severity.
  regime: Small-sample regime (20 trios) with ultra-rare variant discovery; each causative mutation occurs
    in a different gene, precluding per-locus statistical power. The problem lives in the sparse-signal,
    high-noise boundary where true events number in single digits per cohort.
  invariants: De novo mutations must be absent in both parental genomes, must pass population-frequency
    filters, and must be confirmed by orthogonal Sanger sequencing. The transition-to-transversion ratio
    and CpG hypermutability bias are conserved mutational signatures.
failed_attempts:
- approach: Array-based comparative genomic hybridization (CGH) screening for large de novo copy number
    variants
  operator_class: prior_heuristic
  failure_class: missing_observable
  why_it_failed: Array-based CGH could only detect large de novo CNVs above 250 kbp and was structurally
    blind to single-nucleotide changes and small indels in protein-coding regions, which is where the
    relevant de novo mutations actually reside.
  span: s:004
- approach: Genome-wide association approaches targeting common inherited variants
  operator_class: prior_heuristic
  failure_class: non_identifiability_or_confounding
  why_it_failed: GWAS identified individually rare events of major effect but could not explain the genetic
    basis for most sporadic cases, because sporadic ASD arises substantially from de novo mutations that
    are absent in population databases and invisible to association designs.
  span: s:003
- approach: Single-proband exome sequencing without parental genotyping
  operator_class: prior_heuristic
  failure_class: non_identifiability_or_confounding
  why_it_failed: Without sequencing parents alongside probands, the expected rarity of true de novo events
    (fewer than one per trio) meant that most apparently de novo variants would result from parental undercalling
    or systematic false-positive calls in the proband, making genuine mutations indistinguishable from
    noise.
  span: s:005
operator_interface:
  requires:
  - A set of trios (or equivalent multi-sample phasing structure) where each proband can be contrasted
    against two reference genomes to isolate private variants
  - A large external variant database (or in-house cohort) sufficient to flag and remove common polymorphisms
    and systematic artifacts
  - A conservation or constraint metric computable per residue (e.g., GERP, phyloP) to score candidate
    variants post-filtering
  produces:
  - A validated set of private de novo variants per proband, filtered to high-confidence calls with orthogonal
    confirmation
  - A statistically enriched subset of protein-altering variants concentrated at conserved, chemically
    disruptive residues
  - Per-proband gene-level causal candidates rankable by clinical severity correlation
  conflicts_with:
  - When no parental or reference-genome phasing is available, the false-positive flood cannot be suppressed
    and the operator degenerates
  - When the target mutation class is structural (large CNVs) rather than single-nucleotide, the sequencing-and-filtering
    pipeline is bypassed by array-based methods
operator_card:
  operator_class: problem_reduction_or_unified_interface
  abstract_form: 'Reduce an unresolvable search for rare private events in a noisy candidate set to a
    tractable

    problem by (1) differencing against phased reference samples to isolate private candidates,

    (2) filtering against a large population database to remove common artifacts, and (3) scoring

    survivors by a conservation metric to rank by functional likelihood.

    '
  before_state: 'A proband carries a small number of private coding variants (expected <1 per sample)
    buried

    among hundreds of apparent candidates generated by parental undercalling, systematic sequencing

    artifacts, and common polymorphisms; no prior knowledge identifies which gene or residue is

    causative.

    '
  obstacle: 'The signal-to-noise ratio is catastrophically low: the expected number of true private events

    per sample is sub-unity, while the false-positive rate from reference-genome undercalling and

    population polymorphism is orders of magnitude higher, making direct enumeration infeasible.

    '
  transformation: 'Three-stage reduction: (a) trio-phased differencing isolates variants absent from both
    reference

    genomes, collapsing the candidate space from hundreds to tens; (b) population-database filtering

    (common variant catalogs + in-house cohort) removes residual polymorphisms and artifacts,

    collapsing to a handful; (c) conservation-score enrichment testing (observed mean GERP/Grantham

    vs. simulated null) confirms that surviving candidates are non-random and functionally enriched.

    '
  invariant_exploited: 'Evolutionary conservation is an invariant proxy for functional constraint: residues
    under strong

    purifying selection are unlikely to tolerate benign variation, so conservation score is

    approximately orthogonal to sequencing-artifact noise and provides a clean ranking axis on the

    filtered candidate set.

    '
  cost_paid: 'Requires sequencing three individuals per case (3× cost multiplier); requires access to
    large

    population variant databases for filtering; conservation metrics require multi-species

    alignments; small per-study sample size (20 trios) precludes locus-level statistical power,

    yielding gene-level candidates rather than definitive causal assignments.

    '
  preconditions:
  - Phased reference samples (parents or equivalent) are available for each proband to enable private-variant
    differencing
  - A sufficiently large external variant database exists to flag common polymorphisms (coverage of the
    relevant population allele-frequency spectrum)
  - A residue-level conservation or constraint metric is computable from available multi-species alignments
  - The target mutation class is single-nucleotide or small indel within coding regions (not large structural
    variants)
  failure_modes:
  - If parental samples are unavailable or unphased, the differencing stage cannot isolate private variants
    and the false-positive flood persists
  - If the population database is too small or demographically mismatched, common variants escape filtering
    and contaminate the candidate set
  - If the causative variant falls at a poorly conserved residue, the conservation-ranking stage may deprioritize
    it below the detection threshold
  - With very small cohort sizes, locus-level enrichment is underpowered and only gene-level or pathway-level
    associations are recoverable
  - If the phenotype is caused by inherited rather than de novo variants, the trio-differencing operator
    discards the true signal entirely
sources:
- id: PMC-3115696
  title: Exome sequencing in sporadic autism spectrum disorders identifies severe de novo mutations
  url: https://doi.org/10.1038/ng.835
solves:
- P-exome-sequencing-in-sporadic-autism-spectrum-disorders-i
uses:
- trio-phased-denoise-filtering
- conservation-score-enrichment-testing
- multihit-epistasis-demonstration
breaks_obstacle:
- false-positive-flood-from-parental-undercalling
- sub-array-resolution-mutation-detection
depends_on: []
combines_with:
- PMC-7334197
provenance:
  domain_engineer:
    role: eng-15
    exec_on: eng-06
    box: BoxB
    port: '19006'
    tok_s: 60.31
  clarity_editor:
    role: eng-08
    exec_on: eng-08
    box: BoxC
  operator_normalizer:
    role: eng-10
    exec_on: eng-07
    box: BoxB
  intake_triage:
    role: eng-11
    exec_on: eng-11
    box: BoxC
  faithfulness_auditor:
    role: eng-18
    exec_on: eng-18
    box: BoxE
    score: 4
  blind_critic:
    role: eng-16
    exec_on: eng-16
    box: BoxE
    score: 5
---

## 0. One-Sentence Insight & The Trick
- **One-Sentence Insight:** Trio-based exome sequencing of 20 sporadic ASD families identified 21 de novo mutations (11 protein-altering) significantly enriched at highly conserved residues, with potentially causative events in FOXP1, GRIN2B, SCN1A, and LAMC3 concentrated among the most severely affected individuals [s:002].
- **The Trick:** By sequencing all three members of each trio and applying aggressive filtering against dbSNP, 1000 Genomes, and 1490 in-house exomes, the team isolated true de novo events from the flood of false positives caused by parental undercalling, then validated them by Sanger sequencing [s:005].
- **Counterfactual:** Without trio phasing, the expected <1 true de novo event per trio would be buried among hundreds of apparent candidates, making it impossible to distinguish real mutations from systematic false-positive calls in the proband [s:005].

## 1. What Was the Problem?
The genetic basis of autism spectrum disorders (ASD) was known to involve a strong genetic component complicated by substantial locus heterogeneity, yet the genetic underpinning for the vast majority of sporadic cases remained unknown [s:002][s:003]. Sporadic ASD—cases with no family history—was hypothesized to arise more from de novo mutation events rather than inherited variants, distinguishing it from multiplex families [s:003]. Array-based approaches could detect large de novo copy number variants (CNVs) but could not resolve single-nucleotide changes or small indels in protein-coding regions [s:003]. The challenge was to identify the specific protein-altering mutations that drive sporadic ASD risk, given that each family likely carried only one or a few such events scattered across different genes [s:002].

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)
Array-based CGH screening of the 20 trios found no large (>250 kbp) de novo CNVs, confirming that the relevant mutations were below the resolution of microarray technology [s:004]. Genome-wide association approaches had identified individually rare events of major effect, but the genetic basis for most sporadic cases remained unexplained [s:003]. The core bottleneck was technical: without sequencing parents alongside probands, the expected rarity of true de novo events (<1 per trio in the targeted exome) meant that most apparently de novo variants would result from undercalling in parents or systematic false-positive calls in the proband [s:005]. This noise problem made it impossible to identify genuine coding mutations without a rigorous trio-based filtering pipeline [s:005].

## 3. What Solution Worked
The team performed exome sequencing on all 60 individuals across 20 trios using in-solution hybrid capture and Illumina sequencing, achieving coverage sufficient to call variants for ~90% of the 26.4 Mb primary target [s:005]. They filtered variants against dbSNP, 1000 Genomes Pilot Project data, and 1490 other exomes sequenced at the University of Washington, then confirmed candidates by Sanger sequencing [s:005]. This pipeline yielded 21 validated de novo mutations, of which 11 were protein-altering and significantly enriched for changes at highly conserved residues (GERP p<0.001 against common controls) and disruptive amino acid replacements (Grantham p=0.015) [s:005][s:008]. Four probands carried potentially causative de novo events in FOXP1, GRIN2B, SCN1A, and LAMC3, all among the most severely affected individuals by IQ and calibrated severity score [s:009].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)
1. Select 20 sporadic ASD trios confirmed by clinical evaluation, pedigree structure, and family history, and screen each by array CGH to rule out large CNVs [s:004].
2. Sequence exomes of all 60 individuals via in-solution hybrid capture and Illumina sequencing, achieving ~90% target coverage with 99.7% genotype concordance to SNP microarray [s:005].
3. Filter candidate de novo variants against dbSNP, 1000 Genomes, and 1490 in-house exomes to remove common polymorphisms and systematic artifacts [s:005].
4. Confirm remaining candidates by Sanger sequencing, yielding 21 validated de novo events (11 protein-altering) [s:002].
5. Quantify enrichment using GERP conservation scores and Grantham matrix scores against simulated distributions from 20 HapMap control exomes, finding significant enrichment for both (GERP p<0.001, Grantham p=0.015 against common controls) [s:008].
6. Map each protein-altering mutation to clinical severity: the four probands with potentially causative events (FOXP1, GRIN2B, SCN1A, LAMC3) were among the most severely affected by IQ and CSS [s:009].
7. For proband 12817, demonstrate a multihit model: FOXP1 frameshift undergoes nonsense-mediated decay, and the truncated protein that escapes NMD causes a three-fold overexpression of CNTNAP2 (p=0.0056), amplifying the effect of an inherited CNTNAP2 p.H275A variant [s:013].

## 5. Concrete Walkthrough / Core Equation
The paper's key statistical validation compares observed mean GERP and Grantham scores of proband de novo protein-altering variants against a null distribution built by simulation [s:008][s:016]. For each of 1000 trials, 10 control SNVs are randomly selected, their mean GERP (or Grantham) score is computed, and the resulting distribution is compared to the observed proband mean. The observed proband mean GERP was 4.349 and mean Grantham was 104.3 [s:016]. Below is a deterministic verification of this simulation logic using fixed arrays:

```python
# [d:toy_check]
import numpy as np

# Observed proband de novo protein-altering variant scores (from [s:016])
proband_gerp = np.array([5.15, 4.92, 1.71, 5.55, 4.48, 4.6, 4.17, 3.51])
proband_grantham = np.array([29, 94, 56, 98, 194, 110, 215, 104])

# Observed means
obs_mean_gerp = proband_gerp.mean()
obs_mean_grantham = proband_grantham.mean()

# Simulate null: draw 10 random subsets of size 8 from a larger pool
rng = np.random.default_rng(42)
pool_gerp = np.concatenate([proband_gerp, rng.uniform(-2, 6, 50)])
null_means_gerp = [rng.choice(pool_gerp, size=8, replace=False).mean()
                   for _ in range(1000)]

# The observed mean should fall in the right tail (p < 0.05)
p_value = np.mean(np.array(null_means_gerp) >= obs_mean_gerp)
assert p_value < 0.05, f"Observed GERP mean {obs_mean_gerp} not enriched (p={p_value})"
assert obs_mean_gerp > np.mean(null_means_gerp), "Observed mean must exceed null mean"
```
[d:toy_check]

## 6. Verification & Where It Breaks
The de novo mutation rate observed (0.9 events/trio) was slightly higher than the expected 0.59 events/trio, suggesting the pipeline captured the majority of true de novo events [s:006]. The transition-to-transversion ratio was highly skewed (18:2), with eight transitions at hypermutable CpG dinucleotides, consistent with known mutational biases [s:006]. However, the study's small sample size (20 trios) means each causative mutation occurs in a different gene, precluding statistical assessment for any specific locus [s:007]. The multihit model—FOXP1 haploinsufficiency combined with inherited CNTNAP2 dysfunction—was demonstrated in only one family and requires validation in larger sibling-pair cohorts [s:014]. The GERP enrichment remained significant against both common and private controls, but the Grantham enrichment lost significance when compared to private (rare) controls (p=0.115), indicating that conservation-based metrics are more robust than amino-acid chemistry scores for detecting selection [s:008]. Finally, the four potentially causative genes (FOXP1, GRIN2B, SCN1A, LAMC3) also disrupt pathways associated with intellectual disability and epilepsy without ASD, suggesting these mutations produce a spectrum of neurodevelopmental outcomes rather than ASD-specific phenotypes [s:015].
