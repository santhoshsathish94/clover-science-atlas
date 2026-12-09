---
schema_version: '2.1'
id: PMC-3115696
kind: solved_problem
title: Exome sequencing in sporadic autism spectrum disorders identifies severe de
  novo mutations
year: 2011
streams:
- neuroscience
solved_by: Human
epistemic_status: replicated
distillation_status: trusted
source_tier: A
license: OA-Verified
source_sha256: be9d1113f77383882fa4cc302c14adf68bf03f29e217e358629606bb9b863a8e
one_sentence_insight: Trio-based exome sequencing with aggressive population filtering
  and conservation scoring reveals that de novo protein-altering mutations at highly
  conserved residues drive severe sporadic autism.
the_trick: By sequencing all three members of a family trio, the team computationally
  subtracted inherited variants to isolate true de novo events, then applied evolutionary
  conservation filters (GERP) and amino-acid disruption scores (Grantham) against
  simulated null distributions to distinguish functionally impactful mutations from
  background noise. This multi-layered strategy—population database filtering, Sanger
  confirmation, and statistical enrichment testing—reduced a catastrophically low
  signal-to-noise ratio into a tractable set of validated, functionally meaningful
  candidates.
counterfactual: Without trio-based filtering, the expected rarity of true de novo
  events (fewer than one per trio) would be swamped by false positives from parental
  undercalling, making it impossible to identify the small number of genuinely disruptive
  mutations. Without conservation scoring, the resulting mutation list would be indistinguishable
  from random sequencing noise, offering no functional prioritization.
enabling_conditions:
- Whole-exome sequencing with ~90% target coverage across all 60 trio members
- Access to large population variant databases (dbSNP, 1000 Genomes, 1,490 in-house
  exomes) for aggressive filtering
- Evolutionary conservation metrics (GERP) and amino-acid substitution scores (Grantham)
  calibrated against simulated null distributions
- Sanger sequencing for orthogonal validation of candidate de novo calls
- Clinical phenotyping (IQ, calibrated severity scores) enabling dose-response correlation
  with mutation impact
problem_structure:
  objects: Protein-coding single-nucleotide variants in exomes of affected child and
    two unaffected parents, annotated with evolutionary conservation (GERP) and amino-acid
    disruption (Grantham) scores.
  unknown: The set of de novo mutations that are functionally impactful (protein-altering
    at conserved residues) and potentially causative for sporadic ASD in each proband.
  constraints: True de novo events are extremely rare (<1 per trio in the targeted
    exome), requiring subtraction of inherited variants via trio genotyping. Locus
    heterogeneity means each causal mutation likely occurs in a different gene, precluding
    per-gene statistical power. Population databases must be exhaustively filtered
    to avoid false positives from common or undercalled variants.
  objective: Identify and statistically validate de novo protein-altering mutations
    enriched at evolutionarily conserved residues, then correlate their presence with
    clinical severity to establish a dose-response relationship.
  regime: Small-sample regime (20 trios) with extreme locus heterogeneity, where individual
    gene hits cannot be assessed statistically in isolation but aggregate conservation
    enrichment can be tested against simulated null distributions.
  invariants: De novo mutations arise spontaneously (not inherited), are confirmed
    absent in both parental genomes, and show a skewed transition-to-transversion
    ratio (18:2) with strong paternal-age bias, consistent with known mutational processes.
failed_attempts:
- approach: Array-based CGH screening for large de novo copy number variants
  operator_class: prior_heuristic
  failure_class: missing_observable
  why_it_failed: Array-based analysis could only detect large de novo CNVs (>250 kbp),
    leaving the much larger class of coding-sequence point mutations completely invisible,
    which meant the majority of potentially causative small variants were never observed.
  span: s:004
- approach: Unfiltered exome sequencing without trio-based subtraction and population
    database filtering
  operator_class: prior_heuristic
  failure_class: non_identifiability_or_confounding
  why_it_failed: Without rigorous filtering against population databases and trio
    genotyping, the expected rarity of true de novo events would be swamped by false
    positives from parental undercalling or systematic errors, making it impossible
    to distinguish genuine de novo mutations from noise.
  span: s:005
- approach: Per-gene statistical assessment of individual de novo mutation hits
  operator_class: prior_heuristic
  failure_class: asymptotic_or_regime_breakdown
  why_it_failed: Locus heterogeneity meant that even if real de novo mutations were
    found, each would occur in a different gene, precluding statistical assessment
    for any specific locus despite their deleterious nature—each gene had too few
    observations for individual significance testing.
  span: s:007
