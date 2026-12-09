---
schema_version: '2.1'
id: PMC-7365738
kind: solved_problem
title: PICRUSt2 for prediction of metagenome functions
year: 2020
streams:
- biology-genetics
solved_by: Human
epistemic_status: benchmark
distillation_status: trusted
source_tier: A
license: OA-Verified
source_sha256: 51ebf0319b8cbd1610bfd0657fe7b4a17831f6703bdeb5a5680265e2c8107207
one_sentence_insight: PICRUSt2 replaces rigid closed-reference OTU matching with phylogenetic placement
  of any ASV onto a 20,000-genome reference tree, enabling functional prediction from virtually all input
  sequences.
the_trick: By decoupling prediction from reference-OTU membership, PICRUSt2 places ASVs via HMMER, EPA-ng,
  and GAPPA onto a phylogeny built from 41,926 IMG genomes, retaining nearly all input sequences regardless
  of whether they match a known reference. The method simultaneously expands the genome database over
  twenty-fold and the KEGG ortholog database from 6,909 to 10,543 KOs, while using structured EC-to-pathway
  mappings instead of a bag-of-genes approach for more conservative and accurate pathway inference.
counterfactual: Without phylogenetic placement, PICRUSt1 excluded many study sequences that fell outside
  Greengenes reference OTUs, and its database had not been updated since 2013, missing thousands of recently
  added gene families. The result would be both narrower coverage of input data and systematically outdated
  functional annotations.
enabling_conditions:
- Phylogenetic placement tools (HMMER, EPA-ng, GAPPA) that accept arbitrary ASV sequences without requiring
  reference-OTU membership
- A substantially expanded reference genome database (41,926 IMG genomes yielding 20,000 de-replicated
  16S rRNA gene clusters)
- The castor R package for fast hidden-state prediction of gene family copy numbers
- 16S rRNA gene copy number correction factors to normalize ASV abundances before multiplication with
  predicted gene content
- Structured EC-to-pathway mappings (MetaCyc) replacing the bag-of-genes approach for conservative pathway
  inference
problem_structure:
  objects: A set of ASVs (amplicon sequence variants) each with a relative abundance and a 16S rRNA gene
    copy number, a reference phylogenetic tree of 20,000 full-length 16S rRNA genes from bacterial and
    archaeal genomes, and a database of known gene family copy numbers per reference genome.
  unknown: The predicted metagenome function profile—specifically, the abundance of each KEGG ortholog
    (and derived MetaCyc pathway) in a microbial community—estimated from 16S amplicon data alone.
  constraints: Input sequences need not match any reference OTU but must be placeable on the reference
    phylogeny. Predictions are bounded by the functional content of the 41,926 reference genomes; strain-specific
    functionality is unresolvable. 16S rRNA gene copy number varies across taxa and must be corrected
    before abundance multiplication.
  objective: Maximize the correlation between predicted and gold-standard shotgun metagenomic KEGG ortholog
    abundances across diverse environments, while retaining as many input ASVs as possible and covering
    as many gene families as possible.
  regime: Community-level profiling from 16S amplicon sequencing across environments including human stool,
    non-human primate stool, mammalian stool, ocean water, and soil, with paired 16S and shotgun metagenomic
    data available for validation.
  invariants: The phylogenetic tree topology and reference genome gene content are fixed. ASV relative
    abundances sum to one. The mapping from phylogenetic position to predicted gene family copy number
    is deterministic given the hidden-state prediction model.
failed_attempts:
- approach: PICRUSt1 closed-reference OTU-picking against Greengenes
  operator_class: prior_heuristic
  failure_class: missing_observable
  why_it_failed: PICRUSt1 required input sequences to be OTUs generated from closed-reference OTU-picking
    against a compatible version of the Greengenes database, meaning any sequence not matching a known
    reference OTU was simply discarded, and the workflow was incompatible with newer denoising methods
    that produce ASVs with finer taxonomic resolution.
  span: s:004
- approach: PICRUSt1 outdated reference database (unchanged since 2013)
  operator_class: prior_heuristic
  failure_class: expressiveness_bottleneck
  why_it_failed: The bacterial reference databases used by PICRUSt1 had not been updated since 2013 and
    lacked thousands of recently added gene families, capping the functional diversity that could be predicted
    regardless of input sequence quality.
  span: s:004
