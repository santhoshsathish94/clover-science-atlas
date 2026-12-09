---
schema_version: '2.1'
id: PMC-6519457
kind: solved_problem
title: Protocol Update for large-scale genome and gene function analysis with the PANTHER classification
  system (v.14.0)
year: 2019
streams:
- biology-genetics
solved_by: Human
epistemic_status: benchmark
distillation_status: trusted
source_tier: A
license: OA-Verified
source_sha256: 6f8fcad627a047baa94f000107d8fca4fd92ea14bfc9bddba89060d17088c2f9
raw_observation:
  what_was_getting_in_the_way: Researchers analyzing large-scale genome-wide data needed to map their
    gene lists to functional annotations, but PANTHER only covered 131 complete genomes, and adding new
    genomes required downloading a scoring tool to map genes to hidden Markov models—a major obstacle
    for bench scientists not trained in bioinformatics [s:010].
  what_changed: The authors pre-calculated PANTHER HMM hits for all genes in 877 additional Reference
    Proteome genomes, stored results in PANTHER Generic Mapping file format, and added support for VCF
    files to analyze genetic variant data from GWAS and sequencing experiments [s:010][s:007].
  what_moved: Genome coverage expanded from 131 to 1,008 organisms; statistical testing upgraded from
    Binomial with Bonferroni correction to Fisher's Exact test with Benjamini-Hochberg FDR correction
    as default; GO annotations now incorporate manually curated phylogenetic annotations on ancestral
    nodes [s:010][s:008][s:005].
one_sentence_insight: Pre-computing HMM mappings for additional genomes and integrating curated phylogenetic
  annotations eliminated the bioinformatics barrier while improving statistical rigor [s:010][s:005][s:008].
the_trick: Shift the computational burden from users to the database by pre-calculating and storing HMM
  hits for 877 additional genomes, then let users simply convert gene IDs to UniProtKB identifiers and
  upload [s:010]. This eliminates the need for users to download and run HMM scoring tools locally, which
  was the primary obstacle for non-bioinformaticians. The pre-computed mappings are stored in PANTHER
  Generic Mapping file format, making them directly accessible through the web interface without any local
  computation.
counterfactual: Without pre-computed mappings, researchers would still need to download and run HMM scoring
  tools locally, maintaining the barrier that prevented adoption by non-bioinformaticians [s:010]. The
  tool would remain confined to computational biologists rather than serving the broader bench-science
  community.
enabling_conditions:
- Collaboration with InterPro and UniProt Reference Proteomes to obtain genome sequences for pre-computation
  [s:010]
- Existence of a standardized mapping file format (PANTHER Generic Mapping) to store pre-computed HMM
  hits [s:010]
- UniProt ID Mapping service available to translate user gene identifiers to PANTHER internal identifiers
  [s:030]
- Manual curation effort to annotate ancestral nodes on PANTHER phylogenetic trees with GO terms [s:005]
problem_structure:
  objects: Sets of gene or protein identifiers from a query organism, a reference genome database of gene
    families with hidden Markov models, Gene Ontology annotations, pathway memberships, and optionally
    numerical measurement values per gene (e.g., expression levels or variant counts).
  unknown: The functional classification and statistical enrichment of each query gene across Gene Ontology
    categories and pathways, plus the significance (fold enrichment, P-value, Q-value) of each category
    relative to a reference background.
  constraints: Gene identifiers must be mappable to PANTHER internal IDs via UniProt; for VCF inputs,
    variants must fall within a gene region or a user-specified flanking region (default 20Kb); multiple
    variants in the same gene are counted only once; statistical enrichment tests require a second column
    of numerical values.
  objective: Identify which functional categories are statistically overrepresented in the query gene
    list relative to a reference list, with controlled false discovery rate, and report fold enrichment
    with significance measures.
  regime: 'Genome-scale analysis regime: hundreds to thousands of genes per query, hundreds of functional
    categories per organism, spanning up to 1,008 organisms with varying genome completeness and annotation
    quality.'
  invariants: Each gene maps to at most one PANTHER family and subfamily; phylogenetic tree topology is
    fixed once curated; GO annotations on ancestral nodes propagate deterministically to all leaf descendants;
    fold enrichment is always the ratio of observed to expected counts under proportional expectation
    from the reference list.
failed_attempts:
- approach: Requiring users to download and run a local HMM scoring tool to map genes from new genomes
    to PANTHER hidden Markov models
  operator_class: prior_heuristic
  failure_class: expressiveness_bottleneck
  why_it_failed: This requirement proved to be a major obstacle for researchers who were not highly trained
    in bioinformatics applications, effectively limiting PANTHER's use to computational biologists and
    preventing adoption by the broader bench-science community [s:010].
  span: s:010
