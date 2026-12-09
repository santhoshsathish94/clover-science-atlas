---
schema_version: '2.1'
id: PMC-4383874
kind: solved_problem
title: 'STRING v10: protein–protein interaction networks, integrated over the tree of life'
year: 2014
streams:
- biology-genetics
solved_by: Human
epistemic_status: replicated
distillation_status: trusted
source_tier: A
license: cc-by
source_sha256: 64c1e1e9c494c529c90cc0579ef356742237551381fa81bc45ee6ebeba394535
one_sentence_insight: STRING v10 unifies scattered direct and indirect protein–protein interaction evidence
  from five heterogeneous sources into a single confidence-scored network spanning over 2000 organisms.
the_trick: A post-processing pipeline iteratively splits orthology groups so that any two proteins grouped
  together at one phylogenetic clade level are guaranteed to remain grouped at every higher-level clade,
  making the hierarchical orthology assignment fully self-consistent. This consistency enables reliable
  interolog transfer of interaction evidence by traversing up and down the tree of life, which is the
  backbone for scaling coverage to 2031 organisms.
counterfactual: Without self-consistent orthology, interolog transfers would propagate spurious interactions
  across clades because proteins grouped at one phylogenetic level might not be grouped together in all
  higher-level clades, corrupting the transferred network with false edges.
enabling_conditions:
- Five heterogeneous evidence sources (experimental databases, curated pathways, text-mining, computational
  predictions, orthology-based transfer) are benchmarked and calibrated against a common scoring framework.
- Orthology assignments from eggNOG can be post-processed into a self-consistent hierarchy via iterative
  group splitting.
- NCBI GEO provides over 12,000 microarray platforms, 45,000 experiments, and over 1 million expression
  matrices for the redesigned co-expression pipeline.
- The co-expression pipeline enforces minimum thresholds (100 map-able genes per sample, 3 samples per
  experiment, 50 experiments per organism) to ensure statistical reliability.
problem_structure:
  objects: Protein-coding gene loci across 2031 organisms, each associated with a set of direct (physical)
    and indirect (functional) interaction evidence drawn from heterogeneous sources, plus a hierarchical
    orthology tree mapping proteins into nested orthologous groups across phylogenetic clades.
  unknown: A confidence-scored interaction network for each organism that integrates all available evidence
    types into calibrated edge weights, with reliable cross-organism transfer of interaction knowledge
    via self-consistent orthology.
  constraints: 'Evidence sources differ in quality, completeness, and type (experimental, text-mined,
    predicted). Orthology assignments must satisfy hierarchical self-consistency: if proteins are grouped
    at a lower clade, they must remain grouped at all higher clades. Co-expression data requires minimum
    sample and experiment counts per organism.'
  objective: Maximize comprehensiveness and accuracy of the integrated interaction network by optimally
    combining and calibrating all evidence channels while ensuring cross-species transfer fidelity through
    consistent orthology.
  regime: Large-scale biological network integration across 2000+ organisms with millions of expression
    matrices, where the number of potential inter-species interaction transfers grows combinatorially
    with organism count and orthologous group size.
  invariants: Hierarchical subset consistency of orthology groups across clades (lower-clade groups must
    be subsets of higher-clade groups). Each interaction edge carries a calibrated confidence score derived
    from benchmarked evidence channels. Protein identity is resolved at the gene-locus level, not at splice-isoform
    or post-translational-modification granularity.
failed_attempts:
- approach: Independent per-clade orthology assignment in eggNOG without cross-clade consistency enforcement
  operator_class: prior_heuristic
  failure_class: non_identifiability_or_confounding
  why_it_failed: Orthology assignments computed independently for each clade meant that proteins grouped
    together at one phylogenetic level were not always grouped together in all higher-level clades, making
    hierarchical interaction transfer unreliable and prone to propagating spurious inter-species edges.
  span: s:011
- approach: Standalone primary interaction databases without integration
  operator_class: prior_heuristic
  failure_class: expressiveness_bottleneck
  why_it_failed: Known and predicted interactions were scattered over multiple resources with notable
    differences in quality and completeness, and no single resource captured both direct physical and
    indirect functional associations comprehensively enough to serve as a unified network.
  span: s:002
- approach: Partitioning interactions into distinct pathways or complexes
  operator_class: prior_heuristic
  failure_class: discontinuity_or_nondifferentiability
  why_it_failed: Partitioning interactions into discrete pathways or complexes is arbitrary and fails
    to capture the prevalence of crosstalk and dynamic variation between modules, creating artificial
    boundaries that do not reflect biological reality.
  span: s:003
operator_interface:
  requires:
  - A hierarchical taxonomy or phylogenetic tree with clade-level group assignments for entities
  - Multiple heterogeneous evidence channels (experimental, curated, text-mined, predicted) with per-channel
    quality metadata
  - Entity-level identifiers mappable across evidence sources and organisms
  produces:
  - A single confidence-scored integrated network over all organisms in the taxonomy
  - Self-consistent hierarchical group assignments enabling reliable cross-clade transfer
  - Calibrated per-edge scores benchmarked against held-out knowledge
  conflicts_with:
  - Taxonomies with complex reticulate (non-tree) evolutionary histories where strict hierarchical self-consistency
    cannot be enforced
  - Organisms with fewer than ~50 co-expression experiments, where the co-expression channel is too sparse
    to calibrate
