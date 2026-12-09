---
schema_version: '2.1'
id: PMC-2669898
kind: solved_problem
title: Global variation in copy number in the human genome
year: 2006
streams:
- biology-genetics
solved_by: Human
epistemic_status: replicated
distillation_status: trusted
source_tier: A
license: OA-Verified
source_sha256: ed64d5d20ca99c0b5bb31a93b872580b0c349b6247179755cdadf1c5cda51472
one_sentence_insight: Copy number variation covers more nucleotide content per genome
  than SNPs, making CNV a dominant and previously underappreciated axis of human genetic
  diversity.
the_trick: 'Two complementary platforms—a high-density SNP genotyping array (500K
  EA) and a clone-based comparative genomic hybridization array (WGTP)—were run on
  the same 270 HapMap individuals, and their results were merged to produce a far
  more complete CNV map than either platform alone could deliver. Each platform excelled
  in the other''s blind spot: SNP arrays detected smaller CNVs, while clone-based
  arrays detected CNVs in duplicated genomic regions.'
counterfactual: Without the dual-platform merge, the map would have missed CNVs in
  duplicated regions (detectable only by WGTP) and small CNVs (detectable only by
  500K EA), and the total coverage of 1,447 CNVRs spanning 12% of the genome would
  have been substantially incomplete.
enabling_conditions:
- Access to a well-characterized reference DNA collection (HapMap) from four diverse
  populations of apparently healthy individuals
- Two complementary CNV detection platforms with non-overlapping sensitivity profiles
  (SNP arrays for small CNVs, clone-based arrays for duplicated regions)
- Rigorous somatic artifact filtering via karyotyping of all 268 lymphoblastoid cell
  lines and trio-based confirmation
- Algorithm training on technical replicates in well-characterized genomes to keep
  false-positive rates below 5%
- Cross-platform replication criterion to assign confidence levels to individual CNV
  calls
problem_structure:
  objects: Copy number variants (CNVs)—deletions, duplications, and complex rearrangements
    of DNA segments ≥1 kb—observed across 270 individuals from four world populations,
    detected via SNP genotyping intensity and clone-based CGH signal ratios.
  unknown: The complete genome-wide map of CNV regions (CNVRs), their population-level
    allele frequencies, their overlap with genes and segmental duplications, and their
    linkage disequilibrium properties relative to SNPs.
  constraints: CNV breakpoints cannot be precisely defined from comparative hybridization
    data; ancestral vs. derived allele states are ambiguous for most CNVs; somatic
    artifacts in cultured cell lines (especially chromosomes 9, 12, X) confound germline
    signal; false-positive rates must be controlled below 5% per experiment.
  objective: Produce a high-confidence, population-scale CNV map with cross-platform
    replication, quantify its coverage of the genome and its relationship to genes,
    segmental duplications, and disease loci, and determine whether CNVs are adequately
    tagged by surrounding SNPs for association studies.
  regime: Population-scale genomics with 270 individuals across four populations;
    CNV sizes ranging from ~1 kb to multi-megabase deletions/duplications; genome-wide
    coverage of 93.7% euchromatic sequence.
  invariants: CNV regions are defined by overlapping calls across individuals, not
    by precise breakpoints; Mendelian inheritance consistency (~0.2% discordance)
    serves as a conserved quality invariant; segmental duplications with >97% sequence
    similarity are consistently associated with CNV breakpoints via NAHR.
failed_attempts:
- approach: Single-platform SNP array CNV detection without complementary clone-based
    array coverage
  operator_class: prior_heuristic
  failure_class: missing_observable
  why_it_failed: SNP arrays detect smaller CNVs but perform poorly in duplicated genomic
    regions, leaving an entire class of CNVs—those arising via non-allelic homologous
    recombination in segmental duplications—completely invisible to the platform.
  span: s:014
- approach: Single-platform clone-based CGH array CNV detection without complementary
    SNP array coverage
  operator_class: prior_heuristic
  failure_class: expressiveness_bottleneck
  why_it_failed: Clone-based arrays detect CNVs in duplicated regions but overestimate
    boundaries for CNVs spanning only part of a clone, and they miss smaller CNVs
    that fall entirely within a single clone's footprint.
  span: s:012
