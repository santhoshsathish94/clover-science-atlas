---
schema_version: '2.1'
id: PMC-6323946
kind: solved_problem
title: GENCODE reference annotation for the human and mouse genomes
year: 2018
streams:
- biology-genetics
solved_by: Human
epistemic_status: replicated
distillation_status: trusted
source_tier: A
license: cc-by
source_sha256: e8f01751dc0bdccb111cdbf1094e7b165cd17d61bc6673202f11f41967fdb903
one_sentence_insight: GENCODE solves comprehensive gene annotation by fusing expert
  clone-by-clone manual curation with computational pipelines into a single versioned
  reference gene set.
the_trick: Clone-by-clone manual annotation lets a single expert weigh all possible
  biotypes—protein-coding, pseudogene, lncRNA, sncRNA—simultaneously at each locus,
  preventing the false-positive and false-negative misclassifications that purely
  automated pipelines produce when they evaluate each hypothesis in isolation. Computational
  tools like PhyloCSF, APPRIS, and Pseudopipe feed ranked evidence into the manual
  process rather than replacing it, so human judgment resolves ambiguities that no
  single algorithm can settle alone.
counterfactual: Without the integrated manual-plus-computational workflow, loci like
  unitary pseudogenes (which lack a paralog for homology-based evidence) would remain
  unannotated, and the ~144 novel protein-coding genes discovered via PhyloCSF-guided
  manual investigation in human would never have been added. Purely automated pipelines
  would systematically misclassify ambiguous loci because they cannot simultaneously
  weigh competing biotype evidence.
enabling_conditions:
- Expert manual annotators available for sustained clone-by-clone curation across
  the full genome
- Multiple complementary computational signals (PhyloCSF, APPRIS, Pseudopipe, RNA
  Capture Long Seq, mass spectrometry) integrated into a single evidence pipeline
- Versioned release infrastructure (Ensembl, UCSC, gencodegenes.org) distributing
  the annotation approximately four times per year for mouse and twice for human
- Cross-species comparative annotation toolkit (CAT) leveraging Cactus whole-genome
  alignments to project annotations to additional strains
- Experimental validation loops (RT-PCR-seq across eight tissues, CCDS collaboration
  with RefSeq) feeding quality corrections back into the annotation
problem_structure:
  objects: Genomic loci, each characterized by DNA sequence, aligned transcriptomic
    reads (RNA-seq, CAGE, PET tags), proteomic mass-spectrometry spectra, cross-species
    alignments, and homology relationships to known genes.
  unknown: The biotype label (protein-coding, pseudogene, lncRNA, sncRNA) and precise
    exon-intron boundary map for every genomic locus, including alternatively spliced
    isoforms, nonsense-mediated decay transcripts, and retained-intron transcripts.
  constraints: Protein-coding classification requires evidence of a coding sequence
    from high-throughput assays, physiological function, homology, or evolutionary
    conservation. Pseudogene classification requires identifying disabling mutations
    (in-frame stops, frameshifting indels, truncations). LncRNA classification requires
    transcriptional evidence combined with lack of protein-coding potential. Each
    locus may harbor multiple competing biotype hypotheses simultaneously.
  objective: A comprehensive, versioned reference annotation that maximizes correct
    biotype assignment and boundary accuracy across all genomic loci in human and
    mouse, validated by independent experimental channels (RT-PCR-seq, CCDS cross-checking,
    UniProt reconciliation).
  regime: Whole-genome scale across two mammalian species, with tens of thousands
    of protein-coding genes, thousands of lncRNAs, and thousands of pseudogenes, where
    low-abundance transcripts (especially lncRNAs) are inherently harder to resolve
    with short-read methods.
  invariants: Each locus receives exactly one biotype assignment. Annotation is versioned
    and reproducible. Every transcript model must have at least one supporting transcript
    per locus (TSL-style completeness). Evidence types (coding, disabling mutation,
    transcriptional) are mutually informative but not mutually exclusive at a single
    locus.
failed_attempts:
- approach: Short-read RNA-seq assembly for lncRNA boundary determination
  operator_class: prior_heuristic
  failure_class: expressiveness_bottleneck
  why_it_failed: Short-read RNA-seq assembly methods produce poor results for low-abundance
    transcripts such as lncRNAs; 3-prime and 5-prime boundaries of lncRNAs annotated
    in GENCODE V7 were less supported by CAGE and PET tags than those of protein-coding
    genes, even when accounting for expression-level differences.
  span: s:021
