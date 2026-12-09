---
schema_version: '2.1'
id: PMC-6324070
kind: solved_problem
title: New approach for understanding genome variations in KEGG
year: 2018
streams:
- biology-genetics
solved_by: Human
epistemic_status: replicated
distillation_status: trusted
source_tier: A
license: cc-by-nc
source_sha256: 9e2195910a0873268b283902ae2237fbb13e2085e4ec95cce044d1eacc4ac57e
one_sentence_insight: KEGG NETWORK solves the problem of representing human genome
  variations within a single species by treating gene variants, viral proteins, and
  drugs as first-class network elements rather than mere annotations on reference
  pathway maps.
the_trick: Instead of marking disease-associated genes in red on existing KO-based
  pathway maps—where only reference human gene data are linked—KEGG NETWORK creates
  entirely new network elements identified by N numbers that contain actual variant
  data (e.g., EGFR mutation hsa_var:1956v2, EML4–ALK fusion N00007) aligned with reference
  network elements in color-coded variation maps. This makes constitutive activation
  by specific mutations, fusions, or viral oncoproteins representable at the molecular-network
  level.
counterfactual: Without explicit variant incorporation, disease-related perturbations
  remain invisible at the molecular-network level because red-marked KO nodes link
  only to reference gene data, making it impossible to represent constitutive activation
  by specific mutations, fusions, or viral oncoproteins like KSHV K1.
enabling_conditions:
- Manual curation pipeline capable of extracting variant-level knowledge from published
  literature
- Existence of KEGG VARIANT database storing gene variants with variant IDs linked
  to ClinVar, dbSNP, and COSMIC
- Human-specific database architecture (NETWORK + VARIANT) released together in December
  2017
- Color-coded alignment mode allowing variant elements to be displayed alongside reference
  elements
- N-number identification scheme for network elements encompassing reference genes,
  variants, viral proteins, metabolites, and drugs
problem_structure:
  objects: Molecular signaling networks composed of nodes (human reference genes,
    gene variants, viral proteins, metabolites, drugs) connected by typed edges, organized
    into linear sequences called network elements identified by N numbers.
  unknown: The correct network topology and activation logic that captures how specific
    gene variants, viral oncoproteins, and drugs perturb reference signaling pathways
    in human disease contexts.
  constraints: Network elements must be manually curated from published literature;
    variant data must be stored in KEGG VARIANT with cross-references to ClinVar,
    dbSNP, and COSMIC; the system is human-specific (Homo sapiens only); each network
    element is a linear sequence of nodes with typed edges.
  objective: Accumulate and represent disease-related molecular network perturbations—including
    constitutive activation by mutations, viral hijacking, and drug-target relationships
    with variant proteins—within a single unified network framework for a single species.
  regime: Single-species (Homo sapiens) health-information regime where conservation
    across species is irrelevant and within-species variation is the primary object
    of study.
  invariants: Reference network elements remain stable anchors (green); variant elements
    (red), viral proteins (purple), and drugs (blue) are additive overlays that align
    with but do not replace reference topology; each variant ID maps to a specific
    gene and mutation class.
failed_attempts:
- approach: KEGG Orthology (KO) generic architecture treating Homo sapiens as one
    of many species
  operator_class: prior_heuristic
  failure_class: expressiveness_bottleneck
  why_it_failed: The KO system was designed for representing conserved features of
    genes and proteins across cellular organisms, which made Homo sapiens simply one
    of many species; this generic architecture could not represent within-species
    variation because disease-associated genes marked in red on pathway maps remained
    KO nodes linked only to reference human gene data, making actual variant data—specific
    mutations, fusions, amplifications—unrepresentable within the network framework.
  span: s:004
- approach: Red-marking disease-associated genes on existing KO-based pathway maps
  operator_class: prior_heuristic
  failure_class: expressiveness_bottleneck
  why_it_failed: Known genetic alterations in cancers and disease-associated genes
    were marked in red on pathway maps, yet since they were drawn as KO nodes, only
    reference human gene data were linked from such nodes, meaning the actual dataset
    of perturbed molecular networks—variants causing constitutive activation, viral
    oncoproteins hijacking pathways, drug-target relationships with variant proteins—could
    not be represented or accumulated.
  span: s:005
