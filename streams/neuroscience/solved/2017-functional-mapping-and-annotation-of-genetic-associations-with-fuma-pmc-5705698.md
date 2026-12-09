---
schema_version: '2.1'
id: PMC-5705698
kind: solved_problem
title: Functional mapping and annotation of genetic associations with FUMA
year: 2017
streams:
- neuroscience
solved_by: Human
epistemic_status: replicated
distillation_status: trusted
source_tier: A
license: cc-by
source_sha256: b495bea49de3936f4b3f689897a1c215cbcb694ab319bb7726d31c344550f682
one_sentence_insight: FUMA automates post-GWAS causal-variant identification by triangulating
  positional, eQTL, and chromatin-interaction mapping across 18 biological databases
  into a single prioritization pipeline.
the_trick: Instead of relying on any single mapping strategy, FUMA runs three independent
  gene-mapping methods—physical proximity, expression quantitative trait loci, and
  3D chromatin contacts—against the same set of annotated SNPs, then ranks genes by
  how many independent lines of evidence converge on them. Genes hit by multiple strategies
  rise to the top, filtering out noise that any single method would produce.
counterfactual: Without triangulation, researchers must manually query disparate resources
  in an ad-hoc fashion, a process that is time-consuming, error-prone, and inconsistent
  across studies, making cross-study comparison of post-GWAS interpretations incomplete
  and difficult.
enabling_conditions:
- Pre-computed pairwise LD (r²) from the 1000 Genomes Project phase 3 reference panel
  enabling automated clumping without user-supplied LD matrices
- Availability of at least two of three mapping data types (positional windows, eQTL
  catalogs from GTEx/Blood eQTL/BIOS QTL/BRAINEAC, Hi-C chromatin interaction data
  for 14 tissues and 7 cell lines)
- Standardized variant annotation backends (ANNOVAR, CADD, RegulomeDB, ChromHMM 15-core
  model) integrated into a single pipeline with uniform hg19 coordinate space
- Sufficient GWAS sample sizes to produce genome-wide significant loci with enough
  LD proxies for multi-strategy mapping to converge
problem_structure:
  objects: GWAS summary statistics (SNP-level P-values and effect sizes), reference
    LD matrices, variant functional annotations (coding consequence, CADD scores,
    regulatory scores, chromatin states), eQTL association tables, and Hi-C chromatin
    contact maps.
  unknown: The set of likely causal variants and their target genes within each genomic
    risk locus, plus the biological pathways and tissue contexts those genes implicate.
  constraints: Linkage disequilibrium causes statistical signals to spread across
    correlated SNPs spanning multiple genes, so the causal variant is non-identifiable
    from association statistics alone; only converging independent evidence from distinct
    biological modalities can disambiguate.
  objective: Prioritize genes per risk locus by convergence score across mapping strategies,
    then annotate prioritized genes with pathway enrichment and tissue-specific expression
    to generate testable biological hypotheses.
  regime: Large-sample GWAS regime (tens to hundreds of thousands of individuals)
    where thousands of loci are detected but most hits fall in non-coding regions,
    requiring post-hoc functional interpretation rather than direct causal inference.
  invariants: LD structure within a locus is fixed by the reference panel; each mapping
    strategy operates on the same set of independent significant SNPs and their LD
    proxies; convergence scores are additive across strategies and independent per
    locus.
failed_attempts:
- approach: PLINK for LD clumping alone
  operator_class: prior_heuristic
  failure_class: missing_observable
  why_it_failed: PLINK identifies independent significant SNPs but provides no functional
    annotation or gene mapping, leaving the causal variant and target gene unidentified
    within each risk locus.
  span: s:014
- approach: ANNOVAR and VEP for variant annotation alone
  operator_class: prior_heuristic
  failure_class: missing_observable
  why_it_failed: These tools annotate variant consequences (coding, regulatory) but
    do not integrate with GWAS summary statistics or map variants to genes through
    multiple independent evidence types, requiring manual pre-processing before annotation
    could begin.
  span: s:016
- approach: RegulomeDB and HaploReg for regulatory information alone
  operator_class: prior_heuristic
  failure_class: expressiveness_bottleneck
  why_it_failed: These resources provide regulatory potential scores for individual
    variants but cannot connect variants to target genes across tissue types or integrate
    with chromatin interaction data, limiting the biological context of prioritization.
  span: s:015
