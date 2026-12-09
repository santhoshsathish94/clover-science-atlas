---
schema_version: '2.1'
id: PMC-7365738
kind: solved_problem
title: PICRUSt2 for prediction of metagenome functions
year: 2020
streams:
- biology-genetics
solved_by: Human
epistemic_status: replicated
distillation_status: trusted
source_tier: A
license: OA-Verified
source_sha256: 51ebf0319b8cbd1610bfd0657fe7b4a17831f6703bdeb5a5680265e2c8107207
one_sentence_insight: PICRUSt2 replaces rigid closed-reference OTU matching with phylogenetic
  placement of any ASV into a 20,000-genome reference tree, enabling gene family prediction
  for virtually all input sequences.
the_trick: By decoupling input sequences from a fixed reference OTU set and instead
  placing them onto a phylogeny via HMMER, EPA-ng, and GAPPA, PICRUSt2 retains nearly
  all input ASVs regardless of whether they match a known reference. The expanded
  genome database (41,926 vs. 2,011 genomes) and updated gene family catalog (10,543
  vs. 6,909 KOs) leverage phylogenetic proximity rather than exact sequence identity
  to infer gene content.
counterfactual: Without phylogenetic placement, PICRUSt1's closed-reference OTU-picking
  against Greengenes excluded many study sequences entirely, and its database lacked
  thousands of recently added gene families, capping total KOs at 6,909 versus 10,543
  in PICRUSt2.
enabling_conditions:
- Phylogenetic placement tools (HMMER, EPA-ng, GAPPA) that accept arbitrary ASV sequences
  without requiring reference membership
- Expanded IMG genome database with 41,926 bacterial and archaeal genomes covering
  64 phyla
- Updated KEGG ortholog database containing 10,543 gene families
- Structured pathway mappings replacing bag-of-genes approach for conservative pathway
  abundance inference
- 16S rRNA gene copy number correction to normalize predicted gene abundances
problem_structure:
  objects: ASV sequences with relative abundances, a reference phylogenetic tree of
    20,000 genomes with known gene family copy numbers, and a KEGG ortholog gene family
    catalog.
  unknown: Predicted metagenome abundance vector over gene families (KOs) and pathway
    abundances for a microbial community, inferred solely from 16S rRNA marker gene
    data.
  constraints: Input sequences need not match any reference OTU; predictions are constrained
    by phylogenetic proximity to reference genomes; 16S rRNA gene copy number variation
    must be corrected; pathway mappings must be structured rather than bag-of-genes.
  objective: Maximize Spearman correlation between predicted and shotgun-metagenomics-observed
    gene family abundances while retaining maximum input ASV coverage.
  regime: Amplicon-based community profiling where shotgun metagenomics is infeasible
    due to host contamination or low biomass; reference database spans 64 phyla with
    41,926 genomes.
  invariants: Predicted metagenome abundance equals the sum over ASVs of (relative
    abundance × raw gene copy number / 16S rRNA gene copy number); phylogenetic placement
    preserves tree topology for reference genomes while inserting novel ASVs at optimal
    branch positions.
failed_attempts:
- approach: Closed-reference OTU-picking against Greengenes database (PICRUSt1 default
    workflow)
  operator_class: prior_heuristic
  failure_class: missing_observable
  why_it_failed: Standard workflows required closed-reference OTU-picking against
    Greengenes, which meant any sequence not matching a known reference OTU was simply
    excluded from downstream prediction, making PICRUSt1 incompatible with newer ASV-based
    denoising methods.
  span: s:004
- approach: Stale reference genome database with only 2,011 IMG genomes and 6,909
    KEGG orthologs
  operator_class: prior_heuristic
  failure_class: expressiveness_bottleneck
  why_it_failed: The bacterial reference databases used by PICRUSt1 had not been updated
    since 2013 and lacked thousands of recently added gene families, underrepresenting
    taxonomic diversity with only 39 phyla at the phylum level.
  span: s:008
- approach: Bag-of-genes approach to pathway abundance inference
  operator_class: prior_heuristic
  failure_class: non_identifiability_or_confounding
  why_it_failed: The bag-of-genes approach to pathway abundance inference was less
    conservative and less accurate than structured pathway mappings, leading to inflated
    and unreliable pathway-level predictions.
  span: s:007