operator_card:
  operator_class: problem_reduction_or_unified_interface
  abstract_form: 'Heterogeneous, scattered evidence from multiple independent sources is integrated into
    a single calibrated network by enforcing self-consistency on hierarchical group assignments and transferring
    information across levels of a taxonomy tree.

    '
  before_state: 'Multiple independent evidence channels (experimental, curated, text-mined, computationally
    predicted) describe pairwise relationships among entities, but each channel is incomplete, noisy,
    and organism-specific. Hierarchical group assignments at different levels of a taxonomy tree are computed
    independently and may be mutually inconsistent (a pair grouped at a lower level may be split at a
    higher level).

    '
  obstacle: '(1) Evidence is scattered across heterogeneous sources with no unified scoring, making cross-source
    comparison and genome-wide analysis intractable. (2) Hierarchical group assignments lack self-consistency
    across clade levels, so transferring relationships from one level to another propagates spurious links.

    '
  transformation: 'Step 1 — Enforce hierarchical self-consistency: iteratively split orthology (or grouping)
    assignments so that any pair grouped at a lower clade is guaranteed to be grouped at all higher clades
    containing that clade. Step 2 — Transfer relationships across organisms by traversing the now-consistent
    hierarchy (up to a common ancestor, then down). Step 3 — Integrate all evidence channels (direct,
    indirect, predicted, transferred) into a unified score space, benchmarking and calibrating each channel
    against held-out reference knowledge.

    '
  invariant_exploited: 'The subset relation in a hierarchical taxonomy: if two entities belong to the
    same group at clade X, they must belong to the same group at every ancestor clade containing X. Enforcing
    this transitive containment constraint eliminates cross-level contradictions and makes inter-level
    transfer sound.

    '
  cost_paid: 'Iterative splitting of groups is computationally superlinear in the number of organisms
    and clade levels. The co-expression channel requires a minimum of ~50 experiments per organism and
    ~100 mappable genes per sample, excluding data-poor organisms. All evidence channels must be benchmarked
    against a common reference, requiring curated ground-truth sets.

    '
  preconditions:
  - A well-defined hierarchical taxonomy (tree or DAG) over the entities
  - At least two independent evidence channels with sufficient coverage to calibrate against each other
  - Entity identifiers mappable across all evidence sources
  - A held-out reference set for benchmarking and score calibration
  failure_modes:
  - Complex reticulate evolutionary histories (horizontal gene transfer, hybridization) violate the strict
    tree assumption, causing self-consistency enforcement to produce incorrect splits
  - Organisms with very sparse evidence (fewer than ~50 experiments) yield unreliable co-expression scores
    that degrade the integrated network
  - Gene-locus-level resolution collapses splice isoforms and post-translational modifications, losing
    interaction specificity
sources:
- id: PMC-4383874
  title: 'STRING v10: protein–protein interaction networks, integrated over the tree of life'
  url: https://doi.org/10.1093/nar/gku1003
solves:
- P-string-v10-protein-protein-interaction-networks-integrat
uses:
- hierarchical-orthology-consistency-enforcement
- multi-source-evidence-integration-and-calibration
- large-scale-coexpression-mining
breaks_obstacle:
- non-self-consistent-hierarchical-grouping
- scattered-heterogeneous-evidence-sources
depends_on: []
combines_with:
- PMC-6323986
- PMC-5210571
provenance:
  domain_engineer:
    role: eng-13
    exec_on: eng-13
    box: BoxD
    port: '19013'
    tok_s: 67.41
  clarity_editor:
    role: eng-08
    exec_on: eng-00
    box: BoxA
  operator_normalizer:
    role: eng-10
    exec_on: eng-03
    box: BoxA
  intake_triage:
    role: eng-11
    exec_on: eng-00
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
    score: 4
---

## 0. One-Sentence Insight & The Trick
- **One-Sentence Insight:** STRING v10 solves the problem of scattered, heterogeneous protein–protein interaction data by integrating direct physical and indirect functional associations from experimental databases, text-mining, computational prediction, and cross-organism orthology transfer into a single confidence-scored network covering more than 2000 organisms [s:002].
- **The Trick:** The key innovation is a post-processing pipeline that makes hierarchical orthology assignments fully self-consistent by iteratively splitting groups, enabling reliable interaction transfer between organisms by traversing up and down the tree of life [s:011].
- **Counterfactual:** Without self-consistent orthology, interolog transfers would propagate spurious interactions across clades because proteins assigned to an orthologous group at one phylogenetic level might not be grouped together in all higher-level clades [s:011].

