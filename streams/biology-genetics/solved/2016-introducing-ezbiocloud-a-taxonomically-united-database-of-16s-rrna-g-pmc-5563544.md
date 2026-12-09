---
schema_version: '2.1'
id: PMC-5563544
kind: solved_problem
title: 'Introducing EzBioCloud: a taxonomically united database of 16S rRNA gene sequences
  and whole-genome assemblies'
year: 2016
streams:
- biology-genetics
solved_by: Human
epistemic_status: replicated
distillation_status: trusted
source_tier: A
license: cc-by
source_sha256: bb972b7abbaaf3ebaa68ae02c193e6681e402ee2d83aa4d5b96f45c13d6241fb
one_sentence_insight: A multi-step composite pipeline combining gene-based searches
  and tetra-nucleotide composition followed by OrthoANI calculation correctly reidentified
  27% of misclassified bacterial genomes in public databases.
the_trick: Rather than relying on any single marker gene, the pipeline uses a layered
  composite search engine that first narrows candidates via 16S rRNA, gyrB, and recA
  gene hits plus tetra-nucleotide z-scores, then applies OrthoANI with a 95% cutoff
  for final species delineation. This ensures all phylogenetically neighbouring taxa
  are captured before the decisive whole-genome ANI computation, overcoming the resolution
  ceiling of any single method.
counterfactual: Without the composite approach, 4,285 whole-genome assemblies lacking
  16S rRNA gene sequences would have been impossible to place phylogenetically, and
  the 16,701 genomes with incorrect taxonomic names deposited by primary submitters
  would have remained misidentified.
enabling_conditions:
- Availability of a curated Reference Genome Database (RefGD) holding tetra-nucleotide
  compositions, gyrB, and recA sequences from type or representative strains
- Use of usearch for rapid gene-based searching instead of blastn to enable genome-scale
  candidate screening
- OrthoANI algorithm providing a fast and accurate whole-genome similarity metric
  replacing laborious DNA-DNA hybridization
- Composite candidate list construction ensuring all phylogenetically neighbouring
  taxa are included before final ANI computation
problem_structure:
  objects: Whole-genome assemblies (WGAs) of bacterial and archaeal strains, each
    represented as a nucleotide sequence with associated gene sequences (16S rRNA,
    gyrB, recA) and tetra-nucleotide composition profiles.
  unknown: The correct species-level taxonomic assignment (or genus-level if species
    resolution is insufficient) for each query WGA, mapping it to the appropriate
    node in the Linnean hierarchy of Bacteria and Archaea.
  constraints: Some WGAs lack 16S rRNA gene sequences entirely (4,285 out of 62,362
    qualified WGAs). Tetra-nucleotide composition alone is biased by large-scale lateral
    gene transfer. Species delineation requires a hard 95% OrthoANI threshold. Type
    strain genomes may be unavailable for some taxa.
  objective: Maximize the fraction of WGAs correctly identified at the species or
    subspecies level while minimizing misidentification, using a pipeline that is
    robust to missing markers and lateral gene transfer artifacts.
  regime: 'Large-scale genomic census regime: approximately 70,000 publicly available
    genome assemblies spanning thousands of species, where no single identification
    method covers all cases and computational throughput matters.'
  invariants: The 95% OrthoANI threshold for species delineation is fixed. The taxonomic
    hierarchy (phyla, classes, orders, families, genera, species) provides a fixed
    structural framework. Type strain genomes serve as the ground-truth anchor for
    each named species.
failed_attempts:
- approach: 16S rRNA gene-based classification alone
  operator_class: prior_heuristic
  failure_class: non_identifiability_or_confounding
  why_it_failed: Even almost identical 16S rRNA gene sequences may not guarantee that
    two strains belong to the same species, making 16S-based classification unreliable
    at the species level. Additionally, 4,285 qualified WGAs contained no 16S rRNA
    gene sequences at all, making purely 16S-based identification impossible for those
    genomes.
  span: s:003
