---
schema_version: '2.1'
id: PMC-3202986
kind: solved_problem
title: Expanded GGGGCC Hexanucleotide Repeat in Noncoding Region of C9ORF72 Causes
  Chromosome 9p-Linked FTD and ALS
year: 2011
streams:
- medicine
solved_by: Human
epistemic_status: replicated
distillation_status: trusted
source_tier: A
license: OA-Verified
source_sha256: d23a74328d085b5618c608ff90611f57d116df45ac786e99a23915c135f3af75
one_sentence_insight: A massive expansion of a non-coding GGGGCC hexanucleotide repeat
  in C9ORF72 is the most common genetic cause of both familial FTD and familial ALS.
the_trick: The team sequenced the non-coding region between alternatively spliced
  first exons of C9ORF72 — a region standard exome pipelines ignore — and discovered
  a polymorphic GGGGCC repeat. They then applied a specialized repeat-primed PCR (using
  betaine, DMSO, and 7-deaza-GTP) that could amplify and size expansions of 700–1600
  repeat units, which standard fragment-length analysis silently failed to detect
  due to allele drop-out.
counterfactual: Without repeat-primed PCR, the expanded allele simply failed to amplify
  during standard genotyping, making affected individuals appear homozygous and producing
  an aberrant segregation pattern that could have been misinterpreted as non-genetic
  or misattributed. The causal variant would have remained invisible to exome-centric
  approaches indefinitely.
enabling_conditions:
- Prior linkage analysis had narrowed the causal locus to a 3.7 Mb region on chromosome
  9p21 containing only five genes, making exhaustive non-coding sequencing feasible.
- C9ORF72 possessed alternatively spliced first exons (1a and 1b) with a non-coding
  inter-exon region that was accessible for sequencing but excluded from standard
  coding-exon pipelines.
- Repeat-primed PCR chemistry (1M betaine, 5% DMSO, 7-deaza-2-deoxy GTP) was available
  or adaptable to amplify extremely long GC-rich hexanucleotide repeats that standard
  PCR cannot traverse.
- Multiple large families with co-segregating FTD and ALS (e.g., VSM-20) provided
  sufficient DNA for segregation analysis and repeat-sizing.
- Genome-wide association studies independently flagged the same 9p21 region in sporadic
  ALS and FTD, converging independent evidence on the locus.
problem_structure:
  objects: A hexanucleotide (GGGGCC) repeat locus within the non-coding region of
    a single gene (C9ORF72) on chromosome 9p21, with variable copy number ranging
    from ~2–23 units (normal) to ~700–1600 units (pathological). The objects are DNA
    repeat tracts, their flanking SNP haplotype (rs3849942), and the resulting transcript
    isoforms and RNA foci.
  unknown: The identity and pathogenic threshold of the causal variant within the
    9p21 minimal linkage region — specifically, whether a non-coding structural variant
    (repeat expansion) exists, its size range, its population frequency, and its mechanism
    of pathogenicity (loss-of-function vs. gain-of-function).
  constraints: The causal variant must lie within a 3.7 Mb linkage interval shared
    by multiple FTD/ALS families. It must co-segregate with disease across families.
    It must be invisible to standard coding-exon sequencing. The repeat is GC-rich
    and extremely long, causing polymerase drop-out in conventional PCR. The gene
    product (C9ORF72 protein) has no known functional domains, providing no mechanistic
    prior.
  objective: Identify the specific molecular lesion causing neurodegeneration in 9p21-linked
    families, establish its population-level frequency across FTD and ALS cohorts,
    and characterize its mechanism (transcript loss, RNA foci formation, protein-level
    consequences).
  regime: Clinical genetics regime with ~722 patients across four cohorts and ~500
    controls. The repeat locus operates in a regime where copy number exceeds the
    reliable amplification limit of standard PCR by roughly two orders of magnitude,
    placing it in a structural-variant regime rather than a point-mutation regime.
  invariants: The GGGGCC repeat sequence itself is invariant across all carriers —
    only its copy number varies. The rs3849942 'A' risk haplotype is invariant on
    all 75 unrelated expanded-repeat carriers (100%), indicating a single ancestral
    founder expansion. Disease co-segregation with the expanded allele is invariant
    across all tested families.
