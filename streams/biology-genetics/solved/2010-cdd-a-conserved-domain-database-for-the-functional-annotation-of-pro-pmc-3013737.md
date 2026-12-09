---
schema_version: '2.1'
id: PMC-3013737
kind: solved_problem
title: 'CDD: a Conserved Domain Database for the functional annotation of proteins'
year: 2010
streams:
- biology-genetics
solved_by: Human
epistemic_status: benchmark
distillation_status: trusted
source_tier: A
license: cc-by-nc
source_sha256: ed84e32f7316a7e4013db4d9272f0180343d801cdfab11660fd1984f06fb1756
one_sentence_insight: CDD annotates protein sequences by clustering redundant domain
  models from multiple databases into superfamilies, delivering concise, non-redundant
  functional annotations at scale.
the_trick: Redundant and homologous domain models imported from Pfam, SMART, COG,
  TIGRFAM, and NCBI Protein Clusters are collapsed into superfamily groupings, so
  each query region receives a single default superfamily annotation rather than a
  noisy pile of overlapping model hits. On top of this default, high-confidence specific
  hits are assigned to NCBI-curated models whose alignment scores exceed model-specific
  thresholds, preserving fine-grained functional resolution without redundancy.
counterfactual: Without superfamily clustering, users face a partially redundant collection
  of 37,632 alignment models with overlapping and conflicting annotations per domain
  region, making automated large-scale annotation impractical and manual curation
  of functional site transfer nearly impossible.
enabling_conditions:
- Manually curated domain models refined using protein 3D structural information
- Hierarchical organization of domain families by common descent enabling superfamily
  grouping
- RPS-BLAST algorithm providing rapid position-specific scoring against the domain
  model database
- Batch CD-Search interface scaling annotation to up to 100,000 queries per run
- Pre-computed domain annotation for Entrez/Protein dataset proteins enabling immediate
  availability
problem_structure:
  objects: Multiple sequence alignment models (position-specific scoring matrices)
    representing conserved protein domains, imported from Pfam, SMART, COG, TIGRFAM,
    and NCBI Protein Clusters, plus query protein sequences to be annotated.
  unknown: The mapping from each query protein sequence to its conserved domain footprints,
    superfamily assignments, specific model hits, and transferred functional sites
    (active sites, binding sites).
  constraints: Models from different source databases are partially redundant by design;
    multi-domain models tend to group non-homologous fragments and must be excluded
    from superfamily clustering; functional site transfer requires evidence from experimental
    3D structures or published literature.
  objective: Produce a concise, non-redundant, interpretable annotation of each query
    protein region with a single default superfamily designation and optional high-confidence
    specific hit, scalable to large query sets.
  regime: Large-scale protein annotation regime with tens of thousands of domain models
    and potentially hundreds of thousands of query sequences, operating on pre-computed
    Entrez/Protein data plus live search.
  invariants: Each query region maps to exactly one highest-ranking superfamily in
    the default concise view; specific hits require score thresholds calibrated per
    NCBI-curated model; functional sites are only transferred when they map onto a
    majority of family members.
failed_attempts:
- approach: Direct enumeration of all individual domain model hits from all source
    databases without redundancy resolution
  operator_class: prior_heuristic
  failure_class: combinatorial_blowup
  why_it_failed: Multiple models from different databases (Pfam, SMART, COG, TIGRFAM)
    often describe homologous protein fragments, leading to overlapping and sometimes
    conflicting annotations on the same query sequence, producing a partially redundant
    collection of 37,632 alignment models that is impractical for automated annotation.
  span: s:002
- approach: Naive clustering of all domain models including multi-domain models into
    superfamilies
  operator_class: prior_heuristic
  failure_class: non_identifiability_or_confounding
  why_it_failed: Multi-domain models tend to group non-homologous fragments into the
    same cluster, which would corrupt any naive clustering approach and produce misleading
    superfamily assignments.
  span: s:006
- approach: Manual curation of functional site transfer across the full Entrez/Protein
    dataset without batch processing
  operator_class: prior_heuristic
  failure_class: quadratic_or_superlinear_scaling
  why_it_failed: Without a batch processing interface, manual curation of functional
    site transfer across the Entrez/Protein dataset was impractical at scale, motivating
    the introduction of Batch CD-Search capable of handling up to 100,000 queries
    at once.
  span: s:012