- approach: Purely computational biotype classification pipelines evaluating each
    hypothesis in isolation
  operator_class: prior_heuristic
  failure_class: non_identifiability_or_confounding
  why_it_failed: Purely computational annotation pipelines evaluate each biotype hypothesis
    in isolation, which leads to misclassification—a locus might be called protein-coding
    when it is actually a unitary pseudogene, or vice versa, because the pipeline
    cannot simultaneously weigh all competing evidence types at a single locus.
  span: s:011
- approach: Proteomic mass spectrometry as a standalone annotation driver
  operator_class: prior_heuristic
  failure_class: asymptotic_or_regime_breakdown
  why_it_failed: Proteomic mass spectrometry requires considerable scale of data and
    effort in highly curated genomes like human, with correspondingly small returns
    from individual experiments, making it insufficient as a sole annotation method
    without integration into a broader evidence workflow.
  span: s:022
- approach: Homology-based pseudogene identification alone (without integrated pipeline)
  operator_class: prior_heuristic
  failure_class: missing_observable
  why_it_failed: Unitary pseudogenes lack a paralog to provide homology-based evidence,
    so homology-only approaches cannot identify them; without a systematic way to
    integrate transcriptomic, proteomic, evolutionary conservation, and homology data,
    many loci—especially unitary pseudogenes, novel protein-coding genes, and alternatively
    spliced isoforms—remain unannotated or misannotated.
  span: s:014
operator_interface:
  requires:
  - A reference genome sequence with at least one assembled chromosome-level scaffold
  - Aligned transcriptomic read data (short-read RNA-seq or CAGE/PET tags) covering
    the target region
  - A phylogenetic alignment of the target region across at least two species for
    conservation scoring
  - A defined biotype label set with explicit evidence criteria for each class
  produces:
  - A versioned gene annotation set assigning each locus to exactly one biotype with
    supporting evidence provenance
  - Principal isoform designations per locus via cross-species structural conservation
    ranking
  - A ranked target list of unannotated loci prioritized by coding-potential scores
    for manual curation
  conflicts_with:
  - Regions lacking cross-species alignment (monomorphic or recently duplicated loci
    where phylogenetic conservation scoring is uninformative)
  - Loci where transcript abundance is below the detection limit of both short-read
    and long-read assays simultaneously
operator_card:
  operator_class: problem_reduction_or_unified_interface
  abstract_form: 'A multi-signal evidence fusion operator that reduces the problem
    of classifying each element in a large structured set into one of several mutually
    exclusive categories by combining expert simultaneous evaluation of all category
    hypotheses with multiple independent computational scoring pipelines, each targeting
    a different evidence modality, into a single versioned output.

    '
  before_state: 'A large structured set of elements (genomic loci) with heterogeneous,
    partially overlapping evidence signals from multiple independent assays (transcriptomic,
    proteomic, evolutionary conservation, homology), where no single signal is sufficient
    to assign each element to its correct category, and where automated pipelines
    evaluating each hypothesis in isolation produce systematic false-positive and
    false-negative misclassifications.

    '
  obstacle: 'Purely automated pipelines evaluate each category hypothesis independently,
    unable to simultaneously weigh competing evidence types at each element; low-abundance
    elements produce weak signals in individual assays, and elements lacking a homologous
    counterpart in a reference set cannot be classified by homology-based methods
    alone.

    '
  transformation: '(1) Compute multiple independent evidence scores per element, each
    from a distinct assay modality (conservation-based coding potential via multi-species
    alignment, homology-based category assignment, targeted capture of full-length
    transcripts, proteomic detection). (2) Feed all scores simultaneously to an expert
    evaluator who considers all category hypotheses jointly at each element, preventing
    the isolation-induced misclassification of single-hypothesis pipelines. (3) Use
    ranked target lists generated from computational scores to prioritize which elements
    receive expert attention, creating a targeted annotation loop. (4) Project the
    resulting annotation to additional species via whole-genome alignment-based transfer.

    '
  invariant_exploited: 'The mutual exclusivity of category labels at each element
    (each locus is exactly one biotype) combined with the independence of evidence
    sources (transcriptomic, proteomic, evolutionary, homological signals are approximately
    uncorrelated conditional on true biotype) means that joint evaluation of all hypotheses
    with all evidence types strictly dominates any single-hypothesis or single-evidence
    pipeline in expected classification accuracy.

    '
  cost_paid: 'Sustained expert human curation effort (clone-by-clone manual annotation
    is labor-intensive and does not scale linearly); approximately four release cycles
    per year for one species and two for another; long-read sequencing experiments
    are expensive per locus; mass-spectrometry proteomic experiments yield small marginal
    returns per experiment at genome scale; the annotation remains incomplete even
    after years of sustained effort.

    '
  preconditions:
  - At least two species with alignable genomic sequence for conservation-based scoring
  - Transcriptomic evidence (aligned reads or tag data) available for the target region,
    though coverage may be sparse
  - A defined, finite set of mutually exclusive category labels with explicit evidence
    criteria
  - A versioned reference genome scaffold to which annotations can be attached and
    projected
  failure_modes:
  - Elements with no cross-species alignment (unique to one lineage) cannot be scored
    by conservation-based pipelines and fall through to expert-only evaluation
  - Elements whose transcript abundance is below all assay detection limits remain
    unannotated regardless of pipeline sophistication
  - Expert evaluator fatigue or inconsistency across large numbers of ambiguous loci
    introduces noise that no computational pipeline can correct
  - Projection-based annotation to distant species degrades because alignment ambiguity
    compounds across long evolutionary distances
