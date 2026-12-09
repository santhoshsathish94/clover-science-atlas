---
schema_version: '2.1'
id: PMC-6323892
kind: solved_problem
title: 'CADD: predicting the deleteriousness of variants throughout the human genome'
year: 2018
streams:
- biology-genetics
solved_by: Human
epistemic_status: replicated
distillation_status: trusted
source_tier: A
license: cc-by
source_sha256: e6218290f5d3ea16107c3a46c1b33a3548cb780a6081228f44ed0827c06c2b35
one_sentence_insight: CADD scores any genetic variant's deleteriousness genome-wide
  by training on evolutionary fixation as a neutral proxy versus simulated de novo
  variants as a deleterious proxy, bypassing biased curated databases.
the_trick: 'The key mechanism is exploiting evolutionary history as a free, massive
  labeling signal: variants fixed in humans since divergence from the common ancestor
  with apes (95–100% allele frequency, absent in the inferred ancestor) are treated
  as proxy-neutral because they survived millions of years of purifying selection,
  while simulated de novo variants with matching sequence composition serve as proxy-deleterious
  because they have never been filtered by selection. This yields over 30 million
  training examples spanning coding and non-coding regions, eliminating the ascertainment
  bias of curated pathogenicity databases and enabling integration of 60+ diverse
  genomic annotations without overfitting.'
counterfactual: Without the evolutionary proxy strategy, training would be confined
  to the relatively limited number of variants with confirmed pathogenic or benign
  status in curated databases like ClinVar or HGMD, which suffer from ascertainment
  bias toward well-studied variants and genes. The model would lack the sample size
  needed to safely integrate hundreds of features and would inherit the circular dependency
  of learning from only previously classified variants.
enabling_conditions:
- Availability of whole-genome human-ape alignments (Ensembl EPO) to identify fixed
  variants as proxy-neutral labels
- Large-scale genomic annotation resources (ENCODE, RoadMap, PhyloP, GERP++, VEP)
  providing 60+ diverse features per variant
- Computational infrastructure to score all ~9 billion potential SNVs and handle hundreds
  of gigabytes of sparse feature matrices
- PHRED-like scaling convention enabling cross-study comparability of continuous deleteriousness
  scores
problem_structure:
  objects: Single nucleotide variants (SNVs) and insertions/deletions (InDels) across
    the entire human genome, each represented as a high-dimensional sparse feature
    vector of 60+ genomic annotations (conservation scores, regulatory marks, protein
    substitution metrics, variant effect predictions).
  unknown: A continuous deleteriousness score for every possible variant at every
    genomic position, mapped to a PHRED-like scale reflecting relative ranking among
    all ~9 billion potential SNVs.
  constraints: Training labels are noisy proxies (fixation ≠ guaranteed benign; simulated
    de novo ≠ guaranteed deleterious). Annotations are incomplete for alternative
    haplotypes, non-primary contigs, and mitochondrial DNA. Feature space is extremely
    high-dimensional and sparse. No universal pathogenicity cutoff exists because
    appropriate thresholds depend on phenotype severity, dominance, and study context.
  objective: Maximize the ability to rank truly pathogenic variants above benign ones
    (measured by AUROC on external validation sets like ClinVar vs. ExAC common variants)
    while covering both coding and non-coding regions genome-wide.
  regime: Whole-genome scale with ~9 billion potential SNVs, ~30 million training
    examples, and hundreds of features per variant—operating in a regime where massive
    sample size compensates for noisy proxy labels and high-dimensional sparse features.
  invariants: The PHRED-like scaling preserves the ordinal ranking of raw scores regardless
    of the underlying score distribution. The proxy-neutral set is defined by a fixed
    evolutionary criterion (allele frequency 95–100% in humans, absent in human-ape
    ancestor) that is independent of any particular disease or gene, ensuring the
    training signal is genome-wide and unbiased with respect to clinical ascertainment.
failed_attempts:
- approach: Training classifiers on curated databases of known pathogenic versus benign
    variants (e.g., ClinVar, HGMD)
  operator_class: prior_heuristic
  failure_class: non_identifiability_or_confounding
  why_it_failed: Curated databases contain only variants that have been studied and
    classified, creating ascertainment bias and a circular dependency where the model
    learns to replicate existing classification decisions rather than discovering
    genuine deleteriousness signals. The relatively limited number of confirmed variants
    constrains training set size and skews the model toward well-studied genes and
    variant types.
  span: s:004
