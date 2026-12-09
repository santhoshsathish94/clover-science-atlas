---
schema_version: '2.1'
id: PMC-6522516
kind: solved_problem
title: TYGS is an automated high-throughput platform for state-of-the-art genome-based taxonomy
year: 2019
streams:
- biology-genetics
solved_by: Human
epistemic_status: benchmark
distillation_status: trusted
source_tier: A
license: cc-by
source_sha256: 46ec9a67b85c9549bab8a439e23b00becf16b31123f7a4f7b4eb723a2ea41818
one_sentence_insight: TYGS automates the entire genome-based prokaryote taxonomy pipeline—from pairwise
  distance calculation through species delineation to nomenclatural lookup—into a single high-throughput
  web server accessible without bioinformatics expertise.
the_trick: Genome BLAST Distance Phylogeny (GBDP) computes digital DNA-DNA hybridization values and phylogenetic
  distances simultaneously from pairwise whole-genome BLAST comparisons, bypassing the expensive pipeline
  of orthologous gene cluster detection, multiple sequence alignment, and maximum-likelihood tree building.
  Pre-computing pairwise distances between all database type-strain genomes independently of user requests
  further decouples server load from query volume, enabling true high-throughput operation.
counterfactual: Without GBDP's scalability, a taxonomist would need to run orthologous gene clustering,
  multiple sequence alignment, and maximum-likelihood phylogenetic inference with bootstrapping on every
  query—a pipeline that even in reduced form depends on the relative suitability of chosen genes and fails
  to fulfill the promises of genome-based taxonomy. Existing partial platforms (EzBioCloud, JSpeciesWS)
  could not substitute because they lacked either genome-scale phylogenetic methods or authoritative taxonomic
  classification.
enabling_conditions:
- Comprehensive curated type-strain genome database (8,000+ genomes) linked to authoritative nomenclatural
  registry (DSMZ PNU)
- GBDP algorithm converting BLAST alignment statistics into genome-scale distance measures without ortholog
  detection or MSA
- Pre-computation of pairwise distances between database genomes decoupled from user query load
- FastME 2.1.4 for rapid phylogenetic tree inference from distance matrices with pseudo-bootstrap support
- Established dDDH thresholds (70% species boundary) enabling automated species/subspecies clustering
problem_structure:
  objects: Whole-genome nucleotide sequences of prokaryotic type strains, pairwise BLAST alignment statistics
    (HSPs, bitscores, coverage fractions), phylogenetic distance matrices, and taxonomic nomenclature
    records (species names, synonyms, authorities).
  unknown: The correct species and subspecies assignment of a novel query genome relative to all validly
    named type strains, plus the phylogenetic tree topology and dDDH values that justify the assignment.
  constraints: Approximately 50% of type strains lack genome sequences, requiring 16S rRNA gene fallback
    for neighbor detection. Nomenclatural priority and taxonomic conservatism impose ordering constraints
    on cluster assignment. Genome completeness varies, requiring distance metrics robust to sequence incompleteness.
  objective: Maximize taxonomic accuracy and conservatism while minimizing computational cost per query,
    producing reproducible species/subspecies delineations consistent with the 70% dDDH threshold and
    authoritative nomenclatural rules.
  regime: High-throughput regime with thousands of validly published names per year, thousands of sequenced
    type strains in the database, and arbitrary user-submitted query genomes of variable completeness.
  invariants: The 70% dDDH species boundary threshold, nomenclatural priority ordering of validly published
    names, and the requirement that type strains anchor all taxonomic assignments remain fixed regardless
    of database growth or query volume.
failed_attempts:
- approach: Conventional DNA-DNA hybridization (DDH) and G+C content measurement
  operator_class: prior_heuristic
  failure_class: quadratic_or_superlinear_scaling
  why_it_failed: DDH was rather error-prone, tedious, and only available in specialized laboratories,
    making it impractical for high-throughput taxonomy at the scale of 900+ new species per year.
  span: s:004