- approach: Uncurated CNV calls from lymphoblastoid cell lines without somatic artifact
    filtering
  operator_class: prior_heuristic
  failure_class: non_identifiability_or_confounding
  why_it_failed: Chromosomes 9, 12, and X were particularly prone to culture-induced
    trisomy in lymphoblastoid cell lines, making it impossible to distinguish germline
    CNVs from somatic artifacts without karyotyping and trio-based confirmation.
  span: s:009
- approach: Prior studies discovering sub-microscopic CNVs without a unified population-scale
    map
  operator_class: prior_heuristic
  failure_class: missing_observable
  why_it_failed: Prior studies had discovered abundant sub-microscopic CNVs but lacked
    a unified, population-scale map, leaving the full extent, population distribution,
    and relationship to functional elements uncharacterized.
  span: s:003
operator_interface:
  requires:
  - Two or more measurement platforms with complementary but non-overlapping sensitivity
    profiles (different size ranges or genomic contexts)
  - A reference panel of well-characterized samples for algorithm threshold calibration
  - An orthogonal assay capable of independently flagging culture or preparation artifacts
  - Sufficient sample size across subpopulations to compute cross-platform replication
    rates
  produces:
  - A merged catalog of discrete variable regions with cross-platform replication
    confidence scores
  - Per-region population allele frequency estimates with differentiation statistics
  - A quantified false-positive rate bounded by calibration on reference replicates
  conflicts_with:
  - Platforms whose sensitivity profiles are redundant rather than complementary (merging
    adds no coverage)
  - Contexts where the artifact-generating process is indistinguishable from genuine
    signal by any available orthogonal assay
  - Regions where both platforms are simultaneously blind (e.g., highly repetitive
    sequences absent from both probe sets)
operator_card:
  operator_class: divide_and_conquer_or_multiscale
  abstract_form: 'Partition a detection problem across multiple heterogeneous sensing
    modalities with complementary blind spots, calibrate each modality independently
    against reference replicates, filter modality-specific artifacts via orthogonal
    assays, then merge per-modality outputs into a unified catalog whose confidence
    is determined by cross-modality replication.

    '
  before_state: 'A single sensing modality applied to a heterogeneous signal space,
    yielding high sensitivity in some regions but systematic blind spots in others;
    no calibrated false-positive bound; artifact sources indistinguishable from genuine
    signal.

    '
  obstacle: 'Each individual sensing modality has a structural blind spot determined
    by its physical or algorithmic design (e.g., resolution limits, probe design constraints),
    and uncalibrated thresholds allow false positives to accumulate; artifacts introduced
    by sample preparation mimic genuine signal, making single-modality results unreliable.

    '
  transformation: '(1) Deploy N complementary sensing modalities on the same input
    population, each covering a distinct sensitivity regime. (2) Calibrate each modality''s
    detection threshold on reference replicates to bound false-positive rate below
    a target epsilon. (3) Identify and remove modality-specific artifacts using an
    orthogonal assay independent of the sensing channel. (4) Merge per-modality detection
    calls by spatial overlap into discrete regions, assigning each region a replication
    confidence based on how many independent modalities detected it.

    '
  invariant_exploited: 'Complementarity of blind spots: the union of detection-sensitive
    regions across modalities strictly exceeds any single modality''s coverage, and
    cross-modality replication provides an empirical lower bound on true-positive
    rate that is independent of any single modality''s error model.

    '
  cost_paid: 'N-fold increase in measurement cost (one run per modality); computational
    cost of running distinct segmentation algorithms per modality; loss of resolution
    at modality boundaries where neither platform is optimal; residual false positives
    from single-modality-only detections that cannot be cross-validated.

    '
  preconditions:
  - At least two sensing modalities with demonstrably non-overlapping sensitivity
    profiles exist or can be constructed
  - A set of reference samples with known ground truth (or technical replicates) is
    available for threshold calibration
  - An orthogonal, independent assay exists to flag and remove preparation-induced
    artifacts
  - The signal space is large enough that no single modality covers it adequately
  failure_modes:
  - Modalities are redundant (same blind spots), so merging yields no coverage gain
    over the best single modality
  - Calibration reference samples are unrepresentative of the test population, leading
    to miscalibrated thresholds and inflated false-positive rates
  - Artifact-generating processes are shared across modalities, so orthogonal filtering
    cannot distinguish them from genuine signal
  - Sample size is too small for stable cross-modality replication statistics, making
    confidence scores unreliable
