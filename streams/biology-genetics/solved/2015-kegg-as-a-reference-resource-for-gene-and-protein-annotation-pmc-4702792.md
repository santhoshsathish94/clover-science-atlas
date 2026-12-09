---
schema_version: '2.1'
id: PMC-4702792
kind: solved_problem
title: KEGG as a reference resource for gene and protein annotation
year: 2015
streams:
- biology-genetics
solved_by: Human
epistemic_status: replicated
distillation_status: trusted
source_tier: A
license: cc-by-nc
source_sha256: 9a90c0d00e001fd4a2cecdb7c86f0c69c05dff2e1e9101c2640efb3542d9b1b4
one_sentence_insight: KEGG converts raw genome sequences into interpretable biology by routing every gene
  through a shared K-number orthology layer that reconstructs pathway maps and molecular networks automatically
  across any organism.
the_trick: Instead of annotating each gene individually with organism-specific free-text descriptions,
  KEGG assigns every gene a K number linking it to a KEGG Orthology (KO) entry, so that a gene set from
  any genome is automatically converted into a K-number set that reconstructs pathway maps, BRITE hierarchies,
  and modules without further manual curation. The KO database serves as a hub where molecular functions
  are stored and associated with ortholog groups, enabling experimental evidence from one organism to
  extend to all others.
counterfactual: Without the KO abstraction layer, every new genome would require de novo functional annotation
  from scratch, and cross-organism comparison of pathway content would be impossible because each database
  would use organism-specific gene descriptions with no shared node identifiers.
enabling_conditions:
- A sufficiently large and manually curated set of ortholog groups (KOs) covering known molecular functions
  across thousands of organisms
- Protein sequence data from INSDC submissions available to ground each KO entry in experimental evidence
- Automated annotation tools (BlastKOALA, GhostKOALA) capable of rapid K-number assignment against pangenome
  databases
- Expansion of the GENES database beyond complete genomes to include viruses, plasmids, and an addendum
  category for functionally characterized proteins
problem_structure:
  objects: Gene sets from complete genomes, KEGG Orthology (KO) entries (K numbers), pathway maps, BRITE
    hierarchies, KEGG modules, and pangenome databases — all represented as networks of K-number nodes.
  unknown: The mapping from a raw gene set of any organism to a high-level functional interpretation (pathway
    membership, molecular function, module participation) that is consistent across species.
  constraints: Each KO must be grounded in experimental protein sequence data; ortholog groups must be
    defined so that evidence from one organism extends to others; legacy KOs converted from EC number
    groups may have poorly defined sequence associations; only ~45% of KO entries had sequence data linked
    as of September 2015.
  objective: Maximize the fraction of genes across all sequenced organisms that can be automatically annotated
    with K numbers, while preserving full KO coverage in pangenome reductions and maintaining pathway
    map reconstructability.
  regime: Post-genomic era with >4000 complete genomes and ~19,000 KO entries; scaling regime where manual
    annotation is infeasible and automated cross-organism transfer is required.
  invariants: The pangenome KO set equals the union of all individual organism KO sets (no KO is lost
    during redundancy reduction); pathway maps, BRITE hierarchies, and modules are all constructed as
    networks of K-number nodes, so the K-number set uniquely determines network reconstruction.
failed_attempts:
- approach: Organism-specific free-text gene annotation without a shared orthology abstraction layer
  operator_class: prior_heuristic
  failure_class: non_identifiability_or_confounding
  why_it_failed: Most databases annotate individual genes with organism-specific descriptions that are
    not consistent across species, making cross-organism functional comparison extremely difficult and
    preventing experimental evidence from one organism from extending to others.
  span: s:004
- approach: Legacy KOs converted from Enzyme Commission (EC) number groups without re-examination of associated
    sequence data
  operator_class: prior_heuristic
  failure_class: missing_observable
  why_it_failed: A small number of legacy KOs converted from EC number groups had poorly defined associated
    sequence data, and as of September 2015 only 45% of about 19,000 KO entries had sequence data linked,
    meaning more than half lacked direct experimental grounding.
  span: s:013
- approach: Pathway maps created from literature referencing genes from organisms whose genome sequences
    were unknown
  operator_class: prior_heuristic
  failure_class: missing_observable
  why_it_failed: Pathway maps created from literature sometimes referenced genes from organisms whose
    genome sequences were unknown and would never be known, leaving no sequence data to anchor those entries
    in the KO database.
  span: s:005