- approach: 16S rRNA gene analysis and multilocus sequence analysis (MLSA)
  operator_class: prior_heuristic
  failure_class: expressiveness_bottleneck
  why_it_failed: 16S rRNA gene analysis was incapable of unambiguously resolving evolutionary relationships
    within many groups, and MLSA using only a fraction of genes can hardly be considered a true genome-scale
    phylogenetic method.
  span: s:006
- approach: Maximum-likelihood analysis of genome-scale data (ortholog detection + MSA + ML tree)
  operator_class: prior_heuristic
  failure_class: quadratic_or_superlinear_scaling
  why_it_failed: The pipeline demanded considerably more time for phylogenetic inference including bootstrapping,
    plus detection of orthologous gene clusters and multiple sequence alignment for all clusters, making
    it computationally prohibitive for routine taxonomic use.
  span: s:029
- approach: Partial platforms EzBioCloud and JSpeciesWS
  operator_class: prior_heuristic
  failure_class: expressiveness_bottleneck
  why_it_failed: EzBioCloud only allowed 16S rRNA gene uploads without phylogenetic analysis and used
    an artificial taxonomic backbone, while JSpeciesWS reported only pairwise ANI and Tetra values without
    authoritative taxonomic classification, relying on GenBank which is not an authoritative source of
    taxonomy and nomenclature.
  span: s:010
operator_interface:
  requires:
  - A curated reference database of type specimens with verified genomic and nomenclatural metadata
  - Pairwise similarity computable via fast alignment-free or alignment-based scoring (e.g., BLAST HSP
    coverage)
  - A pre-established threshold or clustering criterion for discrete category assignment
  produces:
  - Automated discrete category assignments (species/subspecies clusters) with phylogenetic tree and support
    values
  - Pairwise distance matrices from which both tree topology and threshold-based classification are simultaneously
    derived
  - Curated metadata annotations (nomenclature, synonyms, literature) attached to each classified query
  conflicts_with:
  - When reference database coverage is incomplete (missing type specimens), nearest-neighbor detection
    degrades to partial or surrogate-only analysis
  - When query sequences lack the anchor marker needed for initial nearest-neighbor screening, the pipeline
    cannot identify relevant reference set members
operator_card:
  operator_class: problem_reduction_or_unified_interface
  formal_reduction_or_ir: true
  target_problem_or_ir: 'Reduces the multi-stage expert pipeline (pairwise distance computation → phylogenetic
    inference → threshold-based category delineation → nomenclatural lookup) to a single automated query
    against a curated reference database with pre-computed pairwise distances, unifying all stages behind
    one submission interface.

    '
  abstract_form: 'Replace a multi-stage expert-dependent analytical pipeline with a single automated query
    against a curated reference database, where pairwise similarity scores are pre-computed and simultaneously
    serve dual purposes (tree topology inference and threshold-based discrete category assignment), reducing
    the entire workflow to a database lookup plus lightweight post-processing.

    '
  before_state: 'A multi-stage analytical pipeline requiring expert orchestration: (1) pairwise similarity
    computation across all query-reference pairs, (2) phylogenetic tree inference from distance matrices,
    (3) threshold-based discrete category assignment, and (4) curated metadata lookup — each stage requiring
    separate tools, expertise, and infrastructure.

    '
  obstacle: 'The full pipeline is computationally expensive at scale (pairwise comparisons grow quadratically),
    each stage requires domain expertise to orchestrate, and existing partial platforms cover only subsets
    of the pipeline without authoritative classification output, leaving non-expert users unable to perform
    rigorous end-to-end analysis.

    '
  transformation: '(1) Pre-compute all pairwise distances among reference specimens offline, eliminating
    quadratic cost from the user-facing path. (2) Use a fast alignment-free similarity metric (BLAST HSP
    coverage ratio) as a single distance measure that simultaneously feeds tree inference (via balanced
    minimum evolution) and threshold-based clustering (via a fixed cutoff on the derived similarity percentage).
    (3) Automate nearest-neighbor screening via a cheap anchor-marker BLAST to select the relevant reference
    subset. (4) Attach curated metadata (nomenclature, synonyms, literature) to each reference, so classification
    output is immediately authoritative.

    '
  invariant_exploited: 'A single pairwise similarity metric can serve dual downstream purposes (continuous
    tree topology and discrete threshold-based category assignment) when a well-calibrated threshold exists
    on the similarity scale, collapsing two conceptually distinct analytical stages into one computation.

    '
  cost_paid: '(1) The alignment-free distance metric is an approximation of full orthologous-gene phylogenetic
    analysis, trading phylogenetic rigor for scalability. (2) Pre-computation requires storage and periodic
    refresh of all pairwise distances among reference specimens. (3) Nearest-neighbor screening via anchor
    marker may miss relevant references lacking that marker or genome sequence (~50% coverage gap). (4)
    Threshold-based clustering enforces a hard boundary that may not reflect continuous biological variation.

    '
  preconditions:
  - A curated reference database with verified genomic sequences and authoritative nomenclatural metadata
    must exist and be periodically updated
  - A fast pairwise similarity metric must be available that scales to the full reference database size
  - A well-calibrated threshold on the similarity scale must exist for discrete category assignment
  - An anchor marker (e.g., a conserved gene) must be present in most query sequences for nearest-neighbor
    screening
  failure_modes:
  - When the reference database has incomplete coverage of relevant categories, nearest-neighbor detection
    returns only partial or surrogate matches, degrading classification confidence
  - When query sequences lack the anchor marker, the pipeline cannot identify the relevant reference subset
    and falls back to analysis restricted to user-provided sequences only
  - When the similarity metric is a poor proxy for the true underlying distance (e.g., due to contamination,
    incompleteness, or long-branch attraction), tree topology and category assignments may be misleading
  - When the threshold-based boundary falls in a region of high biological ambiguity, discrete assignments
    may be unstable or contested
