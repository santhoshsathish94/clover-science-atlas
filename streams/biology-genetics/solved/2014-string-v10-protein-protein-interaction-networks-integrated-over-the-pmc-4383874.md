---
schema_version: '2.1'
id: PMC-4383874
kind: solved_problem
title: 'STRING v10: protein–protein interaction networks, integrated over the tree
  of life'
year: 2014
streams:
- biology-genetics
solved_by: Human
epistemic_status: benchmark
distillation_status: trusted
source_tier: A
license: cc-by
source_sha256: 64c1e1e9c494c529c90cc0579ef356742237551381fa81bc45ee6ebeba394535
one_sentence_insight: STRING v10 unifies direct and indirect protein–protein interaction
  evidence from experiments, text-mining, computation, and cross-species orthology
  into one confidence-scored network covering over 2000 organisms.
the_trick: A post-processing pipeline iteratively splits inconsistent orthologous
  group assignments so that proteins grouped at one clade level are guaranteed to
  appear in the corresponding higher-level groups, making the entire orthology hierarchy
  fully self-consistent. This enables reliable interaction transfer by traversing
  nested clade assignments up and down the tree of life without propagating spurious
  associations.
counterfactual: Without self-consistent orthology, interaction transfer would propagate
  spurious associations when proteins assigned to an orthologous group at one clade
  level are inconsistently grouped at higher levels, breaking the nested hierarchy
  that makes cross-species inference reliable.
enabling_conditions:
- eggNOG provides nested clade-level orthology assignments that can be post-processed
  for consistency
- Primary interaction databases supply curated experimental data for benchmarking
  and calibration
- NCBI GEO provides over 1 million expression matrices across 12000+ platforms for
  co-expression analysis
- Text-mining dictionaries map probe identifiers from diverse expression platforms
  to STRING genes
- All interaction sources are benchmarked against previous knowledge to produce calibrated
  confidence scores
problem_structure:
  objects: Protein–protein interaction networks represented as weighted graphs, where
    nodes are proteins across 2031 organisms and edges carry confidence scores integrating
    direct physical binding, functional association, co-expression, text-mined co-mention,
    and computationally predicted interactions. Orthologous groups form a nested hierarchy
    across phylogenetic clade levels in the tree of life.
  unknown: A comprehensive, confidence-scored map of all known and predicted protein–protein
    interactions across all sequenced organisms, including interactions not directly
    observed experimentally but inferable via orthology transfer, co-expression, or
    text-mining.
  constraints: Orthologous group assignments must form a strict nested hierarchy across
    all clade levels (proteins in a lower-level group must appear in the corresponding
    higher-level group). Co-expression analysis requires at least 50 experiments per
    organism and excludes samples with fewer than 100 map-able genes. Interaction
    confidence scores must be calibrated against existing benchmark knowledge.
  objective: Maximize coverage of true protein–protein interactions across organisms
    while maintaining calibrated confidence scores, ensuring that interaction evidence
    from one organism reliably transfers to orthologous proteins in others.
  regime: Large-scale biological network integration across 2031 organisms with heterogeneous
    data quality, where the number of potential interactions grows combinatorially
    with organism count and interaction type, and co-expression data availability
    varies by orders of magnitude across species.
  invariants: The nested orthology hierarchy must remain self-consistent at every
    clade level after post-processing. Confidence scores for each interaction source
    are calibrated against a fixed benchmark (KEGG pathway co-membership), preserving
    relative ranking of evidence quality across sources.
failed_attempts:
- approach: Independent per-clade orthology assignment from eggNOG without cross-level
    consistency enforcement
  operator_class: prior_heuristic
  failure_class: non_identifiability_or_confounding
  why_it_failed: Orthology assignments were computed independently for each clade,
    so proteins assigned to an orthologous group at one phylogenetic level were not
    always grouped together in all higher-level clades, breaking the hierarchical
    structure needed for reliable interaction propagation across species.
  span: s:011
- approach: Co-expression analysis from individual microarray platforms without comprehensive
    multi-platform integration
  operator_class: prior_heuristic
  failure_class: non_identifiability_or_confounding
  why_it_failed: Co-expression analysis suffered from bias of individual platforms
    and experiments, and the impact of non-informative matrices was not adequately
    reduced, leading to unreliable co-expression-based interaction predictions.
  span: s:012