operator_interface:
  requires:
  - A set of raw gene or protein sequences from one or more organisms, each lacking a shared cross-organism
    functional identifier
  - A pre-existing curated ortholog-group database (KO) with manually assigned K numbers linked to molecular
    functions
  - Taxonomic grouping of organisms at a chosen rank (species, genus, or family) for pangenome reduction
  produces:
  - A canonical K-number set per organism that is directly mappable to pathway maps, BRITE hierarchies,
    and modules without further manual curation
  - A reduced non-redundant pangenome database preserving full KO coverage at the chosen taxonomic rank
  - Automated K-number assignment for new genomes (via BlastKOALA) or metagenomes (via GhostKOALA) against
    the pangenome
  conflicts_with:
  - Organisms whose functional repertoire is highly divergent from their taxonomic neighbors, causing
    pangenome representative selection to miss functionally important genes
  - Sequence categories with very low KO annotation rates (e.g., viral sequences at ~7%), where the mapping
    from sequence to K number is unreliable
  - Legacy ortholog groups converted from enzyme-class identifiers with poorly defined associated sequence
    data, where the invariant (shared molecular function per KO) is not experimentally grounded
operator_card:
  operator_class: problem_reduction_or_unified_interface
  abstract_form: 'Map heterogeneous, source-specific element identifiers to a shared canonical symbol
    set via a curated equivalence-class database, then reconstruct structured relational networks (pathways,
    hierarchies, modules) purely from the canonical symbol set, reducing any new source''s annotation
    problem to a lookup in the pre-built equivalence classes.

    '
  before_state: 'A collection of heterogeneous sources (organisms, genomes, metagenomes), each with its
    own element identifiers and free-text functional descriptions that are inconsistent across sources,
    making cross-source comparison and automated network reconstruction impossible.

    '
  obstacle: 'Each source uses source-local identifiers with no shared vocabulary; experimental evidence
    from one source cannot extend to another because functional descriptions are trapped in source-specific
    nomenclature, and the combinatorial space of source-specific annotations grows without bound as new
    sources are added.

    '
  transformation: '(1) Define equivalence classes (ortholog groups) over elements from all sources, each
    class linked to a canonical symbol and a curated molecular-function annotation. (2) Map every element
    from every source to its canonical symbol (K number), discarding source-local descriptions. (3) Define
    all structured relational networks (pathways, hierarchies, modules) as graphs over canonical symbols.
    (4) Reduce the source collection to a non-redundant representative set by computing the union of canonical-symbol
    sets and removing elements whose symbol sets are subsumed by a taxonomically grouped representative.
    (5) Deploy automated assignment tools (sequence-similarity search against the reduced representative
    set) to map new, unseen sources to canonical symbols.

    '
  invariant_exploited: 'Functional equivalence is transitive within an ortholog group: if element A from
    source X and element B from source Y belong to the same equivalence class, then the molecular function
    characterized experimentally for A extends to B without additional curation. This transitivity is
    the algebraic identity that makes the canonical-symbol mapping lossless with respect to functional
    annotation.

    '
  cost_paid: '(1) Manual curation cost: each equivalence class requires expert examination and experimental
    grounding; as of the paper''s date, only 45% of ~19,000 classes had linked sequence data. (2) Pangenome
    reduction loses source-specific detail: when similar sources have divergent element content, the representative
    selection (first in database order) may miss functionally important elements, partially mitigated
    by appending non-representative elements as auxiliary entries. (3) Automated assignment tools trade
    precision for speed: the faster tool uses only top-hit scores, accepting a higher false-assignment
    rate. (4) Coverage is uneven across source categories: some categories (e.g., viral) have very low
    annotation rates (~7%), creating systematic blind spots.

    '
  preconditions:
  - A pre-existing curated equivalence-class database with manually assigned canonical symbols and molecular-function
    annotations
  - Sufficient sequence similarity between elements of different sources to justify grouping into the
    same equivalence class
  - Taxonomic or phylogenetic grouping of sources at a chosen rank to enable non-redundant representative
    selection
  - Each equivalence class must be grounded in at least some experimental evidence (sequence data or literature
    references) to maintain annotation quality
  failure_modes:
  - Legacy equivalence classes converted from older classification schemes with poorly defined associated
    sequence data, breaking the experimental-grounding invariant
  - Source categories with very low annotation coverage, where the mapping from raw elements to canonical
    symbols is unreliable or impossible
  - Closely related sources with highly divergent element content, where representative selection misses
    functionally important elements and the pangenome union is incomplete
  - Rapidly evolving element families where ortholog assignment is ambiguous, causing the equivalence-class
    invariant (shared function) to break down
sources:
- id: PMC-4702792
  title: KEGG as a reference resource for gene and protein annotation
  url: https://doi.org/10.1093/nar/gkv1070