- approach: MAGMA and MAGENTA for gene-based tests alone
  operator_class: prior_heuristic
  failure_class: missing_observable
  why_it_failed: These tools perform gene-level association tests but do not perform
    functional annotation of variants or multi-strategy gene mapping, so they cannot
    distinguish which genes within a locus are causally relevant versus merely co-located.
  span: s:017
- approach: LocusZoom and LocusTrack for visualization alone
  operator_class: prior_heuristic
  failure_class: expressiveness_bottleneck
  why_it_failed: Visualization tools focused on subsets of data sources and could
    not integrate all available biological resources into a unified prioritization,
    leaving researchers to manually cross-reference multiple tools.
  span: s:018
- approach: 3D Genome Browser for chromatin interaction data alone
  operator_class: prior_heuristic
  failure_class: missing_observable
  why_it_failed: The 3D Genome Browser contained chromatin interaction datasets but
    did not integrate with GWAS summary statistics, so chromatin contacts could not
    be systematically linked to associated variants for gene prioritization.
  span: s:018
operator_interface:
  requires:
  - A set of statistically significant associations each tagged with a locus identifier
    and a scalar significance score
  - A precomputed pairwise-correlation reference panel over the same locus identifiers
    to define independent clusters
  - At least two independent mapping resources linking locus identifiers to target
    identifiers via distinct evidence types
  produces:
  - A ranked list of target identifiers scored by convergence across independent mapping
    strategies
  - Functional annotations for each target identifier aggregated from heterogeneous
    biological databases into a unified table
  conflicts_with:
  - When only a single mapping resource is available, convergence scoring degenerates
    to single-evidence ranking and loses its disambiguating power
  - When the reference correlation panel does not match the population structure of
    the input association data, cluster boundaries are misestimated
operator_card:
  operator_class: problem_reduction_or_unified_interface
  abstract_form: 'Reduce a fragmented multi-source annotation problem into a single
    automated pipeline that maps input elements to candidate targets via multiple
    independent evidence channels, then ranks targets by cross-channel convergence
    score.

    '
  before_state: 'A set of statistically significant input elements, each associated
    with a scalar score, and a heterogeneous landscape of N independent annotation
    resources that must each be queried separately with incompatible formats, versioning,
    and pre-processing requirements.

    '
  obstacle: 'No single resource provides complete coverage; manual cross-referencing
    across disparate sources is error-prone, non-reproducible, and prevents systematic
    comparison across independent input datasets.

    '
  transformation: '(1) Cluster input elements by precomputed pairwise correlation
    to identify independent loci. (2) Map each locus to candidate targets through
    K independent mapping strategies (positional proximity, regulatory association,
    spatial interaction). (3) Score each target by the number of distinct strategies
    that support it. (4) Rank targets by convergence score and annotate via unified
    enrichment testing.

    '
  invariant_exploited: 'Independent evidence channels have approximately uncorrelated
    false-positive profiles, so the probability that a non-causal target is supported
    by multiple channels simultaneously is the product of individual false-positive
    rates, yielding exponential suppression of spurious candidates with each added
    channel.

    '
  cost_paid: 'Requires pre-computation and storage of pairwise-correlation matrices
    and multi-resource mapping tables; annotation completeness is bounded by the intersection
    of available resource coverage; results are tied to specific database versions
    and reference assemblies.

    '
  preconditions:
  - Input elements must be assignable to discrete loci via a correlation-based clustering
    threshold
  - At least two mapping resources must cover the locus space with non-redundant evidence
    types
  - Each mapping resource must provide a deterministic target-identifier mapping (no
    manual curation required at query time)
  failure_modes:
  - If all mapping strategies are correlated (e.g., all derived from the same underlying
    data), convergence scoring provides no additional discrimination over single-strategy
    ranking
  - If the correlation reference panel has different population structure than the
    input data, locus boundaries are misestimated and downstream mapping is contaminated
  - If a critical mapping resource is missing or outdated for a subset of loci, convergence
    scores are systematically depressed for targets in those loci, creating false-negative
    bias
sources:
- id: PMC-5705698
  title: Functional mapping and annotation of genetic associations with FUMA
  url: https://doi.org/10.1038/s41467-017-01261-5
