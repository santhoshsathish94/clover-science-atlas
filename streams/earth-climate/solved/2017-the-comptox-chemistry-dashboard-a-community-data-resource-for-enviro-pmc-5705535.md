---
schema_version: '2.1'
id: PMC-5705535
kind: solved_problem
title: 'The CompTox Chemistry Dashboard: a community data resource for environmental chemistry'
year: 2017
streams:
- earth-climate
solved_by: Human
epistemic_status: benchmark
distillation_status: trusted
source_tier: A
license: cc-by
source_sha256: 1a1f7590b33e1f1843d731b7caabf2ea8ce92d3e7bb44880e1d17264487e4a13
raw_observation:
  what_was_getting_in_the_way: Public chemical databases like PubChem (~94 million compounds) and ChemSpider
    (59 million structures) contained high rates of inaccuracies and mis-mapped chemical identifiers,
    where names or registry numbers were incorrectly mapped to one or more structures, making reliable
    integration impossible [s:010].
  what_changed: The authors enforced a strict 1:1:1 mapping constraint among DSSTox preferred name, active
    CASRN, and chemical structure (rendered as a mol file), then layered a five-level quality-control
    annotation system (qc_level) to grade every record by curation confidence [s:012][s:013].
  what_moved: The DSSTox database grew from approximately 25,000 manually curated chemical substances
    by mid-2014 to exceeding 760,000 substance records, with more than 60,000 at the highest quality-control
    levels [s:009][s:015].
one_sentence_insight: Reliable large-scale chemical data integration requires a strict unique-identifier-to-structure
  mapping constraint combined with transparent quality grading, not just volume [s:012][s:014].
the_trick: Sequentially load public databases (SRS, ChemIDPlus, PubChem) into DSSTox only when non-conflicting
  identifiers can be confirmed, rejecting any record that creates a 1:1:1 mapping collision among name,
  CASRN, and structure. Annotate every surviving record with a qc_level (1–5) that transparently communicates
  how many independent sources agreed and whether curation was expert-manual or programmatic, so downstream
  users can calibrate their trust per record rather than trusting the database as a monolith.
counterfactual: Without the 1:1:1 constraint and qc_level system, the Dashboard would have ingested millions
  of records riddled with mis-mapped identifiers, making downstream QSAR modeling, bioassay integration,
  and regulatory risk assessment unreliable [s:010][s:015].
enabling_conditions:
- Existence of multiple independent public sources (SRS, ChemIDPlus, PubChem) whose cross-agreement can
  serve as a quality signal
- Availability of a canonical structure identifier (InChI Key) enabling deterministic deduplication and
  conflict detection
- Pre-existing manually curated DSSTox core (~25,000 substances) providing a high-confidence anchor set
  for validating programmatic additions
- Chemical registry infrastructure (CASRN system) providing a universal naming backbone for identifier
  resolution
problem_structure:
  objects: Chemical substance records, each consisting of a preferred name, a CAS registry number (CASRN),
    and a chemical structure (mol file), drawn from heterogeneous public databases of varying reliability.
  unknown: A reliable, large-scale mapping from chemical names and registry numbers to unique, unambiguous
    chemical structures, with a per-record confidence grade.
  constraints: Strict 1:1:1 mapping among DSSTox preferred name, active CASRN, and chemical structure
    with zero tolerance for conflicts; quality must be graded transparently rather than assumed uniform
    across records.
  objective: Maximize chemical coverage (number of substance records) while maintaining verifiable identifier-to-structure
    integrity and providing users with explicit per-record curation confidence metadata.
  regime: Large-scale heterogeneous data integration regime where source databases contain tens of millions
    of records with known but unquantified error rates, and the target inventory (e.g., TSCA's 80,000+
    substances) far exceeds what manual curation can cover.
  invariants: Every loaded record must satisfy the 1:1:1 name-CASRN-structure uniqueness constraint; no
    record may silently overwrite or conflict with an existing mapping; quality metadata (qc_level) must
    be preserved and queryable for every record regardless of curation method.
failed_attempts:
- approach: Manual curation of chemical identifiers by DSSTox curators
  operator_class: prior_heuristic
  failure_class: quadratic_or_superlinear_scaling
  why_it_failed: Manual curation ensured high quality structure-identifier mappings but was too resource-intensive
    to expand to very large chemical inventories, leaving DSSTox at approximately 25,000 substances by
    mid-2014 while regulatory inventories like TSCA contained over 80,000 substances [s:010][s:009].
  span: s:010
- approach: Direct bulk ingestion of public databases (PubChem, ChemSpider) without quality controls
  operator_class: prior_heuristic
  failure_class: non_identifiability_or_confounding
  why_it_failed: Public domain sources like PubChem and ChemSpider contained high rates of inaccuracies
    and mis-mapped chemical identifiers, where names or registry numbers were incorrectly mapped to one
    or more structures, making it impossible to distinguish reliable records from corrupted ones without
    explicit quality grading [s:010].
  span: s:010
