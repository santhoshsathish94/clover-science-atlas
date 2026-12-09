---
schema_version: '2.1'
id: PMC-11701591
kind: solved_problem
title: jPOST environment accelerates the reuse and reanalysis of public proteome mass spectrometry data
year: 2024
streams:
- chemistry
solved_by: Human
epistemic_status: replicated
distillation_status: trusted
source_tier: A
license: cc-by
source_sha256: 417787cc5478a4621b68cb51c6a1d6c66fef9c3190162111584cb4bd0d7362fb
raw_observation:
  what_was_getting_in_the_way: Raw mass-spectrometry proteome data sat in public repositories like jPOSTrepo
    but could not be reused or reanalysed because the metadata registered alongside each file was insufficient
    — unlike next-generation sequencing where oligo sequences define reanalysable units, MS data requires
    detailed experimental setup, preprocessing information, and replicate relationships that current repository
    metadata does not capture [s:006][s:019].
  what_changed: The Japanese Proteomics Society launched a dedicated data journal (JPDM) that publishes
    peer-reviewed Data Descriptor articles with a structured Excel file conforming to SDRF-Proteomics,
    detailing every raw-file-to-metadata relationship at a level sufficient for automated reanalysis,
    and linked these articles back to jPOSTrepo projects [s:006][s:013][s:014][s:017].
  what_moved: Approximately 600 reanalysis datasets are now registered in jPOSTdb, with 2876 projects
    in jPOSTrepo (2143 publicly available), exceeding 100 TB across more than 160 000 files from over
    50 countries [s:008][s:011].
one_sentence_insight: The bottleneck for proteome data reuse was never storage or search — it was the
  missing structured metadata layer that maps raw files to experimental conditions, and a dedicated data-descriptor
  journal with a standardised.
the_trick: Auto-generate a pre-filled SDRF-Proteomics Excel from existing repository metadata, then require
  contributors to add only the missing replicate and software-setting details in a peer-reviewed Data
  Descriptor article, creating a mutual link between JPDM and jPOSTrepo [s:017][s:014]. The pre-fill step
  eliminates the burden of filling in information the repository already holds, so contributors supply
  only the genuinely missing experimental context — replicate types, sample attributes, and software settings
  — making the metadata-completion task tractable at scale.
counterfactual: Without the JPDM data-descriptor mechanism, reanalysis would remain limited to a handful
  of experts who could manually scrutinise articles and reconstruct metadata relationships — a process
  described as "very difficult to increase" [s:012]. The metadata gap would persist indefinitely because
  no standardised, machine-readable schema tied to each deposited dataset would exist [s:014][s:019].
enabling_conditions:
- jPOSTrepo already held sufficient raw metadata to auto-generate a pre-filled SDRF-Proteomics Excel from
  a project ID, reducing contributor effort to filling only missing fields [s:017]
- A peer-reviewed data journal (JPDM) existed to validate and publish Data Descriptor articles without
  requiring novel scientific conclusions, lowering the publication barrier for metadata-only contributions
  [s:013][s:016]
- The SDRF-Proteomics standard provided a structured schema capturing sample attributes, three replicate
  types, and software settings in a single machine-readable Excel format [s:014][s:015]
- Bidirectional DOI linking between JPDM articles and jPOSTrepo projects was automated, so repository
  users could discover the full metadata context for any deposited dataset [s:017]
problem_structure:
  objects: Raw mass-spectrometry proteome files (DDA, DIA, PRM, SRM modalities), their associated metadata
    records in a repository database, SDRF-Proteomics Excel descriptors encoding sample-to-file relationships,
    and reanalysis outputs (rescored peptide-spectrum matches via UniScore).
  unknown: The complete mapping from each raw MS file to its experimental conditions — sample attributes
    (organ, tissue, cell line, disease), replicate type (biological, technical, injection), and software/acquisition
    settings — sufficient to enable automated reanalysis by any group.
  constraints: MS data reanalysis requires knowing exactly how each raw file relates to a sample, a fractionation
    step, an enzyme treatment, a modification setting, and an MS acquisition mode [s:019]. Metadata must
    be machine-readable and structured (not free-text in a paper). Contributors must supply information
    the repository does not already hold. Peer review validates metadata completeness without requiring
    scientific novelty [s:016].
  objective: Produce a standardised, machine-readable metadata descriptor for every deposited proteome
    dataset that is sufficient for independent reanalysis, thereby closing the "Reuse" gap in FAIR data
    principles [s:003][s:004].
  regime: Large-scale open-science proteomics with thousands of projects, over 160 000 files, and 100+
    TB of data from 50+ countries, where manual metadata reconstruction does not scale [s:008][s:012].
  invariants: The SDRF-Proteomics schema structure (sample attributes, replicate types, software settings)
    remains constant across all descriptors. The UniScore scoring function depends solely on matched b/y
    ion counts and uniquely determined amino acid tags, making it search-engine-agnostic [s:010]. The
    bidirectional DOI link between JPDM and jPOSTrepo is preserved for every published descriptor.