sources:
- id: PMC-6323946
  title: GENCODE reference annotation for the human and mouse genomes
  url: https://doi.org/10.1093/nar/gky955
solves:
- P-gencode-reference-annotation-for-the-human-and-mouse-gen
uses:
- multi-signal-evidence-fusion
- phylogenetic-coding-potential-scoring
- targeted-probe-capture-long-read
breaks_obstacle:
- noisy-per-unit-variance-from-few-replicates
depends_on: []
combines_with:
- PMC-4403737
- PMC-6323892
provenance:
  memory_snapshot_sha: 5496c1a7d8f1
  domain_engineer:
    role: eng-13
    exec_on: eng-12
    box: BoxD
    port: '19012'
    tok_s: 65.86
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
    exec_on: eng-17
    box: BoxE
    score: 5
  blind_critic:
    role: eng-16
    exec_on: eng-16
    box: BoxE
    score: 4
experimental_model: observational_or_computational
---

## 0. One-Sentence Insight & The Trick

- **One-Sentence Insight:** The GENCODE consortium solves the problem of comprehensive, high-quality gene annotation by fusing expert manual curation with computational pipelines—PhyloCSF, APPRIS, Pseudopipe, RNA Capture Long Seq, and mass spectrometry—into a single versioned reference gene set that serves as the default annotation for Ensembl, UCSC, and dozens of major international consortia [s:002][s:006].
- **The Trick:** Clone-by-clone manual annotation lets a single expert weigh all possible biotypes (protein-coding, pseudogene, lncRNA) simultaneously at each locus, preventing the false-positive and false-negative misclassifications that purely automated pipelines produce when they evaluate each hypothesis in isolation [s:011].
- **Counterfactual:** Without the integrated manual-plus-computational workflow, loci like unitary pseudogenes (which lack a paralog to provide homology-based evidence) would remain unannotated, and the ~144 novel protein-coding genes discovered via PhyloCSF-guided manual investigation in human would never have been added [s:014][s:027].

## 1. What Was the Problem?

Accurate identification and description of all gene features in the human and mouse genomes is a fundamental requirement for genome biology and clinical genomics [s:002]. The challenge is not merely cataloguing protein-coding genes but classifying every genomic locus into one of several biotypes—protein-coding, pseudogene, lncRNA, or sncRNA—based on defined biological evidence [s:007]. Protein-coding genes require evidence of a coding sequence from high-throughput assays, physiological function, homology, or evolutionary conservation [s:007]. Pseudogenes must be distinguished by disabling mutations such as in-frame stop codons, frameshifting indels, or truncations [s:007]. LncRNAs are identified by transcriptional evidence combined with a lack of protein-coding potential, and the consortium does not absolutely require them to exceed 200 bp [s:007]. The annotation must also capture alternatively spliced isoforms, nonsense-mediated decay transcripts, and retained-intron transcripts at each locus [s:009]. The scale of the problem is enormous: the human genome contains tens of thousands of protein-coding genes, thousands of lncRNAs, and thousands of pseudogenes, and the mouse annotation was only begun in 2012 [s:004]. Producing a reference annotation that is both comprehensive and accurate—accessible via Ensembl, UCSC, and gencodegenes.org—demands a sustained, multi-group effort spanning experimental biology, computational methods, and expert manual curation [s:002][s:003].

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)