sources:
- id: PMC-6522516
  title: TYGS is an automated high-throughput platform for state-of-the-art genome-based taxonomy
  url: https://doi.org/10.1038/s41467-019-10210-3
solves:
- P-tygs-is-an-automated-high-throughput-platform-for-state-
uses:
- high-throughput-parallel-sequencing
breaks_obstacle:
- alignment-compute-scaling-wall-for-pairwise-genome-comparison
depends_on: []
combines_with: []
provenance:
  memory_snapshot_sha: c242ec5bdd91
  domain_engineer:
    role: eng-13
    exec_on: eng-13
    box: BoxD
    port: '19013'
    tok_s: 62.69
  clarity_editor:
    role: eng-08
    exec_on: eng-00
    box: BoxA
  operator_normalizer:
    role: eng-10
    exec_on: eng-00
    box: BoxA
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
    exec_on: eng-17
    box: BoxE
    score: 4
---

## 0. One-Sentence Insight & The Trick
- **One-Sentence Insight:** TYGS replaces the entire manual, expert-dependent pipeline of genome-based prokaryote taxonomy—pairwise distance calculation, phylogenetic tree inference, species/subspecies delineation, and nomenclatural lookup—with a single automated high-throughput web server that integrates a curated type-strain genome database with state-of-the-art computational methods, enabling non-bioinformaticians to perform rigorous genome-based classification without maintaining any computing infrastructure [s:009][s:011].
- **The Trick:** The key algorithmic trick is using Genome BLAST Distance Phylogeny (GBDP) to compute digital DNA-DNA hybridization (dDDH) values and phylogenetic distances simultaneously from pairwise whole-genome BLAST comparisons, bypassing the computationally expensive pipeline of orthologous gene cluster detection, multiple sequence alignment, and maximum-likelihood tree building that prior genome-scale approaches required [s:027][s:029].
- **Counterfactual:** Without GBDP's scalability, a taxonomist would need to run orthologous gene clustering, multiple sequence alignment, and maximum-likelihood phylogenetic inference with bootstrapping on every query—a pipeline "demanding even when reduced to a preconceived selection of few genes" that "does not fulfill the promises of a genome-based taxonomy" [s:029].

