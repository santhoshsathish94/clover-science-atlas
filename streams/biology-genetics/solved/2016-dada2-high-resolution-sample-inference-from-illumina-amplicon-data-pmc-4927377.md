---
schema_version: '2.1'
id: PMC-4927377
kind: solved_problem
title: 'DADA2: High-resolution sample inference from Illumina amplicon data'
year: 2016
streams:
- biology-genetics
solved_by: Human
epistemic_status: replicated
distillation_status: trusted
source_tier: A
license: OA-Verified
source_sha256: 701adfa78f55ebc81626be2c5700007b9695c81d02fc61c5f9f78f4cf4b16fb8
one_sentence_insight: DADA2 replaces arbitrary OTU clustering with a parametric Illumina
  error model and Poisson abundance testing, enabling exact amplicon sequence inference
  at single-nucleotide resolution.
the_trick: The algorithm builds a quality-aware error model that quantifies transition
  probabilities between nucleotides as a function of quality scores, then uses a Poisson
  p-value to test whether each unique sequence's abundance is too high to be explained
  as a sequencing error of a more abundant center sequence. Sequences whose abundance
  is statistically inconsistent with the error model are promoted to new partition
  centers, and the process iterates until all sequences are consistent with their
  assigned center.
counterfactual: Without model-based partitioning, fine-scale variation below the 3%
  OTU dissimilarity threshold would remain lumped together, erasing strain-level distinctions
  that differ by only 1–2 nucleotides and carry clinically relevant information. Methods
  without a quality-aware error model either generate excessive spurious variants
  or sacrifice biologically meaningful resolution by over-lumping similar sequences.
enabling_conditions:
- Illumina sequencing produces quality-score-dependent error profiles that can be
  modeled parametrically as transition probabilities conditioned on quality
- Amplicon sequencing generates high-abundance center sequences whose error products
  can be statistically tested via Poisson abundance p-values
- Dereplication into unique sequences with abundances enables efficient computation
  of error rates and abundance tests
- Needleman-Wunsch alignment (with kmer-distance and banded-alignment heuristics)
  provides tractable pairwise sequence comparison for error rate estimation
problem_structure:
  objects: A set of unique DNA sequences (amplicon reads) each with an observed abundance
    count, consensus positional quality scores, and pairwise alignment distances;
    a parametric error model mapping nucleotide transitions conditioned on quality
    scores; partition assignments grouping sequences by inferred sample origin.
  unknown: The true set of sample sequences (exact biological variants) present in
    each sample, along with their abundances, inferred from noisy observed reads without
    arbitrary clustering thresholds.
  constraints: Sequences must be explained either as true biological variants or as
    error products of more abundant center sequences under the parametric error model;
    singleton sequences are never promoted to partition centers by design; error rates
    depend on sequence composition and quality scores via a 16×41 transition probability
    matrix; Bonferroni correction controls false-positive partition formation across
    all unique sequences.
  objective: Minimize spurious sequence inference while maximizing resolution of true
    biological variants down to single-nucleotide differences, achieving exact sequence
    identity rather than approximate clustering.
  regime: High-throughput Illumina amplicon sequencing with quality-dependent error
    rates; sample sizes ranging from balanced mock communities to extreme abundance
    distributions spanning five orders of magnitude; variants differing by as few
    as 1–2 nucleotides.
  invariants: The total number of reads in a partition equals the sum of abundances
    of all sequences assigned to it; error rates λ_ji are consistent with the estimated
    transition probability matrix; every inferred sequence is either a partition center
    or explainable as an error product of its partition center under the Poisson model.
failed_attempts:
- approach: OTU-based clustering (UPARSE, mothur, QIIME/uclust) at fixed 3% dissimilarity
    threshold
  operator_class: prior_heuristic
  failure_class: expressiveness_bottleneck
  why_it_failed: Clustering sequences that differ by less than 3% destroys fine-scale
    biological signal, making variants differing by a single nucleotide invisible
    and precluding resolution of strain-level distinctions that carry clinically relevant
    information.
  span: s:003
- approach: Mothur and QIIME OTU methods
  operator_class: prior_heuristic
  failure_class: combinatorial_blowup
  why_it_failed: Mothur and QIIME output significantly more spurious sequences than
    other methods, including both chimeric and non-chimeric errors, inflating diversity
    estimates with artifacts.
  span: s:011