- approach: PICRUSt1 bag-of-genes pathway inference
  operator_class: prior_heuristic
  failure_class: non_identifiability_or_confounding
  why_it_failed: The pathway inference used a bag-of-genes approach that was less conservative than structured
    mappings, leading to less reliable pathway abundance estimates compared to the structured EC-to-pathway
    mappings adopted in PICRUSt2.
  span: s:007
operator_interface:
  requires:
  - Input sequences must be placeable onto a pre-existing reference phylogenetic tree (i.e., they share
    a conserved marker locus with the reference)
  - A reference database with known gene-content annotations for each reference genome must exist and
    be sufficiently large to cover the phylogenetic diversity of the input
  - Per-sequence abundance or relative-abundance values must be available for downstream weighted aggregation
  produces:
  - A predicted functional-gene-abundance table (metagenome profile) for each input sample, with copy-number-corrected
    abundances
  - Structured pathway-level abundance estimates derived from gene-family predictions via curated mappings
  - Binary phenotype predictions per sample based on reference-linked annotations
  conflicts_with:
  - When the input community is dominated by lineages absent from the reference database, predictions
    are biased toward over-represented environments
  - When sample-specific functional variation is small relative to dataset-level structure, shuffled-input
    baselines capture most of the apparent signal, invalidating sample-level inference
  - When strain-level functional resolution is required, phylogenetic placement at the species level cannot
    distinguish strain-specific gene content
operator_card:
  operator_class: problem_reduction_or_unified_interface
  abstract_form: 'Reduce a direct measurement problem (inferring functional gene content from marker-gene
    sequences) to a phylogenetic-placement problem by mapping each input sequence onto a reference tree,
    then propagating known gene-content annotations from reference genomes to placed sequences via hidden-state
    inheritance and copy-number-corrected abundance weighting.

    '
  before_state: 'A set of marker-gene sequences with known taxonomic abundances but unknown functional
    gene content, plus a reference database of genomes with known gene content but no direct link to the
    input sequences.

    '
  obstacle: 'The input sequences cannot be directly matched to reference sequences (closed-reference OTU
    membership discards unmatched inputs), and the reference database is too stale to cover the full functional
    repertoire, creating a coverage gap between input diversity and reference annotation.

    '
  transformation: '(1) Place each input sequence onto a reference phylogeny via profile HMM search, maximum-likelihood
    placement, and tree pruning, removing the requirement for exact reference membership. (2) Predict
    gene-family copy numbers for each placed sequence by hidden-state inheritance from its nearest reference
    neighbors. (3) Correct predicted abundances by marker-gene copy number and aggregate across all placed
    sequences weighted by their abundances to produce a predicted functional profile. (4) Map predicted
    gene families to higher-level functional units via structured (conservative) mappings rather than
    unstructured bag-of-genes aggregation.

    '
  invariant_exploited: 'Phylogenetic proximity implies gene-content similarity: sequences that are phylogenetically
    close share most gene families, so placing a sequence on a reference tree and inheriting gene content
    from its nearest annotated relatives is a valid approximation.

    '
  cost_paid: 'Predictions are constrained to the functional repertoire of the reference database (rare
    or novel functions in under-sampled environments are missed); strain-level functional variation is
    invisible because placement resolves only to species-level phylogenetic position; shuffled-input baselines
    capture a large fraction of the apparent predictive signal, limiting sample-specific resolution.

    '
  preconditions:
  - Input sequences must share a conserved marker locus with the reference tree so that phylogenetic placement
    is possible
  - The reference database must contain genomes with annotated gene content spanning the phylogenetic
    diversity of the input community
  - Per-sequence abundance values must be available for weighted aggregation into sample-level predictions
  failure_modes:
  - Input lineages absent from the reference database receive poor or no gene-content predictions, biasing
    community-level profiles toward over-represented environments
  - When functional variation between samples is small relative to dataset-level structure, shuffled-input
    predictions achieve comparable correlations, indicating the method captures dataset-level rather than
    sample-specific signal
  - Strain-level functional differences (e.g., presence/absence of antibiotic resistance genes within
    a species) are invisible to the method because phylogenetic placement cannot resolve strain-level
    gene content
sources:
- id: PMC-7365738
  title: PICRUSt2 for prediction of metagenome functions
  url: https://doi.org/10.1038/s41587-020-0548-6