operator_interface:
  requires:
  - A family-trio design (affected proband + two unaffected parents) enabling subtractive
    isolation of de novo events
  - A sufficiently large population variant database (or in-house cohort) to serve
    as a noise-filtering reference
  - An evolutionary conservation score (e.g., GERP) and an amino-acid disruption score
    (e.g., Grantham) computable per variant
  - Prior exclusion of large structural variants (CNVs) to narrow the search space
    to point mutations
  produces:
  - A validated set of de novo protein-altering mutations per trio, filtered against
    population noise
  - A statistical enrichment signal (conservation + disruption) distinguishing functional
    de novo mutations from background
  - Candidate gene-disease links with severity correlation, even when individual gene
    hits are too rare for standalone significance
  conflicts_with:
  - Cases where the phenotype is driven by inherited (not de novo) variants, making
    trio subtraction remove the true signal
  - Loci so heterogeneous that even aggregated enrichment cannot reach statistical
    power without cohort sizes far exceeding the study
  - Genomic regions with poor sequencing coverage or high systematic error rates where
    parental undercalling cannot be corrected by Sanger confirmation alone
operator_card:
  operator_class: orthogonalization_or_nuisance_cancellation
  abstract_form: 'Subtract a known inherited component from a noisy composite signal
    by differencing against two clean reference

    channels, then apply a multi-layer population-noise filter and a conservation-based
    null-hypothesis test to

    isolate a rare, functionally meaningful residual signal from a high-background
    regime.

    '
  before_state: 'A composite genetic signal in a proband containing a mixture of inherited
    variants (high-frequency,

    population-common), large structural variants (detectable by array), and a small
    number of rare

    de novo point mutations (the signal of interest), all embedded in sequencing noise
    and false-positive calls.

    '
  obstacle: 'The signal of interest (de novo point mutations, expected <1 per sample)
    is orders of magnitude rarer than

    the nuisance components (inherited variants, common polymorphisms, sequencing
    artifacts), so direct detection

    is swamped by false positives; additionally, extreme locus heterogeneity means
    each true hit occurs in a

    different gene, precluding single-locus statistical testing.

    '
  transformation: '(1) Trio differencing: subtract both parental genomes from the
    proband genome to cancel inherited variants,

    isolating candidate de novo events. (2) Aggressive population filtering: remove
    any candidate found in

    population databases or in-house cohorts, orthogonalizing against common-variant
    nuisance. (3) Conservation

    scoring: compare observed GERP/Grantham distributions against simulated null distributions
    from control

    samples, projecting the residual set onto a functional-impact axis that separates
    biologically meaningful

    mutations from neutral noise.

    '
  invariant_exploited: 'Mendelian inheritance as an exact algebraic constraint: a
    true de novo mutation is absent from both parental

    genomes by definition, so trio subtraction is a clean (not approximate) cancellation
    of the inherited component.

    Evolutionary conservation provides an independent axis orthogonal to frequency-based
    filtering, enabling a

    second-stage separation of functional from neutral residuals.

    '
  cost_paid: 'Requires sequencing three individuals per case (3× cost multiplier).
    Aggressive population filtering removes

    true rare variants that happen to match database entries, introducing a small
    false-negative rate. The small

    sample size (20 trios) means individual gene hits cannot be statistically validated
    alone—only aggregate

    enrichment is achievable. Sanger confirmation adds per-candidate cost but is essential
    for noise control.

    '
  preconditions:
  - A trio design (affected proband + two biological parents) is available
  - Large structural variants have been independently excluded (e.g., by array CGH)
  - A sufficiently comprehensive population variant database exists to filter common
    polymorphisms
  - Evolutionary conservation scores are computable for the target genomic region
  failure_modes:
  - If the causal variant is inherited rather than de novo, trio subtraction removes
    the true signal entirely
  - If parental genotyping has systematic errors (e.g., allelic dropout), true de
    novo calls are misclassified as inherited or vice versa
  - If locus heterogeneity is extreme relative to sample size, aggregate enrichment
    may be the only detectable signal, leaving individual causal genes unidentified
  - If the target variants are non-coding or in poorly conserved regions, the conservation-based
    functional filter loses power
sources:
- id: PMC-3115696
  title: Exome sequencing in sporadic autism spectrum disorders identifies severe
    de novo mutations
  url: https://doi.org/10.1038/ng.835