- approach: Using Binomial distribution tests with Bonferroni correction for overrepresentation testing
  operator_class: prior_heuristic
  failure_class: expressiveness_bottleneck
  why_it_failed: The statistical methods used for overrepresentation testing relied on Binomial distribution
    tests with Bonferroni correction, which did not meet current field standards for multiple testing
    correction and false discovery rate control [s:008].
  span: s:008
- approach: Relying solely on experimental annotations on leaf descendants without incorporating manually
    curated phylogenetic annotations on ancestral nodes
  operator_class: prior_heuristic
  failure_class: expressiveness_bottleneck
  why_it_failed: GO annotations were not yet incorporating the phylogenetic annotation effort where annotations
    are manually curated to ancestral nodes on PANTHER family trees based on experimental annotations
    on their leaf descendants, leaving annotation coverage incomplete [s:005].
  span: s:005
- approach: No support for Variant Call Format (VCF) files to analyze genetic variation data from GWAS
    and sequencing experiments
  operator_class: prior_heuristic
  failure_class: expressiveness_bottleneck
  why_it_failed: Researchers working with genetic variation data from genome-wide association studies
    and genome sequencing experiments had no way to analyze their data within PANTHER because VCF file
    support was absent [s:007].
  span: s:007
operator_interface:
  requires:
  - A set of labeled elements (genes, proteins, or variants) with identifiers mappable to a pre-computed
    classification database
  - A reference population (background set) against which enrichment is tested
  - Pre-computed mapping from element identifiers to functional categories (HMM hits, GO terms, pathways)
  produces:
  - Per-category fold-enrichment scores with FDR-corrected significance (Q-values)
  - Expanded coverage of element-to-category mappings across previously unsupported populations
  conflicts_with:
  - Element identifiers that cannot be resolved through the mapping database (outdated or non-standard
    IDs)
  - Populations outside both the pre-computed set and the downloadable mapping set, requiring manual HMM
    scoring
operator_card:
  operator_class: problem_reduction_or_unified_interface
  formal_reduction_or_ir: true
  target_problem_or_ir: Reduces the problem of cross-population functional enrichment analysis to a pre-computed
    lookup-and-test pipeline, unifying genome coverage expansion, identifier mapping, and statistical
    enrichment into a single user-facing interface
  abstract_form: 'Pre-compute element-to-category mappings for a large set of populations, store them
    in a unified lookup format, and reduce the user''s task to identifier upload followed by automated
    statistical enrichment testing against a reference population.

    '
  before_state: 'A classification system covers a small set of populations; extending coverage to new
    populations requires the user to download, install, and run a separate scoring tool (HMM mapper) to
    map their elements to the system''s internal models, creating a computational-accessibility barrier.

    '
  obstacle: 'The mapping from raw element identifiers to functional categories is population-specific
    and computationally non-trivial, so each new population imposes a per-user bioinformatics burden that
    excludes non-specialist users.

    '
  transformation: 'Shift the HMM scoring computation from the user''s side to the database provider''s
    side by pre-calculating and storing mapping results for 877 additional populations in a standardized
    lookup format, then expose a unified upload-and-test interface that also accepts variant-level input
    (VCF) and applies Fisher''s Exact test with Benjamini-Hochberg FDR correction by default.

    '
  invariant_exploited: 'The hidden Markov model structure is population-independent: once HMMs are defined
    for a protein family, scoring any new genome against those HMMs is a deterministic computation that
    can be pre-executed and cached, exploiting the separability of model definition from model application.

    '
  cost_paid: 'Storage cost of pre-computed HMM hit tables for 877 additional genomes; dependency on external
    identifier resolution (UniProt ID Mapping) which fails for outdated or non-standard identifiers; genomes
    outside both the pre-computed set and the downloadable mapping set still require manual scoring.

    '
  preconditions:
  - Element identifiers must be resolvable through the external identifier mapping service (e.g., UniProt)
  - A reference/background population must be defined for enrichment testing
  - For variant-level input, a genomic coordinate system with a specified flanking region must be available
  failure_modes:
  - Outdated or non-standard element identifiers cannot be mapped, causing silent loss of elements
  - Populations outside both pre-computed and downloadable sets require manual HMM scoring, reintroducing
    the original barrier
  - Statistical enrichment tests fail without a second column of numerical values in the input
  - Workspace persistence does not retain numerical values, breaking downstream enrichment tests
sources:
- id: PMC-6519457
  title: Protocol Update for large-scale genome and gene function analysis with the PANTHER classification
    system (v.14.0)
  url: https://doi.org/10.1038/s41596-019-0128-8