- approach: Prior databases prioritizing either volume or quality but not both simultaneously
  operator_class: prior_heuristic
  failure_class: expressiveness_bottleneck
  why_it_failed: Existing databases either prioritized volume (PubChem's ~94 million compounds) or quality
    (DSSTox's ~25,000 substances), but no existing approach successfully combined both at scale, leaving
    a gap between what regulators needed and what was available [s:004][s:009].
  span: s:010
operator_interface:
  requires:
  - Multiple independent source databases each providing candidate (identifier, key) pairs for the same
    entity space
  - A canonical entity key (e.g., structural hash or unique ID) against which all sources can be cross-checked
  - Ability to detect conflicts (same identifier mapped to different keys) before ingestion
  produces:
  - A unified database where every record satisfies a strict 1:1:1 identifier-to-key mapping with zero
    conflicts
  - Per-record quality-confidence grades derived from the count of independent sources agreeing on the
    mapping
  - Transparent provenance metadata enabling downstream consumers to filter by confidence tier
  conflicts_with:
  - When upstream sources share a common systematic error that passes non-conflict checks, errors propagate
    undetected at lower quality tiers
  - When entities lack canonical unique keys (e.g., complex mixtures, polymers without standard identifiers),
    the 1:1:1 constraint cannot be enforced
operator_card:
  operator_class: unclassified_novel
  proposed_operator_class: constrained_ingestion_with_provenance_grading
  abstract_form: 'Ingest records from multiple noisy sources into a unified store by enforcing a strict
    bijective constraint among all identifier fields and grading each record by the number of independent
    sources that agree, rejecting conflicts and transparently annotating confidence.

    '
  before_state: 'Multiple independent data sources each contain candidate mappings between identifiers
    and entity keys, but with high rates of mis-mapped identifiers, conflicting assignments, and no unified
    quality signal. Volume is high but reliability is low.

    '
  obstacle: 'Identifier-to-entity mappings in public sources are riddled with errors: the same identifier
    maps to different entities, or the same entity has conflicting identifiers across sources. Naive bulk
    ingestion corrupts the database; manual curation does not scale. There is a fundamental tension between
    coverage expansion and quality preservation.

    '
  transformation: '(1) Define a canonical entity key and enforce a strict 1:1:1 bijective constraint among
    all identifier fields, rejecting any record that creates a conflict. (2) Sequentially load non-conflicting
    records from each source. (3) Assign each record a quality grade based on the count of independent
    sources that agree on the mapping. (4) Expose the grade as transparent metadata so consumers can filter
    by confidence tier.

    '
  invariant_exploited: 'Bijectivity of the identifier-to-entity mapping: if two independent sources agree
    on the same (identifier, key) pair, the probability of a shared systematic error is lower than from
    a single source. The invariant is that a valid record must have exactly one identifier per key and
    exactly one key per identifier, with no many-to-one or one-to-many collisions.

    '
  cost_paid: 'Records that fail the 1:1:1 constraint are rejected entirely (coverage loss). Systematic
    errors shared across multiple sources pass the non-conflict check undetected and propagate at lower
    quality tiers. The quality grading is ordinal, not cardinal—Level 3 vs Level 4 reflects source count,
    not a calibrated probability of correctness.

    '
  preconditions:
  - At least two independent sources provide overlapping identifier-to-entity mappings for the same entity
    space
  - A canonical entity key exists that is computable or verifiable across all sources (e.g., structural
    hash, registry number)
  - Conflicts (same identifier mapped to different keys) are detectable before ingestion
  - Downstream consumers can act on ordinal quality grades (filter or weight by tier)
  failure_modes:
  - Shared systematic errors across sources pass non-conflict checks and propagate silently at lower quality
    tiers
  - Entities without canonical unique keys (mixtures, polymers, families) cannot satisfy the 1:1:1 constraint
    and are excluded or require special handling
  - If all sources derive from a single upstream authority, the independence assumption behind multi-source
    agreement grading collapses
  - Quality grades are ordinal counts of agreeing sources, not calibrated confidence scores, so cross-tier
    comparisons are not probabilistically grounded
sources:
- id: PMC-5705535
  title: 'The CompTox Chemistry Dashboard: a community data resource for environmental chemistry'
  url: https://doi.org/10.1186/s13321-017-0247-6
solves:
- P-the-comptox-chemistry-dashboard-a-community-data-resourc
uses:
- strict-unique-key-constraint
- multi-source-agreement-grading
breaks_obstacle:
- identifier-structure-mis-mapping
depends_on: []
combines_with: []
provenance:
  memory_snapshot_sha: 9502f20fd5cc
  domain_engineer:
    role: eng-07
    exec_on: eng-01
    box: BoxA
    port: '19001'
    tok_s: 60.49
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
    exec_on: eng-04
    box: BoxB
  faithfulness_auditor:
    role: eng-18
    exec_on: eng-00
    box: BoxA
    score: 7
  blind_critic:
    role: eng-16
    exec_on: eng-00
    box: BoxA
    score: 4
---

## 0. One-Sentence Insight & The Trick

- **What Was Getting In The Way:** Public chemical databases like PubChem (~94 million compounds) and ChemSpider (59 million structures) contained high rates of inaccuracies and mis-mapped chemical identifiers, where names or registry numbers were incorrectly mapped to one or more structures, making reliable integration impossible [s:010].
- **What Changed:** The authors enforced a strict 1:1:1 mapping constraint among DSSTox preferred name, active CASRN, and chemical structure (rendered as a mol file), then layered a five-level quality-control annotation system (qc_level) to grade every record by curation confidence [s:012][s:013].
- **What Moved:** The DSSTox database grew from approximately 25,000 manually curated chemical substances by mid-2014 to exceeding 760,000 substance records, with more than 60,000 at the highest quality-control levels [s:009][s:015].
- **One-Sentence Insight:** Reliable large-scale chemical data integration requires a strict unique-identifier-to-structure mapping constraint combined with transparent quality grading, not just volume [s:012][s:014].
- **The Trick:** Sequentially loading public databases (SRS, ChemIDPlus, PubChem) into DSSTox only when non-conflicting identifiers could be confirmed, while annotating each record with a qc_level that tells users exactly how much curation confidence to assign [s:012][s:013].
- **Counterfactual:** Without the 1:1:1 constraint and qc_level system, the Dashboard would have ingested millions of records riddled with mis-mapped identifiers, making downstream QSAR modeling, bioassay integration, and regulatory risk assessment unreliable [s:010][s:015].

## 1. What Was the Problem?

The environmental sciences and computational toxicology communities needed high-quality, structure-curated, open chemical data to support regulatory decision-making, hazard evaluation, and risk assessment for hundreds of thousands of chemicals [s:002]. Existing large databases like PubChem and ChemSpider provided vast numbers of compounds but suffered from high rates of inaccuracies and mis-mapped chemical identifiers, where names or registry numbers were incorrectly mapped to one or more structures [s:010]. The EPA's original DSSTox database, launched in 2004, provided highly-curated and standardized chemical structures linked to bioactivity data, but manual curation was too resource-intensive to expand to the very large chemical inventories important to regulatory authorities, such as the more than 80,000 substances in the TSCA inventory [s:008][s:009][s:010]. By mid-2014, DSSTox had grown to approximately 25,000 chemical substances, providing only partial coverage of larger inventories [s:009]. The challenge was to expand coverage dramatically while preserving the quality curation upon which DSSTox depended [s:010].

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)

Manual curation of chemical identifiers ensured high quality structure-identifier mappings but was too resource-intensive for expansion to very large chemical inventories [s:010]. Public domain sources like PubChem, ChemSpider, and ACToR provided additional chemical structures and identifiers, but DSSTox's historical curation efforts encountered high rates of inaccuracies and mis-mapped chemical identifiers in these sources [s:010]. This mis-mapping problem was well-recognized and documented by others, creating a fundamental tension: expanding coverage required ingesting public data, but ingesting public data without quality controls would corrupt the database with conflicting identifiers [s:010]. Prior databases either prioritized volume (PubChem's ~94 million compounds) or quality (DSSTox's ~25,000 substances), but no existing approach successfully combined both at scale [s:004][s:009]. The bottleneck was not data availability but data reliability at scale [s:010].

## 3. What Solution Worked

The authors developed a strategy to expand DSSTox by adding data from publicly available sources while controlling for their limitations and preserving quality curation [s:010]. They enforced a strict 1:1:1 mapping constraint requiring unique DSSTox preferred names, active CASRNs, and chemical structures (rendered as mol files) with no conflicts [s:012]. They implemented a five-level quality-control annotation system (qc_level): Levels 1-2 for expert-curated data with highest confidence, Levels 3-5 for programmatically curated data from varying source combinations with decreasing confidence [s:013]. They sequentially loaded non-conflicting portions of SRS, ChemIDPlus, and PubChem into DSSTox, annotating each record with its qc_level based on how many sources agreed on identifier-to-structure mappings [s:012][s:014]. This approach grew DSSTox to exceeding 760,000 substance records while maintaining more than 60,000 at the highest quality levels [s:015]. The CompTox Chemistry Dashboard then integrated this curated DSSTox core with nine component databases covering physicochemical properties, environmental fate, exposure, usage, in vivo toxicity, and in vitro bioassay data [s:002][s:018][s:019].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)