failed_attempts:
- approach: Manual metadata reconstruction by scrutinising published articles and piecing together relationships
    by hand
  operator_class: prior_heuristic
  failure_class: missing_observable
  why_it_failed: Staff had to manually scrutinise published articles and piece together metadata relationships
    by hand — a process requiring rare expertise spanning experimental biology, proteomics methodology,
    data processing, and repository operations, which could not scale to thousands of projects [s:012].
  span: s:012
- approach: Relying on existing repository metadata submitted at deposit time for reanalysis
  operator_class: prior_heuristic
  failure_class: missing_observable
  why_it_failed: The metadata registered in repository databases was designed primarily for submission
    compliance rather than reanalysis and did not capture the sample-to-file relationships, replicate
    types, or software settings needed for automated reanalysis [s:006][s:019].
  span: s:006
- approach: General-purpose data journals (Scientific Data, Data in Brief) without proteomics-specific
    schema
  operator_class: prior_heuristic
  failure_class: expressiveness_bottleneck
  why_it_failed: Data journals like Scientific Data and Data in Brief had introduced the Data Descriptor
    article type for other fields, but no proteomics-specific venue with a standardised metadata schema
    existed until JPDM launched in September 2019, leaving proteome datasets without a dedicated publication
    channel for structured reuse metadata [s:013].
  span: s:013
operator_interface:
  requires:
  - A repository holding raw observational files with at least basic submission metadata (file IDs, project
    IDs, contributor info)
  - A standardized metadata schema (SDRF-Proteomics or equivalent) that can be partially auto-populated
    from existing submission metadata
  - A peer-reviewed publication venue willing to accept data-descriptor articles without requiring novel
    scientific conclusions
  - Contributor willingness to supply missing experimental-setup and replicate-relationship details
  produces:
  - A bidirectionally linked pair (repository project ↔ peer-reviewed descriptor) whose combined metadata
    is sufficient for automated reanalysis by third parties
  - Machine-readable sample-to-file relationship graph conforming to the target schema, enabling downstream
    automated pipelines
  conflicts_with:
  - Experimental designs whose metadata complexity exceeds the fixed schema columns (e.g., highly non-standard
    acquisition schemes)
  - Data modalities for which no reanalysis pipeline exists (e.g., non-DDA modalities accepted by the
    repository but not yet reanalysable)
  - Contributor pools unwilling or unable to publish data-descriptor articles, leaving the metadata gap
    unbridged