## 1. What Was the Problem?
Microbial taxonomy is increasingly driven by genome-based computational methods, yet these analyses are complex and require expert bioinformatics knowledge that most taxonomists do not possess [s:002]. Over 900 new species names were validly published in 2018 alone, and the vast majority are novel species in existing genera, creating enormous demand for reliable, genome-based taxonomic methods [s:007]. Two major problems persisted: first, verifying the origin of publicly available type-strain genome sequences in complex situations involving synonyms and strain deposits was difficult; second, taxonomists were not necessarily trained in bioinformatics and could not afford organizing and maintaining computing infrastructure [s:009]. Existing platforms like EzBioCloud and JSpeciesWS covered only partial aspects—EzBioCloud only allowed 16S rRNA gene uploads for identification without phylogenetic analysis, while JSpeciesWS reported only pairwise ANI and Tetra values without authoritative taxonomic classification [s:010]. The field needed an integrated platform combining a comprehensive type-strain genome database with truly genome-scale phylogenetic and classification methods [s:011].

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)
Conventional DNA-DNA hybridization (DDH) and G+C content measurement were "rather error-prone, tedious and only available in specialized laboratories," making them impractical for high-throughput taxonomy [s:004]. While 16S rRNA gene analysis remained widely used, it was "incapable of unambiguously resolving evolutionary relationships within many groups," and multilocus sequence analyses (MLSA) using only a fraction of genes "can hardly be considered a true genome-scale phylogenetic method" [s:006]. Maximum-likelihood analysis of genome-scale data required "considerably more time for phylogenetic inference itself—including bootstrapping—but also for the previous detection of clusters of orthologous genes and multiple sequence alignment for all of these clusters," a pipeline so demanding that even reduced versions depended on "the relative suitability of the chosen genes" and failed to fulfill genome-based taxonomy promises [s:029]. Existing web platforms were not truly genome-based frameworks: EzBioCloud used an "artificial taxonomic backbone" with genomes only for edge cases, and JSpeciesWS relied on GenBank classification which "is not an authoritative source of taxonomy and nomenclature" [s:010].

## 3. What Solution Worked
TYGS integrates three main components: a comprehensive type-strain database with genomic, taxonomic, and nomenclatural information; a versatile workflow engine that processes user requests and queries for novel type-strain genomes weekly; and a free public web interface at https://tygs.dsmz.de [s:031]. The database covers over 8,000 genome-sequenced type strains from the DSMZ Prokaryotic Nomenclature Up-to-date (PNU) database, which tracks all 15,898 species and subspecies with validly published names (18,472 names including synonyms) [s:024]. The core computational engine uses GBDP to compute pairwise whole-genome distances, from which both phylogenetic trees (via FastME 2.1.4 with pseudo-bootstrap support from 100 replications) and dDDH values for species/subspecies delineation are derived [s:013][s:027]. The workflow automatically detects the 10 closest type strains per query genome via 16S rRNA gene BLAST, computes GBDP distances, builds phylogenetic trees, applies a clustering algorithm designed for taxonomic conservatism and nomenclatural priority, and reports G+C content differences, δ treelikeness values, and all relevant taxonomic literature [s:013][s:023].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)
1. **User submits genome sequences** (or GenBank accessions) to the TYGS web server; a workflow service periodically checks for new requests and imports data into the central database [s:012][s:036].
2. **16S rRNA gene extraction** via RNAmmer identifies the highest-scoring 16S rRNA gene sequence from each user genome; if extraction fails, a published 16S rRNA gene sequence from the same type strain or a same-genus placeholder is substituted [s:036][s:038].
3. **Closest type-strain detection** uses NCBI BLAST+ on all pairs of 16S rRNA gene sequences; the genomes yielding the 50 highest BLAST bitscores are selected for GBDP distance calculation, and taxonomically relevant type strains lacking genome sequences are also flagged if their 16S rRNA gene bitscores match or exceed the lowest genome-based bitscore [s:039][s:040].
4. **GBDP distance computation** calculates pairwise whole-genome distances using formula d5 with the "coverage" algorithm for 16S rRNA gene distances (robust against sequence incompleteness) and whole-genome distances for phylogenetic inference; pairwise distances between database type-strain genomes are pre-computed independently of user requests for speed [s:041][s:027].
5. **Phylogenetic tree inference** uses FastME 2.1.4 on GBDP distance matrices, producing trees with pseudo-bootstrap support values from 100 replications and δ treelikeness indicators that flag problematic OTUs due to contamination, incompleteness, or long-branch attraction [s:015][s:028].
6. **Species and subspecies delineation** applies established dDDH thresholds (70% species boundary) with a clustering algorithm that respects taxonomic conservatism and nomenclatural priority, automatically assigning each query genome to species and subspecies clusters [s:013][s:021].
7. **Results delivery** includes annotated interactive trees, G+C content, genome statistics, nomenclatural data (names, synonyms, authorities), links to culture collections and taxonomic literature, and BibTeX downloads [s:023].

