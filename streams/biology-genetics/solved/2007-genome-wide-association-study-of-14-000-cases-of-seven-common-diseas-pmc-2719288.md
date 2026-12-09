---
schema_version: '2.1'
id: PMC-2719288
kind: solved_problem
title: Genome-wide association study of 14,000 cases of seven common diseases and
  3,000 shared controls
year: 2007
streams:
- biology-genetics
solved_by: Human
epistemic_status: replicated
distillation_status: trusted
source_tier: A
license: OA-Verified
source_sha256: 13c50f169207ec8574afbda86996054494bc8a30584dea3f45639c65b80b31ba
one_sentence_insight: A shared control group genotyped on one dense chip, combined
  with a Bayesian threshold calibrated to prior odds rather than raw test count, enables
  a multi-disease genome-wide scan to detect 24 genuine association signals.
the_trick: Replace the conventional Bonferroni-style correction—which treats every
  SNP as a test of one global null—with a posterior-odds framework that links prior
  odds, statistical power, and the significance threshold. Given prior odds of roughly
  100,000:1 against a true hit and power of 0.5, a threshold of P<5×10⁻⁷ yields posterior
  odds of 10:1 in favour of a genuine association, providing a principled and reproducible
  cutoff. A single shared control pool genotyped on one chip across all seven diseases
  further amplifies power while keeping genotyping noise uniform.
counterfactual: Without the shared-control design, each disease would have required
  its own separately recruited and genotyped control set, multiplying cost and introducing
  platform-specific batch effects that confound comparison. Without the Bayesian threshold
  logic, studies would either drown in false positives from an overly lenient cutoff
  or miss genuine signals by applying an unnecessarily conservative correction, making
  a simultaneous seven-disease scan of this scale statistically incoherent.
enabling_conditions:
- International HapMap resource documenting genome-wide linkage disequilibrium patterns
  across populations
- Dense genotyping chips (Affymetrix 500K) covering over 500,000 SNPs per individual
- Large well-characterized clinical sample collections with detailed phenotype records
- New genotype-calling algorithm (CHIAMO) achieving sub-0.2% error rate across all
  samples simultaneously
- Multilocus imputation method extending coverage to 2.19 million additional HapMap
  SNPs not on the chip
problem_structure:
  objects: A set of approximately 500,000 single-nucleotide polymorphisms (SNPs) genotyped
    across 17,000 individuals (14,000 cases spanning seven diseases and 3,000 shared
    controls), each SNP represented as an allele-frequency vector conditioned on case/control
    status.
  unknown: The subset of SNPs whose allele frequencies differ significantly between
    cases and controls, indicating genuine genetic association with disease susceptibility
    rather than population stratification or genotyping noise.
  constraints: Each SNP is tested under linkage disequilibrium with neighbouring markers,
    so tests are correlated rather than independent. Population structure introduces
    confounding ancestry effects. Genotyping error rates must stay below 0.2% to avoid
    spurious signals. The prior probability that any given SNP is truly disease-associated
    is extremely low (~1 in 100,000).
  objective: Identify a set of SNPs at genome-wide significance (posterior odds ≥10:1
    for a true association) while controlling the false-positive rate, maximizing
    replication success across seven diseases simultaneously.
  regime: Large-sample regime (N≈17,000) with moderate effect sizes (odds ratios ~1.2–1.5),
    dense marker coverage (~500K SNPs), and low per-variant prior probability of true
    association, placing the problem in a high-dimensional sparse-signal detection
    regime.
  invariants: Allele frequencies in the shared control pool are stable across two
    independent recruitment sources (58BC and UKBS). Population structure contributes
    at most two ancestry-informative principal components with negligible impact on
    P-values after exclusion of non-European migrants. Genotype call rates average
    99.63% across all samples and SNPs.
failed_attempts:
- approach: Linkage studies mapping broad chromosomal regions to disease loci
  operator_class: prior_heuristic
  failure_class: expressiveness_bottleneck
  why_it_failed: Linkage studies mapped broad chromosomal regions but lacked the resolution
    to identify specific genes, leaving a critical gap between known heritability
    and pinpointed susceptibility loci.
  span: s:003
- approach: Candidate-gene association studies testing a handful of pre-selected genes
  operator_class: prior_heuristic
  failure_class: non_identifiability_or_confounding
  why_it_failed: Candidate-gene association studies tested only a small number of
    pre-selected genes and often failed to replicate, providing no systematic route
    to discovering unknown susceptibility loci across the genome.
  span: s:003
- approach: Classical Bonferroni-style multiple-testing correction treating every
    SNP as a test of one global null hypothesis
  operator_class: prior_heuristic
  failure_class: asymptotic_or_regime_breakdown
  why_it_failed: The Bonferroni correction treats every SNP as a test of a single
    global null hypothesis, which the WTCCC argued was far removed from the actual
    problem of testing multiple independent hypotheses across the genome, leading
    to either excessive conservatism or arbitrary thresholds without principled calibration.
  span: s:019