operator_interface:
  requires:
  - A hierarchical (tree-structured) classification of elements into nested groups
    across multiple levels
  - Multiple heterogeneous evidence sources covering overlapping but non-identical
    subsets of the domain
  - A calibrated scoring or benchmarking framework to weight and compare evidence
    across sources
  - Sufficient per-element data density (minimum sample threshold) for statistical
    evidence channels
  produces:
  - A single confidence-scored integrated network/graph spanning all covered elements
  - Self-consistent nested group assignments where every lower-level group is a subset
    of its corresponding higher-level group
  - Cross-level transferable associations that propagate reliably up and down the
    hierarchy
  conflicts_with:
  - Incomplete phylogenetic or hierarchical data preventing full consistency enforcement
  - Elements with insufficient data density (below minimum experiment/sample threshold)
    for any statistical channel
  - Evidence sources whose calibrated confidence scores are mutually contradictory
    with no resolution rule
operator_card:
  operator_class: problem_reduction_or_unified_interface
  abstract_form: 'Heterogeneous evidence from multiple independent sources is integrated
    into a single confidence-scored graph by enforcing self-consistency of nested
    hierarchical group assignments and calibrating each evidence channel against a
    common benchmark, thereby reducing a fragmented multi-source knowledge unification
    problem to a unified scored network.

    '
  before_state: 'Multiple independent evidence sources each produce partial, non-overlapping,
    and inconsistently scored associations over a domain. Hierarchical group assignments
    at different levels of a nested classification are computed independently and
    may be mutually inconsistent (a member at a finer level is absent from its coarser-level
    group). No unified confidence framework exists to compare or combine evidence
    across sources.

    '
  obstacle: 'Independent computation of nested group assignments at each hierarchical
    level produces inconsistencies—elements grouped together at a fine level are not
    grouped at coarser levels—breaking the subset relation required for reliable cross-level
    information transfer. Additionally, heterogeneous evidence sources lack a common
    calibration, making principled integration impossible without a unified scoring
    mechanism.

    '
  transformation: '(1) Enforce hierarchical consistency by iteratively splitting group
    assignments so that every group at a finer level is a strict subset of its corresponding
    group at the next coarser level. (2) Integrate all evidence channels (direct observation,
    curated knowledge, text-derived statistical links, computational predictions,
    cross-level transfers) into a single edge set. (3) Benchmark and calibrate each
    channel against a common reference to produce unified confidence scores on every
    edge.

    '
  invariant_exploited: 'The nested subset invariant of a hierarchical classification:
    if element x is grouped with y at level k, then x and y must also be grouped together
    at every level above k. This invariant is what makes cross-level transfer logically
    sound—violations of the invariant are detected and corrected by set intersection
    with the coarser-level universe.

    '
  cost_paid: 'Consistency enforcement requires iterative splitting that may discard
    valid but isolated fine-level groupings (elements with no coarser-level counterpart
    are removed). Calibration against a common benchmark requires a reference dataset
    of known true associations. The comprehensive co-expression channel requires a
    minimum data density threshold (e.g., ≥50 experiments per element), excluding
    sparse regions from that evidence channel entirely.

    '
  preconditions:
  - A well-defined hierarchical (tree) structure with at least two levels of nested
    grouping
  - At least two independent evidence sources with partially overlapping coverage
  - A benchmarkable reference set of known true associations for calibration
  - Minimum data density per element for each statistical evidence channel
  failure_modes:
  - Incomplete hierarchical data prevents full consistency enforcement, leaving residual
    inconsistencies that propagate spurious cross-level associations
  - Elements below the minimum data density threshold for a statistical channel receive
    no evidence from that channel, reducing coverage
  - Mutually contradictory calibrated scores from different sources with no resolution
    rule produce ambiguous or unreliable integrated scores
  - Hierarchical structure is too shallow or too deep relative to the evidence distribution,
    causing either over-splitting (loss of valid groups) or under-splitting (retention
    of spurious groupings)
sources:
- id: PMC-4383874
  title: 'STRING v10: protein–protein interaction networks, integrated over the tree
    of life'
  url: https://doi.org/10.1093/nar/gku1003
