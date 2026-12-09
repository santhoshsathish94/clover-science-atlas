---
schema_version: '2.1'
id: PMC-5210587
kind: solved_problem
title: 'CDD/SPARCLE: functional classification of proteins via subfamily domain architectures'
year: 2016
streams:
- biology-genetics
solved_by: Human
epistemic_status: benchmark
distillation_status: trusted
source_tier: A
license: public-domain
source_sha256: 42674cca6b901d7850243a15a48b805b382860c19c0f4af1845742fee6a256a2
one_sentence_insight: CDD curators assign accurate functional labels to proteins by
  grouping them under Subfamily Domain Architectures (SDAs) — concise strings of subfamily-level
  domain model accessions — rather than relying on superfamily-collapsed architectures
  alone.
the_trick: SPARCLE defines a Subfamily Domain Architecture as the ordered string of
  domain model accessions that provide the most concise annotation on a protein, preserving
  subfamily-level specificity that superfamily collapsing destroys. Curators then
  assign validated names and functional labels to over 6,500 such SDA keys, with supporting
  evidence recorded for each, and surface these labels directly in CD-Search results
  and a dedicated Entrez database.
counterfactual: Without SDA-based grouping, proteins sharing the same superfamily-level
  architecture would be lumped together even when functionally very diverse, and curators
  would have no systematic way to attach validated functional labels to architecture-level
  clusters. Millions of annotated sequences would remain without clear functional
  characterization.
enabling_conditions:
- CDD maintains a redundant collection of 48,963 subfamily-level domain models (v3.15)
  sourced from Pfam, SMART, COGs, TIGRFAMs, NCBI Protein Clusters, and in-house curation,
  providing fine-grained resolution that superfamily collapsing destroys.
- CDD is integrated into NCBI's Entrez search and retrieval system, cross-linked with
  Entrez/protein, Entrez/Gene, MMDB, BioSystems, PubMed, and PubChem, enabling infrastructure-level
  surfacing of SDA labels.
- Curators can manually assign and validate functional labels for SDAs, recording
  brief characterizations and supporting evidence for each of the 6,500+ labeled architectures.
- InterPro at EMBL-EBI integrates over 1,000 CDD domain signatures, supplementing
  its own sequence annotation with CDD's subfamily-specific models and functional
  site annotations.
problem_structure:
  objects: Protein sequences annotated by sets of domain model accessions from a redundant
    curated collection (CDD v3.15, 48,963 models). Each protein maps to an ordered
    string of subfamily-level domain model accessions constituting its Subfamily Domain
    Architecture (SDA).
  unknown: A mapping from each SDA key to a validated functional name and label, with
    supporting evidence, such that proteins sharing the same architecture receive
    consistent and accurate functional characterization.
  constraints: CDD is a redundant collection of domain models; superfamily-level collapse
    merges functionally diverse subfamilies into indistinguishable groups. SDA keys
    must be deterministic (sorted, space-joined accessions). Functional labels must
    be curator-validated with recorded evidence. Current curation focuses on bacterial
    architectures; eukaryotic and viral architectures are underrepresented.
  objective: Maximize functional resolution of protein classification by operating
    at the subfamily model level rather than the superfamily level, producing actionable
    and validated functional annotations for architecture-level clusters.
  regime: Large-scale annotation regime covering approximately 250 million sequences
    in Entrez/protein (~80% of proteins excluding environmental sampling), with 96%
    coverage of structure-derived sequences over 30 residues.
  invariants: Two proteins sharing the same set of subfamily domain model accessions
    always map to the same SDA key regardless of input order. The SDA string is a
    deterministic, ordered concatenation of sorted domain model accessions. Functional
    site annotations (29,991 on 10,605 of 12,805 curated models) remain tied to individual
    domain models within the architecture.