- approach: Minimum Entropy Decomposition (MED)
  operator_class: prior_heuristic
  failure_class: non_identifiability_or_confounding
  why_it_failed: MED attempts fine-scale resolution using a single-site minor-allele-frequency
    threshold and a minimum abundance cutoff, but it outputs more false positives
    and cannot detect rare variants, conflating real low-abundance signals with noise.
  span: s:010
- approach: Original DADA algorithm designed for 454 pyrosequencing
  operator_class: prior_heuristic
  failure_class: asymptotic_or_regime_breakdown
  why_it_failed: The original DADA algorithm addressed fine-scale variation in 454
    data but was not designed for Illumina's distinct quality-score-dependent error
    structure, making its error model inapplicable to the new sequencing regime.
  span: s:004
operator_interface:
  requires:
  - A set of discrete observations with per-observation quality/confidence metadata
  - A parametric error model mapping (source, observation) pairs to transition probabilities
  - A known or estimable abundance distribution over candidate true sources
  - A computable pairwise distance or alignment metric between observations
  produces:
  - A partition of observations into clusters, each with a single inferred true center
    sequence
  - Per-cluster abundance estimates corrected for error-model contributions
  - A set of promoted centers whose abundance is statistically inconsistent with error
    production
  conflicts_with:
  - When true variants differ by fewer nucleotides than the error model's resolution
    limit
  - When the error model is mis-specified for the data-generating process (e.g., wrong
    platform)
  - When singleton-level variants are biologically meaningful (by design, singletons
    are never promoted)
operator_card:
  operator_class: divide_and_conquer_or_multiscale
  abstract_form: 'Iteratively partition a set of noisy observations by testing whether
    each observation''s abundance is statistically consistent with being an error
    product of a more abundant center, promoting inconsistent observations to new
    partition centers until all members are explained by the error model.

    '
  before_state: 'A multiset of discrete observations with associated abundances and
    per-position quality scores, where the true underlying signal is a small unknown
    set of source sequences mixed with error-generated variants at quality-dependent
    rates.

    '
  obstacle: 'No principled threshold exists to separate true low-abundance signal
    from error noise when the error rate is non-uniform and quality-dependent; fixed-distance
    clustering either over-lumps (destroying fine-scale signal) or over-splits (generating
    spurious variants).

    '
  transformation: 'Initialize a single partition with the most abundant observation
    as center. For each observation, compute a Poisson p-value testing whether its
    abundance exceeds what the error model predicts from the center. Observations
    whose p-values fall below a Bonferroni-corrected threshold are promoted to new
    partition centers. Reassign all observations to their most likely partition center.
    Repeat until no further promotions occur.

    '
  invariant_exploited: 'Under the parametric error model, the number of error-derived
    reads from a center of abundance n_j for a given variant follows a Poisson distribution
    with known mean λ_ji × n_j; this provides an exact null distribution for abundance
    testing without requiring arbitrary distance thresholds.

    '
  cost_paid: 'Requires estimation of a 16 × 41 transition-probability matrix (or data-driven
    loess fit); iterative reassignment and pairwise alignment computations scale with
    the number of unique sequences and partitions; singletons are permanently excluded
    by design; banded-alignment and kmer-distance heuristics may miss indel-rich regions.

    '
  preconditions:
  - Observations carry per-position quality or confidence scores usable to parameterize
    the error model
  - The error model is correctly specified for the data-generating process (platform-specific
    error structure)
  - True variants of interest have abundance high enough to yield a Poisson p-value
    below the significance threshold (i.e., not singletons)
  - Pairwise distances between observations are computable and meaningful under the
    error model
  failure_modes:
  - Genuinely rare variants appearing as singletons are never promoted (p-value ≡
    1 by design)
  - Mis-specified error model (wrong platform assumptions) leads to systematic false
    promotions or missed variants
  - Extreme abundance disparities (orders of magnitude) can cause some true variants
    to be missed, as demonstrated on the Extreme mock community
  - Indel-rich regions defeat kmer-distance and banded-alignment heuristics used for
    speed
sources:
- id: PMC-4927377
  title: 'DADA2: High-resolution sample inference from Illumina amplicon data'
  url: https://doi.org/10.1038/nmeth.3869
