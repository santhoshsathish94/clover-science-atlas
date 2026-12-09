---
schema_version: '2.1'
id: PMC-3965032
kind: solved_problem
title: 'ClinVar: public archive of relationships among sequence variation and human
  phenotype'
year: 2013
streams:
- biology-genetics
solved_by: Human
epistemic_status: replicated
distillation_status: trusted
source_tier: A
license: public-domain
source_sha256: 98cb32663f68b303d6866ae2c27a5c1fb5573ab08d97291384dc92c42c20e8d1
one_sentence_insight: ClinVar solves fragmented clinical variant interpretation by
  creating a single versioned archive that links medically important sequence variations
  to human phenotypes through structured, conflict-flagged records.
the_trick: The database tightly couples variant location data from dbSNP and dbVar
  with phenotypic descriptions from MedGen, then aggregates multiple submitter interpretations
  into unified RCV accessions that flag conflicts and apply expert-panel precedence.
  Each submission receives a unique SCV accession keyed to the submitter-variation-phenotype
  triple, enabling deterministic aggregation and version tracking.
counterfactual: Without ClinVar's aggregation and conflict-flagging architecture,
  each laboratory would maintain isolated variant-phenotype assertions with no mechanism
  to detect disagreements or apply expert curation precedence, leaving clinicians
  to manually reconcile contradictory interpretations across disconnected sources.
enabling_conditions:
- Existing variant location databases (dbSNP, dbVar) providing accessioned genomic
  coordinates
- Standardized phenotype vocabularies (MIM, MeSH, Human Phenotype Ontology) enabling
  concept-level matching
- HGVS nomenclature system for unambiguous variant expression relative to reference
  sequences
- RefSeqGene/LRG collaboration identifying preferred reference standard transcripts
- Structured XML submission format enabling automated validation and aggregation
problem_structure:
  objects: Medically important sequence variations (nucleotide changes relative to
    reference assemblies), human phenotypic concepts, submitter assertions of clinical
    significance, and expert-panel review statuses.
  unknown: The aggregated clinical significance classification for each variation-phenotype
    pair, reconciled across multiple submitters with conflict detection and expert
    precedence.
  constraints: Variations must be expressed relative to a reference sequence using
    HGVS nomenclature; phenotypes must map to controlled vocabularies; each submission
    is uniquely keyed to submitter-variation-phenotype triple; expert-reviewed submissions
    take strict precedence over individual submitter assessments.
  objective: Produce a single, versioned, publicly accessible record per variation-phenotype
    pair that faithfully represents all submitted interpretations, flags conflicts,
    and surfaces expert-curated consensus.
  regime: Multi-submitter aggregation regime with heterogeneous interpretation quality,
    where the number of submitters per variant grows with clinical adoption and conflicts
    are common rather than exceptional.
  invariants: All past record versions are preserved; SCV accessions are immutable
    per submitter-variation-phenotype triple; RCV aggregation is deterministic given
    the set of SCV inputs; expert-panel precedence is absolute over individual submissions.
failed_attempts:
- approach: Relying on dbSNP and dbVar location databases alone for variant interpretation
  operator_class: prior_heuristic
  failure_class: missing_observable
  why_it_failed: dbSNP and dbVar maintained information about the location of variation
    on human assemblies but did not capture the relationship of that variation to
    human health or the evidence supporting each interpretation, making it impossible
    to determine clinical significance from location data alone.
  span: s:003
- approach: Independent laboratory-level variant interpretation without shared aggregation
  operator_class: prior_heuristic
  failure_class: non_identifiability_or_confounding
  why_it_failed: Individual laboratories and research groups collected clinical interpretations
    independently with no shared platform to aggregate, compare, or reconcile their
    assessments, and when multiple submitters provided conflicting interpretations
    there was no mechanism to flag conflicts or establish precedence for expert-curated
    interpretations.
  span: s:013
- approach: Free-text phenotypic descriptions submitted without structured concept
    mapping
  operator_class: prior_heuristic
  failure_class: expressiveness_bottleneck
  why_it_failed: Data flow from some submitters was not amenable to establishing reference
    sequences immediately, requiring free text descriptions connected to public records,
    and the majority of submissions provided only a single broad diagnostic term rather
    than detailed phenotypic descriptions, limiting the granularity of phenotype-variant
    relationships.
  span: s:016