- approach: DNA-DNA hybridization for species delineation
  operator_class: prior_heuristic
  failure_class: asymptotic_or_regime_breakdown
  why_it_failed: DNA-DNA hybridization was used to complement 16S rRNA gene-based
    classification but is error-prone and laborious, making it impractical for genome-scale
    screening of tens of thousands of assemblies.
  span: s:003
- approach: Tetra-nucleotide composition as sole identification method
  operator_class: prior_heuristic
  failure_class: non_identifiability_or_confounding
  why_it_failed: Tetra-nucleotide composition alone is not a phylogenetic approach
    and is prone to bias by large-scale lateral gene transfer, which can cause distantly
    related organisms to appear compositionally similar.
  span: s:015
operator_interface:
  requires:
  - A query entity whose identity must be resolved against a curated reference set
  - Multiple independent, partially redundant similarity signals available for the
    query entity
  - A reference database with quality-controlled entries spanning the relevant taxonomic
    or functional space
  - A calibrated scalar-distance threshold separating same-class from different-class
    pairs
  produces:
  - A taxonomically validated species-level (or equivalent class-level) assignment
    for each query entity
  - A corrected label set replacing depositor-assigned labels with pipeline-verified
    labels
  - A hierarchical classification tree spanning phylum-to-species granularity
  conflicts_with:
  - Query entity lacks all required marker signals (no gene-based or composition-based
    evidence available)
  - Reference database does not yet contain representatives of the relevant class,
    causing false 'unidentified' assignments
  - High rates of horizontal signal transfer between lineages corrupt the composition-based
    filter signal
operator_card:
  operator_class: divide_and_conquer_or_multiscale
  abstract_form: 'A multi-stage filtering pipeline progressively narrows a large candidate
    set using complementary coarse-grained similarity signals, then applies a decisive
    high-resolution scalar-distance threshold at the final stage to resolve identity
    at the target granularity.

    '
  before_state: 'A large set of entities with depositor-assigned labels of unknown
    reliability, plus a curated reference set of quality-controlled exemplars, with
    no validated mapping between query entities and reference classes.

    '
  obstacle: 'No single similarity signal achieves sufficient resolution at the target
    granularity: some signals lack discriminative power at fine scales (ceiling effect),
    some are absent for a non-trivial fraction of queries, and some are corrupted
    by large-scale transfer of signal components between lineages, making any one
    signal insufficient for reliable classification.

    '
  transformation: '(1) Screen queries for minimum quality. (2) For each query, apply
    multiple independent coarse filters (gene-based searches and composition-based
    z-scores) against a reference database, unioning their best hits into a candidate
    list that captures all plausible phylogenetic neighbours. (3) Compute a high-resolution
    pairwise scalar distance (OrthoANI) between the query and each candidate. (4)
    Apply a fixed threshold (95 %) to the scalar distance for final class assignment.
    (5) Assign ''unidentified'' if no candidate passes or if all coarse filters return
    empty.

    '
  invariant_exploited: 'The scalar-distance threshold at the final stage exploits
    the empirical observation that intra-class pairwise distances cluster tightly
    above a sharp boundary (≈ 95 %) while inter-class distances fall below it, creating
    a near-bimodal distribution that permits a single cutoff to separate classes with
    high precision.

    '
  cost_paid: 'Multiple database searches per query (gene-based + composition-based)
    increase computational cost relative to a single-marker approach; the 95 % threshold
    is a fixed cutoff that may misclassify borderline cases; the pipeline cannot resolve
    entities for which all coarse-filter signals are absent, yielding a small but
    nonzero ''unidentified'' rate.

    '
  preconditions:
  - A curated reference database with quality-controlled exemplars spanning the relevant
    class space
  - At least two partially independent similarity signals available per query entity
  - A scalar-distance metric whose intra-class vs. inter-class distributions are empirically
    separable at a fixed threshold
  - Query entities pass a minimum quality screen before pipeline entry
  failure_modes:
  - Query entity lacks all coarse-filter signals (no gene-based or composition-based
    evidence), yielding 'unidentified'
  - Reference database is incomplete for a given class, causing false negatives at
    the final threshold stage
  - High rates of horizontal signal transfer between lineages corrupt the composition-based
    filter, admitting misleading candidates
  - Borderline cases near the 95 % threshold are sensitive to sequencing error or
    assembly quality, potentially flipping classification