failed_attempts:
- approach: CDART (Conserved Domain Architecture Retrieval Tool) — grouping proteins
    by domain architecture at the superfamily level
  operator_class: prior_heuristic
  failure_class: expressiveness_bottleneck
  why_it_failed: CDART collapsed CDD's redundant domain models into domain superfamilies
    for defining architectures, which meant that architectures defined on superfamily
    footprints could summarize sets of proteins that are functionally very diverse
    under a single architecture label, losing the ability to distinguish subfamilies
    with distinct biological roles.
  span: s:008
operator_interface:
  requires:
  - A redundant collection of fine-grained classification models (subfamily-level)
    over a shared annotation namespace
  - A deterministic canonicalization function mapping each item to a sorted, ordered
    key string from its matched model accessions
  - A curated label assignment process capable of annotating each distinct key with
    validated functional metadata
  produces:
  - A deterministic composite key per item that uniquely identifies its finest-grained
    classification context
  - Curated functional labels attached to each distinct key, with supporting evidence
    records
  - A queryable index enabling retrieval of all items sharing a given composite key
  conflicts_with:
  - When the underlying model collection lacks fine-grained subfamily models, distinct
    keys collapse and functional resolution is lost
  - When the model namespace is incomplete for a given domain of items, coverage gaps
    produce unannotated or misassigned keys
operator_card:
  operator_class: problem_reduction_or_unified_interface
  abstract_form: 'Replace a coarse-grained classification key (obtained by collapsing
    fine-grained model identifiers into superordinate groups) with a deterministic
    composite key formed by the sorted concatenation of the finest-grained model identifiers
    matched to each item, then attach curated labels to each distinct composite key.

    '
  before_state: 'A redundant collection of fine-grained classification models over
    a shared namespace, where items are annotated by individual model matches but
    no systematic method exists to assign validated labels to items based on their
    combined fine-grained match profile.

    '
  obstacle: 'Collapsing fine-grained model identifiers into superordinate groups to
    form classification keys destroys subfamily-level specificity, causing functionally
    diverse items to be lumped under a single coarse label.

    '
  transformation: 'For each item, collect the set of finest-grained model accessions
    providing the most concise annotation, sort them deterministically, and concatenate
    into a composite key string. Items sharing the same composite key form a classification
    cluster. Curators then assign validated functional labels to each distinct composite
    key, reducing the annotation problem from per-item to per-key.

    '
  invariant_exploited: 'The deterministic ordering and set-equality of fine-grained
    model accessions is invariant under input annotation order: two items annotated
    by the same set of fine-grained models always produce the same composite key,
    regardless of the order in which models were matched.

    '
  cost_paid: 'Curatorial labor scales with the number of distinct composite keys (6,500+
    in the source), and coverage is limited by the granularity of the underlying model
    collection — where fine-grained models are absent, distinct keys cannot be formed
    and functional resolution degrades to the superfamily level.

    '
  preconditions:
  - A redundant collection of fine-grained classification models exists over a shared
    namespace
  - Each item can be annotated by one or more model accessions from that namespace
  - A deterministic canonicalization (sorting) of accession sets is well-defined
  - Curatorial resources are available to label each distinct composite key
  failure_modes:
  - When the model collection lacks fine-grained subfamily models for a given region,
    distinct functional groups collapse to the same composite key and cannot be separated
  - When the model namespace is incomplete for certain item populations (e.g., underrepresented
    taxonomic or structural domains), composite keys are unannotated or sparsely covered
  - Automated label assignment without curation validation risks propagating incorrect
    functional annotations at scale
sources:
- id: PMC-5210587
  title: 'CDD/SPARCLE: functional classification of proteins via subfamily domain
    architectures'
  url: https://doi.org/10.1093/nar/gkw1129
solves:
- P-cdd-sparcle-functional-classification-of-proteins-via-su
uses:
- subfamily-resolution-key-grouping
breaks_obstacle:
- superfamily-collapse-loss-of-functional-resolution
depends_on:
- id: PMC-3013737
  span: s:008
  reason: SPARCLE explicitly builds on CDD's redundant domain model collection and
    its superfamily clustering; the superfamily collapse is the obstacle SPARCLE overcomes
    by retaining subfamily-level accessions.
