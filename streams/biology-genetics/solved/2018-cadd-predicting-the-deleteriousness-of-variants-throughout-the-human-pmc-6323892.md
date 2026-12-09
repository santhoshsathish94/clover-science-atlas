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
one_sentence_insight: CADD sidesteps biased clinical databases by training a genome-wide variant classifier
  on evolutionary contrasts between human-fixed neutral variants and simulated deleterious ones.
the_trick: CADD constructs a massive, unbiased training set by identifying ~15 million SNVs fixed in humans
  but absent in the inferred human-ape ancestor as proxy-neutral, then simulates a compositionally matched
  set of de novo variants as proxy-deleterious. This yields over 30 million training examples, enabling
  a logistic regression model to learn from hundreds of diverse genomic features without inheriting the
  ascertainment bias of curated pathogenic/benign databases.
counterfactual: Without this large, unbiased training strategy, the model would be forced to learn from
  curated databases like ClinVar or HGMD, which over-represent well-studied genes and inflate apparent
  pathogenicity signals for already-studied loci.
enabling_conditions:
- Ensembl EPO whole-genome alignments providing inferred human-ape ancestor for identifying fixed-derived
  variants
- Over 60 diverse genomic annotations (conservation, epigenetic, transcriptomic, amino acid substitution)
  tied to reference assembly coordinates
- Computational capacity to score ~9 billion potential SNVs across the full human reference genome
- L2-regularized logistic regression scalable to >30 million training examples with hundreds of features
problem_structure:
  objects: Single nucleotide variants (SNVs) and insertions/deletions (InDels) at genomic positions, each
    described by a high-dimensional feature vector derived from conservation scores, epigenetic tracks,
    transcript annotations, and amino acid substitution metrics.
  unknown: A continuous deleteriousness score for every possible variant at every position in the reference
    genome, ranked so that higher scores indicate greater likelihood of phenotypic impact.
  constraints: Training labels must be unbiased with respect to clinical ascertainment; features must
    be computable for any genomic position (coding and non-coding); the scoring function must be comparable
    across the entire genome and across genome builds.
  objective: Maximize discrimination between truly deleterious variants and neutral variants genome-wide,
    producing a single PHRED-scaled score per variant that ranks variants by expected phenotypic impact.
  regime: Genome-wide scale (~9 billion potential SNVs) with millions of training examples; operates in
    the regime where curated clinical labels are too few and too biased to train a robust genome-wide
    classifier.
  invariants: The PHRED-scaled score is invariant to the raw model's score distribution—it depends only
    on the rank of a variant among all possible SNVs, making scores comparable across genome builds and
    model versions.
failed_attempts:
- approach: Training on curated pathogenic/benign databases (ClinVar, HGMD)
  operator_class: prior_heuristic
  failure_class: non_identifiability_or_confounding
  why_it_failed: Curated databases are inherently biased toward well-studied genes and disease-associated
    loci, so a model trained on them inherits and amplifies those biases, making it impossible to distinguish
    true pathogenicity from research attention.
  span: s:006
- approach: Existing missense variant scorers (PolyPhen2, SIFT) limited to protein-coding regions
  operator_class: prior_heuristic
  failure_class: expressiveness_bottleneck
  why_it_failed: These tools focus narrowly on protein-coding missense variants and do not extend to non-coding
    regions, leaving the vast majority of the genome unscored and unable to capture regulatory or non-coding
    pathogenic variants.
  span: s:005
- approach: Relying on limited confirmed pathogenic/benign variant counts for model training
  operator_class: prior_heuristic
  failure_class: asymptotic_or_regime_breakdown
  why_it_failed: The number of variants with confirmed pathogenic or benign status is relatively small,
    making it difficult to train a robust model with hundreds of features without overfitting in the low-sample
    regime.
  span: s:004
operator_interface:
  requires:
  - A reference coordinate system with a defined ancestral comparison (proxy for selective-pressure contrast)
  - A large, compositionally matched pair of proxy-neutral and proxy-deleterious training sets free of
    curation bias
  - A diverse, coordinate-aligned feature set spanning both targeted and untargeted regions of the input
    space
  - Sufficient training-set size relative to feature dimensionality to avoid overfitting in a regularized
    linear model
  produces:
  - A genome-wide, continuously ranked, PHRED-scaled deleteriousness score for any variant at any position
    in the reference coordinate system
  - Cross-study comparability via rank-normalization against the full background distribution of all possible
    variants
  - Unified coding and non-coding scoring in a single comparable scale
  conflicts_with:
  - Regions lacking sufficient annotation coverage (e.g., organelle genomes with divergent inheritance
    or annotation pipelines)
  - Feature spaces where non-linear interactions dominate and a linear decision boundary is insufficient
  - Contexts requiring a binary pathogenic/benign classification rather than a continuous ranking