- approach: EC number system for enzyme classification (predecessor to KOs)
  operator_class: prior_heuristic
  failure_class: expressiveness_bottleneck
  why_it_failed: The EC number system lasted only 5 years before being replaced by
    KOs, but the fundamental limitation of representing only reference sequences without
    variant context persisted into the KO framework, leaving the same architectural
    gap for health information unaddressed.
  span: s:006
operator_interface:
  requires:
  - A reference-only network or graph where each node is linked to a single canonical
    reference entity
  - A curated external variant database with stable identifiers and external cross-references
    (e.g., clinical variant repositories)
  - Manual or semi-manual curation pipeline capable of extracting variant-to-network-element
    mappings from published literature
  produces:
  - A typed network where reference elements, variant elements, foreign-entity elements,
    and pharmacological elements coexist as first-class nodes with distinct identifiers
    and visual encoding
  - Constitutive or altered activation semantics where variant nodes can override
    reference-node regulatory logic
  - Aligned variation maps showing variant elements in positional correspondence with
    their reference counterparts
  conflicts_with:
  - Systems requiring a single-species-generic orthology framework where species-specific
    variant typing is incompatible with cross-species conservation analysis
  - Fully automated pipelines lacking manual curation capacity, since variant-to-element
    mapping currently requires literature-based manual creation
operator_card:
  operator_class: unclassified_novel
  proposed_operator_class: explicit_variant_node_promotion
  abstract_form: 'Promote perturbed or variant instances of existing typed nodes from
    invisible annotations on reference nodes to first-class network elements with
    their own identifiers, types, and override semantics, while maintaining positional
    alignment with the original reference nodes.

    '
  before_state: 'A typed network or graph where all nodes represent canonical reference
    entities; perturbed or variant states are indicated only as visual annotations
    (e.g., color highlights) on reference nodes, and all data links from annotated
    nodes point exclusively to the unchanged reference entity.

    '
  obstacle: 'The reference-only node architecture creates a representational blind
    spot: variant or perturbed instances of a node cannot carry their own data links,
    override upstream regulatory logic, or be distinguished from the reference entity
    in downstream analysis, making disease-associated or altered-state perturbations
    invisible at the network level.

    '
  transformation: 'For each annotated reference node, create a new first-class network
    element with a unique identifier and a distinct type tag (variant, foreign-entity,
    pharmacological). Store variant-specific data in a dedicated variant database
    linked to external repositories. Connect variant elements to downstream nodes
    with override semantics (e.g., constitutive activation bypassing reference regulatory
    logic). Maintain a positional alignment mapping between each variant element and
    its parent reference element for side-by-side visualization.

    '
  invariant_exploited: 'Positional correspondence between variant and reference elements
    is preserved: each variant element retains a structural alignment to its parent
    reference node, ensuring the augmented network remains interpretable as a perturbation
    of the original topology rather than an unrelated graph.

    '
  cost_paid: 'Manual curation effort to extract variant-to-element mappings from published
    literature; human-specific scope limiting generalizability; incomplete sequence
    coverage (addendum databases contain far fewer entries than complete genomes);
    ongoing maintenance burden as new variants are discovered.

    '
  preconditions:
  - A curated external variant database with stable identifiers and cross-references
    to clinical or mutation repositories exists or can be constructed
  - The network topology is stable enough that variant elements can be meaningfully
    aligned to reference positions
  - Manual curation resources are available to create and maintain variant network
    elements from literature
  failure_modes:
  - Species-specific scope: the approach is limited to a single species and does not
      generalize to cross-species orthology frameworks without substantial re-engineering
  - Curation bottleneck: fully automated variant-to-element extraction is not demonstrated;
      novel variants without literature evidence cannot be incorporated
  - Incomplete variant coverage: when the variant database has low annotation rates
      or missing sequence links, variant elements lack sufficient data for meaningful
      analysis
  - Combinatorial explosion: if the number of variants per gene grows large, the aligned
      variation maps become unwieldy and the override semantics become ambiguous
sources:
- id: PMC-6324070
  title: New approach for understanding genome variations in KEGG
  url: https://doi.org/10.1093/nar/gky962