operator_interface:
  requires:
  - Multiple independent agents each producing a categorical assessment on the same
    (item, attribute) pair
  - A canonical identifier scheme that uniquely keys each item-attribute pair across
    agents
  - A review-status hierarchy distinguishing expert-curated assessments from individual
    submissions
  produces:
  - A single aggregated record per item-attribute pair with a consensus assessment
    and an explicit conflict flag
  - Versioned history of all past assessments enabling audit and rollback
  - Precedence-resolved final interpretation when at least one expert-curated assessment
    exists
  conflicts_with:
  - When assessments cannot be mapped to a shared controlled vocabulary (free-text-only
    submissions)
  - When the underlying item identifier cannot be resolved to a canonical reference
    (no accession exists)
operator_card:
  operator_class: problem_reduction_or_unified_interface
  abstract_form: 'Reduce N independent, potentially conflicting categorical assessments
    of the same (item, attribute) pair into a single versioned aggregate record by
    keying on the unique (item, attribute) tuple, detecting disagreement via set-cardinality
    of distinct assessments, and applying a strict review-status precedence lattice
    to resolve conflicts.

    '
  before_state: 'N agents each hold an isolated categorical assessment of the same
    (item, attribute) pair. No shared key exists to identify which assessments refer
    to the same pair. No mechanism detects disagreement. No precedence rule exists
    to resolve conflicting assessments.

    '
  obstacle: 'Fragmented, unkeyed assessments from multiple agents cannot be compared,
    aggregated, or reconciled because there is no canonical (item, attribute) join
    key, no conflict-detection predicate, and no precedence hierarchy to break ties.

    '
  transformation: '(1) Assign each assessment a composite key (canonical_item_id,
    canonical_attribute_id, agent_id) → SCV record. (2) Group all SCV records sharing
    (canonical_item_id, canonical_attribute_id) into one aggregate → RCV record. (3)
    Compute conflict flag = 1[|distinct assessments| > 1]. (4) Apply precedence lattice:
    expert-curated > individual; if expert exists, select expert assessment; else
    report conflict. (5) Version each aggregate on content change.

    '
  invariant_exploited: 'The (item, attribute) pair is a stable join key invariant
    across agents — the same biological entity maps to the same canonical identifier
    regardless of which agent assesses it, enabling deterministic grouping and comparison.

    '
  cost_paid: 'Requires a canonical identifier infrastructure (accessioning service)
    to exist upstream; requires manual curation effort to resolve free-text assessments
    into controlled-vocabulary terms; requires ongoing maintenance of versioned records
    and precedence rules as the agent population grows.

    '
  preconditions:
  - A canonical identifier service exists that can assign unique, stable keys to items
    and attributes
  - Agents can be classified into a review-status hierarchy (e.g., expert vs. individual)
  - Assessments are categorical (discrete labels) rather than continuous-valued, so
    that set-cardinality conflict detection is well-defined
  failure_modes:
  - When assessments use incompatible vocabularies that cannot be mapped to a shared
    controlled vocabulary, the conflict-detection predicate degenerates (false negatives
    from vocabulary mismatch)
  - When the canonical item identifier cannot be resolved (novel item with no accession),
    the grouping step fails and the assessment remains orphaned
  - When all agents are at the same review-status level and disagree, the precedence
    lattice provides no resolution and the output is a conflict flag with no consensus
    — the aggregate is informative but not actionable
sources:
- id: PMC-3965032
  title: 'ClinVar: public archive of relationships among sequence variation and human
    phenotype'
  url: https://doi.org/10.1093/nar/gkt1113
solves:
- P-clinvar-public-archive-of-relationships-among-sequence-v
uses: []
breaks_obstacle:
- fragmented-interpretation-without-aggregation
depends_on: []
combines_with: []
provenance:
  memory_snapshot_sha: ad2631adaddb
  domain_engineer:
    role: eng-13
    exec_on: eng-13
    box: BoxD
    port: '19013'
    tok_s: 66.84
  clarity_editor:
    role: eng-08
    exec_on: eng-08
    box: BoxC
  operator_normalizer:
    role: eng-10
    exec_on: eng-12
    box: BoxD
  intake_triage:
    role: eng-11
    exec_on: eng-09
    box: BoxC
  faithfulness_auditor:
    role: eng-18
    exec_on: eng-03
    box: BoxA
    score: 5
  blind_critic:
    role: eng-16
    exec_on: eng-16
    box: BoxE
    score: 4
experimental_model: observational_or_computational
---

## 0. One-Sentence Insight & The Trick