solves:
- P-string-v10-protein-protein-interaction-networks-integrat
uses:
- hierarchical-orthology-consistency-enforcement
- multi-source-evidence-integration-and-calibration
- comprehensive-coexpression-pipeline
breaks_obstacle:
- inconsistent-nested-orthology-breaking-cross-level-transfer
- platform-bias-in-coexpression-matrices
- fragmentation-of-interaction-knowledge-across-sources
depends_on: []
combines_with: []
provenance:
  memory_snapshot_sha: c2bb0d707dc4
  domain_engineer:
    role: eng-13
    exec_on: eng-16
    box: BoxE
    port: '19016'
    tok_s: 74.0
  clarity_editor:
    role: eng-08
    exec_on: eng-16
    box: BoxE
  operator_normalizer:
    role: eng-10
    exec_on: eng-09
    box: BoxC
  intake_triage:
    role: eng-11
    exec_on: eng-07
    box: BoxB
  faithfulness_auditor:
    role: eng-18
    exec_on: eng-18
    box: BoxE
    score: 5
  blind_critic:
    role: eng-16
    exec_on: eng-17
    box: BoxE
    score: 4
experimental_model: observational_or_computational
---

## 0. One-Sentence Insight & The Trick

- **One-Sentence Insight:** STRING v10 solves the fragmentation of protein–protein interaction knowledge by integrating direct physical and indirect functional associations from experimental databases, text-mining, computational prediction, and cross-organism orthology transfer into a single confidence-scored network covering more than 2000 organisms [s:002].
- **The Trick:** The key innovation is a hierarchical, self-consistent orthology pipeline that enables systematic interaction transfer between organisms by traversing nested clade assignments in the tree of life, ensuring that orthologous group memberships are fully consistent across all phylogenetic levels [s:011].
- **Counterfactual:** Without self-consistent orthology, interaction transfer would propagate spurious associations when proteins assigned to an orthologous group at one clade level are inconsistently grouped at higher levels, breaking the nested hierarchy that makes cross-species inference reliable [s:011].

## 1. What Was the Problem?

Protein function cannot be understood in isolation—interactions with other proteins determine three-dimensional structure context, cooperative binding, allostery, transport, sequestering, and signaling [s:003]. However, known and predicted protein–protein interactions are scattered across multiple resources with notable differences in quality and completeness [s:002]. Primary interaction databases provide curated experimental data from biochemical, biophysical, and genetic techniques, while other resources focus on computational prediction, and integration resources like STRING, GeneMANIA, FunCoup, I2D, and ConsensusPathDB attempt to combine both known and predicted interactions [s:004]. The challenge is to provide a critical assessment and integration that achieves comprehensive coverage in terms of proteins, organisms, and prediction methods while maintaining interaction confidence scoring and long-term stability [s:004].

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)

The fundamental bottleneck was that interaction knowledge from one organism could not be reliably transferred to others without a consistent orthology framework [s:011]. Since version 6.0 of STRING, interaction transfer from orthologous proteins had been a significant source of data, but prior to version 10, the nested orthology assignments from eggNOG were not fully self-consistent for technical reasons—orthology assignments were computed independently for each clade [s:011]. This meant proteins assigned to an orthologous group for a given phylogenetic clade were not always grouped together in all higher-level clades, breaking the hierarchical structure needed for reliable interaction propagation [s:011]. Additionally, co-expression analysis suffered from bias of individual platforms and experiments, and the impact of non-informative matrices was not adequately reduced [s:012].

## 3. What Solution Worked

STRING v10 introduced a post-processing pipeline that makes the orthology setup fully self-consistent by iteratively splitting inconsistent assignments [s:011]. The database now covers 2031 organisms, almost doubling the previous release [s:006]. A completely redesigned co-expression pipeline uses all microarray gene expression experiments deposited in NCBI Gene Expression Omnibus, which as of March 2014 consisted of more than 12,000 different platforms, 45,000 experiments, and over 1 million matrices [s:012]. The pipeline excludes samples with less than 100 map-able genes and experiments with less than three samples, and identifies 22 organisms as providing sufficient data (at least 50 experiments each) [s:012]. All interaction sources are benchmarked and calibrated against previous knowledge [s:005].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)

1. **Interaction sources are integrated:** Known experimental interactions are imported from primary databases, pathway knowledge is parsed from manually curated databases, automated text-mining is applied to uncover statistical and semantic links from Medline abstracts and full-text articles, interactions are predicted de novo by algorithms using genomic information and co-expression analysis, and interactions observed in one organism are systematically transferred to others via pre-computed orthology relations [s:005].