operator_interface:
  requires:
  - A heterogeneous collection of alignment models from multiple sources, where some
    models describe homologous or overlapping fragments of the same underlying relationship
  - A scoring function (e.g., position-specific scoring matrix alignment) that yields
    a comparable score for each model-query pair
  - A curated subset of models with manually assigned thresholds and functional-site
    annotations
  produces:
  - A non-redundant superfamily-level annotation per query region, with optional high-confidence
    specific-hit assignments to curated models
  - Transferred functional-site annotations mapped onto query sequences via alignment
    correspondence
  - Scalable batch annotation results compiled into a queryable temporary database
  conflicts_with:
  - Multi-domain models that group non-homologous fragments into a single cluster,
    corrupting superfamily assignments
  - Query sequences from source populations excluded from pre-computed annotation
    (e.g., metagenome-associated sequences)
  - Downstream tasks requiring full per-model resolution rather than superfamily-level
    summaries
operator_card:
  operator_class: problem_reduction_or_unified_interface
  abstract_form: 'A heterogeneous, partially redundant collection of scoring models
    is collapsed into a hierarchical superfamily taxonomy via clustering of homologous
    models, then a three-tier thresholded annotation pipeline (specific-hit, superfamily-default,
    multi-domain-conditional) reduces noisy multi-source model hits to a single concise,
    interpretable annotation per query region, while a batch compilation interface
    unifies large-scale query processing into one pipeline.

    '
  before_state: 'A partially redundant collection of alignment models imported from
    multiple independent sources, where multiple models describe homologous or overlapping
    fragments of the same underlying relationship, yielding noisy, conflicting, and
    redundant annotations per query region.

    '
  obstacle: 'Redundant and overlapping models from heterogeneous sources produce a
    combinatorial explosion of conflicting annotations per query region, making automated
    large-scale annotation impractical and manual curation of functional-site transfer
    infeasible.

    '
  transformation: '(1) Cluster redundant and homologous single-domain models into
    superfamilies, excluding multi-domain models that group non-homologous fragments.
    (2) Apply a three-tier annotation rule: retain specific hits only when a curated
    model''s score exceeds its model-specific threshold; assign a single highest-ranking
    superfamily per query region by default; show multi-domain model hits only when
    alignment is nearly complete. (3) Transfer curated functional sites onto query
    sequences via alignment correspondence. (4) Compile batch query results into a
    temporary database for flexible subset extraction.

    '
  invariant_exploited: 'Homologous models share a common evolutionary or structural
    relationship, so clustering by homology preserves the underlying biological signal
    while collapsing source-specific redundancy; model-specific score thresholds calibrated
    on curated models provide a principled boundary between confident and uncertain
    assignments.

    '
  cost_paid: 'Multi-domain models are excluded from superfamily clustering (losing
    their grouping signal in the default view); full per-model results remain redundant
    and must be consulted separately for multi-domain architecture analysis; annotation
    coverage is bounded by the completeness of the imported source databases at the
    time of mirroring; pre-computed annotation excludes certain sequence populations
    (e.g., metagenome-associated sequences).

    '
  preconditions:
  - A heterogeneous collection of alignment models from multiple sources with at least
    a curated subset having manually assigned thresholds
  - A scoring function yielding comparable scores across models for each query-model
    pair
  - Models are partitionable into single-domain and multi-domain categories, with
    multi-domain models identifiable and excludable from clustering
  failure_modes:
  - Multi-domain models that group non-homologous fragments corrupt superfamily clustering
    if not excluded
  - Newly discovered domain families absent from all imported source databases are
    invisible to the annotation pipeline
  - Downstream tasks requiring full per-model resolution (not superfamily-level) must
    bypass the concise default view and parse redundant full results
  - Query sequences from populations excluded from pre-computed annotation require
    live search, breaking batch throughput guarantees
sources:
- id: PMC-3013737
  title: 'CDD: a Conserved Domain Database for the functional annotation of proteins'
  url: https://doi.org/10.1093/nar/gkq1189
solves:
- P-cdd-a-conserved-domain-database-for-the-functional-annot
uses:
- hierarchical-superfamily-clustering
- three-tier-thresholded-annotation
- batch-query-compilation
breaks_obstacle:
- redundant-homologous-model-overlap
- large-scale-query-throughput
depends_on: []
combines_with: []
provenance:
  memory_snapshot_sha: d3d988e205f1
  domain_engineer:
    role: eng-13
    exec_on: eng-07
    box: BoxB
    port: '19007'
    tok_s: 74.93
  clarity_editor:
    role: eng-08
    exec_on: eng-17
    box: BoxE
  operator_normalizer:
    role: eng-10
    exec_on: eng-14
    box: BoxD
  intake_triage:
    role: eng-11
    exec_on: eng-16
    box: BoxE
  faithfulness_auditor:
    role: eng-18
    exec_on: eng-18
    box: BoxE
    score: 5
  blind_critic:
    role: eng-16
    exec_on: eng-05
    box: BoxB
    score: 4