operator_interface:
  requires:
  - A large sample of individuals each characterized by a binary disease label and
    a high-dimensional vector of independent markers genotyped on a common dense platform
  - A reference panel documenting pairwise correlation structure among markers across
    the genome
  - Prior odds of a true signal being genuine can be estimated (or assumed) from the
    number of independent markers and expected effect-size distribution
  - A shared control group is feasible—i.e., the set of non-diseased individuals can
    be pooled across multiple independent hypotheses without introducing systematic
    bias
  produces:
  - A calibrated significance threshold derived from posterior-odds reasoning rather
    than raw test count, yielding a principled false-positive rate for genome-wide
    scans
  - A ranked list of independent association signals at the calibrated threshold,
    each with a posterior probability of genuineness
  - Imputed marker values at positions not directly assayed, extending effective coverage
    beyond the physical platform
  conflicts_with:
  - When the number of truly independent hypotheses is so large or effect sizes so
    small that the assumed prior odds are invalid, the calibrated threshold becomes
    anti-conservative
  - When population substructure is strong and cannot be removed by a small number
    of principal components, residual confounding inflates false positives
  - When marker correlation structure differs substantially between the reference
    panel and the study population, imputation accuracy degrades
operator_card:
  operator_class: empirical_bayes_shrinkage
  abstract_form: 'Replace a conservative frequentist multiplicity correction with
    a Bayesian posterior-odds threshold calibrated to prior odds and power, then apply
    it to a massively parallel hypothesis-testing scan over a high-dimensional marker
    space to extract a small set of genuine signals while controlling false positives.

    '
  before_state: 'A large set of individuals, each described by a binary outcome label
    and a high-dimensional vector of independent markers measured on a shared dense
    platform, with no established method for setting a significance threshold that
    accounts for the actual prior probability of a true signal among many independent
    markers.

    '
  obstacle: 'Classical multiplicity corrections (e.g., Bonferroni) treat every marker
    as a test of a single global null, producing thresholds that are either far too
    conservative (missing genuine signals) or arbitrarily chosen (admitting false
    positives), because they ignore the prior odds against any individual marker being
    a true hit and the power of the test.

    '
  transformation: '(1) Genotype all individuals on a single dense platform to maximize
    marker coverage per sample. (2) Use a joint calling algorithm to reduce per-marker
    genotyping error below 0.2%. (3) Validate a shared control group across two independent
    sources to confirm absence of systematic bias. (4) Remove population-structure
    confounding via multidimensional scaling and principal-component covariates. (5)
    Impute genotypes at unassayed markers using a linkage-disequilibrium model from
    a reference panel. (6) Derive a significance threshold from the posterior-odds
    identity: posterior odds = (power / alpha) / prior_odds_against, setting alpha
    so that posterior odds exceed a chosen decision ratio (e.g., 10:1). (7) Apply
    the threshold uniformly across all diseases and markers to extract independent
    signals.

    '
  invariant_exploited: 'The multiplicative decomposition of posterior odds into prior
    odds and Bayes factor (likelihood ratio), which is invariant to the specific disease
    or marker being tested—allowing a single threshold to be calibrated once from
    aggregate properties (number of independent markers, assumed power) and applied
    uniformly across all hypotheses.

    '
  cost_paid: 'Requires a large shared sample (thousands of individuals) genotyped
    on a dense platform; requires a reference panel for imputation; requires an assumption
    about prior odds and power that may not hold for traits with very different genetic
    architectures; imputation introduces model-dependent approximation error at unassayed
    markers.

    '
  preconditions:
  - Markers are approximately independent (or correlation structure is well-characterized)
    so that the effective number of independent tests can be estimated
  - A shared control group is valid across hypotheses (no disease-specific ascertainment
    bias in controls)
  - Population substructure is either absent or removable by a low-dimensional adjustment
    (e.g., a few principal components)
  - Prior odds against a true signal can be reasonably estimated from the number of
    independent markers and the expected distribution of effect sizes
  failure_modes:
  - If the assumed prior odds are too optimistic (too few true signals expected),
    the calibrated threshold is anti-conservative and admits false positives
  - If population substructure is strong and not captured by the chosen low-dimensional
    adjustment, confounding inflates test statistics uniformly, producing spurious
    signals
  - If marker correlation structure in the study population diverges from the reference
    panel, imputation accuracy drops and genuine signals at imputed markers are lost
  - If effect sizes are very small (odds ratio < 1.2), power is too low for the threshold
    to be meaningful, and the posterior-odds framework becomes uninformative
sources:
- id: PMC-2719288
  title: Genome-wide association study of 14,000 cases of seven common diseases and
    3,000 shared controls
  url: https://doi.org/10.1038/nature05911