- **One-Sentence Insight:** ClinVar solves the problem of fragmented clinical variant interpretation by creating a single, publicly accessible archive that links medically important sequence variations to human phenotypes through structured, versioned records with unique accessions `[s:002]`.
- **The Trick:** The database tightly couples variant location data from dbSNP and dbVar with phenotypic descriptions from MedGen, then aggregates multiple submitter interpretations into unified RCV accessions that flag conflicts and apply expert-panel precedence `[s:002]` `[s:021]`.
- **Counterfactual:** Without ClinVar's aggregation and conflict-flagging architecture, each laboratory would maintain isolated variant-phenotype assertions with no mechanism to detect disagreements or apply expert curation precedence, leaving clinicians to manually reconcile contradictory interpretations across disconnected sources `[s:013]` `[s:021]`.

## 1. What Was the Problem?

Interactive and programmatic access to the interpretation of medically important human variation was critical to realizing the promise of genomic medicine, but no comprehensive archive existed to meet that need `[s:003]`. Prior to ClinVar, variant data were scattered across submissions with minimal phenotypic descriptions to dbSNP and dbVar, which maintained location information but not clinical interpretation `[s:003]`. The bottleneck was that individual laboratories and research groups collected clinical interpretations independently, with no shared platform to aggregate, compare, or reconcile their assessments of whether a given sequence variant causes disease `[s:003]`. ClinVar was developed to provide a freely available archive of reports of relationships among medically important variants and phenotypes, accepting direct submissions with rich, structured details of phenotype, interpretation of functional and clinical significance, methodology used to capture variant calls, and supporting evidence `[s:002]` `[s:003]`.

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)

The real bottleneck was not variant discovery but variant interpretation and aggregation. Existing databases like dbSNP and dbVar maintained information about the location of variation on human assemblies but did not capture the relationship of that variation to human health or the evidence supporting each interpretation `[s:002]` `[s:003]`. Submissions to these databases had minimal phenotypic descriptions, making it impossible to determine clinical significance from location data alone `[s:003]`. Furthermore, when multiple submitters provided conflicting interpretations of the same variant's clinical significance, there was no mechanism to flag these conflicts or establish precedence for expert-curated interpretations over individual submitter assessments `[s:013]` `[s:021]`. The data flow from some submitters was not amenable to establishing reference sequences immediately, requiring free text descriptions connected to public records `[s:007]`. Without structured aggregation, versioning, and conflict detection, genomic medicine could not scale to clinical practice.

## 3. What Solution Worked

ClinVar's solution was to create a tightly coupled, versioned archive that aggregates submissions by variation-phenotype combination, assigns unique accessions (SCV for individual submissions, RCV for aggregated records), and flags conflicts when submitters disagree on clinical significance `[s:002]` `[s:013]`. The database accepts submissions categorized by type of data capture (clinical testing, literature evaluation, research) and level of review status (single submission, expert panel, practice guideline) `[s:003]`. Expert curation groups can download ClinVar SCV records to review or submit variations as novel records, and reviewed submissions take precedence over individual submitter interpretations `[s:021]`. ClinVar represents variations relative to reference sequences, reports HGVS expressions based on current reference assemblies, and adds value from other NCBI databases including allele frequencies from the 1000 Genomes project or GO-ESP, molecular consequences, and location data standardized by Sequence Ontology identifiers `[s:009]` `[s:010]`. The database maintains all past versions of records and provides both interactive web access and programmatic access via E-Utilities `[s:015]` `[s:031]`.

## 4. How & Why It Worked (Step-by-Step, Zero Noise)

1. ClinVar accepts submissions for variations identified through clinical testing, research, and literature curation, representing submitters as both organizations and individuals `[s:005]`.
2. Each submission is assigned an SCV accession (format SCV000000000.0) based on the unique combination of submitter, variation, and phenotype `[s:002]` `[s:004]`.
3. Variations are compared with variant locations accessioned by dbSNP or dbVar; if known, ClinVar adds the rs# or variant call identifier to the RCV record, otherwise the variant is submitted to dbSNP or dbVar for accessioning `[s:008]`.
4. Phenotypes are represented as single concepts or sets of concepts, with submitters encouraged to submit phenotypic information via identifiers like MIM number, MeSH term, or Human Phenotype Ontology identifier `[s:011]`.
5. When multiple submitters provide interpretations for the same variation-phenotype combination, ClinVar aggregates them into an RCV accession and marks the record as having conflicts if submitters disagree on clinical significance `[s:013]` `[s:022]`.
6. Expert curation groups and practice guidelines provide reviewed submissions that take precedence over individual submitter interpretations `[s:021]`.
7. Data flow into ClinVar includes semi-automated streams from OMIM, GeneReviews, and dbSNP, plus direct submissions converted to standard XML format `[s:016]` `[s:017]` `[s:018]` `[s:019]`.
8. The submission process involves validation steps, comparison to other submissions for the same variation, and consultation with submitters if conflicting data are detected `[s:020]`.
9. ClinVar reports HGVS expressions based on current reference assemblies, with preferred names selected based on the first reference standard transcript identified by RefSeqGene/LRG collaboration `[s:009]`.
10. NCBI adds value including alternate HGVS expressions, allele frequencies, molecular consequences, and location data standardized by Sequence Ontology identifiers `[s:010]`.
11. All past versions of records are maintained, and new versions are assigned when submitter content changes but not when NCBI-added data changes `[s:022]` `[s:031]`.
12. Data are released weekly to the website for interactive browsing or programmatic access via E-Utilities, with comprehensive monthly extractions for FTP access coordinated with dbSNP `[s:015]`.