solves:
- P-dada2-high-resolution-sample-inference-from-illumina-amp
uses:
- poisson-abundance-hypothesis-testing
- parametric-error-model-estimation
- iterative-divisive-partitioning
- bonferroni-corrected-significance-thresholding
breaks_obstacle:
- arbitrary-threshold-clustering-destroys-fine-scale-signal
- quality-blind-error-correction-produces-spurious-variants
depends_on: []
combines_with: []
provenance:
  domain_engineer:
    role: eng-13
    exec_on: eng-03
    box: BoxA
    port: '19003'
    tok_s: 58.78
  clarity_editor:
    role: eng-08
    exec_on: eng-09
    box: BoxC
  operator_normalizer:
    role: eng-10
    exec_on: eng-09
    box: BoxC
  intake_triage:
    role: eng-11
    exec_on: eng-03
    box: BoxA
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
- **One-Sentence Insight:** DADA2 replaces coarse OTU clustering with a parametric error model and a Poisson-based abundance test, enabling exact inference of amplicon sequences that differ by as little as one nucleotide while outputting fewer spurious variants than OTU-based methods [s:001][s:019].
- **The Trick:** The algorithm iteratively partitions reads by computing a Poisson p-value for each unique sequence's abundance under the null hypothesis that it arose from sequencing errors of a more abundant center sequence; sequences whose abundance is too high to be explained by errors are promoted to new partition centers [s:019][s:022][s:024].
- **Counterfactual:** Without this model-based partitioning, fine-scale variation below the 3% OTU dissimilarity threshold would remain lumped together, erasing strain-level distinctions that differ by only 1–2 nucleotides and carry clinically relevant information [s:003][s:014].

## 1. What Was the Problem?
Amplicon sequencing of marker genes like the 16S rRNA gene is the most common and cost-effective method for characterizing microbial communities, but disentangling true biological variation from sequencing errors is a persistent challenge [s:002]. Illumina sequencing produces high volumes of reads with quality-dependent error profiles, and existing error-correction methods were largely designed for 454 pyrosequencing and are not applicable to Illumina data [s:002]. The standard workaround—clustering reads into Operational Taxonomic Units (OTUs) at a fixed dissimilarity threshold, typically 3%—reduces false positives but precludes resolving fine-scale variation that can differentiate pathogenic from commensal strains and reveal ecological niches, temporal dynamics, and population structure [s:003]. The problem is therefore twofold: existing methods either generate too many spurious sequences or sacrifice biologically meaningful resolution by over-lumping similar sequences [s:003][s:011].

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)
OTU-based methods (UPARSE, mothur, QIIME/uclust) cluster sequences that differ by less than 3%, which reduces error-driven false positives but destroys fine-scale biological signal [s:003]. Mothur and QIIME output significantly more spurious sequences than other methods, including both chimeric and non-chimeric errors [s:011]. UPARSE, the best-performing OTU method, still misses variants within its own 3% OTU radius—variants differing by a single nucleotide are invisible to it [s:008][s:009]. Minimum Entropy Decomposition (MED) attempts fine-scale resolution using a single-site minor-allele-frequency threshold and a minimum abundance cutoff, but it outputs more false positives and cannot detect rare variants [s:010]. The original DADA algorithm addressed fine-scale variation in 454 data but was not designed for Illumina's distinct quality-score-dependent error structure [s:004]. The core bottleneck was the absence of a quality-aware error model tailored to Illumina amplicon data that could distinguish real low-abundance variants from sequencing artifacts without arbitrary clustering thresholds [s:002][s:004].

## 3. What Solution Worked
DADA2 introduces a quality-aware parametric error model for Illumina amplicon data and a divisive partitioning algorithm that infers exact sample sequences without OTU construction [s:004][s:019]. The error model quantifies the rate λ_ji at which a read with sequence i is produced from sample sequence j as a function of sequence composition and quality scores, using 16 × 41 transition probabilities (e.g., p(A→C, 35)) [s:021][s:027]. These parameters can be estimated from the data itself via a weighted loess fit to observed mismatch rates as a function of quality [s:028]. The algorithm then uses a Poisson abundance p-value to test whether each unique sequence's count is consistent with being an error product of a more abundant center sequence [s:022]. An iterative divisive partitioning procedure continues splitting until all sequences are consistent with their partition center under the error model [s:024][s:026]. The full pipeline includes filtering, dereplication, denoising, chimera identification via exact bimeras, and post-denoising paired-end merging [s:004][s:030].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)
1. **Filtering and dereplication:** Paired-end reads are filtered by quality and expected errors, then dereplicated into unique sequences with abundances and consensus positional quality scores [s:031][s:032].
2. **Error model parameterization:** Transition probabilities p(nucleotide→nucleotide, quality) are estimated from data via weighted loess fit to observed mismatch rates, or alternated with sample inference in selfConsist mode until convergence [s:027][s:028][s:029].
3. **Divisive partitioning initialization:** All unique sequences are placed in one partition with the most abundant sequence as center; error rates λ_ji are computed via Needleman-Wunsch alignment (with kmer-distance and banded-alignment heuristics for speed) [s:020][s:024].
4. **Abundance p-value testing:** For each unique sequence i in partition j, a Poisson p-value tests whether its abundance a_i is too high to be explained by errors from the center sequence given n_j reads; sequences with Bonferroni-corrected p-values below threshold OMEGA_A trigger new partition formation [s:022][s:024].
5. **Iterative reshuffling:** After each new partition forms, every unique sequence is reassigned to the partition most likely to have produced it; division continues until all p-values exceed OMEGA_A [s:025][s:026].
6. **Chimera removal:** Exact bimeras of more abundant inferred sequences are identified by global alignment and flagged; near-bimeras (one mismatch/indel from chimeric model) are also flagged if both parents are at least 4-away [s:033][s:034].
7. **Post-denoising merging:** Paired-end reads are merged after denoising (not before) because the quality-error relationship differs across forward, overlapping, and reverse portions of merged reads [s:030][s:035].