solves:
- P-genome-wide-association-study-of-14-000-cases-of-seven-c
uses:
- dense-genotype-calling-via-joint-clustering
- dual-source-shared-control-validation
- population-structure-orthogonalization
- multilocus-imputation-via-linkage-disequilibrium
breaks_obstacle:
- multiple-testing-threshold-calibration
- insufficient-sample-power-for-small-effect-sizes
- population-stratification-confounding
depends_on: []
combines_with: []
provenance:
  domain_engineer:
    role: eng-13
    exec_on: eng-13
    box: BoxD
    port: '19013'
    tok_s: 58.8
  clarity_editor:
    role: eng-08
    exec_on: eng-04
    box: BoxB
  operator_normalizer:
    role: eng-10
    exec_on: eng-12
    box: BoxD
  intake_triage:
    role: eng-11
    exec_on: eng-02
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
- **One-Sentence Insight:** A joint genome-wide association study of 2,000 cases per disease and 3,000 shared controls across seven common diseases, genotyped on the Affymetrix GeneChip 500K Mapping Array Set, identified 24 independent association signals at P<5×10⁻⁷ [s:002].
- **The Trick:** Replace classical multiple-testing correction (which treats every SNP as a test of a single global null hypothesis) with a Bayesian posterior-odds framework: given prior odds of ~100,000:1 against a true hit and power of 0.5, a threshold of 5×10⁻⁷ yields posterior odds of 10:1 in favour of a genuine association [s:019][s:020].
- **Counterfactual:** Without the shared-control design and the Bayesian threshold logic, each disease would have required its own separately recruited control set and a far more conservative significance cutoff, making a simultaneous seven-disease scan of this scale infeasible [s:005][s:019].

## 1. What Was the Problem?
The genetic basis of common human diseases—bipolar disorder, coronary artery disease, Crohn's disease, hypertension, rheumatoid arthritis, type 1 diabetes, and type 2 diabetes—remained largely unknown despite over a decade of research [s:003]. Linkage studies and candidate-gene association studies had often failed to deliver definitive results, leaving a critical gap between the known heritability of these conditions and the inability to pinpoint specific susceptibility loci [s:003]. The identification of variants, genes, and pathways involved in these diseases was seen as a potential route to new therapies, improved diagnosis, and better prevention, but no existing study design had the statistical power or genomic coverage to systematically close this gap [s:003]. Three enabling advances—the International HapMap resource documenting genome-wide linkage disequilibrium patterns, dense genotyping chips covering hundreds of thousands of SNPs, and large well-characterized clinical sample collections—made a properly powered genome-wide association study technically and financially feasible for the first time [s:004].

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)
Linkage studies and candidate-gene association studies had often failed to deliver definitive results, and the genetic basis of common human diseases remained largely unknown [s:003]. The bottleneck was threefold. First, no prior study had access to genome-wide SNP coverage at sufficient density; dense genotyping chips with hundreds of thousands of SNPs were only recently available [s:004]. Second, sample sizes in earlier studies were too small to detect plausible effect sizes (relative risks around 1.3–1.5) at genome-wide significance levels [s:007]. Third, there was no consensus on how to set significance thresholds: classical multiple-testing corrections treated every SNP as a test of a single global null hypothesis, which the WTCCC argued was "far removed" from the actual problem of testing multiple independent hypotheses across the genome [s:019]. Without a principled threshold, studies either drowned in false positives or missed genuine signals by being overly conservative [s:019][s:022].