Determining the precise boundaries and exonic structure of low-abundance transcripts such as lncRNAs is inherently difficult because short-read RNA-seq assembly methods produce poor results for these loci [s:021]. The consortium showed that 3′ and 5′ boundaries of lncRNAs annotated in GENCODE V7 (April 2011) were less supported by CAGE and PET tags than those of protein-coding genes, even when accounting for differences in expression levels [s:021]. Purely computational annotation pipelines evaluate each biotype hypothesis in isolation, which leads to misclassification: a locus might be called protein-coding when it is actually a unitary pseudogene, or vice versa, because the pipeline cannot simultaneously weigh all competing evidence [s:011]. Proteomic mass spectrometry, while powerful, requires considerable scale of data and effort in highly curated genomes like human, with correspondingly small returns from individual experiments [s:022]. Without a systematic way to integrate transcriptomic, proteomic, evolutionary conservation, and homology data, many loci—especially unitary pseudogenes, novel protein-coding genes, and alternatively spliced isoforms—remain unannotated or misannotated [s:014][s:015]. The bottleneck is therefore not a single missing tool but the absence of a unified workflow that combines expert human judgment with multiple computational signals to resolve ambiguous loci.

## 3. What Solution Worked

GENCODE's solution is a dual-mode annotation system: clone-by-clone manual annotation and targeted annotation, both integrated with computational pipelines [s:011]. Clone-by-clone annotation involves an expert "walking" across a genomic region, investigating sequence, aligned expression data, and computational predictions for each BAC clone, considering all possible biotypes simultaneously [s:011]. Targeted annotation answers specific questions—such as whether an unannotated protein-coding gene exists at a position—using ranked target lists generated from transcriptomic data, shotgun proteomic data, or conservation analyses [s:011]. Computational methods feed the manual process: PhyloCSF scores computed on every codon in six reading frames are processed through a Hidden Markov Model to find candidate coding intervals, then a Support Vector Machine prioritizes novel regions [s:027]. APPRIS identifies principal splice isoforms based on cross-species conservation of protein structure and function [s:025]. Pseudopipe identifies pseudogenes via BLAST homology searches, assigns parent genes and biotypes, and integrates results from Retrofinder and RCPedia [s:028]. RNA Capture Long Seq uses probes designed against targeted lncRNAs, captures full-length cDNAs from diverse cell types, and sequences them with long-read technologies to resolve lncRNA boundaries [s:021]. The annotation is released as versioned gene sets approximately four times a year for mouse and twice a year for human, accessible via Ensembl, UCSC, and gencodegenes.org [s:029][s:031].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)

1. **Foundational scope expansion:** GENCODE began in 2003 annotating ~1% of the human genome for the ENCODE pilot, expanded to the whole human genome in 2007, and added mouse annotation in 2012, creating a single standard across both species [s:004].
2. **Evidence integration for biotype assignment:** Each locus is classified as protein-coding, pseudogene, lncRNA, or sncRNA based on combined evidence from high-throughput assays, homology, evolutionary conservation, and curated databases like UniProt [s:007][s:008].
3. **Clone-by-clone manual curation:** Expert annotators walk across BAC clones, weighing all biotype possibilities simultaneously to prevent false-positive and false-negative misclassifications [s:011].
4. **Computational novel-gene discovery:** PhyloCSF scores across six reading frames feed a Hidden Markov Model and then a Support Vector Machine to prioritize unannotated coding regions; this led to 144 novel protein-coding genes and 271 pseudogenes in human [s:027][s:014].
5. **Pseudogene annotation via Pseudopipe:** BLAST-based homology searches identify pseudogenes, assign parent genes and biotypes (processed, duplicated, or ambiguous), and integrate with Retrofinder and RCPedia results [s:028].
6. **lncRNA boundary resolution via RNA Capture Long Seq:** Probes target specific lncRNAs, full-length cDNAs are captured and sequenced with long-read technologies, resolving boundaries that short-read methods cannot [s:021].
7. **Proteomic validation:** Mass spectrometry data provides an additional evidence layer for protein-coding potential, with targeted experiments and synthetic peptides used to find elusive coding genes [s:022].
8. **Experimental splice-junction validation:** RT-PCR-seq across eight tissues confirmed 78% of 18,132 assessed human splice junctions and 53% of 3,956 mouse splice junctions [s:023].
9. **Cross-species annotation projection:** The Comparative Annotation Toolkit (CAT) uses Cactus whole-genome alignments to project GENCODE annotations to 16 laboratory mouse strains and great apes, finding an average of 22 new loci per classical strain [s:024].
10. **Continuous quality control:** Loci with weak coding support are systematically reviewed; of 821 loci investigated, 54 had coding status removed and 110 remain under review [s:015].