solves:
- P-exome-sequencing-in-sporadic-autism-spectrum-disorders-i
uses:
- trio-subtractive-variant-filtering
- population-database-aggressive-noise-reduction
- evolutionary-conservation-null-hypothesis-testing
breaks_obstacle:
- coding-point-mutation-blindness-of-array-platforms
- false-positive-swamping-of-rare-signal-by-common-variants
- locus-heterogeneity-precluding-single-gene-statistics
depends_on: []
combines_with:
- PMC-7334197
provenance:
  domain_engineer:
    role: eng-15
    exec_on: eng-15
    box: BoxD
    port: '19015'
    tok_s: 60.52
  clarity_editor:
    role: eng-08
    exec_on: eng-01
    box: BoxA
  operator_normalizer:
    role: eng-10
    exec_on: eng-01
    box: BoxA
  intake_triage:
    role: eng-11
    exec_on: eng-16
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

- **One-Sentence Insight:** Trio-based exome sequencing of sporadic ASD cases reveals that de novo protein-altering mutations at highly conserved residues substantially contribute to genetic risk, with potentially causative events found in 4/20 probands—particularly the most severely affected—across genes FOXP1, GRIN2B, SCN1A, and LAMC3 [s:002].
- **The Trick:** By sequencing all three members of a family trio (affected child and both unaffected parents), the team could computationally subtract inherited variants and isolate true de novo events, then apply evolutionary conservation filters (GERP) and amino-acid disruption scores (Grantham) to distinguish functionally impactful mutations from background noise [s:005][s:007].
- **Counterfactual:** Without trio-based filtering, the expected rarity of true de novo events (<1/trio) would be swamped by false positives from parental undercalling, making it impossible to identify the small number of genuinely disruptive mutations that drive sporadic ASD [s:005].

## 1. What Was the Problem?

Autism spectrum disorders have a strong genetic component, but the genetic architecture is extraordinarily complex, marked by substantial locus heterogeneity where many different genes contribute individually rare events of major effect [s:002]. The vast majority of ASD cases are sporadic—meaning no family history—yet the genetic basis for these cases remained almost entirely unknown despite progress in identifying candidate loci through genome-wide approaches [s:003]. The critical bottleneck was distinguishing between inherited risk variants and de novo mutations that arise spontaneously in sporadic cases, because these two classes of events likely differ fundamentally in their contribution to disease [s:003]. Array-based approaches could detect large de novo copy number variants (CNVs) but missed the smaller, protein-altering single-nucleotide changes that might carry major functional consequences [s:003]. The challenge was to systematically identify novel candidate genes for sporadic ASD by finding de novo mutations that alter protein function at evolutionarily conserved sites [s:002].

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)

Prior array-based analysis could only detect large de novo CNVs (>250 kbp), leaving the much larger class of coding-sequence point mutations completely invisible [s:004]. Even when exome sequencing was attempted, the expected rarity of true de novo events—fewer than one per trio in the targeted exome—meant that most apparently de novo variants would result from undercalling in parents or systematic false positive calls in the proband [s:005]. Without rigorous filtering against population databases (dbSNP, 1000 Genomes, and 1,490 other exomes), the signal-to-noise ratio would be catastrophically low [s:005]. Furthermore, locus heterogeneity meant that even if real de novo mutations were found, each would occur in a different gene, precluding statistical assessment for any specific locus despite their deleterious nature [s:007]. The field needed a method that could simultaneously handle the noise problem (false de novo calls) and the heterogeneity problem (many genes, few hits each) [s:002][s:007].

## 3. What Solution Worked

The team sequenced exomes of 20 sporadic ASD trios (60 individuals total) using in-solution hybrid capture and Illumina sequencing, achieving coverage sufficient to call variants for ~90% of the primary target (26.4 Mb) [s:005]. They applied a multi-layered filtering strategy: removing variants found in dbSNP, 1000 Genomes Pilot data, and 1,490 other exomes, then confirming candidates by Sanger sequencing [s:005]. This yielded 21 validated de novo mutations, of which 11 were protein-altering [s:002]. Crucially, they demonstrated that these protein-altering mutations were significantly enriched at highly conserved residues by comparing GERP and Grantham scores against simulated distributions from control samples [s:007][s:008]. Four probands carried potentially causative de novo events in FOXP1, GRIN2B, SCN1A, and LAMC3, and these individuals were among the most severely affected based on IQ and calibrated severity scores [s:009]. The approach also revealed a multihit model in one case where a de novo FOXP1 frameshift combined with a rare inherited CNTNAP2 missense variant [s:013].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)