solves:
- P-protocol-update-for-large-scale-genome-and-gene-function
uses:
- automated-sequence-annotation
- gene-ontology-enrichment-analysis
breaks_obstacle:
- cross-genome-knowledge-siloing
depends_on: []
combines_with: []
provenance:
  memory_snapshot_sha: 62021e4ff46d
  domain_engineer:
    role: eng-13
    exec_on: eng-00
    box: BoxA
    port: '19000'
    tok_s: 61.23
  clarity_editor:
    role: eng-08
    exec_on: eng-05
    box: BoxB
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
    exec_on: eng-07
    box: BoxB
    score: 5
  blind_critic:
    role: eng-16
    exec_on: eng-00
    box: BoxA
    score: 5
---

## 0. One-Sentence Insight & The Trick

- **What Was Getting In The Way:** Users who wanted to analyze genomes beyond the 131 complete genomes in the PANTHER database had to download a scoring tool to map their genes of interest to the PANTHER HMMs, which proved to be a major obstacle for researchers not highly trained in bioinformatics applications [s:010].
- **What Changed:** In collaboration with InterPro and UniProt Reference Proteomes, the authors pre-calculated the PANTHER HMM hits for all genes in each of 877 additional Reference Proteome genomes and stored the results in PANTHER Generic Mapping file format, so users only need to convert their gene list to UniProtKB IDs and upload [s:010].
- **What Moved:** Genome coverage grew from the 131 genomes in the PANTHER database to also include the 877 additional Reference Proteome genomes, and Fisher's Exact test with Benjamini-Hochberg false discovery rate correction was added as the default algorithm for the overrepresentation test [s:010][s:008].
- **One-Sentence Insight:** Moving the HMM mapping computation off the user's machine and onto the database side removed the bioinformatics barrier that had blocked non-specialist users [s:010].
- **The Trick:** Pre-compute and store HMM hits for every gene in each Reference Proteome, then let the user supply only a UniProtKB identifier list [s:010].
- **Counterfactual:** Without pre-calculated HMM hits, users of genomes outside the PANTHER database would still have to download and run a scoring tool locally, which the authors identified as a major obstacle [s:010].

## 1. What Was the Problem?

The PANTHER Classification System is designed to be a comprehensive platform for the analysis of gene function on a genome-wide scale, combining genomes, gene function classifications, pathways, and statistical analysis tools so biologists can analyze large-scale genome-wide experimental data [s:002][s:003]. The current system covers 131 complete genomes organized into gene families and subfamilies, with evolutionary relationships represented in phylogenetic trees, multiple sequence alignments, and statistical models called hidden Markov models [s:002]. One of the most frequent requests from PANTHER users was to include additional genomes beyond these 131 [s:010]. Separately, users who analyze genetic variation data, including single nucleotide polymorphism data from experiments such as genome wide association studies and genome sequencing data, had increasing requests for support, which the authors addressed by adding a new feature to support genetic variant data in Variant Call Format [s:007]. The authors also noted that to meet the current standard in the field, improvements to the statistical testing algorithms were needed [s:008].

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)

Before this update, users who wanted to analyze a genome not in the PANTHER database would have to download a scoring tool to map their genes of interest to the PANTHER HMMs, and the authors state this proved to be a major obstacle for researchers who are not highly trained in bioinformatics applications [s:010]. The GO slim annotation data sets reported in the previous protocol did not yet use data from the Gene Ontology phylogenetic annotation effort, which consists of manually curated annotations to the ancestral nodes on PANTHER family trees based on the experimental annotations on their leaf descendants [s:005]. Pathway coverage was narrower than planned, and the authors' plan was to add more data from the Pathway Commons project, including pathway databases such as KEGG, HumanCyc, and WikiPathway, and protein-protein interaction databases such as IntAct and BioGRID [s:006]. On the statistics side, the original settings used a Binomial distribution test with Bonferroni correction, which the authors replaced as the default in order to meet the current standard in the field [s:008].

## 3. What Solution Worked

The improvements were made in four main areas [s:004]. First, annotation data quality and coverage improved: the GO slim annotation data sets now use data from the Gene Ontology phylogenetic annotation effort, where annotations are manually curated to ancestral nodes on PANTHER family trees based on experimental annotations on their leaf descendants, and the annotation can be inferred to other leaf sequences that have not been tested experimentally under the annotated ancestral node; the data are updated monthly [s:005]. Second, Reactome pathways data sets were added to expand pathway coverage [s:006]. Third, a new feature supports genetic variant data in Variant Call Format, where each variant is mapped to a gene if it is within the gene region or the flanking region specified by the user, and multiple variants in the same gene are only counted once to avoid artifacts [s:007]. Fourth, Fisher's Exact test with the Benjamini-Hochberg false discovery rate correction for multiple testing was added as the default algorithm for the overrepresentation test, and FDR correction was added to the binomial distribution test and to the enrichment test [s:008].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)