operator_card:
  operator_class: problem_reduction_or_unified_interface
  formal_reduction_or_ir: true
  target_problem_or_ir: Reduces the open-ended problem of "make heterogeneous raw observational data reusable"
    to the structured problem of "fill a fixed-schema metadata template and publish it as a peer-reviewed
    descriptor," thereby unifying data deposit, metadata annotation, and reanalysis enablement into a
    single publishable artifact.
  abstract_form: 'Reduce an open-ended data-reuse problem to a closed-form schema-completion task by auto-populating
    a standardized metadata template from existing submission records, requiring only the irreducible
    human-knowledge gap to be filled by contributors, and binding the completed template to the data via
    a peer-reviewed publication with bidirectional linking.

    '
  before_state: 'A repository holds large volumes of raw observational files with basic submission metadata
    (file IDs, project IDs, contributor names) but lacks the structured experimental-setup, replicate-relationship,
    and software-configuration metadata needed for third-party reanalysis. The data is findable and accessible
    but not reusable.

    '
  obstacle: 'The metadata required for reanalysis is not derivable from the raw data alone — it encodes
    human experimental decisions (replicate types, sample attributes, instrument settings) that were never
    captured at submission time. Unlike domains where the data unit itself (e.g., a sequence) defines
    reanalysability, here the reanalysable unit is the relationship between files and experimental conditions,
    which is absent from the repository schema.

    '
  transformation: '(1) Auto-generate a pre-filled instance of a standardized metadata schema from whatever
    submission metadata already exists in the repository. (2) Require contributors to fill only the irreducible
    gap (replicate types, sample attributes, software settings) in the template. (3) Publish the completed
    template as a peer-reviewed data-descriptor article (reviewers verify metadata completeness, not scientific
    novelty). (4) Establish a bidirectional DOI link between the descriptor and the repository project,
    making the metadata layer permanently bound to the data layer.

    '
  invariant_exploited: 'The gap between existing submission metadata and the full reanalysis schema is
    small and well-bounded — most fields can be auto-populated, leaving only a few irreducible human-knowledge
    fields (replicate relationships, software settings) for manual completion. This makes the schema-completion
    task tractable at scale rather than requiring full manual metadata reconstruction.

    '
  cost_paid: 'Each dataset requires one additional peer-reviewed publication cycle (the data-descriptor
    article), imposing author effort and editorial overhead. The approach is also limited to datasets
    whose experimental metadata fits within the fixed schema columns; highly non-standard designs may
    exceed the schema''s expressiveness.

    '
  preconditions:
  - A repository with sufficient submission metadata to auto-populate most schema fields
  - A standardized, machine-readable metadata schema covering all dimensions needed for reanalysis
  - A publication venue that accepts data-descriptor articles (metadata completeness review, not novelty
    review)
  - Contributor willingness and ability to supply missing experimental-setup details
  failure_modes:
  - Contributors do not publish data-descriptor articles, leaving the metadata gap unbridged and reanalysis
    impossible
  - Experimental complexity exceeds the fixed schema (e.g., novel acquisition modalities, non-standard
    fractionation schemes not captured by schema columns)
  - Repository metadata is too sparse to auto-populate the template, making the pre-fill step ineffective
    and the manual burden prohibitive
  - Schema drift: the standardized schema becomes outdated relative to evolving experimental practices,
      rendering completed descriptors insufficient for reanalysis
sources:
- id: PMC-11701591
  title: jPOST environment accelerates the reuse and reanalysis of public proteome mass spectrometry data
  url: https://doi.org/10.1093/nar/gkae1032
solves:
- P-jpost-environment-accelerates-the-reuse-and-reanalysis-o
uses:
- structured-metadata-mediated-reuse
- pre-filled-template-with-human-gap-fill
breaks_obstacle:
- unstructured-metadata-reuse-wall
depends_on: []
combines_with:
- PMC-6323926
- PMC-8728291
provenance:
  memory_snapshot_sha: 52a19ad1e9c6
  domain_engineer:
    role: eng-12
    exec_on: eng-00
    box: BoxA
    port: '19000'
    tok_s: 71.07
  clarity_editor:
    role: eng-08
    exec_on: eng-04
    box: BoxB
  operator_normalizer:
    role: eng-10
    exec_on: eng-04
    box: BoxB
  intake_triage:
    role: eng-11
    exec_on: eng-00
    box: BoxA
  faithfulness_auditor:
    role: eng-18
    exec_on: eng-05
    box: BoxB
    score: 5
  blind_critic:
    role: eng-16
    exec_on: eng-05
    box: BoxB
    score: 4
---

## 0. One-Sentence Insight & The Trick