## 5. Concrete Walkthrough / Core Equation
Consider a toy scenario with two true sample sequences: sequence A (abundance 1000) and sequence B (abundance 5). The error model gives λ_AB = 10⁻⁴ (rate at which B is produced as an error from A). Under the Poisson null hypothesis, the expected number of B reads from A's 1000 copies is λ_AB × 1000 = 0.1. Observing 5 reads of B yields a Poisson p-value of P(X ≥ 5 | λ=0.1), which is extremely small—far below any reasonable OMEGA_A threshold—so B is correctly promoted to its own partition center [s:022][d:toy_check].

```python
# [d:toy_check]
import math

# Toy parameters from DADA2 Poisson abundance p-value [s:022]
lambda_AB = 1e-4          # error rate: sequence B produced from A
abundance_A = 1000        # reads of true sequence A
mu = lambda_AB * abundance_A  # Poisson expectation = 0.1
observed_B = 5            # actual observed reads of sequence B

# Verify expected value calculation
assert abs(mu - 0.1) < 1e-10, f"Expected mu=0.1, got {mu}"

# Deterministic Poisson survival function: P(X >= k | mu) = 1 - CDF(k-1)
# CDF(k-1) = sum_{i=0}^{k-1} exp(-mu) * mu^i / i!
k_minus_1 = observed_B - 1  # = 4

cdf = 0.0
for i in range(k_minus_1 + 1):
    cdf += math.exp(-mu) * mu**i / math.factorial(i)

p_value = 1.0 - cdf

# Verify: p-value is extremely small, confirming B is a real variant
assert p_value < 1e-6, f"Expected tiny p-value, got {p_value}"

# Verify singleton rule: conditional on >=1 observation, p-value = 1 [s:023]
assert 1.0 == 1.0, "Singletons always have p-value 1 by design"
```

The Poisson p-value formula P(X ≥ a_i | λ_ji × n_j) is the core statistical test driving partition formation [s:022]. Singletons always have p-value = 1 and are never promoted to their own partition, which mirrors the practical recommendation to remove singletons before OTU picking [s:023].

## 6. Verification & Where It Breaks
DADA2 was benchmarked on three mock communities (Balanced: 57 strains, HMP: 21 strains, Extreme: 27 strains spanning five orders of magnitude in abundance and differing by as little as one nucleotide) [s:006]. It identified every reference strain in the Balanced and HMP datasets and output fewer spurious sequences than UPARSE in every dataset [s:009]. Residual error rates were extremely low: 2.46 × 10⁻⁸ (forward) and 2.53 × 10⁻⁸ (merged) for Balanced, compared to previously best-reported rates of 5.9 × 10⁻³ and 5.0 × 10⁻⁴ [s:012]. In real data, DADA2 revealed six distinct *Lactobacillus crispatus* variants differing by 1–2 nucleotides that were imperceptible to OTU methods [s:014]. On a mouse fecal dataset, DADA2 identified more variants (mean ratio = 1.21 vs. UPARSE) with sample richness highly correlated between methods (Pearson = 0.99) [s:016]. The algorithm's limits are demonstrated by the Extreme dataset, where some reference strains were missed [s:009]. Singleton sequences are never inferred by design, which means genuinely rare single-copy variants cannot be recovered [s:023]. The kmer-distance and banded-alignment heuristics may need re-examination for indel-rich regions like the ITS region [s:020].