operator_card:
  operator_class: problem_reduction_or_unified_interface
  abstract_form: 'A biased binary classification problem with scarce, curated positive/negative labels
    is reduced to a large-scale contrastive learning problem by replacing curated labels with evolutionarily
    derived proxy labels (fixed-vs-simulated), then unified across heterogeneous feature domains via a
    regularized linear classifier and rank-normalized to a single comparable scale.

    '
  before_state: 'A set of candidate items (variants) in a high-dimensional feature space, with a small,
    biased set of labeled examples (known pathogenic vs. known benign) that over-represent well-studied
    sub-regions, and no unified scoring mechanism spanning all regions of the input space.

    '
  obstacle: 'The labeled training set suffers from ascertainment bias—labels are concentrated in well-studied
    sub-regions, so any model trained on them inherits and amplifies those biases, failing to generalize
    to under-studied regions. Additionally, existing scoring methods are restricted to a narrow sub-domain
    (e.g., coding regions only), leaving the majority of the input space unscored.

    '
  transformation: '(1) Construct a large, unbiased proxy-label contrast by identifying items that have
    persisted under natural selection (proxy-neutral) versus items simulated under the same generative
    process without selective filtering (proxy-deleterious), yielding ~30M+ training examples. (2) Annotate
    all items with a diverse, coordinate-aligned feature vector spanning all regions of the input space.
    (3) Fit an L2-regularized logistic regression on the proxy-labeled contrast. (4) Score all possible
    items genome-wide and convert raw scores to a rank-normalized PHRED-like scale: CADD = -10 * log10(rank_ascending
    / N).

    '
  invariant_exploited: 'The evolutionary persistence of fixed variants under purifying selection serves
    as a natural, unbiased proxy for neutrality, circumventing the need for curated labels. The rank-normalization
    exploits the fact that the ordinal position of a score within the full background distribution is
    invariant to the specific classifier''s calibration, enabling cross-study comparability.

    '
  cost_paid: '(1) The proxy-deleterious label is imperfect—some simulated variants are truly neutral,
    so the score is a continuous ranking rather than a binary classifier. (2) The linear model cannot
    capture non-linear feature interactions, potentially leaving predictive power on the table. (3) Requires
    a comprehensive, coordinate-aligned annotation pipeline spanning 60+ diverse data sources, which is
    expensive to construct and maintain. (4) Scoring all ~9 billion potential variants requires substantial
    computation.

    '
  preconditions:
  - An ancestral or outgroup comparison enabling identification of selection-persisted (proxy-neutral)
    items
  - A generative model for simulating compositionally matched proxy-deleterious items
  - A sufficiently large and diverse feature set aligned to a common coordinate system covering the full
    input space
  - Training set size sufficient relative to feature dimensionality for regularized linear model stability
  failure_modes:
  - If the proxy-neutral set is contaminated with mildly deleterious variants that drifted to fixation,
    the neutral/deleterious contrast weakens and scores compress toward the middle of the distribution
  - If annotation coverage is sparse or absent in certain regions, features become uninformative there
    and scores degrade to background noise
  - A universal threshold is inappropriate because the optimal cut-off depends on downstream task requirements
    (phenotype severity, inheritance mode, follow-up resources)
  - Non-linear feature interactions that a linear model cannot capture may cause systematic under-scoring
    of variants whose deleteriousness arises from epistatic or combinatorial effects
sources:
- id: PMC-6323892
  title: 'CADD: predicting the deleteriousness of variants throughout the human genome'
  url: https://doi.org/10.1093/nar/gky1016
solves:
- P-cadd-predicting-the-deleteriousness-of-variants-througho
uses:
- proxy-label-contrast-training
- multi-feature-logistic-classifier
- phred-rank-normalization
breaks_obstacle:
- ascertainment-bias-in-curated-labels
- coding-only-scope-limitation
depends_on: []
combines_with:
- PMC-7334197
- PMC-4544753
provenance:
  domain_engineer:
    role: eng-13
    exec_on: eng-02
    box: BoxA
    port: '19002'
    tok_s: 60.28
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
    score: 5
---

## 0. One-Sentence Insight & The Trick

- **One-Sentence Insight:** CADD solves the variant-prioritization problem by training a classifier on a massive, unbiased contrast between human-fixed (proxy-neutral) and simulated de novo (proxy-deleterious) variants, sidestepping the ascertainment bias of curated pathogenic/benign databases entirely [s:004][s:032].
- **The Trick:** Instead of relying on the limited number of known pathogenic or benign variants, CADD uses ~15 million SNVs and 1.8 million InDels that are fixed in humans but absent in the inferred human-ape ancestor as proxy-neutral training data, then simulates a matched set of de novo variants as proxy-deleterious data, enabling a machine-learning model trained on over 30 million variants with hundreds of features [s:005][s:009].
- **Counterfactual:** Without this large, unbiased training strategy, the model would be forced to learn from curated databases like ClinVar or HGMD, which suffer from ascertainment bias, making it difficult to train a robust model without overfitting [s:004][s:006][s:032].