## 1. What Was the Problem?
Protein–protein interactions are at the core of cellular processing, but known and predicted interactions are scattered over multiple resources with notable differences in quality and completeness [s:002]. A protein's function is hierarchical: its three-dimensional structure becomes meaningful only in the context of a larger assembly, its molecular actions may be regulated by co-operative binding or allostery, and its cellular context is controlled by transport, sequestering, and signaling interactions [s:003]. Partitioning interactions into distinct pathways or complexes can be arbitrary and may not capture the prevalence of crosstalk and dynamic variation [s:003]. The challenge was to provide a critical assessment and integration of both direct (physical) and indirect (functional) associations across a comprehensive set of organisms [s:002].

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)
Primary interaction databases provide curated experimental data from biochemical, biophysical, and genetic techniques, but computational prediction resources focus on algorithms, and integration resources like STRING, GeneMANIA, FunCoup, I2D, and ConsensusPathDB aim for high comprehensiveness [s:004]. The bottleneck for cross-organism interaction transfer was that orthology assignments in eggNOG were computed independently for each clade, meaning proteins assigned to an orthologous group for a given phylogenetic clade were not always grouped together in all higher-level clades [s:011]. This lack of self-consistency made hierarchical interaction transfer unreliable. Additionally, STRING v10 needed to cover 2031 organisms—almost doubling the previous release—which necessitated novel, scalable algorithms for transferring interaction information [s:006].

## 3. What Solution Worked
STRING v10 integrates interactions from five sources: (i) known experimental interactions from primary databases, (ii) pathway knowledge from manually curated databases, (iii) automated text-mining based on Medline abstracts and full-text articles, (iv) de novo predictions using genomic information and co-expression analysis, and (v) systematic transfer of interactions between organisms via pre-computed orthology relations [s:005]. The solution introduced a post-processing pipeline that makes orthology assignments fully self-consistent by iteratively splitting groups [s:011]. The co-expression pipeline was completely redesigned to use all microarray gene expression experiments deposited in NCBI GEO, including more than 12,000 different platforms, 45,000 experiments, and over 1 million matrices [s:012]. All interaction evidence sources are benchmarked and calibrated against previous knowledge [s:005].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)
1. **Self-consistent orthology pipeline:** A post-processing pipeline iteratively splits orthology groups to ensure proteins assigned to an orthologous group at one clade level are grouped together in all higher-level clades, enabling reliable interaction transfer [s:011].
2. **Multi-source interaction integration:** Interactions are derived from experimental databases, pathway knowledge, text-mining, computational predictions, and orthology-based transfer, all benchmarked and calibrated [s:005].
3. **Redesigned co-expression pipeline:** Uses all NCBI GEO microarray data (12,000+ platforms, 45,000+ experiments, 1M+ matrices), maps probe identifiers to STRING genes, excludes samples with fewer than 100 map-able genes and experiments with fewer than three samples [s:012].
4. **Hierarchical network view:** Users can inspect interaction evidence, adjust score-cutoffs, cluster networks, and test for statistical enrichments in human disease associations and tissue annotations via partner databases TISSUES and DISEASES [s:008].
5. **R/Bioconductor access:** The STRINGdb package interacts with STRING via REST API, caches networks locally in R, and provides high-level functions for network analysis built around the iGraph framework [s:014].

## 5. Concrete Walkthrough / Core Equation
Consider a toy example of self-consistent orthology: suppose we have three proteins A, B, C where A and B are orthologs in clade X, and B and C are orthologs in clade Y. For self-consistency, if A and B are grouped at clade X, they must also be grouped at all higher clades containing X [d:toy_check]. The co-expression pipeline excludes samples with fewer than 100 map-able genes [s:012]. Here's a verification of the orthology consistency constraint:

```python
# [d:toy_check]
import numpy as np

# Toy orthology groups: proteins as indices 0,1,2
# Clade X: {0,1}, Clade Y: {1,2}, Higher clade Z: {0,1,2}
# Self-consistency: if {0,1} in X, they must be in Z
# If {1,2} in Y, they must be in Z

clade_X = {0, 1}
clade_Y = {1, 2}
clade_Z = {0, 1, 2}

# Check self-consistency: all lower clade members must be in higher clades
def check_consistency(lower_clade, higher_clade):
    return lower_clade.issubset(higher_clade)

# Verify consistency for both relationships
assert check_consistency(clade_X, clade_Z), "Clade X must be subset of Z"
assert check_consistency(clade_Y, clade_Z), "Clade Y must be subset of Z"

# Toy co-expression filter: exclude samples with <100 map-able genes
sample_genes = [50, 150, 80, 200]
valid_samples = [g for g in sample_genes if g >= 100]
assert len(valid_samples) == 2, "Only samples with >=100 genes should pass"
```
[d:toy_check]

## 6. Verification & Where It Breaks
STRING v10's co-expression pipeline was benchmarked using KEGG pathway maps, where predicted interactions are considered true positives when both interacting proteins are annotated to the same KEGG map [s:013]. The improved pipeline showed better ROC curve performance relative to the previous version in four model organisms [s:013]. The system centers on protein-coding gene loci—alternative splice isoforms or post-translationally modified forms are not resolved but collapsed at the gene locus level [s:005]. The approach breaks down when orthology assignments cannot be made self-consistent due to complex evolutionary histories, or when organisms lack sufficient co-expression data (at least 50 experiments required) [s:012]. The network view may become unwieldy for very large gene sets, which the R/Bioconductor interface specifically addresses [s:016].