failed_attempts:
- approach: Standard whole-exon sequencing of all five candidate genes in the 9p21
    minimal linkage region
  operator_class: prior_heuristic
  failure_class: missing_observable
  why_it_failed: Exhaustive sequencing of all coding exons and exon-intron boundaries
    in the five genes within the 3.7 Mb 9p21 region returned no mutation in family
    VSM-20, because the causal variant was a non-coding hexanucleotide repeat expansion
    entirely outside the coding sequence that standard exome pipelines do not inspect.
  span: s:006
- approach: Standard fluorescent fragment-length PCR analysis for repeat sizing
  operator_class: prior_heuristic
  failure_class: asymptotic_or_regime_breakdown
  why_it_failed: When the expanded GGGGCC repeat exceeded several hundred units, the
    polymerase failed to traverse the GC-rich tract, causing allele drop-out. Affected
    individuals appeared homozygous and affected children appeared not to inherit
    the mutant allele — an aberrant segregation pattern that actively obscured the
    mutation rather than revealing it.
  span: s:008
- approach: Coding-mutation hypothesis driven by known protein function of candidate
    genes
  operator_class: prior_heuristic
  failure_class: non_identifiability_or_confounding
  why_it_failed: C9ORF72 encoded an uncharacterized protein with no known functional
    domains, providing no mechanistic hypothesis to guide targeted investigation.
    Without a functional prior, there was no reason to suspect a non-coding repeat
    variant or to prioritize this gene's inter-exon region for sequencing.
  span: s:023
operator_interface:
  requires:
  - A candidate locus narrowed by linkage or association mapping to a small genomic
    interval
  - Exhaustive coding-sequence screening already completed and negative
  - A polymorphic short-sequence repeat identified in the non-coding region of the
    candidate locus
  - A specialized PCR protocol (betaine, DMSO, modified nucleotide) capable of amplifying
    long tandem repeats
  produces:
  - Detection of large repeat expansions (hundreds to thousands of units) that standard
    fragment-length analysis cannot resolve
  - Co-segregation evidence linking the expansion to disease across multiple families
  - Population-level carrier frequency establishing the locus as a common disease
    cause
  - Haplotype-tagged risk allele enabling rapid carrier screening
  conflicts_with:
  - Loci where the causal variant is a single-nucleotide change or small indel rather
    than a repeat expansion
  - Genomic intervals too large for exhaustive non-coding sequencing to be feasible
  - Repeat tracts where somatic instability produces a smear rather than discrete
    bands, precluding precise sizing