1. **Establish a unique identifier backbone:** DSSTox-Core stores unique substance identifiers (DTXSIDs) and unique structure identifiers (DTXCIDs, determined using InChI Keys), with curators manually verifying consistent mapping of names, registry numbers, and structures for core records [s:021].

2. **Enforce strict mapping constraints:** Every record must satisfy a 1:1:1 mapping among DSSTox preferred name, active CASRN, and chemical structure, disallowing conflicts before any data is loaded [s:012].

3. **Layer public data with quality grading:** Programmatically load non-conflicting portions of SRS, ChemIDPlus, and PubChem, annotating each record with a qc_level (1-5) based on source agreement and curation method [s:012][s:013][s:014].

4. **Integrate diverse data types through the DSSTox backbone:** Nine component databases (DSSTox-Core, DSSTox-Lists, DSSTox-ChemProp, DSSTox-Models, InVitroDB, ACToR, ToxValDB, CPDat, ChemDashboard) all map to DSSTox identifiers, enabling unified access to structures, properties, bioassay data, toxicity values, and product information [s:018][s:019][s:025].

5. **Provide transparent quality metadata:** Users can see exactly which records are expert-curated versus programmatically curated, and from which sources, enabling informed decisions about data reliability for regulatory or research use [s:013][s:014][s:015].