solves:
- P-picrust2-for-prediction-of-metagenome-functions
uses:
- phylogenetic-placement
- hidden-state-inheritance
- copy-number-correction
- structured-pathway-mapping
breaks_obstacle:
- closed-reference-membership-discard
- stale-reference-database
- bag-of-genes-pathway-inference
depends_on: []
combines_with: []
provenance:
  domain_engineer:
    role: eng-13
    exec_on: eng-03
    box: BoxA
    port: '19003'
    tok_s: 66.11
  clarity_editor:
    role: eng-08
    exec_on: eng-02
    box: BoxA
  operator_normalizer:
    role: eng-10
    exec_on: eng-02
    box: BoxA
  intake_triage:
    role: eng-11
    exec_on: eng-07
    box: BoxB
  faithfulness_auditor:
    role: eng-18
    exec_on: eng-19
    box: BoxE
    score: 5
  blind_critic:
    role: eng-16
    exec_on: eng-16
    box: BoxE
    score: 5
---

## 0. One-Sentence Insight & The Trick
- **One-Sentence Insight:** PICRUSt2 replaces the rigid closed-reference OTU matching of its predecessor with phylogenetic placement of any ASV into a 20,000-genome reference tree, enabling functional prediction from virtually all input sequences regardless of whether they match a known reference [s:006][s:018].
- **The Trick:** By decoupling prediction from reference-OTU membership—placing ASVs via HMMER, EPA-ng, and GAPPA onto a phylogeny built from 41,926 IMG genomes—the method retains nearly all input sequences and leverages a >20-fold larger genome database with 10,543 KEGG orthologs instead of 6,909 [s:006][s:008][s:009].
- **Counterfactual:** Without phylogenetic placement, PICRUSt1 excluded many study sequences that fell outside Greengenes reference OTUs, and its database had not been updated since 2013, missing thousands of recently added gene families [s:004][s:018].

## 1. What Was the Problem?
The most common method for profiling bacterial communities—sequencing the conserved 16S rRNA gene—provides taxonomic composition but cannot directly reveal the functional potential of a community because strain variation prevents functional identification from marker-gene data alone [s:003]. Shotgun metagenomic sequencing (MGS) can characterize functions by sequencing entire genomes, but it fails when host contamination is high (e.g., in biopsies) or when community biomass is very low [s:003]. This created a gap: researchers had abundant 16S amplicon data but no reliable way to infer what metabolic functions those communities carried out. PICRUSt (2013) was the first tool to bridge this gap, but it imposed severe constraints on input sequences and relied on an outdated reference database [s:002][s:004].

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)
PICRUSt1 required input sequences to be OTUs generated from closed-reference OTU-picking against a compatible version of the Greengenes database [s:004]. This meant any sequence not matching a known reference OTU was simply discarded, and the workflow was incompatible with newer denoising methods that produce ASVs with finer taxonomic resolution [s:004]. Additionally, the bacterial reference databases used by PICRUSt1 had not been updated since 2013 and lacked thousands of recently added gene families [s:004]. The pathway inference used a "bag-of-genes" approach that was less conservative than structured mappings [s:007]. Together, these limitations meant PICRUSt1 predictions were both less accurate and less broadly applicable than needed for modern microbiome studies.

## 3. What Solution Worked
PICRUSt2 addresses each bottleneck systematically [s:005]. First, it places ASVs into a reference phylogeny using HMMER, EPA-ng, and GAPPA, removing the requirement that sequences match a reference OTU [s:006]. Second, it expands the default genome database from 2,011 to 41,926 bacterial and archaeal genomes from IMG, yielding 20,000 de-replicated 16S rRNA gene clusters and a 5.3-fold increase in species-level diversity [s:008]. Third, it increases the KEGG ortholog database from 6,909 to 10,543 KOs [s:009]. Fourth, it uses the castor R package for substantially faster hidden-state prediction, corrects ASVs by 16S rRNA gene copy number, and infers pathway abundances through structured EC-to-pathway mappings rather than a bag-of-genes approach [s:007]. Finally, it enables prediction of 41 microbial phenotypes and supports custom reference databases [s:006][s:015].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)
1. **Input ASVs are placed phylogenetically:** ASV sequences are positioned onto a reference tree of 20,000 full 16S rRNA genes from bacterial and archaeal IMG genomes using HMMER for placement, EPA-ng for optimal positioning, and GAPPA for tree output [s:006].
2. **Hidden-state prediction infers gene content:** The castor R package predicts gene family copy numbers for each ASV based on its phylogenetic position relative to reference genomes with known gene content [s:007].
3. **Copy-number correction is applied:** ASVs are corrected by their 16S rRNA gene copy number and then multiplied by their functional predictions to produce a predicted metagenome [s:007].
4. **Pathway abundances are computed via structured mappings:** EC gene families are mapped to MetaCyc pathways through structured mappings, which are more conservative than the bag-of-genes approach used in PICRUSt1 [s:007].
5. **Phenotype predictions are generated:** Binary predictions for 41 microbial phenotypes (e.g., "Glucose utilizing," "Denitrifier") are produced based on annotations linked to IMG genomes [s:015].
6. **Validation confirms accuracy:** Across seven datasets, PICRUSt2 KO prediction correlations ranged from a mean of 0.79 (sd = 0.028; primate stool) to 0.88 (sd = 0.019; Cameroonian stool), outperforming or matching competing methods [s:011].