operator_interface:
  requires:
  - Input sequences must be alignable to a conserved marker-gene reference phylogeny
    (i.e., share a homologous locus with reference genomes)
  - A sufficiently dense reference phylogeny with annotated gene copy numbers must
    exist for the target clade
  - Input sequences must carry abundance or frequency weights for downstream aggregation
  produces:
  - Per-element predicted gene-family copy-number vector corrected by marker-gene
    copy number
  - Aggregated predicted functional abundance profile (sum of abundance × corrected
    copy number)
  - Binary phenotype-presence predictions for each reference-annotated trait
  conflicts_with:
  - Input sequences from lineages with no phylogenetic neighbors in the reference
    tree (novel deep branches)
  - Environments where functional diversity is driven by strain-level variation not
    captured by 16S phylogeny
  - Datasets requiring sample-specific functional resolution when dataset-level structure
    dominates the prediction signal
operator_card:
  operator_class: problem_reduction_or_unified_interface
  abstract_form: 'Reduce a functional-composition inference problem to a phylogenetic-proximity
    lookup by placing arbitrary input elements onto a dense annotated reference tree,
    then inferring hidden traits via nearest-neighbor transfer on the tree topology,
    thereby unifying previously incompatible input formats (closed-reference OTUs
    vs. denoised ASVs) under a single placement-based pipeline.

    '
  before_state: 'A set of input sequences with abundance weights, a fixed reference
    set of OTUs, and a target functional annotation space. Input sequences that do
    not exactly match a reference OTU are discarded; the reference database is small
    and stale, leaving many functional categories unannotated.

    '
  obstacle: 'Closed-reference matching acts as a hard filter: any input element outside
    the reference OTU set is excluded entirely, and the reference database''s limited
    size and staleness caps the reachable functional annotation space, creating a
    coverage bottleneck that cannot be resolved by better matching alone.

    '
  transformation: 'Replace the hard closed-reference filter with a soft phylogenetic
    placement step (HMMER → EPA-ng → GAPPA) that maps every input element to a position
    on a large annotated reference tree, then apply hidden-state prediction (trait
    transfer by phylogenetic proximity) to infer gene copy numbers, followed by marker-gene
    copy-number normalization and multiplicative aggregation into a predicted functional
    profile.

    '
  invariant_exploited: 'Phylogenetic proximity as a proxy for functional similarity:
    closely related lineages on the reference tree tend to share gene-family content,
    so tree-position-based interpolation is a valid estimator even when exact sequence
    identity is absent.

    '
  cost_paid: '(1) Phylogenetic placement is an approximation—placement accuracy degrades
    for deeply divergent or highly novel lineages. (2) The prediction is bounded by
    the reference database''s taxonomic and functional coverage; functions absent
    from the reference remain invisible. (3) Dataset-level functional structure dominates
    over sample-specific resolution (shuffled-ASV control captures most correlation
    signal), so per-sample predictive precision is inherently limited. (4) Marker-gene
    copy-number correction assumes uniform per-genome copy number, introducing bias
    for genomes with variable copy numbers.

    '
  preconditions:
  - Input sequences must share a conserved marker locus with the reference phylogeny
    (homology assumption)
  - Reference tree must be dense enough that most input elements have close phylogenetic
    neighbors with annotated traits
  - Functional traits of interest must be represented in the reference genome annotations
  - Input abundances must be quantitative (relative or absolute) for meaningful aggregation
  failure_modes:
  - Novel lineages with no close relatives in the reference tree receive unreliable
    or extrapolated trait predictions
  - Strain-level functional differences (e.g., pathogenicity islands, antibiotic resistance)
    are invisible to marker-gene phylogeny
  - When the reference database lacks the relevant functional categories, predictions
    are silently incomplete with no coverage warning
  - If dataset-level compositional structure dominates (low within-dataset variance),
    sample-specific predictions degrade toward the dataset mean
sources:
- id: PMC-7365738
  title: PICRUSt2 for prediction of metagenome functions
  url: https://doi.org/10.1038/s41587-020-0548-6
solves:
- P-picrust2-for-prediction-of-metagenome-functions
uses:
- phylogenetic-placement-via-hmm-profile-search
- hidden-state-trait-inference-from-tree
- copy-number-normalization-correction
breaks_obstacle:
- closed-reference-exclusion-of-unmatched-sequences
- stale-reference-database-coverage-gap
depends_on:
- id: PMC-2719288
  span: s:010
- id: PMC-2990499
  span: s:010
- id: ARXIV-1011.0765
  span: s:010
- id: ARXIV-1111.2998
  span: s:010
- id: PMC-3329765
  span: s:022
- id: PMC-3795411
  span: s:010