solves:
- P-functional-mapping-and-annotation-of-genetic-association
uses:
- precomputed-correlation-clustering
- multi-evidence-source-convergence-scoring
- hypergeometric-enrichment-testing
breaks_obstacle:
- fragmented-resource-query-bottleneck
- non-coding-association-to-functional-element-attribution
depends_on: []
combines_with: []
provenance:
  domain_engineer:
    role: eng-15
    exec_on: eng-18
    box: BoxE
    port: '19018'
    tok_s: 57.53
  clarity_editor:
    role: eng-08
    exec_on: eng-08
    box: BoxC
  operator_normalizer:
    role: eng-10
    exec_on: eng-11
    box: BoxC
  intake_triage:
    role: eng-11
    exec_on: eng-04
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
    score: 5
experimental_model: human_clinical
---

## 0. One-Sentence Insight & The Trick

- **One-Sentence Insight:** FUMA solves the post-GWAS causal-variant identification bottleneck by integrating 18 biological data repositories into a single automated pipeline that combines positional mapping, eQTL mapping, and chromatin interaction mapping to prioritize likely causal SNPs and genes from GWAS summary statistics [s:004].
- **The Trick:** Rather than relying on any single line of evidence, FUMA triangulates across three independent mapping strategies—physical position, expression quantitative trait loci, and 3D chromatin interactions—so that genes supported by multiple converging lines of evidence rise to the top of the prioritization list [s:010].
- **Counterfactual:** Without this integration, researchers would need to manually query multiple disparate resources, a process described as "time consuming and error prone," and different GWAS studies would use different selection of queried resources, rendering their post-GWAS interpretation "incomplete and difficult to compare" [s:004][s:019].

## 1. What Was the Problem?

Genome-wide association studies (GWAS) have identified thousands of genetic loci for hundreds of traits, with more than 2500 GWAS conducted in the past decade [s:003]. However, the majority of GWAS hits are located in non-coding or intergenic regions, meaning that direct inference from significantly associated SNPs rarely yields functional variants [s:003][s:001]. The presence of linkage disequilibrium causes statistical effects to spread across multiple correlated SNPs within a genomic risk locus, which may cover multiple closely located genes—some relevant to the disease, others not [s:001][s:003]. The core challenge is therefore to pinpoint which specific variants and genes within a risk locus are truly causal, a task that becomes increasingly difficult as GWAS sample sizes grow toward 0.5–1 million individuals [s:003]. Without a systematic method to translate statistical associations into actionable biological candidates, the flood of GWAS findings cannot be converted into hypotheses for functional experiments or drug target testing [s:001][s:003].

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)

Multiple bioinformatics tools existed for individual aspects of post-GWAS annotation—PLINK for LD clumping, ANNOVAR and VEP for variant annotation, RegulomeDB and HaploReg for regulatory information, MAGMA and MAGENTA for gene-based tests, and LocusZoom for visualization [s:014][s:015][s:016][s:017][s:018]. However, each tool addressed only a subset of the problem, and critically, most required manual pre-processing of GWAS results before annotation could begin [s:016]. No single platform integrated all available resources, so different GWAS studies used different selections of queried resources, making cross-study comparison incomplete and difficult [s:019]. Visualization tools like LocusZoom and LocusTrack focused on subsets of data sources, while the 3D Genome Browser contained chromatin interaction datasets but did not integrate with GWAS summary statistics [s:018]. The extraction and interpretation of relevant biological information from available repositories was "not always straightforward, and can be time consuming as well as error prone" [s:004].

## 3. What Solution Worked

FUMA provides a single web-based platform that automates the entire post-GWAS annotation workflow from summary statistics input to gene prioritization and interactive visualization [s:004][s:007]. The pipeline consists of two core processes: **SNP2GENE**, which annotates SNPs with biological functionality and maps them to genes via three strategies (positional mapping, eQTL mapping, and chromatin interaction mapping), and **GENE2FUNC**, which annotates prioritized genes in biological context through tissue-specific expression heatmaps, pathway enrichment, and gene-set overrepresentation testing [s:006][s:007][s:011]. FUMA incorporates 18 biological data repositories and tools, automates LD clumping using pre-computed pairwise LD from the 1000 Genomes Project phase 3, and performs variant annotation using ANNOVAR, CADD scores, RegulomeDB scores, and 15-core chromatin state predictions [s:005][s:006][s:015]. Users can customize filtering parameters and receive downloadable tables and high-resolution figures, with annotation typically completing in approximately 30 minutes [s:033].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)