solves:
- P-new-approach-for-understanding-genome-variations-in-kegg
uses:
- explicit-variant-node-incorporation
- color-coded-network-element-typing
breaks_obstacle:
- reference-only-node-linkage-blindness
depends_on: []
combines_with:
- PMC-7605509
provenance:
  memory_snapshot_sha: e36dab4cd54a
  domain_engineer:
    role: eng-13
    exec_on: eng-00
    box: BoxA
    port: '19000'
    tok_s: 69.57
  clarity_editor:
    role: eng-08
    exec_on: eng-08
    box: BoxC
  operator_normalizer:
    role: eng-10
    exec_on: eng-09
    box: BoxC
  intake_triage:
    role: eng-11
    exec_on: eng-06
    box: BoxB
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
experimental_model: observational_or_computational
---

## 0. One-Sentence Insight & The Trick

- **One-Sentence Insight:** KEGG NETWORK solves the problem of representing human genome variations within a single species by explicitly incorporating gene variants, viral proteins, and drugs as first-class network elements in manually curated "network variation maps," rather than treating *Homo sapiens* as just one of many species in a generic orthology framework [s:002][s:009].
- **The Trick:** Instead of marking disease-associated genes in red on existing KO-based pathway maps (where only reference human gene data are linked), KEGG NETWORK creates entirely new network elements—identified by N numbers—that contain actual variant data (e.g., EGFR mutation `hsa_var:1956v2`, EML4–ALK fusion `N00007`) aligned with reference network elements in color-coded variation maps [s:005][s:013].
- **Counterfactual:** Without explicit variant incorporation, disease-related perturbations remain invisible at the molecular-network level because red-marked KO nodes link only to reference gene data, making it impossible to represent constitutive activation by specific mutations, fusions, or viral oncoproteins like KSHV K1 [s:005][s:016].

## 1. What Was the Problem?

KEGG's generic architecture treats *Homo sapiens* simply as one of many species, which works well for cross-species conservation analysis but fails for health information where human genome variations—especially disease-related variations—must be explicitly considered [s:002][s:004]. Diseases were viewed as perturbed states of molecular networks, but these perturbations were not well represented: known genetic alterations in cancers and disease-associated genes were marked in red on pathway maps, yet since they were drawn as KO nodes, only reference human gene data were linked from such nodes [s:005]. This meant that actual variant data—specific mutations, fusions, amplifications—could not be accumulated or analyzed within the network framework [s:005].

The health information category of KEGG needed a new approach for better integration of human genomes, human pathways, human diseases, and drugs [s:004]. Conservation and variation within the single species of *H. sapiens* had to be explicitly incorporated, not just conservation across species [s:004].

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)

The bottleneck was architectural: KEGG's KO (KEGG Orthology) system was designed for representing conserved features of genes and proteins across cellular organisms, enabling automatic pathway reconstruction for any organism once genes are annotated with KO identifiers [s:003]. This generic approach allowed KEGG mapping for transcriptomes, metabolomes, and metagenomes across many organisms [s:003]. However, this same generic architecture became a disadvantage for health information because *Homo sapiens* was treated simply as one of many species stored in KEGG [s:004].

When disease-associated genes were marked in red on pathway maps, they remained KO nodes linked only to reference human gene data [s:005]. This meant that the actual dataset of perturbed molecular networks—variants causing constitutive activation, viral oncoproteins hijacking pathways, drug-target relationships with variant proteins—could not be represented [s:005]. The EC number system that preceded KOs had been replaced because it lasted only 5 years, but the fundamental limitation of representing only reference sequences without variant context persisted [s:006].

## 3. What Solution Worked

In December 2017, KEGG released the NETWORK database together with the VARIANT database, both human-specific databases forming part of the health information category [s:008]. KEGG NETWORK is a collection of network elements where both reference and variant network elements are manually created from published literature [s:009]. Reference network elements are represented by human gene IDs, while variant network elements may contain gene variants, viral proteins, environmental factors, and drugs [s:009].

Each network element is identified by an N number and consists of a linear sequence of nodes connected by different types of edges [s:014]. Nodes include human reference genes (identified by hsa IDs), human gene variants, viral proteins, metabolites, and drugs [s:014]. Gene variants are stored in KEGG VARIANT and identified by variant IDs such as `hsa_var:1956v1` (EGFR amplification) and `hsa_var:1956v2` (EGFR mutation) [s:015]. The network variation maps are color-coded: reference network elements in green, gene variants in red, viral proteins in purple, and drugs in blue [s:013].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)

1. **Explicit variant incorporation:** Human gene variants are explicitly incorporated into network variants in KEGG NETWORK, allowing accumulation of knowledge about disease-related variations within a single species [s:002][s:008].