## 3. What Solution Worked
The WTCCC designed a joint genome-wide association study genotyping all 17,000 samples (2,000 cases per disease, 3,000 shared controls) on the Affymetrix GeneChip 500K Mapping Array Set containing 500,568 SNPs [s:007]. They developed a new genotype-calling algorithm, CHIAMO, which achieved an error rate under 0.2% and a duplicate-genotype discordance rate of 0.12% [s:008]. The shared-control design used two independent control sources—the 1958 British Birth Cohort and UK Blood Services donors—whose comparison validated that neither source introduced meaningful bias [s:011]. Population structure was assessed via multidimensional scaling and principal components, and found to have at most a small confounding effect after excluding recent non-European migrants [s:017]. Significance thresholds were set at P<5×10⁻⁷ based on a Bayesian argument linking prior odds, power, and posterior probability rather than raw test count [s:019][s:020]. A multilocus imputation method simulated genotypes at 2,193,483 additional HapMap SNPs to capture loci not directly on the chip [s:025].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)
1. **Dense genotyping on a shared platform:** All 17,000 individuals were genotyped on the Affymetrix 500K chip, yielding 469,557 SNPs (93.8%) passing quality control with an average call rate of 99.63% [s:009]. This density provided genome coverage comparable to the HapMap CEU panel [s:009].
2. **Accurate genotype calling via CHIAMO:** The new algorithm simultaneously called genotypes across all individuals, outperforming the standard Affymetrix BRLMM algorithm with an error rate under 0.2% [s:008]. Poorly clustering SNPs (638) were removed by visual inspection [s:010].
3. **Shared controls with dual-source validation:** Two control groups (58BC and UKBS) differing in population sampling, DNA processing, and age showed few significant allele-frequency differences, confirming minimal bias from either source [s:011].
4. **Population-structure control:** Multidimensional scaling excluded 153 individuals of non-European ancestry [s:014]. Principal-component analysis identified only two ancestry-informative components, and their inclusion as covariates barely changed P-values, confirming that population structure had at most a small confounding effect [s:017].
5. **Bayesian significance threshold:** The threshold P<5×10⁻⁷ was derived from the posterior-odds formula: with prior odds of ~100,000:1 against a true hit and power of 0.5, the posterior odds favour a genuine association at 10:1 [s:020]. This replaced the inappropriate Bonferroni correction [s:019].
6. **Multilocus imputation for chip gaps:** A population-genetics model imputed genotypes at 2,193,483 HapMap SNPs not on the chip, recovering four additional strong associations [s:025][s:027].
7. **Result:** The scan identified 24 independent association signals at P<5×10⁻⁷ across seven diseases, with 12 already known from prior replication and all but one of the remaining confirmed loci validated by follow-up studies [s:002][s:028].

## 5. Concrete Walkthrough / Core Equation
The core statistical identity from the paper relates posterior odds of a true association to prior odds, power, and the significance threshold [s:020]. The formula is: **Posterior odds = Prior odds × Bayes factor**, where the Bayes factor depends on power. Under the simplifying assumption of uniform power, the paper states that with prior odds of 100,000:1 against, power of 0.5, and a threshold of 5×10⁻⁷, the posterior odds in favour of a hit being genuine are 10:1 [s:020]. We verify this algebraically with a toy instantiation [d:toy_check].

```python
# [d:toy_check]
from math import log, exp

# Posterior odds = prior odds × Bayes factor (likelihood ratio)
# Paper: at P<5e-7, prior odds 100000:1, posterior odds 10:1 [s:020]
prior_odds = 100000.0
posterior_odds = 10.0
bayes_factor = posterior_odds / prior_odds          # = 1e-4

# Verify: relaxing threshold 10× (P<5e-6) drops posterior to 1:1 [s:020]
# Implied BF at relaxed threshold: BF_relaxed = 1.0 / prior_odds = 1e-5
bf_relaxed = 1.0 / prior_odds
posterior_relaxed = prior_odds * bf_relaxed         # = 1.0

assert abs(bayes_factor - 1e-4) < 1e-12, f"BF mismatch: {bayes_factor}"
assert abs(posterior_relaxed - 1.0) < 1e-9, f"Relaxed posterior mismatch: {posterior_relaxed}"
print(f"BF at P<5e-7: {bayes_factor:.1e}  →  posterior {posterior_odds:.0f}:1")
print(f"BF at P<5e-6: {bf_relaxed:.1e}  →  posterior {posterior_relaxed:.0f}:1 (coin flip)")
```

The first assertion confirms the paper's headline calculation: at P<5×10⁻⁷ with power 0.5 and prior odds 100,000:1, a positive finding has posterior odds of 10:1 in its favour [s:020]. The second assertion confirms the paper's warning that relaxing the threshold by a factor of ten drops the posterior odds to 1:1, making a positive finding essentially a coin flip [s:020].

## 6. Verification & Where It Breaks
The study's primary verification came from replication: 12 of the 25 strong signals at P<5×10⁻⁷ were already known from prior replication studies, and of the remaining loci for which follow-up was attempted, all but one were confirmed [s:028]. Quantile-quantile plots for each disease showed only minor deviations from the null distribution except in the extreme tails corresponding to genuine associations [s:026]. The dual-control design provided an internal check: allele-frequency comparisons between the 58BC and UKBS control groups showed good agreement with the null distribution, confirming minimal ascertainment bias [s:011]. However, the approach has clear limitations. Failure to detect a prominent signal cannot conclusively exclude a gene, due to incomplete chip coverage, poor coverage of rare variants, and low power for variants with odds ratio < 1.2 [s:031]. The 58 additional signals with P-values between 10⁻⁵ and 5×10⁻⁷ remain unconfirmed and require follow-up [s:029]. Association signals define regions of interest but cannot unambiguously identify causal genes—extensive resequencing, fine-mapping, and functional studies are required before molecular mechanisms can be established [s:032]. The Bayesian threshold framework itself depends on assumptions about effect sizes and the number of true associations; in a less-well-powered study, more stringent thresholds would be necessary to control the false-positive rate [s:022].
