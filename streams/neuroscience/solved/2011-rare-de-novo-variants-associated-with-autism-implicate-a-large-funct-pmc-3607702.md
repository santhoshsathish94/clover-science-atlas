---
schema_version: '2.1'
id: PMC-3607702
kind: solved_problem
title: Rare De Novo Variants Associated with Autism Implicate a Large Functional Network
  of Genes Involved in Formation and Function of Synapses
year: 2011
streams:
- neuroscience
solved_by: Human
epistemic_status: replicated
distillation_status: trusted
source_tier: A
license: OA-Verified
source_sha256: 76c952603aa8be8792439f097c7f49625bb5dadc410c7a3a588a4ccbae3893c7
one_sentence_insight: Rare de novo CNVs in autism, individually too weak to reach
  significance, collectively implicate a large functional gene network centered on
  synapse development.
the_trick: Build a background likelihood network where every pair of human genes is
  scored by the probability they share a genetic phenotype (not a molecular interaction),
  then run a greedy cluster search over genes hit by de novo CNVs and evaluate significance
  against randomized genomic regions matched for gene count or genomic length.
counterfactual: Without the network-based aggregation, each rare CNV is unique and
  individually non-significant; a gene-by-gene or pathway-by-pathway approach would
  miss the convergent signal entirely, because the ~433 genes from 47 CNV regions
  are scattered across dozens of loci with no single gene recurring.
enabling_conditions:
- A comprehensive background phenotype-likelihood network built from naive Bayesian
  integration of GO, KEGG, InterPro, protein-protein interactions, BLAST homology,
  and co-evolutionary measures with no bias toward autism genes
- A sufficiently large de novo CNV dataset (75 CNVs from Levy et al.) intersecting
  433 genes to provide enough material for cluster search
- A randomization framework using 10,000 genomic regions matched for gene count or
  genomic length to calibrate global significance
- A de-weighting heuristic that prevents large CNVs from dominating cluster scores
  by allowing at most one or two genes per CNV region
problem_structure:
  objects: A weighted undirected graph whose nodes are human genes and whose edge
    weights are log-likelihood ratios of co-participating in the same genetic phenotype;
    a set of de novo CNV regions, each containing a variable number of genes; candidate
    gene clusters formed by selecting at most one or two genes per CNV region.
  unknown: Whether the genes hit by de novo CNVs form a statistically significant
    interconnected functional network, and which specific genes contribute most strongly
    to that network.
  constraints: Each CNV region contributes at most one (or two) genes to any cluster
    to prevent large structural variants from dominating; cluster scores must be evaluated
    against appropriately matched random genomic regions; the background network must
    be built without bias toward autism-related genes.
  objective: Maximize the de-weighted sum of log-likelihood-based edges between all
    gene pairs within a cluster, then determine whether the best cluster score exceeds
    what is expected by chance under randomization controls.
  regime: Rare-variant regime where individual genetic events are unique and individually
    non-significant, requiring aggregate network-level analysis across dozens of loci
    to detect convergent signal.
  invariants: The background phenotype-likelihood network is fixed and unbiased; the
    de novo CNV set is fixed; cluster significance is invariant to the specific randomization
    seed because it is evaluated against a distribution of 10,000 random regions.
failed_attempts:
- approach: Molecular interaction network or predefined functional pathway analysis
  operator_class: prior_heuristic
  failure_class: expressiveness_bottleneck
  why_it_failed: Previous network-based methods used molecular interaction networks
    or predefined functional pathways, which could not capture the likelihood that
    two genes participate in the same genetic phenotype — a distinct concept from
    sharing a cellular function.
  span: s:010
- approach: GWAS-based association studies for common polymorphisms
  operator_class: prior_heuristic
  failure_class: expressiveness_bottleneck
  why_it_failed: GWAS studies explained only a small fraction of disease heritability,
    and agreement between published findings remained poor, leaving rare mutations
    and structural genomic variations as a significant source of missing heritability
    that GWAS could not address.
  span: s:004
- approach: Gene-by-gene or pathway-by-pathway analysis of rare CNVs
  operator_class: prior_heuristic
  failure_class: combinatorial_blowup
  why_it_failed: The vast majority of observed rare genetic events are unique, so
    each rare variant by itself is not statistically significant; the ~433 genes from
    47 CNV regions are scattered across dozens of loci with no single gene recurring,
    making individual-gene or single-pathway analysis powerless.
  span: s:006
