---
schema_version: '2.1'
id: PMC-6323939
kind: solved_problem
title: 'PANTHER version 14: more genomes, a new PANTHER GO-slim and improvements in
  enrichment analysis tools'
year: 2018
streams:
- biology-genetics
solved_by: Human
epistemic_status: benchmark
distillation_status: trusted
source_tier: A
license: cc-by
source_sha256: c220b3bef717096370229a913e4948b73c21c3e510b56c1e066a7df09475d451
one_sentence_insight: PANTHER v14 quadrupled its GO-slim, replaced legacy annotations
  with expert-curated phylogenetic annotations, and switched to Fisher's exact test
  with FDR correction, enabling analysis of 900+ genomes with less conservative enrichment
  results.
the_trick: A two-stage GO-slim construction rule selects only GO terms annotated on
  more than five phylogenetic tree branches (counting descendants via is_a and part_of
  relations), then closes the set under common ancestors to guarantee full traceability
  to the ontology root. This deterministic filter transforms 8759 raw curated terms
  into a coherent, non-redundant slim that is over four times larger than the previous
  655-term version while remaining structurally sound.
counterfactual: Without the expanded GO-slim and phylogenetic annotation pipeline,
  PANTHER would have retained only 655 function terms, failing to represent the 8759
  distinct GO terms actually used during manual curation across 5500+ families. Users
  would have remained limited to 104 genomes with overly conservative Bonferroni corrections
  masking biologically significant enrichment results.
enabling_conditions:
- Expert biocurators in the GO Phylogenetic Annotation project mapping GO terms onto
  specific branches of PANTHER family trees
- Collaboration with Ensembl Compara/TreeFam to identify and recluster 228 families
  with poor multiple sequence alignments
- Quest for Orthologs Consortium and Phylogenes project partnerships supplying 28
  new genomes including tripled plant coverage
- UniProt Reference Proteome database providing pre-scored HMM classifications for
  800+ additional genomes with >4000 protein-coding genes
- Availability of Fisher's exact test and Benjamini-Hochberg FDR as established statistical
  alternatives to binomial + Bonferroni
problem_structure:
  objects: Phylogenetic gene family trees, Gene Ontology DAG (directed acyclic graph
    with is_a and part_of relations), protein family HMM profiles, genome-wide gene
    sets, and statistical enrichment test frameworks.
  unknown: The optimal set of GO-slim terms that balances coverage of curated annotations
    against redundancy, the correct genome-to-family assignment map, and the appropriate
    statistical correction for ontology-structured multiple testing.
  constraints: GO-slim terms must be traceable to the ontology root via common-ancestor
    closure; family boundaries must reflect alignment quality (core alignment length
    and member fraction); enrichment tests must account for class-subclass dependencies
    in ontologies that violate independence assumptions of Bonferroni correction.
  objective: Maximize functional annotation coverage and genome support while maintaining
    statistical validity of enrichment results and phylogenetic tree quality.
  regime: Large-scale comparative genomics regime with hundreds of genomes, thousands
    of protein families, and tens of thousands of GO terms, where multiple testing
    burden and ontology structure dominate statistical behavior.
  invariants: The GO ontology DAG structure (is_a and part_of relations) is fixed;
    phylogenetic tree topology constrains which branches can share annotations; family
    membership is determined by sequence alignment quality thresholds.
failed_attempts:
- approach: Static manually curated GO-slim of 655 terms
  operator_class: prior_heuristic
  failure_class: expressiveness_bottleneck
  why_it_failed: The legacy GO-slim of 655 terms was a static, manually curated subset
    that had not kept pace with the much richer phylogenetic annotations being produced
    by expert biocurators who used 8759 distinct GO terms across over 5500 manually
    curated families, creating a massive mismatch between the slim and the full annotation
    set.
  span: s:012
- approach: Low-quality multiple sequence alignments for highly diverse protein families
  operator_class: prior_heuristic
  failure_class: ill_conditioning
  why_it_failed: Many PANTHER protein families had low-quality multiple sequence alignments
    because they were highly diverse in sequence and/or domain structure, which degraded
    tree inference quality; 228 families were identified where either over 50% of
    members did not align to the retained core, or the core alignment was shorter
    than 100 columns while the total alignment was at least 4 times larger.
  span: s:009
- approach: Bonferroni correction for multiple testing in enrichment analysis
  operator_class: prior_heuristic
  failure_class: asymptotic_or_regime_breakdown
  why_it_failed: The Bonferroni correction assumes independent tests, but PANTHER's
    ontologies contain many class-subclass relations that violate this independence
    assumption, making the correction overly conservative and potentially masking
    biologically significant enrichment results.
  span: s:022