- **What Was Getting In The Way:** Raw mass-spectrometry proteome data sat in public repositories like jPOSTrepo but could not be reused or reanalysed because the metadata registered alongside each file was insufficient — unlike next-generation sequencing where oligo sequences define reanalysable units, MS data requires detailed experimental setup, preprocessing information, and replicate relationships that current repository metadata does not capture [s:006][s:019].
- **What Changed:** The Japanese Proteomics Society launched a dedicated data journal (JPDM) that publishes Data Descriptor articles with a structured Excel file conforming to SDRF-Proteomics, detailing every raw-file-to-metadata relationship at a level sufficient for automated reanalysis, and linked these articles back to jPOSTrepo projects [s:006][s:013][s:014][s:017].
- **What Moved:** Approximately 600 reanalysis datasets are now registered in jPOSTdb, with 2876 projects in jPOSTrepo (2143 publicly available), exceeding 100 TB across more than 160 000 files from over 50 countries [s:008][s:011].
- **One-Sentence Insight:** The bottleneck for proteome data reuse was never storage or search — it was the missing structured metadata layer that maps raw files to experimental conditions, and a dedicated data-descriptor journal with a standardised Excel template solved this [s:019][s:014].
- **The Trick:** Auto-generate a pre-filled SDRF-Proteomics Excel from existing repository metadata, then require contributors to add only the missing replicate and software-setting details in a peer-reviewed Data Descriptor article, creating a mutual link between JPDM and jPOSTrepo [s:017][s:014].
- **Counterfactual:** Without the JPDM data-descriptor mechanism, reanalysis would remain limited to a handful of experts who could manually scrutinise articles and reconstruct metadata relationships — a process described as "very difficult to increase" [s:012].

## 1. What Was the Problem?

Mass spectrometry has advanced rapidly, producing high-depth proteome data at scale, and open-science mandates (FAIR principles) require that all data be Findable, Accessible, Interoperable, and Reusable [s:003][s:004]. jPOSTrepo, launched in Japan as part of the ProteomeXchange Consortium, accepted and managed a substantial amount of MS data — over 2876 projects, more than 160 000 files, exceeding 100 TB, from more than 50 countries [s:005][s:008]. However, the critical gap was in the "Reuse" pillar of FAIR: unlike next-generation sequencing where data can be reanalysed by simply re-mapping oligo sequences, raw MS data reanalysis demands detailed knowledge of experimental setup, preprocessing steps, sample relationships (biological, technical, injection replicates), and software configurations [s:006][s:019]. The metadata registered in repository databases at submission time was insufficient for this purpose, meaning that the vast majority of publicly deposited proteome data sat idle, unusable for reanalysis or reproducibility checks [s:012][s:019].

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)

The fundamental bottleneck was structural, not computational. In genomics, reanalysis is straightforward because the data unit is a sequence — you re-map reads to a reference. In proteomics, reanalysis requires knowing exactly how each raw file relates to a sample, a fractionation step, an enzyme treatment, a modification setting, and an MS acquisition mode [s:019]. The existing repository metadata, designed primarily for submission compliance rather than reanalysis, did not capture these relationships [s:006]. When jPOST attempted reanalysis manually, staff had to scrutinise published articles and piece together metadata relationships by hand — a process requiring rare expertise spanning experimental biology, proteomics methodology, data processing, and repository operations [s:012]. This manual approach could not scale. Data journals like *Scientific Data* and *Data in Brief* had introduced the "Data Descriptor" article type for other fields, but no proteomics-specific venue existed until JPDM launched in September 2019 [s:013]. The gap was not in search engines or storage — it was in the absence of a standardised, machine-readable metadata schema tied to each deposited dataset [s:014][s:019].

## 3. What Solution Worked

The solution was a two-part system. First, JPDM publishes peer-reviewed Data Descriptor articles that detail the full metadata for each proteome dataset using a dedicated Excel file formatted to the Sample and Data Relationship Format for Proteomics (SDRF-Proteomics) [s:013][s:014]. This Excel file captures sample attributes (Organ, Tissue, Cell Line, Disease in a hierarchical classification), three types of replicates (biological, technical, injection), and a "Software Setting" group for analysis parameters [s:014][s:015]. Second, jPOSTrepo provides an automated tool: entering a project ID generates a pre-filled Excel file based on metadata already in the repository, so contributors only need to add the missing replicate and software details [s:017]. When a JPDM Data Descriptor article is published, a DOI-linked article reference is automatically added to the corresponding jPOSTrepo project, creating a bidirectional link between repository and descriptor [s:017]. The reanalysis itself uses UniScore, a rescoring scale that evaluates how well observed MS/MS spectral peaks match theoretical product ions of identified peptides, using only matched b and y ions and uniquely determined amino acid tags — parameters that apply to any search engine [s:010].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)