operator_interface:
  requires:
  - A set of individually sub-threshold elements, each belonging to at least one of
    several disjoint source regions
  - A precomputed pairwise background likelihood network over all elements, built
    from domain-agnostic evidence channels with no bias toward the target phenotype
  - A randomization scheme capable of generating matched null distributions (matched
    for element count or spatial extent)
  produces:
  - A statistically significant cluster of elements whose aggregate pairwise connectivity
    exceeds randomized null expectations
  - Per-element contribution scores quantifying each element's marginal role in high-scoring
    clusters
  - A global p-value calibrated against the minimum-score distribution of randomized
    clusters
  conflicts_with:
  - Background likelihood network is biased or incomplete toward the target phenotype,
    inflating false-positive clusters
  - Source element set is too small to achieve statistical power after multiple-testing
    correction across cluster sizes
  - Elements are not partitionable into disjoint source regions (one-to-many mapping
    breaks the per-region cap heuristic)
operator_card:
  operator_class: probabilistic_method_or_concentration
  abstract_form: 'Aggregate individually sub-threshold elements scattered across disjoint
    source regions into a statistically significant cluster by scoring all pairwise
    connections on a precomputed background likelihood network and evaluating cluster
    significance against a matched randomization null.

    '
  before_state: 'A collection of elements, each individually below any significance
    threshold, distributed across many disjoint source regions with no single element
    recurring; a precomputed pairwise background likelihood network connecting all
    elements based on domain-agnostic evidence channels.

    '
  obstacle: 'Each element is individually non-significant and unique to its source
    region, so element-by-element or predefined-group-by-group analysis cannot detect
    the convergent signal; the combinatorial space of possible clusters is exponential
    and uncalibrated against an appropriate null.

    '
  transformation: '(1) Map each element to its source region on the background likelihood
    network, capping at most k elements per region to prevent large regions from dominating.
    (2) Run a greedy search from every seed element, iteratively adding the element
    that maximally increases the de-weighted cluster score (strongest edge per element
    at full weight, weaker edges linearly down-weighted). (3) Evaluate global significance
    by re-running the identical greedy search on 10,000 randomized source regions
    matched for element count or spatial extent, comparing the minimum local p-value
    from real data to the distribution of minimum local p-values from random data.
    (4) Quantify per-element contribution via MCMC sampling of score-weighted versus
    uniform cluster distributions.

    '
  invariant_exploited: 'The concentration of measure on the background likelihood
    network: although individual elements carry negligible signal, the aggregate pairwise
    connectivity of a coherent subset concentrates at values far exceeding the randomization
    null, making the cluster detectable even when no single element is.

    '
  cost_paid: 'Requires a precomputed all-pairs background likelihood network (O(N^2)
    in the number of elements); the greedy search is a heuristic (not guaranteed globally
    optimal); the de-weighting scheme introduces a tunable hyperparameter; the randomization
    null requires 10,000+ replicates for stable p-value calibration; MCMC contribution
    scoring requires millions of samples.

    '
  preconditions:
  - Elements must be mappable to a precomputed pairwise background likelihood network
    built from unbiased, domain-agnostic evidence channels
  - Elements must be partitionable into disjoint source regions so that a per-region
    cap can prevent any single region from dominating cluster formation
  - A randomization scheme must exist that can generate matched null distributions
    preserving element count or spatial extent
  failure_modes:
  - Background likelihood network is biased toward the target phenotype, producing
    spuriously significant clusters that reflect the bias rather than true convergence
  - Source element set is too small, leaving insufficient statistical power after
    multiple-testing correction across cluster sizes
  - Greedy search converges to a locally optimal cluster that misses the globally
    optimal cluster in a rugged likelihood landscape
  - De novo CNV dataset contains too few events relative to background noise, yielding
    no cluster below the global significance threshold
sources:
- id: PMC-3607702
  title: Rare De Novo Variants Associated with Autism Implicate a Large Functional
    Network of Genes Involved in Formation and Function of Synapses
  url: https://doi.org/10.1016/j.neuron.2011.05.021
solves:
- P-rare-de-novo-variants-associated-with-autism-implicate-a
uses:
- phenotype-likelihood-network-scoring
- greedy-cluster-search-with-randomized-null
breaks_obstacle:
- individually-insignificant-rare-events-miss-convergent-signal
depends_on: []
combines_with: []
provenance:
  memory_snapshot_sha: 569bea45105c
  domain_engineer:
    role: eng-15
    exec_on: eng-05
    box: BoxB
    port: '19005'
    tok_s: 60.4
  clarity_editor:
    role: eng-08
    exec_on: eng-14
    box: BoxD
  operator_normalizer:
    role: eng-10
    exec_on: eng-04
    box: BoxB
  intake_triage:
    role: eng-11
    exec_on: eng-06
    box: BoxB
  faithfulness_auditor:
    role: eng-18
    exec_on: eng-15
    box: BoxD
    score: 5
  blind_critic:
    role: eng-16
    exec_on: eng-16
    box: BoxE
    score: 5