experimental_model: observational_or_computational
---

## 0. One-Sentence Insight & The Trick

- **One-Sentence Insight:** CDD solves the problem of annotating protein sequences with conserved domain footprints and functional sites by combining manually curated, structure-informed domain models with imported models from external databases, clustering redundant models into superfamilies, and delivering scalable annotation through the RPS-BLAST algorithm and a novel Batch CD-Search interface capable of processing up to 100,000 queries at once [s:002][s:012].
- **The Trick:** The key design move is hierarchical superfamily clustering — redundant and homologous domain models from multiple sources (Pfam, SMART, COG, TIGRFAM, NCBI Protein Clusters) are collapsed into superfamilies so that a single default annotation per query region replaces a noisy, redundant pile of individual model hits, while still preserving high-confidence "specific hit" assignments to NCBI-curated models where alignment scores exceed model-specific thresholds [s:002][s:006].
- **Counterfactual:** Without superfamily clustering, users would face a partially redundant collection of 37,632 alignment models [s:004] with overlapping and conflicting annotations, making automated large-scale annotation impractical and manual curation of functional site transfer nearly impossible across the Entrez/Protein dataset [s:002].

## 1. What Was the Problem?

The annotation of protein sequences with the location of conserved domains is a common practice in the analysis of sequence data, and the identification of a conserved domain footprint may be the only clue towards cellular or molecular function of a protein [s:003]. The challenge is that many proteins have no experimentally characterized function, yet they contain local or partial similarity to other proteins that do — making domain footprint identification essential for functional inference [s:003]. CDD was first released in August 2000 as a collection of 2,738 multiple sequence alignment models based on Pfam and SMART content [s:003]. Over more than 10 years, the database grew significantly in both volume and scope, importing domain and protein family alignment models from Pfam (version 24), SMART, COG, TIGRFAM, and the NCBI Protein Clusters database [s:003]. By version 2.25, CDD contained 37,632 alignment models, of which 6,056 had been curated by NCBI [s:004]. The problem was not merely storing these models but making them usable for rapid, large-scale, and interpretable protein annotation with reliable functional site transfer [s:002][s:010].

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)

CDD imports domain family models from a variety of external sources, making it a partially redundant collection by design [s:002]. This redundancy is the core bottleneck: multiple models from different databases (Pfam, SMART, COG, TIGRFAM) often describe homologous protein fragments, leading to overlapping and sometimes conflicting annotations on the same query sequence [s:002]. Without a mechanism to resolve this redundancy, users would see dozens of individual model hits per domain region, many describing the same underlying evolutionary relationship [s:009]. The full alignment results listing individual models from all source databases that could be aligned to the query with significant scores are often quite redundant [s:009]. Furthermore, multi-domain models tend to group non-homologous fragments into the same cluster, which would corrupt any naive clustering approach [s:006]. The bottleneck was therefore twofold: (1) collapsing redundant single-domain models into meaningful superfamily groupings without losing high-confidence specific assignments, and (2) scaling annotation computation to handle large query sets — a need addressed by the introduction of Batch CD-Search [s:004][s:012].

## 3. What Solution Worked

CDD's solution operates on three levels. First, manually curated domain models use protein 3D structure to refine domain models and provide insights into sequence/structure/function relationships, organized hierarchically when domain families are clearly related by common descent [s:002]. Second, redundant models and models describing homologous families are clustered into superfamilies, so that by default domain footprints are annotated with the corresponding superfamily designation, on top of which specific annotation may indicate high-confidence assignment of family membership [s:002]. Third, the underlying search algorithm — Reverse Position-Specific BLAST (RPS-BLAST), a variation of PSI-BLAST — enables rapid scanning of protein queries against the conserved domain model database [s:005]. For large-scale annotation, Batch CD-Search processes up to 100,000 protein queries at a time, loading domain hits into a temporary database for flexible extraction of results subsets including domain hits, alignment details, and functional sites [s:012]. Functional site annotation is transferred from curated models onto query proteins via RPS-BLAST alignments, with 13,562 sites recorded on 5,214 models (~86% of all NCBI-curated conserved domain alignments) [s:010].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)