## 5. Concrete Walkthrough / Core Equation

Consider a toy example where we model ClinVar's aggregation logic: multiple submitters provide interpretations for the same variant-phenotype combination, and we need to detect conflicts and apply precedence rules `[d:toy_check]`. Let's represent three submitters providing clinical significance interpretations for a BRCA1 variant associated with breast cancer `[d:toy_check]`. Submitter A (clinical testing lab) says "Pathogenic", Submitter B (research group) says "Pathogenic", and Submitter C (another lab) says "Uncertain Significance" `[d:toy_check]`. The aggregation logic must: (1) detect that Submitter C conflicts with A and B, (2) mark the RCV record as having conflicts, and (3) if an expert panel later provides a reviewed submission saying "Pathogenic", that interpretation takes precedence `[d:toy_check]`. We can model this with a simple Python structure where each submission has a submitter type (individual vs. expert panel) and an interpretation, and the aggregation function returns both the consensus interpretation and a conflict flag `[d:toy_check]`.

```python
# [d:toy_check]
import numpy as np

# Model three submitters: (submitter_type, interpretation)
# submitter_type: 0 = individual, 1 = expert_panel
submissions = [
    (0, "Pathogenic"),      # Submitter A
    (0, "Pathogenic"),      # Submitter B  
    (0, "Uncertain Significance")  # Submitter C
]

# Extract interpretations and detect conflicts
interpretations = [interp for _, interp in submissions]
unique_interps = set(interpretations)
has_conflict = len(unique_interps) > 1

# Apply precedence: expert_panel > individual
# For this example, no expert submissions yet
expert_interps = [interp for stype, interp in submissions if stype == 1]
if expert_interps:
    final_interpretation = expert_interps[0]
else:
    # No expert panel, report conflict if exists
    final_interpretation = "Conflicting" if has_conflict else interpretations[0]

# Verify aggregation logic
assert has_conflict == True, "Should detect conflict"
assert final_interpretation == "Conflicting", "Should report conflict when no expert panel"
assert len(unique_interps) == 2, "Should have 2 unique interpretations"

# Now add expert panel submission
submissions_with_expert = submissions + [(1, "Pathogenic")]
expert_interps = [interp for stype, interp in submissions_with_expert if stype == 1]
final_interpretation = expert_interps[0] if expert_interps else "Conflicting"

assert final_interpretation == "Pathogenic", "Expert panel should take precedence"
assert len(expert_interps) == 1, "Should have exactly one expert interpretation"
```

## 6. Verification & Where It Breaks

ClinVar's verification relies on several validation steps: HGVS expressions are tested and submitters are informed if the reference sequence has been suppressed or the expression is not valid, and any term used to report clinical significance or phenotype that differs from standard is verified with the submitter `[s:023]`. The submission process involves loading data to a test database to compare content to other submissions for the same variation, and if there are conflicting data, these are reported to the submitter for review `[s:020]`. ClinVar maintains all past versions of records and provides web access to that history, similar to revision history in other NCBI's sequence databases `[s:031]`. However, the system breaks down when submitters provide free text descriptions that cannot be mapped to standardized concepts, or when the reference sequence is rarely provided in OMIM record titles or text, requiring manual curation to determine if there is a unique nucleotide solution for missense or nonsense records `[s:016]` `[s:011]`. The majority of submissions provide only a single, often broad, diagnostic term rather than detailed phenotypic descriptions, limiting the granularity of phenotype-variant relationships that can be captured `[s:012]`. Additionally, ClinVar does not include unreviewed data from GWAS studies, although variants determined to be of interest through GWAS and curated to provide an interpretation of clinical significance are in scope `[s:005]`.