combines_with: []
provenance:
  memory_snapshot_sha: 5267dabc9a63
  domain_engineer:
    role: eng-13
    exec_on: eng-13
    box: BoxD
    port: '19013'
    tok_s: 72.96
  clarity_editor:
    role: eng-08
    exec_on: eng-05
    box: BoxB
  operator_normalizer:
    role: eng-10
    exec_on: eng-13
    box: BoxD
  intake_triage:
    role: eng-11
    exec_on: eng-15
    box: BoxD
  faithfulness_auditor:
    role: eng-18
    exec_on: eng-05
    box: BoxB
    score: 5
  blind_critic:
    role: eng-16
    exec_on: eng-05
    box: BoxB
    score: 5
---

## 0. One-Sentence Insight & The Trick

- **One-Sentence Insight:** PICRUSt2 replaces the rigid closed-reference OTU matching of its predecessor with phylogenetic placement of any ASV into a 20,000-genome reference tree, enabling hidden-state prediction of gene family copy numbers for virtually all input sequences regardless of whether they match a known reference [s:006] [s:018].
- **The Trick:** By decoupling input sequences from a fixed reference OTU set and instead placing them onto a phylogeny via HMMER, EPA-ng, and GAPPA, PICRUSt2 retains nearly all input ASVs and leverages a >20-fold larger genome database (41,926 vs. 2,011 genomes) to infer gene content through phylogenetic proximity rather than exact sequence identity [s:006] [s:008].
- **Counterfactual:** Without phylogenetic placement, PICRUSt1's closed-reference OTU-picking against Greengenes excluded many study sequences entirely, and its database lacked thousands of recently added gene families, capping the total KOs at 6,909 versus 10,543 in PICRUSt2 [s:004] [s:009].

## 1. What Was the Problem?

The most common method for profiling bacterial communities is sequencing the conserved 16S rRNA gene, but this approach does not directly reveal the functional composition of sampled communities because functional profiles cannot be identified from 16S rRNA gene sequence data owing to strain variation [s:003]. Shotgun metagenomic sequencing (MGS) can characterize community functions by sequencing entire genomes, but it fails when there is host contamination (e.g., in a biopsy) or when community biomass is very low [s:003]. PICRUSt (PICRUSt1), developed in 2013, was the first tool to predict microbial community functions from 16S marker gene sequences alone, but it suffered from critical limitations: its default workflow required input sequences to be OTUs generated from closed-reference OTU-picking against a compatible version of the Greengenes database, making it incompatible with newer sequence denoising methods that produce ASVs [s:004]. Additionally, the bacterial reference databases used by PICRUSt1 had not been updated since 2013 and lacked thousands of recently added gene families [s:004].

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)

PICRUSt1's fundamental bottleneck was its restriction to reference OTUs: standard workflows required closed-reference OTU-picking against Greengenes, which meant any sequence not matching a known reference OTU was simply excluded from downstream prediction [s:004] [s:018]. This was especially problematic because ASVs—produced by denoising methods—have finer resolution that allows closely related organisms to be more readily distinguished, yet PICRUSt1 could not accept them as input [s:004]. The second bottleneck was database staleness: PICRUSt1 relied on only 2,011 IMG genomes and 6,909 KEGG orthologs, missing thousands of gene families added to KEGG after 2013 [s:008] [s:009]. The third bottleneck was the "bag-of-genes" approach to pathway abundance inference, which was less conservative and less accurate than structured pathway mappings [s:007]. Together, these constraints meant PICRUSt1 excluded many study sequences, underrepresented taxonomic diversity (only 39 phyla at the phylum level), and could not leverage the growing genomic knowledge base [s:008] [s:018].

## 3. What Solution Worked