- approach: Tools focused exclusively on coding regions or specific variant types
    (e.g., missense-only predictors)
  operator_class: prior_heuristic
  failure_class: expressiveness_bottleneck
  why_it_failed: Many existing tools address only coding regions or specific variant
    categories, leaving non-coding variants and regulatory elements poorly served,
    which fails to meet the requirement for a genome-wide scoring system covering
    all variant types.
  span: s:003
operator_interface:
  requires:
  - A large unlabeled or weakly-labeled dataset of items spanning the full domain
    space
  - An independent, unbiased proxy signal that correlates with item quality or impact
    (e.g., evolutionary conservation, fixation frequency)
  - A diverse, high-dimensional feature set (>=10 heterogeneous annotation types)
    extractable for every item
  - A generatable negative/comparison set matched in composition to the positive set
  produces:
  - A continuous, genome-wide (domain-wide) calibrated score for every possible item,
    not just observed ones
  - PHRED-scaled rank-percentile scores comparable across studies and builds
  - A single unified scoring function covering all item types (coding, non-coding,
    structural) without type-specific sub-models
  conflicts_with:
  - When the proxy-neutral assumption breaks (e.g., recently fixed variants under
    ongoing selection)
  - When the domain space is too small relative to feature dimensionality (overfitting
    risk)
  - When a single binary pathogenic/benign cutoff is required rather than a continuous
    ranking
operator_card:
  operator_class: problem_reduction_or_unified_interface
  abstract_form: 'Replace a biased, small labeled training set with a large, unbiased
    contrast set derived from an independent proxy signal (fixation vs. de novo),
    then train a high-capacity classifier on diverse features to produce a calibrated
    continuous score over the entire domain space.

    '
  before_state: 'A classification problem where labeled examples are scarce, biased
    toward items that were previously studied, and cover only a small fraction of
    the full input space. Existing tools are fragmented across item types with no
    unified scoring function.

    '
  obstacle: 'Ascertainment bias in curated labels creates a circular dependency: the
    model can only learn from variants that were already studied, which are non-representative
    of the full space. The number of confirmed labels is too small to support a high-dimensional
    feature model without overfitting.

    '
  transformation: '(1) Construct a proxy-neutral set from items that reached fixation
    (proxy for neutrality via purifying selection over evolutionary time). (2) Construct
    a proxy-deleterious set by simulating de novo items matched in composition. (3)
    Extract >60 heterogeneous features per item. (4) Train a regularized linear classifier
    on the massive contrast set. (5) Score all possible items in the domain. (6) Apply
    rank-based PHRED transformation for calibrated, interpretable output.

    '
  invariant_exploited: 'Evolutionary fixation frequency serves as an unbiased proxy
    for selective neutrality: variants fixed since a known divergence point have survived
    purifying selection, providing a natural, large-scale ground-truth label that
    is independent of human curation effort.

    '
  cost_paid: 'The proxy labels are an imperfect approximation—some proxy-deleterious
    variants are truly neutral and some proxy-neutral variants may have subtle effects.
    Requires >60 diverse annotation pipelines to be pre-computed for the entire domain
    space (hundreds of GB of feature data). The linear model sacrifices non-linear
    feature interactions for scalability and overfitting resistance.

    '
  preconditions:
  - An evolutionary or temporal divergence point exists to define fixation-based neutrality
    proxy
  - A generatable negative set can be simulated with matched composition to the positive
    set
  - A sufficiently diverse feature set (>=10 types) is available for every item in
    the domain
  - The domain space is enumerable (all possible items can be scored exhaustively)
  failure_modes:
  - Proxy-neutral assumption fails when fixation is driven by drift rather than selection
    (small effective population size)
  - Feature annotations are unavailable for certain sub-regions of the domain (e.g.,
    unannotated regions)
  - A single universal pathogenicity cutoff is imposed, discarding the continuous
    information and introducing threshold-dependent errors
  - Domain-specific biological differences (e.g., different mutation rates, different
    selection pressures) violate the uniformity assumption of the proxy