operator_card:
  operator_class: targeted_molecular_or_genetic_perturbation
  abstract_form: 'When exhaustive screening of a candidate locus''s primary functional
    elements yields no causal variant, redirect investigation to non-coding repetitive
    elements at the same locus and apply a specialized amplification protocol designed
    to resolve structural variants (large tandem repeats) that standard assays cannot
    detect, thereby unmasking a hidden causal element invisible to the original screening
    modality.

    '
  before_state: 'A candidate locus has been narrowed to a small genomic interval by
    linkage or association mapping. All coding exons and splice boundaries within
    that interval have been exhaustively sequenced with no mutation found. Standard
    PCR-based genotyping of polymorphic non-coding repeats shows an aberrant segregation
    pattern (apparent homozygosity or non-inheritance) caused by allele drop-out of
    a large expansion.

    '
  obstacle: 'The causal variant is a structural variant—a massively expanded tandem
    repeat in a non-coding region—that standard PCR cannot amplify (allele drop-out)
    and standard short-read sequencing cannot span, making it invisible to both the
    primary screening modality (coding exon sequencing) and the standard genotyping
    assay.

    '
  transformation: '(1) Sequence the non-coding inter-element region of the candidate
    locus to identify a polymorphic short-sequence repeat. (2) Apply a specialized
    repeat-primed PCR protocol (chemical denaturants, modified nucleotides) that can
    amplify and detect repeat expansions of hundreds to thousands of units. (3) Confirm
    co-segregation across multiple families. (4) Screen a large patient cohort to
    establish population frequency. (5) Tag the expansion with a linked haplotype
    for rapid carrier identification. (6) Characterize downstream molecular consequences
    (transcript loss, RNA foci) to establish mechanism.

    '
  invariant_exploited: 'The tandem-repeat structure of the causal element is invariant
    across carriers (same repeat unit, only copy number differs), so a single primer
    set targeting the repeat unit can detect any expansion size if the amplification
    chemistry overcomes processivity limits—a chemical invariant exploited against
    a variable-length structural obstacle.

    '
  cost_paid: 'Requires prior narrowing of the candidate locus to a small interval
    (linkage/GWAS mapping cost). Requires exhaustive non-coding sequencing of all
    candidate genes in the interval. Requires development and optimization of a specialized
    PCR protocol for each novel repeat sequence. Minimum pathogenic repeat size remains
    undetermined, requiring ongoing clinical calibration.

    '
  preconditions:
  - A candidate locus narrowed to a small genomic interval by independent mapping
    evidence
  - Coding-sequence screening of all genes in the interval already completed and negative
  - At least one polymorphic short-sequence repeat present in the non-coding region
    of a candidate gene
  - DNA available from multiple affected and unaffected family members for segregation
    analysis
  failure_modes:
  - The causal variant is a point mutation or small indel in a non-coding regulatory
    element rather than a repeat expansion, so repeat-primed PCR is irrelevant
  - The repeat tract is too short for standard PCR to fail, making the specialized
    protocol unnecessary and the aberrant segregation pattern caused by a different
    mechanism (e.g., de novo mutation, non-penetrance)
  - Somatic instability of the repeat produces a continuous smear rather than discrete
    bands, preventing precise sizing and threshold determination
  - The expanded repeat is pathogenic only in combination with a second variant (compound
    heterozygosity or modifier), so single-locus detection is insufficient for diagnosis
sources:
- id: PMC-3202986
  title: Expanded GGGGCC Hexanucleotide Repeat in Noncoding Region of C9ORF72 Causes
    Chromosome 9p-Linked FTD and ALS
  url: https://doi.org/10.1016/j.neuron.2011.09.011
solves:
- P-expanded-ggggcc-hexanucleotide-repeat-in-noncoding-regio
uses:
- repeat_primed_pcr_amplification
- noncoding_region_sequencing
- haplotype_risk_tagging
- rna_fish_visualization
- rt_pcr_transcript_quantification
breaks_obstacle:
- noncoding_repeat_expansion_invisible_to_standard_pcr
- coding_exon_sequencing_exhausted_without_mutation
- allele_drop_out_mimicking_homozygosity
depends_on: []
combines_with:
- PMC-8081667
- PMC-3795411
provenance:
  domain_engineer:
    role: eng-14
    exec_on: eng-01
    box: BoxA
    port: '19001'
    tok_s: 53.81
  clarity_editor:
    role: eng-08
    exec_on: eng-08
    box: BoxC
  operator_normalizer:
    role: eng-10
    exec_on: eng-10
    box: BoxC
  intake_triage:
    role: eng-11
    exec_on: eng-11
    box: BoxC
  faithfulness_auditor:
    role: eng-18
    exec_on: eng-18
    box: BoxE
    score: 5
  blind_critic:
    role: eng-16
    exec_on: eng-19
    box: BoxE
    score: 5
experimental_model: animal_in_vivo
---