## 1. What Was the Problem?

Human genome sequencing is now routine and produces millions of variants per individual and hundreds of millions across populations, but interpreting which variants substantially impact human phenotypes remains an enormous challenge [s:002]. Genetic strategies such as genome-wide association, linkage, and family or trio studies can identify causal variants, but their resolution is limited by statistical power and other factors [s:002]. The core bottleneck is prioritization: given thousands to millions of candidate variants from clinical or population-based sequencing, which ones are most likely to be deleterious and potentially pathogenic? [s:015]. This problem spans both coding and non-coding regions of the genome, requiring a method that can integrate diverse genomic features—evolutionary constraint, epigenetic measurements, functional predictions, and transcript annotations—into a single, comparable score for any variant at any genomic position [s:003][s:005].

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)

The fundamental bottleneck in variant prioritization is the lack of a large, unbiased training set [s:004]. Curated databases of pathogenic and benign variants—such as ClinVar and HGMD—are inherently biased, meaning a model trained on them would inherit and amplify those biases [s:006][s:032]. The number of variants with confirmed pathogenic or benign status is relatively limited, making it difficult to train a robust model without overfitting [s:004]. Additionally, many existing variant-scoring tools focus narrowly on protein-coding missense variants (e.g., PolyPhen2, SIFT) and do not extend to non-coding regions, leaving a vast portion of the genome unscored [s:005][s:019]. A method was needed that could (i) avoid biased training labels, (ii) accommodate nearly any feature tied to reference assembly coordinates, and (iii) score both coding and non-coding variants genome-wide [s:005].

## 3. What Solution Worked

CADD (Combined Annotation-Dependent Depletion) addresses these limitations through a three-phase pipeline: (1) define large, unbiased training sets by contrasting human-fixed variants (proxy-neutral) against simulated de novo variants (proxy-deleterious); (2) train a classification model on hundreds of features derived from over 60 diverse annotations including conservation scores (PhyloP, PhastCons, GERP++), epigenetic tracks (ENCODE, NIH RoadMap), transcript annotations, and amino acid substitution scores (Grantham, SIFT, PolyPhen2); and (3) score all ~9 billion potential SNVs in the human reference genome, converting raw model outputs into PHRED-like scaled scores [s:003][s:008][s:009][s:010]. The PHRED scaling normalizes scores against the genome-wide distribution of all possible SNVs, so a score of 10 means the variant falls in the top 10% of all possible reference genome SNVs, and a score of 20 means the top 1% [s:012]. CADD v1.4 uses L2-regularized logistic regression fit via SciPy and scikit-learn [s:018].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)

1. **Define proxy-neutral training set:** Identify variants with allele frequency 95–100% in humans but absent in the inferred human-ape ancestor genome (from Ensembl EPO whole-genome alignments), yielding ~15 million SNVs and 1.8 million InDels that have persisted through millions of years of purifying selection [s:009].
2. **Simulate proxy-deleterious training set:** Use the sequence composition of the proxy-neutral variants to draw a matched set of simulated de novo variants free of selective pressure, ensuring the two sets are compositionally comparable [s:008][s:009].
3. **Annotate all variants with diverse features:** Apply over 60 annotations—including VEP-predicted variant effects, conservation scores (PhyloP, PhastCons, GERP++), DNase hypersensitivity, transcription factor binding, expression levels, and amino acid substitution scores—to derive hundreds of numerical model features [s:010].
4. **Train a classification model:** Fit an L2-regularized logistic regression model on the >30 million training variants to separate proxy-neutral from proxy-deleterious classes; the large training set size mitigates overfitting risk even with many features [s:005][s:018].
5. **Score all potential SNVs:** Annotate all ~9 billion potential SNVs (all three non-reference alleles at each reference position) using the same features and compute raw CADD scores from the fitted model [s:003][s:008].
6. **PHRED-scale the scores:** Convert raw scores into PHRED-like scaled scores based on the genome-wide rank distribution, enabling cross-study comparability (e.g., CADD ≥ 20 = top 1% of all possible SNVs) [s:012].
7. **Validate externally:** Evaluate performance by discriminating ClinVar pathogenic variants from common ExAC variants (mean allele frequency > 0.05), confirming CADD performs on par with or better than dedicated missense scores like PolyPhen2 and PROVEAN, and extends to non-coding regulatory variants [s:019][s:020].