sources:
- id: PMC-5563544
  title: 'Introducing EzBioCloud: a taxonomically united database of 16S rRNA gene
    sequences and whole-genome assemblies'
  url: https://doi.org/10.1099/ijsem.0.001755
solves:
- P-introducing-ezbiocloud-a-taxonomically-united-database-o
uses:
- multi-marker-candidate-filtering
- scalar-distance-threshold-delineation
breaks_obstacle:
- single-marker-resolution-ceiling
- noisy-per-unit-variance-from-few-replicates
depends_on: []
combines_with: []
provenance:
  memory_snapshot_sha: c3058275c288
  domain_engineer:
    role: eng-13
    exec_on: eng-02
    box: BoxA
    port: '19002'
    tok_s: 71.7
  clarity_editor:
    role: eng-08
    exec_on: eng-02
    box: BoxA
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

- **One-Sentence Insight:** A composite bioinformatics pipeline combining gene-based searches (16S rRNA, gyrB, recA) and tetra-nucleotide composition followed by OrthoANI calculation can taxonomically identify whole-genome assemblies at the species level, correcting 16 737 misidentified genomes (27 % of qualified WGAs) in the NCBI Assembly Database [s:016].
- **The Trick:** Rather than relying on any single marker, the pipeline uses a multi-step composite search engine that first narrows candidates via 16S rRNA, gyrB, recA gene hits and tetra-nucleotide z-scores, then applies OrthoANI with a 95 % cutoff for final species delineation, ensuring all phylogenetically neighbouring taxa are captured before the decisive ANI computation [s:010][s:015].
- **Counterfactual:** Without this composite approach, 4 285 WGAs lacking 16S rRNA gene sequences would have been impossible to place phylogenetically, and the 16 701 genomes with incorrect taxonomic names deposited by primary submitters would have remained misidentified [s:015][s:016].

## 1. What Was the Problem?

Almost 70 000 genome sequences were available in primary public databases such as the NCBI Assembly Database, but their metadata and taxonomic names required substantial curation because they had been assigned originally by primary data depositors and were frequently incorrect [s:005][s:016]. The current species definition for Bacteria and Archaea is based on comparison of genome sequences between type strains and other strains in a given species, making a quality-controlled genome database with correct taxonomic information a prerequisite for exploring prokaryotic diversity, discovering novel species, and performing routine identifications [s:002]. Without such a database, researchers lacked a unified, taxonomically validated reference against which to classify newly sequenced genomes, hindering both fundamental taxonomy and clinical microbiology [s:004].

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)

PCR followed by sequencing of 16S rRNA genes had revolutionized understanding of phylogeny, and comprehensive 16S rRNA gene databases covering almost all known species had significantly improved the rate of discovering novel species [s:003]. However, 16S rRNA gene-based classification has a critical limitation at the species level: even almost identical 16S rRNA gene sequences may not guarantee that two strains belong to the same species [s:003]. DNA–DNA hybridization was used to complement 16S rRNA gene-based classification, but it is error-prone and laborious [s:003]. Furthermore, tetra-nucleotide composition alone is not a phylogenetic approach and is prone to bias by large-scale lateral gene transfer [s:015]. Additionally, out of 62 362 qualified WGAs, 4 285 contain no 16S rRNA gene sequences at all, making purely 16S-based identification impossible for those genomes [s:015].

## 3. What Solution Worked