- approach: Binomial test as default statistical method for enrichment
  operator_class: prior_heuristic
  failure_class: asymptotic_or_regime_breakdown
  why_it_failed: The binomial test was less accurate than Fisher's exact test (hypergeometric
    distribution) for smaller gene lists, leading to unreliable enrichment results
    in the regime where gene lists are short.
  span: s:022
- approach: Limited genome support restricted to phylogenetic tree genomes only
  operator_class: prior_heuristic
  failure_class: expressiveness_bottleneck
  why_it_failed: Users could only analyze genomes present in the phylogenetic trees
    (104 genomes), and the downloadable software for analyzing genomes outside those
    trees was difficult to use for those with limited computational expertise, severely
    restricting the scope of comparative analyses.
  span: s:018
operator_interface:
  requires:
  - A hierarchical ontology with typed parent-child relations (e.g. is_a, part_of)
  - A set of elements annotated onto branches of a phylogenetic or classification
    tree
  - A frequency or usage count per ontology term across annotated branches
  - A pre-existing classification system (e.g. HMM profiles) applicable to new elements
  produces:
  - A reduced but traceable ontology subset closed under ancestor relations
  - A less conservative multiple-testing correction calibrated to ontology dependency
    structure
  - Expanded coverage of the classification space beyond the original curated set
  conflicts_with:
  - When the underlying classification boundaries are poorly drawn, enrichment results
    inherit those errors
  - When ontology terms are used on fewer branches than the threshold, they are excluded
    even if biologically critical
operator_card:
  operator_class: renormalization_or_coarse_graining
  abstract_form: 'Coarsen a high-resolution hierarchical structure by selecting elements
    exceeding a usage-frequency threshold, then close the selected set under ancestor
    relations to preserve traceability to the root, and simultaneously relax the statistical
    correction from a conservative to a liberal regime to match the dependency structure
    of the hierarchy.

    '
  before_state: 'A fine-grained hierarchical ontology with thousands of annotated
    terms, a coarse static subset used for classification, a small set of supported
    elements, and a conservative multiple-testing correction (Bonferroni) that assumes
    independence among non-independent tests.

    '
  obstacle: 'The coarse subset is orders of magnitude smaller than the full annotation
    set, creating a granularity mismatch; the conservative correction over-corrects
    due to class-subclass dependencies in the ontology; and the element coverage is
    too narrow to support general analysis.

    '
  transformation: '(1) Select ontology terms whose branch-usage count exceeds a threshold
    T. (2) Close the selected set under ancestor relations (add all common ancestors
    of selected terms). (3) Replace legacy annotations with tree-branch-mapped annotations
    enabling function propagation. (4) Swap the multiple-testing correction from Bonferroni
    to Benjamini-Hochberg FDR. (5) Pre-score new elements against existing classification
    profiles to expand coverage without re-running inference.

    '
  invariant_exploited: 'The ancestor-closure property of the hierarchy guarantees
    that any selected term''s full path to the root is preserved, so the coarse-grained
    subset remains a valid, traceable sub-ontology; the ontology''s class-subclass
    dependency structure violates the independence assumption of Bonferroni, justifying
    a less conservative FDR correction.

    '
  cost_paid: 'The threshold T introduces a hard cutoff that excludes low-frequency
    but potentially critical terms; pre-scoring new elements against fixed HMM profiles
    assumes classification quality is stable and does not adapt to novel element types;
    the FDR correction, while less conservative, still depends on the quality of the
    underlying classifications and annotations.

    '
  preconditions:
  - A hierarchical ontology with well-defined typed parent-child relations
  - Branch-level annotation data with usage counts per ontology term
  - A pre-existing classification system (e.g. profile HMMs) applicable to new elements
  - Ontology dependency structure that violates independence assumptions of conservative
    corrections
  failure_modes:
  - Terms used on fewer than T branches are excluded even if biologically essential
    (threshold sensitivity)
  - If the underlying classification boundaries are poorly drawn, the coarse-grained
    ontology inherits and amplifies those errors
  - Pre-scored classification of new elements fails for elements outside the original
    classification domain or below a minimum size threshold
  - Ancestor-closure may reintroduce a large number of terms if the selected set is
    highly dispersed in the hierarchy, partially defeating the coarsening goal
sources:
- id: PMC-6323939
  title: 'PANTHER version 14: more genomes, a new PANTHER GO-slim and improvements
    in enrichment analysis tools'
  url: https://doi.org/10.1093/nar/gky1038