sources:
- id: PMC-2669898
  title: Global variation in copy number in the human genome
  url: https://doi.org/10.1038/nature05329
solves:
- P-global-variation-in-copy-number-in-the-human-genome
uses:
- dual-platform-complementary-signal-merging
- algorithm-calibration-on-reference-replicates
- somatic-artifact-filtering-via-orthogonal-assay
- cross-sample-overlap-merging-into-discrete-regions
- population-differentiation-statistic-comparison
breaks_obstacle:
- single-platform-detection-blindness
- cell-line-culture-artifacts-confounding-signal
- false-positive-swamping-without-calibration
depends_on:
- id: W2612812586
  span: s:006
combines_with:
- PMC-2592715
- PMC-7334197
provenance:
  domain_engineer:
    role: eng-13
    exec_on: eng-02
    box: BoxA
    port: '19002'
    tok_s: 55.52
  clarity_editor:
    role: eng-08
    exec_on: eng-08
    box: BoxC
  operator_normalizer:
    role: eng-10
    exec_on: eng-02
    box: BoxA
  intake_triage:
    role: eng-11
    exec_on: eng-02
    box: BoxA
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
experimental_model: human_clinical
---

## 0. One-Sentence Insight & The Trick

- **One-Sentence Insight:** Copy number variation covers more nucleotide content per genome than SNPs, making CNV a dominant and previously underappreciated axis of human genetic diversity [s:002].
- **The Trick:** Two complementary platforms—a high-density SNP genotyping array (500K EA) and a clone-based comparative genomic hybridization array (WGTP)—were run on the same 270 HapMap individuals, and their results were merged to produce a far more complete CNV map than either platform alone could deliver [s:006][s:014].
- **Counterfactual:** Without the dual-platform merge, the map would have missed CNVs in duplicated regions (detectable only by WGTP) and small CNVs (detectable only by 500K EA), and the total coverage of 1,447 CNVRs spanning 12% of the genome would have been substantially incomplete [s:014][s:013].

## 1. What Was the Problem?

Copy number variation—deletions, duplications, and complex rearrangements of DNA segments ≥1 kb—was known to influence gene expression, phenotypic variation, and disease, yet no comprehensive map existed [s:003][s:004]. CNVs encompassed more nucleotide content per genome than SNPs, but their full extent, population distribution, and relationship to functional elements remained uncharacterized [s:002]. The challenge was to build a first-generation genome-wide CNV map across diverse human populations, using a reference DNA collection (HapMap) from apparently healthy individuals, and to determine how CNVs relate to genes, disease loci, segmental duplications, and linkage disequilibrium patterns [s:005][s:002].

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)

Prior studies had discovered abundant sub-microscopic CNVs but lacked a unified, population-scale map [s:003]. Single-platform approaches were inherently limited: SNP arrays detect smaller CNVs but perform poorly in duplicated genomic regions, while clone-based arrays detect CNVs in duplicated regions but overestimate boundaries for CNVs spanning only part of a clone [s:014][s:012]. Additionally, distinguishing germline CNVs from somatic artifacts in lymphoblastoid cell lines was a persistent confound—chromosomes 9, 12, and X were particularly prone to culture-induced trisomy [s:009]. Without rigorous quality control, false-positive rates could swamp genuine signals, and without cross-platform replication, confidence in individual CNV calls remained low [s:008][s:010].

## 3. What Solution Worked

The team deployed two complementary platforms on 270 HapMap individuals from four populations (YRI, CEU, JPT, CHB): Affymetrix 500K EA SNP arrays analyzing 474,642 SNPs, and a WGTP array of 26,574 large-insert clones covering 93.7% of euchromatic genome [s:006]. Distinct segmentation algorithms were trained to achieve <5% false-positive rates per experiment [s:008]. Somatic artifacts were filtered by karyotyping all 268 cell lines and removing aberrant chromosomes [s:009]. Overlapping CNVs from all individuals were merged into 1,447 discrete CNVRs covering ~360 Mb (12% of the genome), with 66% replicated by at least one independent method [s:013]. The two platforms complemented each other: 500K EA excelled at smaller CNVs, WGTP at CNVs in duplicated regions [s:014].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)