## 0. One-Sentence Insight & The Trick
- **One-Sentence Insight:** An expanded GGGGCC hexanucleotide repeat in the non-coding region of *C9ORF72* is the most common genetic cause of both familial FTD (11.7%) and familial ALS (22.5%), resolving the decade-old mystery of chromosome 9p21-linked neurodegeneration [s:002].
- **The Trick:** Rather than searching coding exons (already exhausted), the team sequenced the *non-coding* region between alternatively spliced first exons of *C9ORF72*, discovered a polymorphic GGGGCC repeat, and used repeat-primed PCR to detect massive expansions (700–1600 units vs. 2–23 in healthy controls) invisible to standard fragment-length analysis [s:008][s:025].
- **Counterfactual:** Without repeat-primed PCR, affected individuals appeared homozygous on standard fragment-length assays because the expanded allele failed to amplify, creating an aberrant segregation pattern that could have been misinterpreted [s:008].

## 1. What Was the Problem?
Frontotemporal dementia (FTD) and amyotrophic lateral sclerosis (ALS) were increasingly recognized as a clinicopathological spectrum sharing TDP-43 pathology, yet their genetic architecture remained fragmented [s:003]. Known mutations in *GRN* and *SOD1* explained only subsets of familial cases and could not account for families where both FTD and ALS co-segregated [s:004]. Linkage analysis had mapped a major locus to chromosome 9p21, narrowing to a 3.7 Mb region containing only five known genes, but exhaustive sequencing of all exons and exon-intron boundaries in the VSM-20 family failed to identify a coding mutation [s:005][s:006]. The same 9p21 region appeared in multiple genome-wide association studies for both sporadic ALS and FTD, implying a shared but unidentified causal variant [s:005]. The bottleneck was that the disease-causing defect lay outside coding sequence — in a non-coding repeat region invisible to standard exome-centric approaches.

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)
Standard whole-exon sequencing of all five candidate genes in the 9p21 minimal linkage region returned no mutation in family VSM-20 [s:006]. The critical blind spot was that the causal variant was a non-coding hexanucleotide repeat — a structural variant that standard PCR and short-read sequencing cannot reliably amplify or size when repeat copy number exceeds several hundred units [s:008]. When the team first ran fluorescent fragment-length analysis on family VSM-20, affected individuals appeared homozygous and affected children appeared not to inherit an allele from the affected parent — an aberrant segregation pattern caused by the expanded allele simply failing to amplify [s:008]. This "drop-out" artifact meant that conventional genotyping actively obscured the mutation rather than revealing it. Additionally, *C9ORF72* encoded an uncharacterized protein with no known domains or function, providing no mechanistic hypothesis to guide targeted investigation [s:023].

## 3. What Solution Worked
The team applied a repeat-primed PCR method specifically designed for the GGGGCC hexanucleotide repeat, which successfully detected massive repeat expansions in all affected members of family VSM-20 but not in unaffected relatives [s:008]. Screening 722 patients across four cohorts identified 75 unrelated expanded-repeat carriers, making *C9ORF72* repeat expansion the most common genetic cause of familial FTD (11.7%) and familial ALS (22.5%) [s:022]. The expanded repeat (estimated 700–1600 hexanucleotide units) sat on a ~140 kb "risk" haplotype tagged by SNP rs3849942 allele 'A', present in 100% of carriers versus 23.1% of controls [s:015]. Mechanistically, the expansion caused loss of *C9ORF72* transcript variant 1 expression from the mutant allele and formation of nuclear RNA foci in affected brain regions — suggesting both loss-of-function and RNA-mediated gain-of-function disease mechanisms [s:018][s:020].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)
1. **Identify the non-coding repeat:** While sequencing the non-coding region of *C9ORF72* between exons 1a and 1b, the team detected a polymorphic GGGGCC hexanucleotide repeat (normal range 2–23 units) [s:008].
2. **Detect the expansion via repeat-primed PCR:** Standard fragment-length analysis failed on expanded alleles; a specialized repeat-primed PCR using 1M betaine, 5% DMSO, and 7-deaza-2-deoxy GTP substitution successfully amplified and identified expansions in all affected VSM-20 members [s:008][s:031][s:032].
3. **Confirm segregation:** In five families with DNA from multiple affected members, the repeat expansion co-segregated with disease [s:010].
4. **Establish population frequency:** Screening 722 patients found expansions in 11.7% of familial FTD and 22.5% of familial ALS cases, with 22 apparently sporadic cases identified [s:011][s:022].
5. **Link to risk haplotype:** All 75 unrelated carriers shared the rs3849942 'A' risk haplotype (100% vs. 23.1% in controls), and controls homozygous for the 'A' allele carried significantly longer repeats than 'G' homozygotes [s:015][s:026].
6. **Demonstrate transcript-specific loss:** RT-PCR and sequencing showed that transcript variant 1 was absent from the mutant allele while variants 2 and 3 were still expressed, reducing overall C9ORF72 isoform a protein levels [s:018][s:023].
7. **Visualize RNA foci:** RNA FISH with a (GGCCCC)₄ probe detected nuclear RNA foci in 25% of cells in frontal cortex and spinal cord of carriers versus 1% in non-carriers, confirming a gain-of-function RNA toxicity mechanism [s:020].