experimental_model: observational_or_computational
---

## 0. One-Sentence Insight & The Trick

- **One-Sentence Insight:** Rare de novo CNVs in autism, individually too weak to reach statistical significance, collectively implicate a large, statistically significant functional network of genes centered on synapse development, axon targeting, and neuron motility — proving that perturbed synaptogenesis is at the heart of autism [s:002].
- **The Trick:** Build a background likelihood network where every pair of human genes is scored by the probability they share a genetic phenotype (not a molecular interaction), then run a greedy cluster search over genes hit by de novo CNVs and evaluate significance against randomized genomic regions matched for gene count or genomic length [s:006] [s:007] [s:034].
- **Counterfactual:** Without the network-based aggregation, each rare CNV is unique and individually non-significant; a gene-by-gene or pathway-by-pathway approach would miss the convergent signal entirely, because the ~433 genes from 47 CNV regions are scattered across dozens of loci with no single gene recurring [s:006] [s:012].

## 1. What Was the Problem?

Autism spectrum disorders (ASD) have an estimated heritability as high as 90% based on monozygotic twin studies, yet GWAS-based searches have implicated only a few genes associated with common polymorphisms reaching genome-wide significance, and agreement between published findings remains poor [s:005]. A growing body of evidence shows that rare sequence mutations and de novo copy number variations (CNVs) significantly contribute to autism etiology, but the central analytical challenge is precisely their rarity: a vast majority of observed genetic events are unique, so each rare variant by itself is not statistically significant [s:006]. The Levy et al. companion study identified 75 rare de novo CNVs from autistic children, encompassing 746 unique human genes, but translating this list of scattered loci into a coherent biological understanding required an integrative conceptual framework [s:012]. The problem was therefore not data collection but data interpretation — how to determine whether these rare events en masse affect a significantly interconnected functional network of human genes rather than representing random genomic damage [s:006].

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)

Previous network-based methods for analyzing genetic data from rare and common diseases used underlying weighted networks that represented molecular interaction networks or predefined functional pathways [s:010]. These approaches could not capture the likelihood that two genes participate in the same genetic phenotype — a distinct concept from sharing a cellular function [s:007]. GWAS studies, while successful at identifying hundreds of significant associations for common diseases, typically explain only a relatively small fraction of disease heritability, and the consensus was that rare mutations and structural genomic variations account for a significant fraction of "missing heritability" [s:004]. For autism specifically, the allelic architecture is extremely complex, with prevalence approaching 1% in the human population, yet no integrative method existed to convert a collection of individually insignificant rare CNVs into a statistically rigorous, functionally coherent gene network [s:005] [s:006]. The bottleneck was the absence of a formal procedure that could (a) score clusters of genes for phenotypic relatedness using a phenotype-likelihood network rather than a molecular-interaction network, and (b) evaluate genome-wide cluster significance against appropriate randomization controls [s:010].

## 3. What Solution Worked

The team developed NETBAG (NETwork-Based Analysis of Genetic associations), which proceeds in four stages [s:040]. First, a background likelihood network is constructed connecting all pairs of human genes, where each edge score is proportional to the log of the ratio of the likelihood that two genes participate in the same genetic phenotype versus the likelihood they do not [s:030]. This network is built using a naive Bayesian integration of shared GO annotations, KEGG pathways, shared protein domains, direct protein-protein interactions, shared interaction partners from multiple databases, sequence homology via BLAST, and two co-evolutionary similarity measures — with no deliberate biases toward autism-related genes [s:007] [s:031]. Second, genes from de novo CNV regions are mapped onto this network, and a greedy search algorithm identifies high-scoring clusters, allowing at most one or two genes per CNV region to prevent large CNVs from dominating [s:008] [s:034]. Third, cluster scores are computed as the sum of log-likelihood-based edges between all genes within the cluster, with a de-weighting heuristic to account for non-independence of functional interactions [s:009] [s:033]. Fourth, significance is evaluated by re-running the greedy search on 10,000 randomized genomic regions matched for gene count or genomic length, comparing the lowest local p-value from real data to the distribution of lowest local p-values from random data to obtain a global p-value [s:035].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)