solves:
- P-kegg-as-a-reference-resource-for-gene-and-protein-annota
uses:
- orthology_group_canonical_mapping
- pangenome_union_reduction
- layered_ko_network_reconstruction
breaks_obstacle:
- organism_specific_annotation_inconsistency
- cross_source_functional_comparison_impossibility
- redundant_organism_search_space
depends_on: []
combines_with:
- PMC-8454663
- PMC-6447622
provenance:
  domain_engineer:
    role: eng-13
    exec_on: eng-13
    box: BoxD
    port: '19013'
    tok_s: 61.95
  clarity_editor:
    role: eng-08
    exec_on: eng-06
    box: BoxB
  operator_normalizer:
    role: eng-10
    exec_on: eng-17
    box: BoxE
  intake_triage:
    role: eng-11
    exec_on: eng-13
    box: BoxD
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
---

## 0. One-Sentence Insight & The Trick
- **One-Sentence Insight:** KEGG solves the problem of converting raw genome sequences into interpretable high-level biological functions by organizing molecular knowledge into a two-layer architecture: a KEGG Orthology (KO) database of ortholog groups linked to molecular functions, and manually curated pathway maps, BRITE hierarchies, and modules built as networks of KO nodes [s:002][s:004].
- **The Trick:** Instead of annotating each gene individually with inconsistent free-text descriptions, KEGG assigns every gene a K number that links it to a KO entry, so that a gene set from any genome is automatically converted into a K-number set that reconstructs pathway maps and molecular networks without further manual curation [s:004].
- **Counterfactual:** Without the KO abstraction layer, every new genome would require de novo functional annotation from scratch, and cross-organism comparison of pathway content would be impossible because each database would use organism-specific gene descriptions with no shared node identifiers [s:004][s:030].

## 1. What Was the Problem?
Determining genome sequences became routine, but fully understanding the biological meanings encoded in those sequences remained a challenging task [s:003]. Thousands of complete genomes existed, yet there was no systematic way to link a collective set of genes in a genome to high-level functions of the cell and the organism [s:003]. The core bottleneck was annotation: molecular functions needed to be stored in a way that allowed experimental evidence from one organism to extend to others, rather than being trapped in organism-specific descriptions [s:004]. KEGG was initiated in 1995 as part of the Japanese Human Genome Program specifically to build a reference knowledge base for this biological interpretation [s:003]. By 2015, more than 4000 complete genomes were annotated with KOs in the KEGG GENES database, but quality improvements were still needed in the KO database itself, including linking each KO to experimental protein sequence data [s:002][s:014].

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)
Most databases annotate individual genes with organism-specific descriptions that are not consistent across species, making cross-organism functional comparison extremely difficult [s:004]. KEGG's approach differs fundamentally: molecular functions are stored in the KO database and associated with ortholog groups so that experimental evidence in one organism extends to others [s:004]. However, complications arose. A single KO may consist of multiple sequence similarity groups, and some legacy KOs converted from Enzyme Commission (EC) number groups had poorly defined associated sequence data [s:013]. As of September 2015, references (PubMed links) were included in only 76% and sequence data (GENES links) in only 45% of about 19,000 KO entries, meaning nearly half the KO entries lacked direct experimental sequence grounding [s:014]. Additionally, pathway maps created from literature sometimes referenced genes from organisms whose genome sequences were unknown and would never be known, leaving no sequence data to anchor those entries [s:005].

## 3. What Solution Worked
KEGG's solution is a layered architecture centered on the KO database as a hub [s:010]. First, each KO record was re-examined and associated with protein sequence data used in functional characterization experiments, grounding ortholog groups in experimental evidence [s:002][s:014]. Second, the GENES database was expanded beyond complete genomes to include viruses, plasmids, and an addendum category for functionally characterized proteins not represented in complete genomes, capturing knowledge that would otherwise be lost [s:002][s:005]. Third, pangenome data sets were created by removing similar organisms while retaining KO content at species, genus, or family levels, reducing database size by 55% and 24% for prokaryotes at species and genus levels, and 81% and 59% for eukaryotes at genus and family levels [s:020][s:021]. Fourth, automated annotation tools—BlastKOALA for genomes and GhostKOALA for metagenomes—were built on these pangenomes, enabling rapid K-number assignment [s:021][s:023]. Finally, signature modules and signature KOs were developed for antimicrobial resistance characterization, with beta-lactamase mutations organized into tight KOs linked to resistant drug groups [s:024][s:028].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)
1. **Define ortholog groups (KOs):** Molecular functions are stored in the KO database and associated with ortholog groups, enabling experimental evidence from one organism to extend to others [s:004].
2. **Annotate genomes by K-number assignment:** Each gene in the GENES database is assigned a K number linking it to a KO entry; no updates are made to original gene names or descriptions, keeping the mapping clean and unambiguous [s:004].
3. **Build networks as KO-node graphs:** Pathway maps, BRITE hierarchies, and KEGG modules are all created as networks of K-number nodes, so converting a gene set to a K-number set automatically reconstructs these networks [s:004][s:006].
4. **Ground KOs in experimental sequence data:** Each KO entry is annotated with PubMed references and, where possible, protein sequence data from INSDC submissions, making the basis of KO grouping transparent [s:014].
5. **Expand GENES beyond complete genomes:** Viruses, plasmids, and an addendum category were added so that functionally characterized proteins from organisms without sequenced genomes are still captured with sequence data [s:005][s:018].
6. **Create pangenome data sets:** Similar organisms are removed while retaining KO content, producing non-redundant databases that preserve taxonomic diversity and dramatically reduce search space [s:020][s:021].
7. **Deploy automated annotation tools:** BlastKOALA uses BLASTP against pangenomes for genome annotation; GhostKOALA uses GHOSTX (100× faster) for metagenome annotation, both assigning K numbers for KEGG mapping [s:022][s:023].
8. **Develop signature modules for AMR:** Tight KOs are defined from finely classified beta-lactamase mutation groups (~1200 sequences examined), linked to phenotypic resistance features and annotated with CDC threat levels [s:024][s:028].