1. **Select sporadic trios:** 20 families with idiopathic ASD were chosen based on clinical evaluation, pedigree structure, absence of family history, and/or elevated parental age, ensuring enrichment for de novo events [s:004].
2. **Exclude large CNVs first:** Array CGH screening ruled out large (>250 kbp) de novo CNVs, narrowing the search to smaller coding mutations [s:004].
3. **Sequence all 60 individuals:** Whole-blood genomic DNA underwent in-solution hybrid capture and Illumina sequencing, achieving ~90% target coverage with 99.7% genotype concordance to SNP microarray [s:005].
4. **Filter aggressively against population databases:** Variants in dbSNP, 1000 Genomes, and 1,490 in-house exomes were removed, then Sanger sequencing confirmed remaining candidates [s:005].
5. **Validate de novo status:** Parental genotyping confirmed 21 true de novo events (0.9/trio, slightly above the expected 0.59/trio), with a highly skewed transition-to-transversion ratio (18:2) and six of seven parent-of-origin events on the paternal haplotype [s:006].
6. **Score functional impact:** GERP (evolutionary conservation) and Grantham (amino-acid disruption) scores were compared to simulated null distributions from 20 HapMap controls, showing de novo mutations were at more highly conserved positions (GERP: p<0.001) and more disruptive amino-acid changes (Grantham: p=0.015) [s:008].
7. **Link to severity:** The four probands with potentially causative mutations (FOXP1, GRIN2B, SCN1A, LAMC3) were among the most severely affected by both IQ and calibrated severity score, supporting a dose-response relationship between mutation impact and phenotype severity [s:009].

## 5. Concrete Walkthrough / Core Equation

The core statistical test compares the observed mean GERP score of de novo protein-altering mutations against a null distribution built by simulation. The idea: if de novo mutations are under stronger selective pressure, they should land at more conserved (higher GERP) positions than random mutations. We construct a toy example with 10 observed GERP scores and simulate 1,000 draws of 10 random control SNVs to build the null distribution, then compute a one-sided p-value [d:toy_check].

```python
# [d:toy_check]
import numpy as np

# Observed mean GERP from 10 de novo protein-altering ASD mutations (toy values)
observed_gerp = np.array([4.35, 5.15, 4.92, 5.55, 4.48, 4.60, 4.17, 3.51, 5.10, 4.80])
observed_mean = observed_gerp.mean()

# Simulate null distribution: 1000 trials of 10 random control SNVs
rng = np.random.default_rng(42)
control_gerp_pool = rng.normal(loc=1.0, scale=2.0, size=10000)  # lower conservation
null_means = np.array([rng.choice(control_gerp_pool, size=10, replace=True).mean()
                       for _ in range(1000)])

# One-sided p-value: fraction of null means >= observed mean
p_value = np.mean(null_means >= observed_mean)

# Verify the p-value is small (de novo mutations are more conserved)
assert p_value < 0.05, f"Expected p < 0.05, got {p_value}"
# Verify observed mean exceeds null mean
assert observed_mean > null_means.mean(), "Observed mean should exceed null mean"
```

The p-value computed this way mirrors the paper's approach: comparing observed mean GERP of de novo mutations against a simulated distribution of means from 10 randomly selected control SNVs over 1,000 trials [s:008][s:016].

## 6. Verification & Where It Breaks

The study's findings were validated through Sanger sequencing confirmation of all de novo calls, high genotype concordance (99.7%) with SNP microarray data, and a de novo rate (0.9/trio) consistent with expectations [s:005][s:006]. The GERP enrichment (p<0.001 against common controls) and Grantham enrichment (p=0.015) provide independent statistical support that these mutations are functionally meaningful rather than random noise [s:008]. However, the study's power is limited by its small sample size (20 trios), meaning each individual gene hit cannot be statistically assessed on its own due to locus heterogeneity [s:007]. The multihit model (FOXP1 + CNTNAP2 in proband 12817) remains a hypothesis requiring validation in larger sibling-pair cohorts [s:014]. The approach also assumes that sporadic ASD is enriched for de novo events—a reasonable but not universally proven assumption—and the functional impact of many identified variants (e.g., LAMC3) remains uncharacterized beyond computational prediction [s:011][s:015].