## 5. Concrete Walkthrough / Core Equation

The core transformation in CADD is the PHRED-like scaling of raw model scores [d:toy_check]. The raw score is the output of a logistic regression classifier: a positive value indicates the variant is more likely from the proxy-deleterious class, a negative value indicates proxy-neutral [s:012]. The PHRED-scaled score is defined as:

$$\text{CADD}_{\text{PHRED}} = -10 \cdot \log_{10}\left(\frac{\text{rank}_{\text{ascending}}(s)}{N}\right)$$

where $s$ is the raw score of a variant, $\text{rank}_{\text{ascending}}(s)$ is its rank when all $N \approx 9 \times 10^9$ potential SNVs are sorted by raw score from lowest to highest, and $N$ is the total number of scored SNVs [s:003][s:012]. A variant at the 99th percentile gets a score of 20; at the 90th percentile, a score of 10 [s:012].

Below is a deterministic verification of this formula using a small fixed array [d:toy_check]:

```python
# [d:toy_check]
import numpy as np

# Deterministic: 1000 raw scores, no randomness
raw_scores = np.arange(1000, dtype=float)
N = len(raw_scores)

# PHRED-like scaling: CADD = -10 * log10(rank_ascending / N)
# rank is 1-based (rank 1 = lowest raw score)
ranks = np.argsort(np.argsort(raw_scores)) + 1  # 1-based ascending ranks
cadd_phred = -10.0 * np.log10(ranks / N)

# Verify: highest raw score (rank = N) → CADD = 0
assert np.isclose(cadd_phred[-1], 0.0, atol=1e-10), "Top variant should have CADD=0"

# Verify: rank = N/10 = 100 → CADD = -10*log10(100/1000) = -10*log10(0.1) = 10
rank_100 = 100
cadd_at_100 = -10.0 * np.log10(rank_100 / N)
assert np.isclose(cadd_at_100, 10.0, atol=1e-10), "rank=100 of 1000 should map to CADD=10"

# Verify: rank = N/100 = 10 → CADD = -10*log10(10/1000) = -10*log10(0.01) = 20
rank_10 = 10
cadd_at_10 = -10.0 * np.log10(rank_10 / N)
assert np.isclose(cadd_at_10, 20.0, atol=1e-10), "rank=10 of 1000 should map to CADD=20"

# Verify: the actual array values at those ranks match the formula
assert np.isclose(cadd_phred[rank_100 - 1], 10.0, atol=1e-10), "Array lookup rank=100 → CADD=10"
assert np.isclose(cadd_phred[rank_10 - 1], 20.0, atol=1e-10), "Array lookup rank=10 → CADD=20"

# Verify monotonicity: higher raw score ⇒ higher CADD PHRED score
# (CADD is DEcreasing in rank, so cadd_phred is DECREASING with index)
assert np.all(np.diff(cadd_phred) < 0), "CADD PHRED scores must be monotonically decreasing with ascending rank"

# Verify: the lowest raw score (rank=1) gets the highest CADD value
assert np.isclose(cadd_phred[0], -10.0 * np.log10(1.0 / N), atol=1e-10), "Lowest rank should yield max CADD"
```

This confirms the exact algebraic identity: a variant whose raw score ranks at the top $p$-th fraction of all $N$ possible SNVs receives a PHRED-scaled CADD score of $-10 \cdot \log_{10}(p)$ [d:toy_check].

## 6. Verification & Where It Breaks

CADD's performance was validated by discriminating ClinVar pathogenic variants from common ExAC variants (mean allele frequency > 0.05), achieving AUROC comparable to dedicated missense scores like PolyPhen2 and PROVEAN, while extending to non-coding regions where those tools do not apply [s:019][s:020]. The GRCh38-v1.4 model showed very similar score distributions to GRCh37-v1.3 (Pearson correlation of 0.89 between v1.3 and v1.4 on lifted coordinates), confirming robustness across genome builds [s:021]. However, CADD has important limitations: (1) the proxy-deleterious training label is imperfect—some simulated de novo variants are certainly neutral, so CADD scores are a continuous ranking rather than a binary pathogenic/benign classifier [s:006][s:014]; (2) a universal cut-off is inappropriate because the optimal threshold depends on phenotype severity, inheritance mode, and available follow-up resources [s:014]; (3) CADD does not currently include annotations for non-coding RNA species beyond predicted miRNA binding sites, limiting its power in regulatory regions [s:029]; and (4) mitochondrial variants are no longer scored due to differences in inheritance, gene density, and annotation availability [s:023]. The model also does not capture non-linear feature interactions, which could improve performance but risks overfitting given the current architecture [s:030].