## 5. Concrete Walkthrough / Core Equation
Consider a toy example where we model the pangenome reduction described in the paper: given a set of organisms at a given taxonomic rank, we remove similar organisms while retaining the union of their KO content [s:020][s:021]. The key identity is that the pangenome KO set equals the union of all individual organism KO sets, and the reduction ratio measures how much database size shrinks while preserving full KO coverage. [d:toy_check]

```python
# [d:toy_check]
import numpy as np

# Toy pangenome: 4 organisms, each with a set of K numbers (encoded as boolean vectors over 6 KOs)
# Organism A: K0001, K0002, K0003
# Organism B: K0001, K0002, K0004  (similar to A, adds K0004)
# Organism C: K0003, K0005         (distinct)
# Organism D: K0001, K0005, K0006  (adds K0006)
organism_ko_sets = [
    np.array([1, 1, 1, 0, 0, 0]),  # A
    np.array([1, 1, 0, 1, 0, 0]),  # B
    np.array([0, 0, 1, 0, 1, 0]),  # C
    np.array([1, 0, 0, 0, 1, 1]),  # D
]

# Pangenome = union of all KO sets (element-wise OR)
pangenome = np.zeros(6, dtype=int)
for ko_set in organism_ko_sets:
    pangenome = np.maximum(pangenome, ko_set)

# Verify: pangenome contains all 6 KOs
assert pangenome.sum() == 6, "Pangenome should contain all 6 KOs"

# Verify: pangenome KO set equals union (no KO lost)
union = np.zeros(6, dtype=int)
for ko_set in organism_ko_sets:
    union |= ko_set
assert np.array_equal(pangenome, union), "Pangenome must equal union of all organism KO sets"

# Reduction ratio: total individual KO assignments vs pangenome size
total_individual = sum(int(ks.sum()) for ks in organism_ko_sets)  # 3+3+2+3 = 11
pangenome_size = int(pangenome.sum())  # 6
reduction_ratio = 1 - pangenome_size / total_individual  # 1 - 6/11 ≈ 0.4545
assert abs(reduction_ratio - (1 - 6/11)) < 1e-10, "Reduction ratio must be 1 - pangenome_size / total_individual"
```
The pangenome retains all 6 KOs from 4 organisms while reducing total gene entries from 11 to 6, a ~45% reduction—mirroring the paper's reported 55% reduction for prokaryotes at the species level [s:021][d:toy_check].

## 6. Verification & Where It Breaks
KEGG's quality depends critically on the KO database, and the paper acknowledges that a small number of legacy KOs converted from EC number groups still have poorly defined associated sequence data [s:013]. As of September 2015, only 45% of about 19,000 KO entries had sequence data linked, meaning more than half lacked direct experimental grounding [s:014]. The annotation rate for viruses is very low—about 7% compared to 46% for KEGG organisms—limiting metagenome annotation coverage for viral sequences [s:017]. The pangenome reduction works well when similar organisms share most KOs, but if closely related strains have divergent KO content, the representative genome selection (first in KEGG organism order) may miss functionally important genes, though the paper addresses this by adding genes from other group members as if on additional chromosomes or plasmids [s:020]. GhostKOALA uses only top scores for K-number assignment, which is faster but less precise than BlastKOALA's full scoring method [s:023]. The drug interaction network via DGROUP is still in development, with interaction currently defined simply by pairs of D or DG numbers, and plans to incorporate human genomic factors like CYP polymorphism remain aspirational [s:032].