combines_with: []
provenance:
  memory_snapshot_sha: 12c64d2faf31
  domain_engineer:
    role: eng-13
    exec_on: eng-13
    box: BoxD
    port: '19013'
    tok_s: 72.94
  clarity_editor:
    role: eng-08
    exec_on: eng-13
    box: BoxD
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

- **One-Sentence Insight:** CDD curators can assign accurate functional names and labels to proteins by grouping them under Subfamily Domain Architectures (SDAs) — the string of domain model accessions providing the most concise annotation on a protein — rather than relying on individual domain matches alone [s:009].
- **The Trick:** Because CDD is a redundant collection of domain models, collapsing models into domain superfamilies for CDART loses subfamily-level specificity; SPARCLE instead uses the full subfamily-level domain model accession string as a classification key, preserving fine-grained functional resolution [s:008][s:009].
- **Counterfactual:** Without SDA-based grouping, proteins sharing the same superfamily-level architecture would be lumped together even when functionally very diverse, and curators would have no systematic way to attach validated functional labels to architecture-level clusters [s:008][s:009].

## 1. What Was the Problem?

The Conserved Domain Database (CDD) at NCBI annotates approximately 250 million sequences in Entrez/protein, covering about 80% of proteins excluding environmental sampling sequences, and 96% of structure-derived protein sequences over 30 residues long [s:004]. CDD curators maintain 48,963 protein- and protein-domain models in version 3.15, sourced from Pfam, SMART, COGs, TIGRFAMs, NCBI Protein Clusters, and in-house curation [s:002]. Despite this massive annotation effort, a critical gap existed: while individual domain matches were recorded, there was no systematic method to assign accurate functional names and labels to proteins based on their combined domain architecture at the subfamily level [s:009]. The existing CDART tool grouped proteins by domain architecture but collapsed redundant domain models into superfamilies, which could summarize sets of proteins that are functionally very diverse under a single architecture label [s:008]. Curators needed a finer-grained classification system that leveraged the richness of subfamily-level domain models to produce actionable functional annotations [s:009].

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)

The CDART service grouped proteins by common domain architecture, but because CDD is a redundant collection, protein domain models were collapsed into domain superfamilies for defining architectures [s:008]. A protein domain superfamily was defined as a set of domain models annotating overlapping footprints on protein sequences, and an automated clustering method grouped models into superfamily clusters followed by manual review [s:008]. This superfamily-level collapse meant that architectures defined on superfamily footprints could summarize sets of proteins that are functionally very diverse — losing the ability to distinguish subfamilies with distinct biological roles [s:008]. The bottleneck was therefore not a lack of domain models or annotations, but the absence of a classification scheme that operated at the subfamily model level rather than the superfamily level [s:008][s:009]. Without such a scheme, curators had no structured way to attach validated functional labels to architecture-level groupings, leaving millions of annotated sequences without clear functional characterization [s:009].

## 3. What Solution Worked

The CDD group introduced SPARCLE (Subfamily Protein Architecture Labeling Engine), which defines a Subfamily Domain Architecture (SDA) as the string of domain model accessions that provide the most concise annotation on a protein [s:009]. CDD curators assigned names and functional labels to more than 6,500 SDAs, with supporting evidence recorded for each label [s:010]. A publicly accessible Entrez database was created to support querying and provide summary information for SDAs, including links to the NCBI protein collection [s:010]. For user protein queries submitted to CD-Search, the functional label assigned to the corresponding SDA is now shown on the results page when available [s:010]. The current set of curated SDA names and labels focuses on architectures common in bacterial genomes, with plans to investigate methods for automating name and label assignments [s:013].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)