2. **Orthology consistency is enforced:** A post-processing pipeline iteratively splits inconsistent orthologous group assignments to ensure that proteins grouped at one clade level are consistently grouped in all higher-level clades, enabling reliable interaction transfer by traversing up and down the hierarchy of clades in the tree of life [s:011].

3. **Co-expression is computed from comprehensive data:** The pipeline maps probe identifiers from each platform file to STRING genes using text-mining dictionaries, excludes low-quality samples and experiments, and leverages the large amount of diverse arrays to decrease platform bias and reduce the impact of non-informative matrices [s:012].

4. **All evidence is benchmarked:** Every source of interaction evidence is benchmarked and calibrated against previous knowledge to provide confidence scores [s:005].

5. **Users access data through multiple interfaces:** The website supports protein search with weighted ranking, external cross-links from partner resources like STITCH and eggNOG, and a My Data section for gene-list uploads and identifier mappings [s:007]. The network view allows inspection of interaction evidence, score-cutoff adjustment, network clustering, and statistical enrichment testing for human disease associations and tissue annotations [s:008].

6. **Programmatic access is provided:** A REST-based API, wholesale data download, and direct access from R via the STRINGdb Bioconductor package enable high-level network analysis functions built around the iGraph framework [s:014].

## 5. Concrete Walkthrough / Core Equation

Consider a toy example of hierarchical orthology consistency enforcement. Suppose we have three proteins A, B, and C, and two clade levels: a broad clade (mammals) and a narrow clade (primates). At the mammal level, proteins A and B are assigned to orthologous group M1, while at the primate level, proteins A, B, and C are assigned to orthologous group P1. If C is not a mammal, this creates an inconsistency: C is in P1 (primate) but not in M1 (mammal), violating the nested hierarchy. The consistency pipeline would split P1 to remove C, ensuring that only proteins present in both levels remain grouped together. This enforces the rule that proteins in a lower-level orthologous group must also appear in the corresponding higher-level group [d:toy_check].

```python
# [d:toy_check]
import numpy as np

# Toy orthology hierarchy: proteins at two clade levels
# Mammal-level groups (universe)
mammal_groups = {
    'M1': {'A', 'B'},
    'M2': {'D'}
}

# Primate-level groups (initially inconsistent)
primate_groups = {
    'P1': {'A', 'B', 'C'},  # C is not mammal - inconsistent!
    'P2': {'E', 'F'}        # E, F are not mammal - inconsistent!
}

# Mammal proteins (universe for consistency check)
mammal_proteins = set().union(*mammal_groups.values())

# Enforce consistency: primate groups must be subsets of mammal universe
# Split inconsistent groups by intersecting with mammal_proteins
primate_groups = {k: v & mammal_proteins for k, v in primate_groups.items()}

# Remove empty groups after intersection
primate_groups = {k: v for k, v in primate_groups.items() if v}

# Verify consistency: all primate groups must be subsets of mammal_proteins
for group in primate_groups.values():
    assert group.issubset(mammal_proteins), f"Inconsistent group: {group}"

# After enforcement, P1 = {A, B} which is consistent
assert primate_groups['P1'] == {'A', 'B'}
# P2 should be removed since {E, F} ∩ mammal_proteins = ∅
assert 'P2' not in primate_groups
```

## 6. Verification & Where It Breaks

STRING v10's co-expression pipeline was benchmarked using KEGG pathway maps, where predicted interactions are considered true positives when both interacting proteins are annotated to the same KEGG map [s:013]. The improved pipeline showed better ROC curve performance relative to the previous version of STRING in four model organisms [s:013]. The database covers 2031 organisms as of version 10.0, with all primary data sources re-imported and processed, all prediction algorithms re-run, and the entire text-mining pipeline re-executed with new dictionaries and extended text collections [s:006].

The system breaks down when: (1) orthology assignments cannot be made self-consistent due to incomplete phylogenetic data, (2) co-expression analysis lacks sufficient data (fewer than 50 experiments per organism), (3) text-mining dictionaries fail to map probe identifiers from expression platforms, or (4) interaction evidence from one source contradicts calibrated confidence scores from another source [s:011][s:012][s:005]. The R/Bioconductor interface proves particularly valuable for users arriving with very large gene sets, for which the web-based interface had previously been a major bottleneck [s:016].