1. The authors, in collaboration with InterPro and UniProt Reference Proteomes, pre-calculated the PANTHER HMM hits for all of the genes in each Reference Proteome with UniProtKB identifiers, and stored the results in PANTHER Generic Mapping file format [s:010].
2. Users working with one of the additional Reference Proteome genomes just need to convert their gene list to UniProtKB IDs and upload it to the website, with a stated timing of less than 15 minutes [s:010][s:013].
3. Users working with a genome that is neither one of the 131 genomes nor one of the Reference Proteome genomes prepare a PANTHER Generic Mapping file by mapping their IDs to PANTHER HMM IDs, which usually takes 15 minutes to download the data and 10 minutes to run the script [s:013][s:029].
4. For genetic variant data, users gather VCF files and select VCF file format, specifying a flanking region, which is the number of base pairs on either side of the gene on the chromosome; by default the tool uses 20Kb on either side of the gene [s:014][s:018].
5. Each variant is mapped to a gene if it is within the gene region or the flanking region specified by the user, and to avoid artifacts multiple variants in the same gene are only counted once, with a given variant only associated with a single gene [s:007].
6. The tools use the UniProt ID Mapping to map the uploaded IDs to the IDs in the PANTHER annotation data set, and not all IDs can be mapped, which is mainly caused by outdated IDs used in the uploaded list [s:030].
7. For the overrepresentation test, the default option uses the PANTHER reference list for the genome as the reference list and the PANTHER GO-Slim Biological Process annotation gene set for the analysis, and users can change these on the configuration page [s:025][s:026].
8. On the results page, the fold enrichment column is the ratio of the observed number over the expected number, and the expected value is the number of genes you would expect in your list for this category based on the reference list [s:035][s:036].
9. The Q-value column is the adjusted P-value reflecting the False Discovery Rate as calculated by the Benjamini-Hochberg procedure, and by default a critical value of 0.05 is used to filter results, so all results shown are valid for an overall FDR<0.05 [s:037].
10. The statistical enrichment test reports a P-value calculated from the Mann-Whitney U Test (Wilcoxon Rank-Sum test), already adjusted for multiple testing using the Bonferroni correction, with a cutoff of 0.05 recommended as a starting point [s:042].

## 5. Concrete Walkthrough / Core Equation

The overrepresentation result table reports an expected value, which is the number of genes you would expect in your list for this PANTHER category based on the reference list, and a fold enrichment column, which is the ratio of the observed number over the expected number [s:035][s:036]. Below is a deterministic toy instantiation of that ratio identity using small fixed integer arrays, with no randomness [d:toy_check].

```python
# [d:toy_check]
import numpy as np

# Fixed toy counts (integers only, no randomness)
ref_total_genes      = 1000   # genes in the reference list
ref_genes_in_cat     = 20     # reference genes mapping to this category
analyzed_total_genes = 100    # genes in the uploaded (analyzed) list
analyzed_genes_cat   = 8      # observed genes in the uploaded list for this category

# Expected value = (reference category share) * (analyzed list size)
expected = (ref_genes_in_cat / ref_total_genes) * analyzed_total_genes

# Fold enrichment = observed / expected  (per the PANTHER result table)
fold_enrichment = analyzed_genes_cat / expected

# Identity checks on the exact arithmetic
assert expected == 2.0, "expected value must equal 2.0"
assert fold_enrichment == 4.0, "fold enrichment must equal observed/expected = 4.0"

# Cross-check: observed == fold_enrichment * expected (ratio identity)
assert np.isclose(analyzed_genes_cat, fold_enrichment * expected)

# Sign convention: '+' means observed > expected (over-representation)
sign = "+" if analyzed_genes_cat > expected else "-"
assert sign == "+", "observed exceeds expected, so the sign must be '+'"
```

[d:toy_check]

## 6. Verification & Where It Breaks

Verification of the update rests on the reported scale of use: nearly 1600 unique IP addresses access the PANTHER website with over 30,000 page views daily, and according to Google Scholar over 11,000 publications have cited the work, with 5000 of them since 2016 [s:003]. The current system covers 131 complete genomes organized into gene families and subfamilies, annotated with Gene Ontology terms, with sequences assigned to PANTHER pathways [s:002]. Where it breaks: the VCF support currently only supports the overrepresentation test, and only the human reference genome release GRCh38/hg38 is supported [s:007]. Not all uploaded IDs can be mapped through the UniProt ID Mapping, mainly caused by outdated IDs used in the uploaded list, and the result of the mapping is summarized at the top of the results page [s:030]. Numeric values cannot be saved in the Workspace, so a Workspace-saved list does not support the Statistical enrichment test [s:016]. The input file must be in simple text file format such as .txt or .tab and must use IDs supported in the PANTHER system in the correct tab delimited format [s:015]. Finally, users are cautioned that clicking the link to view all results regardless of FDR yields additional results that are not statistically significant [s:038].