## 5. Concrete Walkthrough / Core Equation
The core computational step in PICRUSt2 is the copy-number-corrected multiplication of predicted gene family abundances by ASV abundances to produce a predicted metagenome table [s:007]. Consider a toy example with three ASVs and two gene families (K00001, K00002). Each ASV has a predicted copy number per gene family and a 16S rRNA gene copy number correction factor. The predicted abundance of gene family *k* in the metagenome is the sum over all ASVs of (ASV relative abundance × 16S copy number correction × predicted gene family copy number) [d:toy_check].

```python
# [d:toy_check]
import numpy as np

# Three ASVs with relative abundances
asv_abundance = np.array([0.5, 0.3, 0.2])

# 16S rRNA gene copy number correction factors per ASV
copy_num_correction = np.array([1.0, 2.0, 1.5])

# Predicted gene family copy numbers per ASV (castor hidden-state output)
# Rows = ASVs, Columns = [K00001, K00002]
predicted_gene_copies = np.array([
    [3.0, 1.0],  # ASV1
    [2.0, 4.0],  # ASV2
    [5.0, 0.5],  # ASV3
])

# Core formula: corrected_abundance = asv_abundance * copy_num_correction
corrected = asv_abundance * copy_num_correction  # shape (3,)

# Predicted metagenome: sum over ASVs of corrected * predicted_gene_copies
predicted_metagenome = corrected @ predicted_gene_copies  # shape (2,)

# Manual check: ASV1: 0.5*1.0*3.0 + ASV2: 0.3*2.0*2.0 + ASV3: 0.2*1.5*5.0
expected_k1 = 0.5*1.0*3.0 + 0.3*2.0*2.0 + 0.2*1.5*5.0  # = 1.5 + 1.2 + 1.5 = 4.2
expected_k2 = 0.5*1.0*1.0 + 0.3*2.0*4.0 + 0.2*1.5*0.5  # = 0.5 + 2.4 + 0.15 = 3.05

assert np.isclose(predicted_metagenome[0], expected_k1), f"K00001 mismatch: {predicted_metagenome[0]} vs {expected_k1}"
assert np.isclose(predicted_metagenome[1], expected_k2), f"K00002 mismatch: {predicted_metagenome[1]} vs {expected_k2}"
```

## 6. Verification & Where It Breaks
PICRUSt2 was validated on seven published datasets spanning human stool, non-human primate stool, mammalian stool, ocean water, and soil environments, using paired 16S and MGS data [s:010]. KO prediction correlations against gold-standard MGS ranged from 0.79 to 0.88 across datasets, and PICRUSt2 predictions were either better than or comparable with the best competing method (paired-sample, two-tailed Wilcoxon tests P < 0.05) [s:011]. However, a critical caveat emerged: shuffled-ASV predictions (which randomize ASV labels within a dataset) achieved correlations of 0.77–0.84, meaning much of the signal reflects overall dataset-level functional structure rather than sample-specific resolution [s:012]. Differential abundance tests showed relatively low precision (0.38–0.58 for PICRUSt2), and MetaCyc pathway predictions similarly had shuffled ASVs contributing the majority of the signal [s:013][s:014]. Phenotype predictions performed well with mean F1 of 84.8% (sd = 9.01%) [s:015]. The two main limitations are bias toward existing reference genomes (rare environment-specific functions are underrepresented) and inability to resolve strain-specific functionality [s:016].