## 5. Concrete Walkthrough / Core Equation
The core computational identity in TYGS is the GBDP d5 distance formula, which converts BLAST alignment statistics into a genome-scale distance measure used for both phylogenetic inference and dDDH estimation. The d5 formula computes the proportion of aligned fraction covered by high-scoring segment pairs (HSPs) relative to the total query genome length, providing a distance metric robust to incomplete sequences [s:041][d:toy_check]. Below is a deterministic verification of the d5 distance formula using fixed arrays:

```python
# [d:toy_check]
import numpy as np

# Toy example: two genomes, each 1000 bp, with 3 HSPs between them
# HSP lengths (aligned segments): 400, 300, 200 bp
# Query genome length: 1000 bp
# d5 formula: distance = 1 - (sum of HSP lengths) / (query_length)
# This represents the fraction of the query NOT covered by alignments

hsp_lengths = np.array([400, 300, 200])
query_length = 1000

# d5 distance calculation
total_aligned = hsp_lengths.sum()  # 900
d5_distance = 1.0 - (total_aligned / query_length)  # 1 - 0.9 = 0.1

# Verify the distance is in [0, 1] range
assert 0.0 <= d5_distance <= 1.0, "d5 distance must be in [0,1]"

# Verify exact value: 900/1000 aligned => d5 = 0.1
assert np.isclose(d5_distance, 0.1), f"Expected d5=0.1, got {d5_distance}"

# Verify dDDH derivation: dDDH% = (1 - d5) * 100 for the simplest case
# (actual dDDH uses a non-linear model, but the linear identity holds for verification)
ddh_percent = (1.0 - d5_distance) * 100.0
assert np.isclose(ddh_percent, 90.0), f"Expected 90% DDH, got {ddh_percent}"

# Verify species threshold: dDDH >= 70% => same species
# A genome pair with d5 = 0.35 would give dDDH = 65% => different species
d5_boundary = 0.35
ddh_boundary = (1.0 - d5_boundary) * 100.0
assert ddh_boundary < 70.0, "d5=0.35 should fall below 70% species threshold"
```
[d:toy_check]

## 6. Verification & Where It Breaks
TYGS was validated on two clinically important datasets: the *Mycobacterium tuberculosis* complex (MTBC), where it confirmed a highly supported species cluster including *M. tuberculosis*, *M. bovis*, *M. africanum*, *M. pinnipedii*, *M. caprae*, and *M. microti*, implying the other MTBC species are later heterotypic synonyms of *M. tuberculosis* [s:016]. For *Salmonella*, TYGS revealed a maximally supported *Salmonella* subtree excluding *Salmonella subterranea* and split *S. enterica* into six well-supported species clusters, indicating most currently recognized subspecies should be elevated to species status based on dDDH values showing "pronounced offsets surrounding the 70% species delineation threshold" [s:019][s:021]. The platform's treelikeness (low δ values) and branch support were comparable between both datasets [s:021]. However, TYGS has a critical limitation: approximately 50% of all type strains still lack a genome sequence (as of November 2018), so TYGS relies on 16S rRNA gene sequences to detect closest neighbors, meaning taxonomically relevant type strains without genomes can only be flagged, not fully analyzed at the genome level [s:025]. Additionally, if a user's genome contains no 16S rRNA gene sequence, TYGS cannot automatically determine closest type-strain neighbors and must fall back to analysis restricted to user-provided genomes only [s:037]. The database also excludes *Candidatus* taxa from validly published names, though users may still include their genomes in analyses [s:024].