sources:
- id: PMC-6323892
  title: 'CADD: predicting the deleteriousness of variants throughout the human genome'
  url: https://doi.org/10.1093/nar/gky1016
solves:
- P-cadd-predicting-the-deleteriousness-of-variants-througho
uses:
- evolutionary-fixation-as-neutrality-proxy
- large-scale-feature-integration-ml-classification
- phred-rank-scaling
breaks_obstacle:
- ascertainment-bias-in-curated-label-sets
- limited-labeled-training-data-for-genome-wide-scoring
depends_on:
- id: PMC-2719288
  span: s:002
- id: PMC-3795411
  span: s:002
- id: PMC-4481139
  span: s:002
- id: PMC-3712628
  span: s:002
- id: PMC-2857523
  span: s:002
- id: PMC-6128408
  span: s:002
combines_with: []
provenance:
  memory_snapshot_sha: 5267dabc9a63
  domain_engineer:
    role: eng-13
    exec_on: eng-13
    box: BoxD
    port: '19013'
    tok_s: 59.54
  clarity_editor:
    role: eng-08
    exec_on: eng-00
    box: BoxA
  operator_normalizer:
    role: eng-10
    exec_on: eng-00
    box: BoxA
  intake_triage:
    role: eng-11
    exec_on: eng-14
    box: BoxD
  faithfulness_auditor:
    role: eng-18
    exec_on: eng-17
    box: BoxE
    score: 5
  blind_critic:
    role: eng-16
    exec_on: eng-17
    box: BoxE
    score: 5
---

## 0. One-Sentence Insight & The Trick
- **One-Sentence Insight:** CADD ranks genetic variants throughout the human genome by training a machine learning model on a massive, unbiased contrast between fixed human variants and simulated de novo variants, rather than relying on the relatively limited number of variants with known pathogenic or benign status [s:004].
- **The Trick:** The core innovation is using evolutionary fixation as a proxy for neutrality: variants fixed or nearly fixed in humans since the last human-ape ancestor are assumed "proxy-neutral" because they persisted despite millions of years of purifying selection, while simulated de novo variants with matching sequence composition serve as "proxy-deleterious" [s:004][s:009].
- **Counterfactual:** Without this evolutionary proxy strategy, CADD would be constrained by the "relatively limited number of genomic variants for which pathogenic or benign status is 'known'" and would suffer from ascertainment bias inherent to curated sets like ClinVar or HGMD [s:004][s:032].

## 1. What Was the Problem?
Human genome sequencing is now routine and facilitates the ascertainment of millions of genetic variants within individuals and hundreds of millions of variants across populations, but the interpretation of genetic variants remains an enormous challenge [s:002]. Genetic strategies to identify phenotypically impactful variants—genome-wide association, linkage, and family or trio studies—are limited by statistical power and other factors [s:002]. The core bottleneck is prioritization: from thousands to millions of candidate variants discovered in clinical or population studies, researchers need a systematic way to identify those most likely to be deleterious and potentially pathogenic [s:015]. This includes de novo, dominant, and recessive variants from family-based sequencing as well as variants identified in population-based studies [s:015].

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)
Traditional approaches relied on training classifiers using curated databases of known pathogenic versus benign variants, but these datasets suffer from ascertainment bias—they contain only variants that have been studied and classified, creating a circular dependency [s:004][s:032]. The number of variants with confirmed pathogenic or benign status is "relatively limited," which constrains both training set size and introduces bias toward variants that happen to have been studied [s:004]. Additionally, many existing tools focus narrowly, leaving non-coding variants poorly served, whereas CADD's key advantages include "the capacity to score both coding and non-coding variants" [s:005]. The challenge was to create a scoring system that could handle diverse variant types across the entire genome while avoiding the bias of curated training sets [s:005].