solves:
- P-panther-version-14-more-genomes-a-new-panther-go-slim-an
uses:
- threshold-based-element-selection
- ancestor-closure-completion
- conservative-to-liberal-correction-swap
- precomputed-classification-expansion
breaks_obstacle:
- annotation-granularity-mismatch
- overly-conservative-multiple-testing
- coverage-scarcity-in-classification-space
depends_on: []
combines_with: []
provenance:
  memory_snapshot_sha: 53b8cb370605
  domain_engineer:
    role: eng-13
    exec_on: eng-07
    box: BoxB
    port: '19007'
    tok_s: 69.73
  clarity_editor:
    role: eng-08
    exec_on: eng-01
    box: BoxA
  operator_normalizer:
    role: eng-10
    exec_on: eng-07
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

- **One-Sentence Insight:** PANTHER version 14 dramatically expanded its GO-slim to over four times as many Gene Ontology terms, replaced legacy annotations with phylogenetic annotations from expert biocurators, and switched enrichment analysis defaults from Bonferroni correction to Benjamini-Hochberg FDR, enabling analysis of over 900 different genomes with more accurate and less conservative statistical testing [s:002][s:022].
- **The Trick:** The key trick is a two-stage GO-slim construction: first select only GO terms used to annotate more than five different tree branches (counting descendants via `is_a` and `part_of` relations), then add any GO terms that are common ancestors of two or more selected terms, ensuring full traceability to the ontology root [s:014].
- **Counterfactual:** Without the expanded GO-slim and phylogenetic annotation pipeline, PANTHER would have retained only 655 distinct function terms (as in versions 9.0–13.1), failing to represent the 8759 distinct GO terms actually used during manual curation, and users would have remained limited to 104 genomes with overly conservative Bonferroni corrections masking biologically significant results [s:004][s:005][s:012][s:022].

## 1. What Was the Problem?

PANTHER's evolutionary and functional classification of genes faced three compounding problems by version 13.1. First, phylogenetic tree coverage was insufficient: only 131 genomes were represented, with prokaryotic sampling particularly low compared to eukaryotes, and plant genomes severely underrepresented [s:007][s:018]. Second, the PANTHER GO-slim was too narrow—containing only 655 distinct function terms—while expert biocurators in the GO Phylogenetic Annotation project were actually using 8759 distinct GO terms across over 5500 manually curated families, creating a massive mismatch between the slim and the full annotation set [s:004][s:012][s:014]. Third, the enrichment analysis tools were limited: users could only analyze genomes present in the phylogenetic trees (104 genomes), the default statistical test (binomial) was less accurate for smaller gene lists, and the Bonferroni correction for multiple testing was too conservative given the many class-subclass relations in the ontologies, potentially masking biologically significant results [s:005][s:018][s:021][s:022].

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)

The real bottleneck was threefold. On the phylogenetic side, many PANTHER protein families had low-quality multiple sequence alignments because they were highly diverse in sequence and/or domain structure, which degraded tree inference quality; the Ensembl Compara/TreeFam collaboration identified 228 families with poor alignments where either over 50% of members did not align to the retained core, or the core alignment was shorter than 100 columns while the total alignment was at least 4 times larger [s:009]. On the functional annotation side, the legacy GO-slim of 655 terms was a static, manually curated subset that had not kept pace with the much richer phylogenetic annotations being produced by expert biocurators who used 8759 distinct GO terms [s:012][s:014]. On the tooling side, the downloadable software for analyzing genomes outside the phylogenetic trees was difficult to use for those with limited computational expertise, and the statistical defaults (binomial test + Bonferroni correction) were poorly suited to the ontology structure: Bonferroni assumes independent tests, but PANTHER's ontologies contain many class-subclass relations, making the correction overly conservative [s:018][s:022].

## 3. What Solution Worked

PANTHER version 14 addressed each bottleneck with targeted solutions. For phylogenetic coverage, 28 new genomes were added (an almost 30% increase), including three bacteria, one archaeon, leech, red flour beetle, gar, Japanese rice fish, and—through collaboration with the Phylogenes project—tripled the number of plant genomes [s:007][s:008]. For functional annotation, a completely new PANTHER GO-slim was constructed by selecting GO terms used on more than five tree branches and adding their common ancestors, yielding over four times as many terms as before [s:002][s:014]. All legacy annotations were replaced by phylogenetic annotations from the GO Phylogenetic Annotation project, where expert biocurators map GO terms onto specific branches of PANTHER family trees [s:012]. For tooling, over 800 additional genomes (all UniProt Reference Proteomes with more than 4000 protein-coding genes) were supported via pre-scored HMM classifications, the default statistical test was switched to Fisher's exact test (hypergeometric distribution), and the default correction was changed to Benjamini-Hochberg FDR [s:005][s:019][s:022]. The PANTHER Protein Class hierarchy for proteases was also aligned with the MEROPS database [s:016].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)