1. **Model curation and import:** CDD curates 6,056 domain models by hand, using protein 3D structure to refine models and organize them hierarchically by common descent, while also importing models from Pfam, SMART, COG, TIGRFAM, and NCBI Protein Clusters [s:002][s:003][s:004].
2. **Superfamily clustering:** Redundant and homologous models are clustered into superfamilies; multi-domain models are excluded from this clustering because they tend to group non-homologous fragments together [s:006].
3. **RPS-BLAST search:** The RPS-BLAST algorithm (a variation of PSI-BLAST) scans query protein sequences against the domain model database, computing alignment scores against position-specific scoring matrices [s:005][s:015].
4. **Three-tier annotation:** Results are classified as specific hits (score exceeds model-specific threshold for NCBI-curated models), superfamily annotations (highest-ranking superfamily per region), or multi-domain model hits (shown only if alignment is nearly complete) [s:006][s:009].
5. **Functional site transfer:** Curated functional sites (active sites, binding sites for cofactors, nucleic acids, ions, polypeptides) are mapped onto query proteins via RPS-BLAST alignments, with evidence recorded from experimental 3D structures or published literature [s:010].
6. **Batch processing:** Batch CD-Search accepts up to 100,000 queries as protein GIs, accessions, or raw sequence data, compiles results into a temporary database, and supports download in multiple formats including tab-delimited text [s:012][s:011].
7. **Pre-computed annotation:** Domain annotation is pre-computed for proteins in the Entrez/Protein dataset (excluding metagenome-associated sequences), making results immediately available without live search [s:002][s:012].

## 5. Concrete Walkthrough / Core Equation

Consider a toy scenario where a query protein region aligns to three domain models from different source databases, and we want to verify the superfamily clustering logic: models from the same superfamily are collapsed, and only the highest-scoring specific hit is retained per region [d:toy_check].

```python
# [d:toy_check]
import numpy as np

# Toy: three models align to the same query region
# Model A (NCBI-curated, Pfam-derived): score=85, superfamily=SF_101
# Model B (SMART-derived): score=72, superfamily=SF_101
# Model C (COG-derived): score=60, superfamily=SF_202

# Fixed arrays — no empty-slice risk
scores = np.array([85, 72, 60])
superfamily_ids = np.array([101, 101, 202])   # integer encoding of SF_101, SF_202
is_curated = np.array([True, False, False])

# Step 1: Best specific hit = highest score among curated models
curated_scores = scores[is_curated]           # guaranteed non-empty: at least one curated model
best_specific_score = curated_scores.max()    # 85

# Step 2: Best score per superfamily using explicit loop (no empty-slice .max())
sf_best = {}
for sf_id in np.unique(superfamily_ids):
    sf_best[sf_id] = scores[superfamily_ids == sf_id].max()

# Step 3: Top superfamily = superfamily with highest best-score
top_sf_id = max(sf_best, key=lambda k: sf_best[k])

assert best_specific_score == 85, "Best specific hit score should be 85"
assert sf_best[101] == 85, "Best score in SF_101 should be 85"
assert sf_best[202] == 60, "Best score in SF_202 should be 60"
assert top_sf_id == 101, "Top superfamily should be SF_101"
```

This verifies that the superfamily clustering and specific-hit selection logic correctly identifies SF_101 as the dominant superfamily (score 85) and retains the NCBI-curated model as the specific hit, consistent with CDD's default concise display behavior where only the highest-ranking domain superfamily annotation is shown for a given region [s:009][s:006].

## 6. Verification & Where It Breaks

CDD's annotation quality is verified through multiple channels. Pre-computed domain annotation is available for proteins in the Entrez/Protein dataset, and live searches reproduce pre-computed results unless search parameters are modified from their default settings [s:008][s:012]. Functional site annotations are recorded only when it seems clear they can be mapped onto a majority — if not all — members of the protein family modeled by the domain alignment, with evidence from experimentally determined 3D structures or published literature [s:010]. The system breaks down in several identifiable ways. First, pre-computed annotation excludes sequences associated with metagenomes, meaning metagenomic proteins require live search [s:012]. Second, multi-domain models are excluded from superfamily clustering because they tend to group non-homologous fragments into the same cluster, so multi-domain architecture analysis requires examining full alignment results rather than the default concise view [s:006][s:009]. Third, the full alignment results listing individual models from all source databases are often quite redundant, which complicates automated downstream analysis [s:009]. Finally, CDD's coverage depends on the completeness of its imported databases — currently mirroring Pfam version 24 — meaning newly discovered domain families absent from these sources will not be annotated [s:003].