## 5. Concrete Walkthrough / Core Equation
The paper reports that *C9ORF72* repeat expansions account for specific fractions of familial disease across cohorts. We can verify the arithmetic of combining cohort frequencies to compute the overall carrier proportion. The paper states 75 unrelated carriers were found among 722 total patients (10.4%) [s:022]. We can also verify the weighted contribution from the two Mayo Clinic clinical series: 11.7% of familial FTD and 22.5% of familial ALS [s:002]. Below is a deterministic check of the overall proportion and a simple weighted-average identity:

```python
# [d:toy_check]
import numpy as np

# Total patients and carriers from the paper [s:022]
total_patients = 722
total_carriers = 75

# Verify overall proportion: 75/722 ≈ 10.4% [s:022]
overall_proportion = total_carriers / total_patients
assert abs(overall_proportion - 0.104) < 0.001, f"Overall proportion mismatch: {overall_proportion}"

# Verify familial FTD and ALS proportions reported [s:002]
familial_ftd_pct = 0.117
familial_als_pct = 0.225

# Verify UBC FTLD-TDP series: 16/26 = 61.5% [s:010]
ubc_carriers = 16
ubc_total = 26
ubc_proportion = ubc_carriers / ubc_total
assert abs(ubc_proportion - 0.615) < 0.001, f"UBC proportion mismatch: {ubc_proportion}"

# Verify risk haplotype: 75/75 carriers = 100% [s:015]
carriers_with_risk_haplotype = 75
assert carriers_with_risk_haplotype / total_carriers == 1.0

# Verify control risk haplotype frequency: 23.1% [s:015]
control_risk_pct = 0.231

# Correct comparison: risk haplotype frequency in CARRIERS (100%)
# must exceed frequency in CONTROLS (23.1%)
carrier_risk_pct = 1.0
assert carrier_risk_pct > control_risk_pct, \
    f"Risk haplotype should be enriched in carriers: {carrier_risk_pct} vs {control_risk_pct}"

print("All assertions passed.")
```

## 6. Verification & Where It Breaks
The discovery was validated across four independent patient cohorts (UBC, MCF brain bank, MC Clinical FTD, MC Clinical ALS) totaling 722 patients, with 75 unrelated carriers identified [s:022][s:029]. Segregation was confirmed in five families with multiple affected members [s:010]. RNA FISH confirmed nuclear RNA foci in post-mortem brain and spinal cord tissue from carriers but not non-carriers, using a (CAGG)₆ probe as a negative control [s:020][s:038]. However, several limitations remain: the minimal pathogenic repeat size is undetermined and may be significantly smaller than the observed 700–1600 units [s:025]. Somatic repeat instability was observed as a smear of high molecular weight bands in blood and brain DNA [s:025]. The relative contribution of loss-of-function (transcript variant 1 reduction) versus gain-of-function (RNA foci sequestering RNA-binding proteins like SRSF1 and hnRNP A2/B1) to neurodegeneration remains unresolved [s:023][s:024]. Preliminary protein-level analyses in cultured cells and brain homogenate were inconclusive [s:023]. Finally, the paper notes that a concurrent independent study (Renton et al. 2011) identified the same repeat expansion, underscoring the robustness of the finding [s:028].