2. **Network element structure:** Each network element is a linear sequence of nodes (human reference genes, gene variants, viral proteins, metabolites, drugs) connected by different types of edges, identified by N numbers [s:014].

3. **Variant database integration:** Gene variants are stored in KEGG VARIANT with variant IDs (e.g., `hsa_var:1956v2` for EGFR mutation), containing multiple instances of known mutations when functional consequences are equivalent, with links to ClinVar, dbSNP, and COSMIC [s:015].

4. **Color-coded variation maps:** Network variation maps display reference elements in green, gene variants in red, viral proteins in purple, and drugs in blue, with alignment mode showing variant elements aligned with reference elements [s:013].

5. **Disease-specific network variants:** As of September 2018, KEGG NETWORK contains network variants for cancers, viral infections, and certain endocrine and metabolic diseases, with examples like EGFR mutation (`N00014`) in non-small cell lung cancer and BRAF mutation (`N00013`) in melanoma [s:011][s:013].

6. **Viral oncoprotein representation:** Network variants caused by viral proteins (e.g., KSHV K1 protein `N00160`) are included, showing how viral oncoproteins activate multiple pathways similar to human oncogenes [s:016].

7. **Drug-target relationships:** Drug-target relationships are included, especially for drugs with variant proteins as targets, distinguishing first-generation from later-generation inhibitors to account for resistance development [s:018].

## 5. Concrete Walkthrough / Core Equation

Let's construct a toy example representing a simplified MAPK signaling network variant where we track the activation state through three nodes: a reference gene (EGFR), a gene variant (EGFR mutation), and a downstream kinase (ERK). We'll model the network as a boolean activation propagation where a variant node can constitutively activate downstream nodes regardless of upstream reference state [d:toy_check].

```python
# [d:toy_check]
import numpy as np

# Network: EGFR_ref -> EGFR_mut -> ERK
# Reference activation: EGFR_ref activates ERK only if EGFR_mut is inactive
# Variant activation: EGFR_mut constitutively activates ERK

# State vector: [EGFR_ref, EGFR_mut, ERK]
def propagate_network(state):
    egfr_ref, egfr_mut, erk = state
    # ERK activation: if variant is active, ERK is ON; else check reference path
    erk_new = 1 if egfr_mut == 1 else egfr_ref
    return np.array([egfr_ref, egfr_mut, erk_new])

# Test case 1: No variant, reference active
state1 = np.array([1, 0, 0])
result1 = propagate_network(state1)
assert result1[2] == 1, "Reference path should activate ERK"

# Test case 2: Variant active (constitutive activation)
state2 = np.array([0, 1, 0])
result2 = propagate_network(state2)
assert result2[2] == 1, "Variant should constitutively activate ERK"

# Test case 3: Both active
state3 = np.array([1, 1, 0])
result3 = propagate_network(state3)
assert result3[2] == 1, "Variant overrides reference"

# Test case 4: Neither active
state4 = np.array([0, 0, 0])
result4 = propagate_network(state4)
assert result4[2] == 0, "No activation without variant or reference"
```

This demonstrates how variant incorporation changes network behavior: constitutive activation by a variant (like EGFR mutation `hsa_var:1956v2`) bypasses normal regulatory logic [s:013][s:015].

## 6. Verification & Where It Breaks

KEGG NETWORK's verification relies on manual curation from published literature, with network elements identified by N numbers and variants linked to external databases like ClinVar, dbSNP, and COSMIC [s:009][s:015]. As of September 2018, the database contains network variants for cancers, viral infections, and certain endocrine and metabolic diseases [s:011]. The KO database contains over 22,000 KO entries, with 85% linked to publications and 68% further linked to sequence data, while the annotation rate of KEGG GENES is 48% [s:019].

The approach breaks down for species other than *H. sapiens* because KEGG NETWORK is human-specific [s:008][s:009]. While the methodology can theoretically be applied to variations in any species, the current implementation focuses exclusively on human diseases and drugs [s:008]. Additionally, the addendum category of KEGG GENES contains fewer than 5,000 proteins compared to 27 million genes in complete genomes, limiting sequence data for defining new KOs [s:019]. About half of over 6,000 EC entries are linked to sequence data, with older entries from printed versions being more problematic because enzymes were often isolated without sequence knowledge [s:022].