1. **Expand phylogenetic tree coverage:** 28 genomes were added in collaboration with the Quest for Orthologs Consortium and Phylogenes project, tripling plant genomes and adding key outgroups (leech as basal protostome, red flour beetle as outgroup insect, gar as basal ray-finned fish diverging prior to the teleost-specific whole genome duplication) [s:007][s:008].
2. **Refine family boundaries:** The Ensembl Compara/TreeFam team identified 228 families with poor alignments using two criteria (>50% non-core members, or core <100 columns with total alignment ≥4× core length), and these were reclustered into smaller, more closely related sequence families [s:009].
3. **Construct new GO-slim:** Select GO terms used on >5 tree branches (counting descendants via `is_a` and `part_of`), then add common ancestors of selected terms to ensure root traceability, producing over four times as many terms as the previous 655-term slim [s:014][s:002].
4. **Replace legacy annotations:** All legacy GO-slim annotations were replaced by phylogenetic annotations from the GO Phylogenetic Annotation project, where biocurators map GO terms to specific ancestral branches on PANTHER family trees, enabling function propagation to unannotated descendants [s:012].
5. **Align protease classification with MEROPS:** The PANTHER Protein Class hierarchy for proteases was restructured to match MEROPS upper-level classes, and all PANTHER protease families were mapped to MEROPS families [s:016].
6. **Expand genome support:** Over 800 additional genomes (UniProt Reference Proteomes with >4000 protein-coding genes) were pre-scored against PANTHER HMMs and stored in the database, enabling seamless web-based analysis [s:019].
7. **Update statistical defaults:** Switched from binomial to Fisher's exact test (hypergeometric distribution, more accurate for smaller gene lists) and from Bonferroni to Benjamini-Hochberg FDR correction (less conservative given ontology class-subclass dependencies) [s:022].

## 5. Concrete Walkthrough / Core Equation

The GO-slim construction rule from [s:014] can be expressed as a deterministic set operation: given a set of GO terms annotated on tree branches, select those used on more than a threshold number of branches, then close under common ancestors. We verify this with a small fixed example. `[d:toy_check]`

```python
# [d:toy_check]
# GO-slim selection: terms used on >5 branches are selected,
# then common ancestors of selected terms are added.
# Simulate with a small toy ontology graph.

# Toy GO graph: root -> A, root -> B, A -> C, A -> D, B -> D
# Branch usage counts (how many tree branches each term annotates):
branch_counts = {"root": 10, "A": 7, "B": 3, "C": 8, "D": 6}

# Step 1: Select terms used on more than 5 branches
threshold = 5
selected = {t for t, c in branch_counts.items() if c > threshold}
# selected = {"root", "A", "C", "D"}  (B has count 3, excluded)

# Step 2: Add common ancestors of selected terms
# In this toy graph, ancestors of C and D are A and root (already selected).
# Ancestors of A are root (already selected).
# No new terms needed — all ancestors already in selected.
ancestors = {"C": {"A", "root"}, "D": {"A", "root"}, "A": {"root"}, "root": set()}
closure = set(selected)
for term in selected:
    closure.update(ancestors.get(term, set()))

assert selected == {"root", "A", "C", "D"}
assert closure == {"root", "A", "C", "D"}
assert "B" not in closure  # B was not selected and is not an ancestor of selected terms
```

## 6. Verification & Where It Breaks

The improvements are verified through several concrete benchmarks. The new GO-slim contains over four times as many Gene Ontology terms as the previous version (up from 655 terms in versions 9.0–13.1) [s:002][s:004]. Over 5500 families have been manually curated using 8759 distinct GO terms as of October 2018 [s:012]. The number of supported genomes expanded from 104 to over 900 [s:005]. The 28 new genomes represent an almost 30% increase in phylogenetic tree coverage [s:007]. The 228 families with poor alignments were identified and reclustered [s:009]. However, the approach has clear limitations: prokaryotic sampling remains low compared to eukaryotes [s:007], many newly added plant genomes are polyploid which complicates gene tree inference [s:007], and the pre-scored HMM approach for the 800+ additional genomes relies on UniProtKB identifiers, meaning genomes without UniProt Reference Proteome entries (or with fewer than 4000 protein-coding genes) are not supported [s:019]. The Fisher's exact test with FDR correction, while less conservative than Bonferroni, still depends on the quality of the underlying family classifications and GO annotations—if family boundaries are poorly drawn or annotations are incomplete, enrichment results will reflect those errors [s:009][s:012].