## 3. What Solution Worked
CADD integrates "more than 60 different, diverse annotations" including genomic features, gene model annotations, evolutionary constraint metrics (PhyloP, PhastCons, GERP++), epigenetic measurements from ENCODE and RoadMap projects, and functional predictions (SIFT, PolyPhen2, Grantham) into a single machine learning model [s:010]. The model is trained on more than 30 million variants: 15 million proxy-neutral SNVs and 1.8 million proxy-neutral InDels (variants fixed in humans but absent in the inferred human-ape ancestor genome from Ensembl EPO alignments) contrasted against a matching set of simulated de novo variants [s:005][s:009]. This massive training set allows integration of many annotations without substantial risk of overfitting [s:005]. The final scores are transformed into PHRED-like scaled scores based on the genome-wide distribution of all ~9 billion potential SNVs, making them directly comparable across studies [s:003][s:012].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)
1. **Define proxy-neutral training set:** Identify variants with 95–100% allele frequency in humans that are absent in the inferred genome sequence of the human-ape ancestor (15 million SNVs and 1.8 million InDels identified from Ensembl EPO whole genome alignments) [s:009].
2. **Generate proxy-deleterious set:** Use the sequence composition of the proxy-neutral variants to simulate a matching set of de novo variants free of selective pressure [s:009].
3. **Extract diverse annotations:** Apply more than 60 annotations including VEP variant effects, conservation scores, DNase hypersensitivity, transcription factor binding, expression levels, and amino acid substitution scores [s:010].
4. **Train classification model:** Use L2-regularized logistic regression (or linear SVM in v1.0 via LIBOCAS) on sparse matrix representation to handle hundreds of gigabytes of fully annotated training data [s:018].
5. **Score all potential variants:** Calculate raw scores for all ~9 billion potential SNVs (three non-reference alleles at each position of the reference assembly) using the trained model [s:003].
6. **PHRED transformation:** Convert raw scores to PHRED-scaled scores using a conversion table derived from relative ranking, where a scaled score of 10 indicates a raw score in the top 10% and a score of 20 indicates the top 1% of all possible reference genome SNVs [s:012].
7. **Validate externally:** Test performance on ClinVar pathogenic vs. ExAC common variants (mean allele frequency > 0.05), achieving AUROC performance on par with dedicated missense scores like PolyPhen2 and PROVEAN [s:019][s:020].

## 5. Concrete Walkthrough / Core Equation
The PHRED-like scaling transforms raw machine learning scores into an interpretable rank-based metric. For a raw score `r`, the PHRED-scaled score is calculated as `-10 * log10(rank_percentile)`, where rank_percentile is the fraction of all ~9 billion potential SNVs with lower raw scores [d:toy_check].

```python
# [d:toy_check]
import numpy as np

# Toy example: 5 variants with raw scores, total population = 1000
raw_scores = np.array([0.8, 0.6, 0.4, 0.2, 0.1])
total_variants = 1000

# Calculate rank percentiles (fraction of variants with lower scores)
sorted_indices = np.argsort(raw_scores)
rank_percentiles = np.zeros(len(raw_scores))

for i, idx in enumerate(sorted_indices):
    count_lower = np.sum(raw_scores < raw_scores[idx])
    rank_percentiles[idx] = count_lower / total_variants

# PHRED-like scaling: -10 * log10(1 - percentile)
phred_scores = -10 * np.log10(1 - rank_percentiles)

# Verify: highest raw score should have highest PHRED score
assert np.argmax(raw_scores) == np.argmax(phred_scores), "PHRED preserves ranking"
assert phred_scores[0] > phred_scores[4], "Top variant scores higher than bottom"
```

## 6. Verification & Where It Breaks
CADD's performance is validated by its ability to separate ClinVar pathogenic variants from ExAC common variants (mean allele frequency > 0.05), achieving AUROC performance on par with dedicated protein missense variant scores like PolyPhen2 and PROVEAN [s:019][s:020]. The model extends beyond missense variants to other variant effect categories, including experimental assessments of transcriptional regulatory influence [s:019]. CADD v1.4 provides scores for GRCh38 and shows very similar score distributions to GRCh37 builds, with a Pearson correlation of 0.79 when compared through coordinate liftover on a random sample of sites [s:021]. However, CADD has limitations: the proxy-neutral/proxy-deleterious labels provide an "imperfect approximation" of true benign/pathogenic status, as an unknown proportion of proxy-deleterious variants are certainly neutral [s:006]. The tool does not support alternative haplotypes, other contigs, or mitochondrial variants due to annotation availability and biological differences [s:023]. Declaring a single universal cutoff for pathogenicity is flawed—it would result in a substantial loss of information from binarizing continuous-valued scores, and the appropriate threshold depends on phenotype severity, dominance, and available resources [s:014].