1. **LD Clumping & Risk Locus Definition:** FUMA uses pre-computed pairwise LD (r²) from the 1000 Genomes Project phase 3 reference panel to identify independent significant SNPs (genome-wide significant P < 5×10⁻⁸, independent at r² < 0.6) and defines genomic risk loci by merging LD blocks within 250 kb [s:037][s:038].
2. **Functional Annotation of SNPs:** All independent significant SNPs and their LD proxies are annotated with functional consequences via ANNOVAR, deleteriousness scores (CADD), regulatory potential (RegulomeDB), and chromatin state (ChromHMM 15-core model across 127 tissue/cell types) [s:006][s:040].
3. **Three-Way Gene Mapping:** Annotated SNPs are mapped to genes through positional mapping (physical proximity, default 10 kb window), eQTL mapping (significant eQTL associations from GTEx, Blood eQTL Browser, BIOS QTL, and BRAINEAC), and chromatin interaction mapping (Hi-C data for 14 tissue types and 7 cell lines) [s:008][s:036].
4. **Convergence Prioritization:** Genes supported by multiple mapping strategies are prioritized, as the combination "may reveal multiple lines of evidence pointing towards the same genes" [s:010].
5. **Biological Context via GENE2FUNC:** Prioritized genes are tested for pathway enrichment (hypergeometric test against MsigDB and WikiPathways gene sets), tissue-specific expression patterns (GTEx v6 RNA-seq across 53 tissue types), and differentially expressed gene set overrepresentation [s:011].

## 5. Concrete Walkthrough / Core Equation

Consider a toy example where a GWAS risk locus contains 3 SNPs in LD with a lead SNP, and we want to see how FUMA's three mapping strategies converge on a gene. [d:toy_check]

**Setup:** SNP_A is a coding SNP within Gene1 (positional mapping hit). SNP_B is an eQTL for Gene1 (eQTL mapping hit). SNP_C interacts with Gene1's promoter via Hi-C (chromatin interaction mapping hit). Gene2 is only hit by positional mapping (an intronic SNP). We simulate a simple convergence score where each gene gets +1 per mapping strategy that supports it. [d:toy_check]

```python
# [d:toy_check]
import numpy as np

# Define mapping strategies as boolean arrays per gene
# Genes: Gene1, Gene2, Gene3
# Strategies: positional, eQTL, chromatin_interaction
mapping_matrix = np.array([
    [1, 1, 1],  # Gene1: hit by all three strategies
    [1, 0, 0],  # Gene2: hit only by positional mapping
    [0, 0, 1],  # Gene3: hit only by chromatin interaction
])

# Convergence score = number of strategies supporting each gene
convergence_scores = mapping_matrix.sum(axis=1)

# Gene1 should have the highest convergence score (3)
assert convergence_scores[0] == 3, "Gene1 should be supported by all 3 strategies"
# Gene2 and Gene3 each have score 1
assert convergence_scores[1] == 1, "Gene2 should be supported by 1 strategy"
assert convergence_scores[2] == 1, "Gene3 should be supported by 1 strategy"
# Gene1 is the top-prioritized gene by convergence
assert np.argmax(convergence_scores) == 0, "Gene1 should be top-prioritized"
```

This mirrors FUMA's logic: in the BMI example, 16 genes had both deleterious coding SNPs and eQTLs, and 59 genes were mapped by both eQTLs and chromatin interactions, with IRX3 at the 16q.12.2 locus being a key convergence example [s:020][s:023]. [d:toy_check]

## 6. Verification & Where It Breaks

FUMA was validated on three large GWAS summary statistics datasets: BMI (236,231 individuals), Crohn's disease (6,333 cases and 15,056 controls), and Schizophrenia (36,989 cases and 113,075 controls) [s:020][s:028][s:030]. For BMI, FUMA confirmed known genes and prioritized 400 total genes including 263 novel candidates, with 67 loci containing at least one prioritized gene [s:020][s:024]. For Crohn's disease, 276 total genes were prioritized including 215 novel candidates, with well-known CD genes like NOD2, IL23R, and SLC22A5 recovered [s:028][s:024]. For Schizophrenia, 113 candidate genes were identified including 35 novel candidates, with enrichment in brain-system pathways such as nicotinic acetylcholine receptors and long-term potentiation [s:030][s:031][s:032]. However, chromatin interaction data remains limited in tissue/cell type coverage and is time-dependent, which constrains the chromatin interaction mapping strategy [s:034]. The tool relies on hg19 assembly and specific database versions (Ensembl build 85, GTEx v6, 1000 Genomes phase 3), so updates to reference assemblies or data releases would require re-annotation [s:036][s:041].