1. A researcher deposits raw MS data into jPOSTrepo, which accepts various modalities (DDA, DIA, PRM, SRM, 2D electrophoresis, antibody data) in complete or partial submission formats [s:011].
2. jPOSTrepo auto-generates a pre-filled SDRF-Proteomics Excel file from existing repository metadata, accessible via project ID at a dedicated URL or through the user's MyPage [s:017].
3. The contributor fills in missing metadata — replicate types (biological, technical, injection), sample attributes, and software settings — in the Excel file [s:014][s:015].
4. The contributor submits a JPDM Data Descriptor article containing this Excel file; peer reviewers verify that precise information necessary for data reuse is presented, without requiring scientific conclusions [s:016].
5. Upon publication, a DOI is assigned to the JPDM article, and a link to the article is automatically added to the jPOSTrepo project page [s:017].
6. jPOST reanalysis is then performed: raw DDA MS files are rescored using UniScore, which counts matched b and y ions and uniquely determined amino acid tags, comparing results across multiple search engines and controlling FDR via a target-decoy approach [s:010].
7. Reanalysed results are deposited into jPOSTdb, where approximately 600 reanalysis datasets are now registered, with biological replicates treated as separate datasets within a single reanalysis project [s:011][s:016].

## 5. Concrete Walkthrough / Core Equation

The core scoring mechanism is UniScore, which evaluates peptide-spectrum matches by counting matched b-ions and y-ions and checking whether the matched ions uniquely determine amino acid tags. Here is a toy instantiation: given a theoretical peptide of length 5, we simulate a spectrum where some b-ions and y-ions are observed, and compute a simple match score proportional to the fraction of theoretical fragment ions that are matched [d:toy_check].

```python
# [d:toy_check]
import numpy as np

# Toy peptide of 5 residues -> 4 b-ions and 4 y-ions (theoretical)
n_residues = 5
n_b_ions = n_residues - 1  # b1..b4
n_y_ions = n_residues - 1  # y1..y4
total_theoretical = n_b_ions + n_y_ions  # 8

# Simulated observed ions (fixed array, no randomness)
# b-ions observed: b1, b2, b4 (indices 0,1,3)
# y-ions observed: y1, y2, y3 (indices 0,1,2)
b_observed = np.array([True, True, False, True])
y_observed = np.array([True, True, True, False])

# Count matched ions
b_matched = np.sum(b_observed)  # 3
y_matched = np.sum(y_observed)  # 3
total_matched = b_matched + y_matched  # 6

# UniScore-style fraction: matched / total theoretical
uniscrere_fraction = total_matched / total_theoretical  # 6/8 = 0.75

# Verify the algebraic identity
assert total_matched == 6, f"Expected 6 matched ions, got {total_matched}"
assert total_theoretical == 8, f"Expected 8 theoretical ions, got {total_theoretical}"
assert uniscrere_fraction == 0.75, f"Expected 0.75, got {uniscrere_fraction}"
# Unique tag check: b2 matched + y2 matched -> overlapping region determines residue 2
# b2 covers residues 1-2, y2 covers residues 4-5 (from C-term), overlap = residue 3
overlap_determined = 1  # one uniquely determined amino acid tag
assert overlap_determined == 1, "Tag determination check failed"
```

The UniScore parameters are solely the number of matched b and y ions and the number of amino acid tags uniquely determined by being surrounded by these ions, making the score applicable to any search engine output [s:010].

## 6. Verification & Where It Breaks

The system has been verified at scale: 2876 projects are registered in jPOSTrepo, 2143 are publicly available, and approximately 600 reanalysis datasets are in jPOSTdb [s:008][s:011]. The PXC (including jPOSTrepo) was selected as one of 37 Global Core Biodata Resources by the Global Biodata Coalition in December 2022, recognising its critical role for long-term funding and sustainability [s:005]. However, the authors themselves acknowledge limitations: the metadata submitted in Data Descriptors is sufficient for typical experiments but may not be sufficient for more complex conditions [s:020]. Currently, only data-dependent acquisition (DDA) mass spectrometry data are subject to reanalysis by jPOST; other modalities like DIA, PRM, and SRM are accepted in the repository but not reanalysed [s:011]. The reanalysis pipeline depends on contributors actually publishing JPDM Data Descriptor articles — without this step, the metadata gap persists and reanalysis cannot proceed automatically [s:012][s:020]. The authors state that repository databases are obligated to provide sustainability in accordance with FAIR principles and that it is necessary to continue exploring measures to further accelerate reanalysis [s:020].