EzBioCloud was built as an integrated database holding the taxonomic hierarchy of Bacteria and Archaea, represented by quality-controlled 16S rRNA gene and genome sequences [s:002]. The pipeline screens all WGAs in the NCBI Assembly Database for low quality, then subjects them to a composite identification bioinformatics pipeline employing gene-based searches (16S rRNA, gyrB, recA) followed by tetra-nucleotide composition z-scores, and finally OrthoANI calculation with a 95 % cutoff for species delineation [s:002][s:010]. The database comprises 61 700 species/phylotypes organized in a hierarchy of 207 phyla, 433 classes, 1 019 orders, 2 805 families, 11 446 genera, and 387 subspecies [s:013]. The composite search engine ensures that all possible phylogenetically neighbouring taxa are chosen for final ANI calculations, overcoming the limitations of any single marker [s:015].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)

1. All WGAs in the NCBI Assembly Database were screened for low quality and processed through a genome annotation pipeline using a combination of software tools and databases [s:008].
2. A Reference Genome Database (RefGD) was compiled holding tetra-nucleotide compositions, gyrB, and recA sequences from all available genome sequences of type or representative strains [s:008].
3. The 16S rRNA, gyrB, and recA gene sequences of a query WGA were searched against respective databases using usearch (instead of blastn to speed up the search), and best hits were added to a candidate list [s:007][s:010].
4. Tetra-nucleotide composition correlation values (z-scores) were calculated against all WGAs in RefGD, and best hits were added to the candidate list [s:010].
5. Final identification was carried out by comparing OrthoANI values between the query WGA and candidates in the list, using 95 % as the cutoff for species delineation [s:010].
6. If identification at the genus level was not possible due to lack of 16S rRNA, gyrB, and recA gene sequences, the WGA was assigned as 'Unidentified' [s:010].
7. As a result, 42 136 WGAs were identified at the species level, 15 794 at the subspecies level, and 4 432 at the genus level, while 36 WGAs could not be identified [s:016].

## 5. Concrete Walkthrough / Core Equation

Consider a toy scenario where a query WGA is compared against three candidate reference genomes using OrthoANI values to determine species membership at the 95 % cutoff [d:toy_check]. The decision rule is: if OrthoANI ≥ 95 %, the query and reference belong to the same species; otherwise they do not [s:010]. Below is a deterministic numpy verification of this threshold-based species delineation identity:

```python
# [d:toy_check]
import numpy as np

# Toy OrthoANI values between a query WGA and three reference genomes
# Candidate A: 98.7% (matches Blautia hansenii example from paper)
# Candidate B: 98.6% (matches Vibrio alginolyticus example from paper)
# Candidate C: 93.2% (below threshold, different species)
ani_values = np.array([98.7, 98.6, 93.2])
threshold = 95.0

# Species delineation: ANI >= threshold means same species
same_species = ani_values >= threshold

# Verify: first two are same species, third is not
assert same_species[0] == True, "Candidate A should be same species"
assert same_species[1] == True, "Candidate B should be same species"
assert same_species[2] == False, "Candidate C should be different species"

# Verify the count of species-level identifications
n_same_species = np.sum(same_species)
assert n_same_species == 2, "Exactly 2 candidates should pass species threshold"
```

The 98.7 % ANI value corresponds to the identification of strain 6_1_63FAA as Blautia hansenii, and the 98.6 % OrthoANIu value corresponds to strain TUMSAT_H03_S5 being identified as Vibrio alginolyticus, both exceeding the 95 % species boundary [s:017][d:toy_check].

## 6. Verification & Where It Breaks

The pipeline successfully identified 42 136 WGAs at the species level, 15 794 at the subspecies level, and 4 432 at the genus level, while only 36 WGAs could not be identified by the current version of RefGD [s:016]. The taxonomic names of 16 701 WGAs were found to be incorrect, supported by OrthoANI values, and 16 737 WGAs (27 % of total qualified WGAs) had their names changed from the original NCBI Assembly Database assignments [s:016]. The system breaks down when a WGA lacks 16S rRNA, gyrB, and recA gene sequences entirely, in which case it is assigned as 'Unidentified' [s:010]. The tetra-nucleotide composition component alone is prone to bias by large-scale lateral gene transfer, which is why it is only used as a preliminary filter and not for final species assignment [s:015]. The authors expect that the portion of WGAs identified at the species/subspecies level will increase as more genome sequences become available for type strains [s:016].