PICRUSt2 addresses each bottleneck systematically [s:005]. First, it replaces closed-reference OTU matching with phylogenetic placement: ASVs are placed into a reference tree containing 20,000 full 16S rRNA genes from bacterial and archaeal genomes in the IMG database using HMMER for placement, EPA-ng for optimal positioning, and GAPPA for tree output [s:006]. This makes PICRUSt2 agnostic to whether input sequences are within a reference or not, retaining almost all input ASVs [s:018]. Second, the default genome database was expanded to 41,926 bacterial and archaeal genomes—a >20-fold increase—with taxonomic diversity increases of 5.3-fold at the species level, 2.2-fold at the genus level, and phylum coverage rising from 39 to 64 phyla [s:008]. Third, the gene family database now includes 10,543 KOs (a 1.5-fold increase over PICRUSt1's 6,909) [s:009]. Fourth, pathway abundances are inferred via structured pathway mappings rather than the bag-of-genes approach [s:007]. Fifth, PICRUSt2 enables predictions of 41 microbial phenotypes and supports custom reference databases [s:015] [s:006].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)

1. **Input ASVs are placed phylogenetically:** ASV sequences and abundances are taken as input; HMMER places ASVs, EPA-ng determines their optimal position in the reference phylogeny, and GAPPA outputs a new tree incorporating the placements [s:006].
2. **A combined tree is constructed:** The resulting phylogenetic tree contains both reference genomes and environmentally sampled organisms, serving as the scaffold for gene content prediction [s:006].
3. **Hidden-state prediction infers gene copy numbers:** Using the `castor` R package (substantially faster than PICRUSt1's approach), gene family copy numbers are predicted for each ASV based on its phylogenetic neighbors [s:007].
4. **Copy-number correction is applied:** ASVs are corrected by their 16S rRNA gene copy number and then multiplied by their functional predictions to produce a predicted metagenome [s:007].
5. **Pathway abundances are tabulated:** Structured mappings of EC gene families to MetaCyc pathways produce conservative pathway abundance estimates, replacing PICRUSt1's bag-of-genes approach [s:007] [s:014].
6. **Phenotype predictions are generated:** Binary predictions for 41 microbial phenotypes (e.g., "Glucose utilizing," "Denitrifier") are produced based on IMG genome annotations [s:015].
7. **The procedure is re-run per dataset:** Each input dataset triggers a fresh phylogenetic placement and prediction run, allowing users to utilize custom reference databases optimized for specific microbial niches [s:006].

## 5. Concrete Walkthrough / Core Equation

Consider a toy example where three ASVs are placed onto a reference tree with known gene family copy numbers. The core operation is: predicted metagenome abundance for gene family *g* in sample = Σ over ASVs of (ASV relative abundance × predicted gene copy number for that ASV, corrected by 16S rRNA gene copy number) [s:007]. We verify this multiplicative-then-summed identity with a small fixed array. `[d:toy_check]`

```python
# [d:toy_check]
import numpy as np

# Three ASVs with relative abundances summing to 1
asv_abundance = np.array([0.5, 0.3, 0.2])

# Predicted gene family copy numbers (before 16S correction)
gene_copy_raw = np.array([2.0, 1.0, 3.0])

# 16S rRNA gene copy numbers for correction
copy_16s = np.array([1.0, 2.0, 1.0])

# Corrected gene copy = raw_copy / 16S_copy (per ASV)
gene_copy_corrected = gene_copy_raw / copy_16s

# Predicted metagenome abundance = sum(abundance * corrected_copy)
predicted_metagenome = np.sum(asv_abundance * gene_copy_corrected)

# Manual check: 0.5*(2/1) + 0.3*(1/2) + 0.2*(3/1) = 1.0 + 0.15 + 0.6 = 1.75
assert np.isclose(predicted_metagenome, 1.75), f"Got {predicted_metagenome}"
```

This confirms the formula: predicted metagenome = Σᵢ (abundanceᵢ × raw_copyᵢ / 16S_copyᵢ), which is exactly the procedure described in PICRUSt2 where ASVs are corrected by their 16S rRNA gene copy number and then multiplied by their functional predictions [s:007] [d:toy_check].

## 6. Verification & Where It Breaks

PICRUSt2 was validated on seven published datasets spanning human-associated (57 Cameroonian stool, 91 Indian stool, 137 HMP body sites) and non-human-associated (77 non-human primate stool, 8 mammalian stool, 6 ocean, 22 blueberry rhizosphere) environments [s:010]. Spearman correlations between predicted and MGS-observed KO abundances ranged from a mean of 0.79 (sd = 0.028; primate stool) to 0.88 (sd = 0.019; Cameroonian stool), and PICRUSt2 predictions were either better than or comparable with the best competing method across all seven datasets [s:011]. For differential abundance testing, PICRUSt2 displayed the highest F1 score (ranging from 0.46–0.59; mean = 0.51; sd = 0.06), though all prediction tools showed relatively low precision (PICRUSt2 precision ranged from 0.38–0.58; mean = 0.48; sd = 0.08) [s:013]. Phenotype predictions achieved mean F1 = 84.8% (sd = 9.01%), precision = 86.5% (sd = 6.21%), and recall = 83.5% (sd = 11.4%) [s:015]. However, a critical caveat is that shuffled-ASV predictions (which randomize ASV labels within a dataset) captured the majority of the correlation signal, meaning dataset-level functional structure dominates over sample-specific resolution [s:012] [s:014]. Additionally, amplicon-based predictions cannot distinguish strain-specific functionality and are biased toward existing reference genomes, making rare environment-specific functions less likely to be identified [s:016].