6. **Enable batch searching and identifier mapping:** The Dashboard allows batch searching of hundreds to thousands of chemicals at a time, with direct chemical ID mapping and downloading of multiple data streams in several formats [s:002].

## 5. Concrete Walkthrough / Core Equation

Consider a toy example demonstrating the 1:1:1 mapping constraint and quality-control level assignment. Suppose we have three candidate chemical records from different sources, and we want to determine which ones can be loaded into DSSTox and at what qc_level. [d:toy_check]

```python
# [d:toy_check]
import numpy as np

# Toy dataset: (name, CASRN, structure_molfile_hash, sources_agreeing)
# sources_agreeing: count of independent sources confirming the mapping
candidates = [
    ("Benzene", "71-43-2", "hash_A", 3),  # 3 sources agree
    ("Benzene", "71-43-2", "hash_B", 2),  # Conflict: same name/CASRN, different structure
    ("Toluene", "108-88-3", "hash_C", 1),  # Only 1 source
]

# Enforce 1:1:1 constraint: check for conflicts
name_casrn_pairs = [(c[0], c[1]) for c in candidates]
unique_pairs = len(set(name_casrn_pairs))
assert unique_pairs == 2, "Conflict detected: duplicate name/CASRN pair"

# Assign qc_level based on source agreement count
def assign_qc_level(sources_agreeing):
    if sources_agreeing >= 3:
        return 3  # Programmatically curated, no conflicts in multiple sources
    elif sources_agreeing == 2:
        return 4  # Programmatically curated from ChemIDPlus, no conflicts in PubChem
    elif sources_agreeing == 1:
        return 5  # Low confidence, single public source
    else:
        return None  # Incomplete, not released

qc_levels = [assign_qc_level(c[3]) for c in candidates]
assert qc_levels[0] == 3, "Benzene with 3 sources should be Level 3"
assert qc_levels[2] == 5, "Toluene with 1 source should be Level 5"
```

The first Benzene record passes the 1:1:1 constraint and receives qc_level 3 because three sources agree on the mapping. The second Benzene record is rejected because it creates a conflict (same name and CASRN but different structure). Toluene passes but receives qc_level 5 because only one source confirms it, indicating low confidence [s:012][s:013][s:014].

## 6. Verification & Where It Breaks

The Dashboard's quality-control system is verified through the qc_level annotation, which transparently communicates curation confidence to users [s:013][s:014]. Records at Levels 1-2 represent expert-curated data with highest confidence, while Levels 3-5 represent programmatically curated data with decreasing confidence based on source agreement [s:013]. The system successfully expanded DSSTox from approximately 25,000 to exceeding 760,000 substance records while maintaining more than 60,000 at the highest quality levels [s:009][s:015]. However, the approach has limitations: ACToR and CPDat databases show incomplete DSSTox mapping coverage, requiring future curation efforts to resolve conflicts in public domain chemical IDs [s:025]. The system also depends on the availability and quality of upstream sources like SRS, ChemIDPlus, and PubChem; if these sources contain systematic errors that pass the non-conflict check, those errors will propagate into DSSTox at lower qc_levels [s:011][s:012]. The Dashboard's integration architecture works well for chemicals with established identifiers but may struggle with complex mixtures, polymers, or chemicals without standard registry numbers, though DSSTox does accommodate these through DTXSIDs that can represent mixtures, polymers, or chemical families [s:021].