1. **Dual-platform screening** of 270 HapMap individuals using 500K EA SNP arrays and WGTP clone-based arrays provided complementary sensitivity across CNV size ranges and genomic contexts [s:006].
2. **Algorithm training** on technical replicates in two well-characterized genomes (NA10851, NA15510) set threshold parameters to keep false-positive rates below 5% per experiment [s:008].
3. **Somatic artifact removal** via karyotyping of all 268 cell lines identified 30 aberrant lines; aberrant chromosomes were excluded, and trio-based analysis confirmed that culture-induced changes (e.g., chromosome 12 trisomy) were absent in blood DNA [s:009].
4. **Quality validation** showed high CNV call reproducibility across technical replicates, ~0.2% Mendelian discordance at 67 biallelic CNVs in trios, and successful experimental validation of all 14 dual-platform singleton CNVs [s:010].
5. **Merging** overlapping CNVs across all 270 samples yielded 1,447 CNVRs covering 12% of the genome; 66% were replicated by cross-platform detection, locus-specific assays, or prior studies [s:013].
6. **Mechanistic analysis** revealed that 24% of CNVRs were associated with segmental duplications, consistent with non-allelic homologous recombination (NAHR) as a major CNV formation mechanism, with breakpoint-proximal segmental duplications showing >97% sequence similarity [s:016][s:019].
7. **Functional annotation** showed 58% of CNVRs overlap known RefSeq genes, deletions are biased away from genes relative to duplications (p=1.7×10⁻⁹), and enriched GO categories include cell adhesion and sensory perception [s:021][s:022][s:024].
8. **LD analysis** demonstrated that only 51% of biallelic CNVs in non-African populations are tagged by neighboring SNPs at r²>0.8, compared to 75–80% of SNPs, limiting the power of SNP-based association studies to detect CNV-driven disease signals [s:033].

## 5. Concrete Walkthrough / Core Equation

Consider the F_ST statistic for population differentiation at a biallelic CNV locus. The paper reports an average F_ST of 0.11 for 67 autosomal CNVs, very similar to 0.13 for all autosomal Phase I HapMap SNPs [s:037]. F_ST quantifies the proportion of total genetic variance attributable to allele frequency differences between populations. For a biallelic locus, F_ST = (H_T − H_S) / H_T, where H_T is the expected heterozygosity in the pooled population and H_S is the average expected heterozygosity within subpopulations. [d:toy_check]

```python
# [d:toy_check]
import numpy as np

# Three populations with biallelic CNV allele frequencies (minor allele)
p = np.array([0.30, 0.10, 0.50])  # YRI, CEU, JPT+CHB minor allele freqs
n_pop = len(p)

# Within-population heterozygosity (H_S)
H_S = np.mean(2 * p * (1 - p))

# Pooled allele frequency and pooled heterozygosity (H_T)
p_bar = np.mean(p)
H_T = 2 * p_bar * (1 - p_bar)

# F_ST = (H_T - H_S) / H_T
F_ST = (H_T - H_S) / H_T

# Verify F_ST is between 0 and 1 and matches manual calculation
assert 0 < F_ST < 1, f"F_ST={F_ST} out of range"
# Manual: H_S = mean(0.42, 0.18, 0.50) = 0.3667
# p_bar = 0.30, H_T = 2*0.30*0.70 = 0.42
# F_ST = (0.42 - 0.3667) / 0.42 ≈ 0.127
assert abs(F_ST - (0.42 - np.mean([0.42, 0.18, 0.50])) / 0.42) < 1e-10
```

[d:toy_check]

## 6. Verification & Where It Breaks

Validation was multi-layered: technical replicates (including triplicates for ten individuals) confirmed high CNV call reproducibility [s:010]. Mendelian inheritance checks at 67 biallelic CNVs in trios showed only ~0.2% discordance, consistent with genotyping error rather than de novo events [s:010]. Locus-specific quantitative assays validated 173 (12%) of the 1,447 CNVRs [s:013]. All 14 dual-platform singleton CNVs were experimentally validated, while single-platform singletons had higher false-positive rates [s:010]. However, the map has clear limitations: CNV breakpoints cannot be precisely defined, so functional sequences may flank rather than fall within CNVRs [s:021]. The comparative nature of the data makes it impossible to determine ancestral states unambiguously for most CNVs [s:015]. Somatic artifacts in cell lines remain a confound, particularly for chromosomes 9, 12, and X [s:009]. Finally, the LD analysis shows that most CNVs are poorly tagged by neighboring SNPs, meaning SNP-based genome-wide association studies have limited power to detect CNV-driven disease associations [s:033][s:042].