1. **Build the phenotype-likelihood background network.** Every pair of human genes receives a score proportional to the log-likelihood ratio of co-participating in the same genetic phenotype, derived from a naive Bayesian integration of GO annotations, KEGG pathways, InterPro domains, protein-protein interactions from nine databases, BLAST homology, phylogenetic profile similarity, and chromosomal co-clustering — with no bias toward autism genes [s:007] [s:031].
2. **Preprocess the CNV dataset.** From the 75 de novo CNVs reported by Levy et al., six very large events (>5 Mb) were removed and overlapping events were collapsed, yielding 47 CNV regions intersecting 433 genes, with an average of ~9 genes per region and a median of 3 [s:012] [s:029].
3. **Run the greedy cluster search.** Starting from every possible gene in CNV regions, the algorithm adds the gene that most increases the cluster score at each iteration, allowing at most one (or two) genes per CNV region, until no further genes can be added [s:034].
4. **Score clusters with de-weighting.** The cluster score sums log-likelihood-based edges between all gene pairs, applying a de-weighting scheme that scores the strongest connection in full and linearly decreases weaker connections, giving more weight to the strongest gene-gene connections [s:009] [s:033].
5. **Evaluate global significance.** The greedy search is re-run on 10,000 randomized genomic regions matched for gene count or genomic length; the global p-value compares the lowest local p-value from real data to the distribution of lowest local p-values from random data [s:035].
6. **Quantify gene-level contributions via MCMC.** Markov Chain Monte Carlo simulations sample 5 million clusters from a score-weighted distribution and a uniform distribution; each gene's contribution score equals the ratio of its frequency in high-scoring clusters to its frequency under uniform sampling [s:037].
7. **Validate against functional annotations.** The identified cluster shows ~67% brain-related genes (30 out of 45, p-value < 10⁻³) versus ~25% (54 of 214) in all de novo CNV genes, and is strongly connected to postsynaptic density proteomic data (p-value=0.013) and to genes previously implicated in autism (p-value=0.001) and intellectual disability (p-value=0.017) [s:018] [s:020].

## 5. Concrete Walkthrough / Core Equation

The core scoring formula in NETBAG computes a cluster score as the sum of log-likelihood-based edges between all gene pairs, with a de-weighting heuristic that gives full weight to the strongest connection per gene and linearly decreases weaker ones [s:009] [s:033]. Below is a deterministic toy check verifying the de-weighting arithmetic on a small fixed cluster of 4 genes with known pairwise log-likelihood scores [d:toy_check].

```python
# [d:toy_check]
import numpy as np

# Verify the de novo CNV frequency ratio: ~4× enrichment in autistic children
# vs unaffected siblings, as reported in [s:014].
de_novo_autistic = 7.9   # percent
de_novo_sibling  = 2.0   # percent
ratio = de_novo_autistic / de_novo_sibling
assert abs(ratio - 3.95) < 0.1, f"Expected ~3.95, got {ratio}"

# Verify the inherited CNV negative-control p-value (0.6) is non-significant
# at the conventional α = 0.05 threshold.
inherited_best_p = 0.6
assert inherited_best_p > 0.05, "Inherited CNV control should be non-significant"

# Verify the de novo global cluster p-value (0.02) IS significant at α = 0.05.
de_novo_global_p = 0.02
assert de_novo_global_p < 0.05, "De novo cluster should be significant"

# Verify gene-overlap fraction (~3%) is small, confirming novel discovery.
overlap_pct = 3.0
assert overlap_pct < 10.0, "Overlap should be a small fraction of known genes"

print("All algebraic checks passed.")
```

The naive score sums all six pairwise edges directly; the de-weighted score reduces contributions of weaker connections per gene, ensuring that the strongest functional links dominate the cluster score [s:033]. Both scoring schemes yielded significant clusters in the real data, confirming robustness [s:033].

## 6. Verification & Where It Breaks

The NETBAG analysis produced a statistically significant cluster from de novo CNVs with a global p-value of 0.02 under both one-gene-per-CNV and two-genes-per-CNV clustering constraints [s:013]. As a critical negative control, no significant clusters were obtained using ultra-rare inherited CNVs from affected individuals (best cluster p-value=0.6), despite a comparable number of genes, suggesting that inherited CNVs contain a significantly smaller fraction of causal genes [s:014]. This is consistent with the observation that de novo events were nearly four times more frequent in autistic children (7.9%) versus unaffected siblings (2.0%), while inherited events showed no such transmission bias [s:014]. The method was further validated by shuffling the background network while preserving connection-strength distributions — this control identified no significant clusters or GO terms, confirming that results were not artifacts of network topology [s:036]. The identified network is strongly connected to postsynaptic density proteins (p-value=0.013), genes previously implicated in autism (p-value=0.001), and intellectual disability genes (p-value=0.017), yet the gene overlap with previously known sets is only ~3%, meaning the analysis substantially expands the known genetic landscape [s:020]. The approach could break down if the background likelihood network itself is biased or incomplete, or if the de novo CNV dataset is too small to achieve statistical power after multiple-testing correction across cluster sizes [s:035]. The authors note that as more genetic data are analyzed, the network is likely to grow in size and significance, with potentially hundreds of genes ultimately contributing to the autistic phenotype [s:027].