1. **Define SDA as a subfamily-level accession string.** Each protein is annotated by the set of domain model accessions providing the most concise annotation; the ordered string of these accessions constitutes the Subfamily Domain Architecture [s:009].
2. **Leverage CDD's redundant model collection.** CDD contains 48,963 models (v3.15) from Pfam, SMART, COGs, TIGRFAMs, NCBI Protein Clusters, and in-house curation, providing subfamily-level resolution that superfamily collapsing destroys [s:002][s:008].
3. **Curate functional labels for SDAs.** Curators assign names and functional labels to more than 6,500 SDAs, recording brief functional characterizations and supporting evidence for each [s:010].
4. **Integrate with existing infrastructure.** CDD is part of NCBI's Entrez search and retrieval system, cross-linked with Entrez/protein, Entrez/Gene, 3D-structure (MMDB), NCBI BioSystems, PubMed, and PubChem [s:004].
5. **Surface labels in search results.** For CD-Search queries and pre-computed domain annotation displays, the SDA functional label is shown on the results page, with links to summary pages containing evidence [s:010].
6. **Provide retrieval tools.** Summary pages include a browser for retrieving sub-sets of sequences sharing the same subfamily architecture by source, organism, or PubMed linkage [s:011].
7. **Collaborate with InterPro.** More than 1,000 domain signatures provided by CDD have been integrated by InterPro at EMBL-EBI, supplementing InterPro's sequence annotation with CDD's subfamily-specific models and functional site annotations [s:007].

## 5. Concrete Walkthrough / Core Equation

Consider a toy example where a protein is annotated by three domain models with accessions `cd00714`, `cd05008`, and `cd05009`, matching the real example from the paper for GenBank accession KUG45846, a hypothetical protein from *Pseudomonas savastanoi* pv. *Fraxini* [s:011]. The SDA is the string `'cd00714 cd05008 cd05009'`, shared by over 70,000 sequences in Entrez/protein [s:011]. We verify that the SDA string is a deterministic, ordered concatenation of sorted domain model accessions, and that two proteins sharing the same set of accessions map to the same SDA key [d:toy_check].

```python
# [d:toy_check]
import numpy as np

# Toy SDA assignment: three proteins, each annotated by domain model accessions
# Protein A: cd00714, cd05008, cd05009 (from [s:011])
# Protein B: cd00714, cd05008, cd05009 (same architecture)
# Protein C: cd00714, cd05008 (different architecture)

def make_sda_key(accessions):
    """SDA key = space-joined sorted accessions (deterministic string)."""
    return ' '.join(sorted(accessions))

prot_a = ['cd05009', 'cd00714', 'cd05008']
prot_b = ['cd00714', 'cd05008', 'cd05009']
prot_c = ['cd00714', 'cd05008']

key_a = make_sda_key(prot_a)
key_b = make_sda_key(prot_b)
key_c = make_sda_key(prot_c)

# Verify: same accession sets produce identical SDA keys regardless of input order
assert key_a == 'cd00714 cd05008 cd05009', f"Unexpected key: {key_a}"
assert key_b == key_a, "Same accessions must yield same SDA key"
assert key_c != key_a, "Different accession sets must yield different keys"
assert key_c == 'cd00714 cd05008', f"Unexpected key: {key_c}"
```

## 6. Verification & Where It Breaks

The SPARCLE resource's coverage and functional diversity vary widely across subfamily domain architectures [s:012]. The resolution of this protein classification with respect to specific function depends directly on the availability of specific reagents in the CDD domain model collection [s:012]. Where CDD lacks fine-grained subfamily models, SDAs cannot distinguish functionally distinct protein groups, and future curation work aims to provide more fine-grained classifications where they may help better resolve functionally distinct SDAs [s:012]. The current set of curated SDA names and labels focuses on architectures common in bacterial genomes, meaning eukaryotic and viral architectures remain underrepresented [s:013]. Automated name and label assignments are under investigation but will be flagged as not validated if displayed publicly as annotation on query sequences [s:013]. Additionally, CDD maintains 29,991 site annotations on 10,605 out of 12,805 NCBI-curated domain models, with conserved sequence patterns recorded for 2,123 of these site annotations [s:005], indicating that functional site annotation coverage is not yet complete across all models.