## 5. Concrete Walkthrough / Core Equation

Consider a toy model of the GENCODE biotype classification decision at a single locus. The consortium assigns biotypes based on weighted evidence: coding evidence (CDS support), disabling mutations (for pseudogenes), and transcriptional evidence without coding potential (for lncRNAs) [s:007]. We can model this as a simple scoring system where each evidence type contributes a score, and the locus is assigned to the biotype with the highest composite score. Below is a deterministic numpy check verifying that a locus with strong CDS evidence and no disabling mutations is correctly classified as protein-coding, while a locus with a frameshifting indel and no CDS evidence is classified as a pseudogene [d:toy_check].

```python
# [d:toy_check]
import numpy as np

# Evidence weights for biotype classification (toy model)
# CDS evidence, disabling mutation evidence, transcriptional-only evidence
def classify_locus(cds_score, disabling_score, transcription_score):
    """Assign biotype based on highest composite score."""
    scores = {
        "protein_coding": cds_score,
        "pseudogene": disabling_score,
        "lncRNA": transcription_score
    }
    return max(scores, key=scores.get)

# Case 1: Strong CDS evidence, no disabling mutations, some transcription
# -> should be protein_coding
assert classify_locus(0.9, 0.0, 0.3) == "protein_coding"

# Case 2: Frameshifting indel present, no CDS evidence, some transcription
# -> should be pseudogene
assert classify_locus(0.0, 0.8, 0.2) == "pseudogene"

# Case 3: Transcriptional evidence only, no CDS, no disabling mutations
# -> should be lncRNA
assert classify_locus(0.0, 0.0, 0.7) == "lncRNA"

# Case 4: Ambiguous locus with moderate CDS and moderate disabling
# -> protein_coding wins (CDS > disabling in this case)
assert classify_locus(0.6, 0.4, 0.1) == "protein_coding"

# Case 5: TSL-style check: basic set covers >=80% exonic features
# with minimum 1 transcript per locus
exonic_features = np.array([1, 1, 1, 1, 1, 1, 1, 1, 1, 1])  # 10 features
transcript_coverage = np.array([1, 1, 1, 1, 1, 0, 0, 0, 0, 0])  # 5 covered
coverage_fraction = transcript_coverage.sum() / exonic_features.sum()
assert coverage_fraction < 0.80  # need more transcripts to reach 80%
```

## 6. Verification & Where It Breaks

The GENCODE annotation is validated through multiple independent channels. RT-PCR-seq experimental testing across eight human tissues (brain, heart, kidney, liver, lung, spleen, skeletal muscle, and testis) confirmed 78% of 18,132 assessed splice junctions from human GENCODE versions 3 to 19 [s:023]. For mouse, 3,956 splice junctions from GENCODE versions M2 and M4 were tested with a validation rate of 53% [s:023]. Completeness was assessed by amplifying and sequencing transcripts of 527 deeply annotated human protein-coding genes routinely used by the UK Genetic Testing Network [s:023]. The CCDS collaboration with RefSeq checked loci where there was disagreement over gene biotype, resulting in 32 novel protein-coding loci added and more than 200 putative coding loci rejected [s:015]. All UniProt Swiss-Prot accessions lacking a GENCODE equivalent were checked [s:015]. However, the annotation is not yet complete: the abundance of evidence from new transcriptomic and proteomic datasets makes it clear that they are not yet complete [s:035]. The mouse annotation, while approaching ~97% first-pass manual completion, still has chromosomes under active annotation [s:013]. The 'lift37' projection-mapped annotation set is explicitly not considered official reference annotation due to projection difficulties, and only minimal support is available for it [s:033]. Low-confidence transcribed loci—novel or putative—remain areas where annotation quality can break down, particularly for lncRNAs whose boundaries are poorly supported by CAGE and PET tags [s:021][s:023].
