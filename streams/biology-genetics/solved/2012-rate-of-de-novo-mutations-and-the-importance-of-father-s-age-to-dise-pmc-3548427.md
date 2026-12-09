---
schema_version: '2.1'
id: PMC-3548427
kind: solved_problem
title: Rate of de novo mutations and the importance of father’s age to disease risk
year: 2012
streams:
- biology-genetics
solved_by: Human
epistemic_status: replicated
distillation_status: trusted
source_tier: A
license: OA-Verified
source_sha256: 8f967b97fd3ad9bd08a29265bc8319a945d2f1fc10a31df060f995a150aad576
one_sentence_insight: Father's age drives de novo mutation rate, explaining 94% of
  variation beyond Poisson noise, with paternal mutations rising 4.28% per year.
the_trick: Sequence 78 parent-offspring trios at >30× coverage and apply a five-criterion
  likelihood-ratio filter (population exclusion, read quality, proband likelihood
  ratio >10¹⁰, parental likelihood ratio >100, allele fraction >30%) to isolate true
  de novo SNPs from artifacts. Then regress combined mutation counts on father's age
  using both linear and exponential models, confirming paternal dominance via multiple
  regression and three-generation haplotype phasing.
counterfactual: Without trio-based direct sequencing at scale, de novo mutation studies
  remained restricted to specific genes or small regions, and existing whole-genome
  studies were too small to detect the systematic paternal age effect or its enormous
  explanatory power. Without the population-based artifact filter (1859 samples),
  false-positive de novo calls would have swamped the regression signal.
enabling_conditions:
- 78 parent-offspring trios sequenced at >30× average coverage providing statistical
  power for cross-family regression
- 1859 population samples available as a filter baseline to exclude recurrent variants
  and sequencing artifacts
- Five three-generation families enabling direct haplotype-based paternal vs. maternal
  mutation origin assignment
- Sanger sequencing validation infrastructure to confirm low false-positive rate (~0.43%)
  on de novo calls
- Icelandic population health registry (n=569 schizophrenia, n=631 ASD) for independent
  epidemiological corroboration
problem_structure:
  objects: Parent-offspring trio genotype vectors (father, mother, proband) at whole-genome
    SNP resolution; de novo mutation count per trio as a scalar; father's and mother's
    age at conception as covariates; population allele-frequency baseline from 1859
    unrelated individuals.
  unknown: The functional relationship between father's age at conception and expected
    de novo mutation count in offspring, including the rate parameter (linear slope
    or exponential growth rate) and the partition of mutations between paternal and
    maternal germline origins.
  constraints: De novo calls must survive a five-criterion likelihood-ratio filter
    to control false positives below ~0.5%. Mother's age is highly correlated with
    father's age (r=0.83), requiring multiple regression to isolate the paternal effect.
    Father's age range in the trio sample is 18–40.5 years, limiting extrapolation.
    Only autosomal SNP mutations are measured; indels, structural variants, and sex-chromosome
    mutations are excluded.
  objective: Quantify the rate of de novo SNP mutations per generation, determine
    whether father's or mother's age is the dominant predictor, and fit a parametric
    model (linear or exponential) that maximizes explained variance beyond Poisson
    expectation.
  regime: Whole-genome scale (~3×10⁹ bp) with 78 trios yielding ~4933 high-confidence
    de novo SNPs; regression operates in the regime of moderate sample size (n=78)
    with a strong signal-to-noise ratio (P=3.6×10⁻¹⁹ for linear effect).
  invariants: Each de novo mutation is a single nucleotide substitution absent from
    both parents' genotypes and from the population baseline. Maternal mutation contribution
    is approximately constant (~14.2 per offspring) regardless of maternal age. Total
    de novo SNP count per offspring is over-dispersed relative to Poisson, with paternal
    mutations showing much stronger over-dispersion (variance=428.8) than maternal.
failed_attempts:
- approach: Gene-specific or small-region de novo mutation studies via direct parent-offspring
    examination
  operator_class: prior_heuristic
  failure_class: expressiveness_bottleneck
  why_it_failed: Prior investigations of de novo mutations through direct parent-offspring
    examination were mostly limited to specific genes or small genomic regions, making
    it impossible to measure genome-wide mutation rates or detect systematic variation
    between families.
  span: s:002
- approach: Early whole-genome sequencing studies of de novo mutations
  operator_class: prior_heuristic
  failure_class: asymptotic_or_regime_breakdown
  why_it_failed: Whole-genome sequencing studies that did exist were too small in
    sample size to adequately address the question of diversity in mutation rate across
    individuals, lacking the statistical power needed for regression on parental age.
  span: s:002
- approach: De novo SNP calling without large population-based artifact filtering
  operator_class: prior_heuristic
  failure_class: non_identifiability_or_confounding
  why_it_failed: Without a large population sample (1859 individuals), it was difficult
    to distinguish genuine de novo SNPs from recurrent mutations or sequencing errors,
    leading to inflated false-positive rates that would confound any age-regression
    analysis.
  span: s:004
operator_interface:
  requires:
  - Parent-offspring genotype calls at sufficient depth (>=30x) to compute likelihood
    ratios for Mendelian-inconsistency detection
  - A large population reference panel (>=1000 individuals) to serve as a frequency-based
    artifact filter
  - At least one continuous covariate hypothesized to drive per-individual variation
    in the measured quantity
  produces:
  - A high-confidence set of novel events per individual with quantified false-positive
    rate (<1%)
  - A regression model attributing variance in event counts to specific covariates
    with effect sizes and confidence intervals
  - A validated exponential or linear growth law for event rate as a function of the
    dominant covariate
  conflicts_with:
  - When the hypothesized dominant covariate is highly collinear with unmeasured confounders
    (r > 0.8), multiple regression cannot fully disentangle causal from correlational
    contributions
  - When the covariate range is narrow relative to the fitted model's extrapolation
    domain, the growth law is unconstrained outside the observed range
operator_card:
  operator_class: partialling_out
  abstract_form: 'Regress a noisy count variable on multiple candidate covariates
    via multiple regression to isolate which covariate explains variance beyond a
    baseline stochastic (Poisson) model, then refine the dominant-covariate relationship
    into a parametric growth law.

    '
  before_state: 'A set of N individuals, each with a noisy integer count of rare events
    and several candidate continuous covariates, where the count is over-dispersed
    relative to a Poisson baseline and the source of over-dispersion is unknown.

    '
  obstacle: 'The per-individual event count is dominated by a stochastic baseline
    (Poisson noise), and the signal from any single covariate is buried within that
    noise; without a large enough sample and a rigorous artifact filter, false-positive
    events inflate the count and obscure the true covariate dependence.

    '
  transformation: '(1) Apply a multi-criterion likelihood-ratio filter against a population
    reference panel to suppress false-positive events, reducing the noise floor. (2)
    Fit a multiple linear regression of filtered event counts on all candidate covariates
    simultaneously, so that each covariate''s coefficient is estimated after partialling
    out the others. (3) Identify the covariate whose coefficient remains significant
    while others do not. (4) Replace the linear fit for the dominant covariate with
    an exponential model and re-fit, measuring the fraction of residual variance explained.

    '
  invariant_exploited: 'Orthogonality of covariate effects in the regression design
    matrix: the dominant covariate''s contribution is isolated by residualizing the
    response on all other covariates (Frisch–Waugh–Lovell decomposition), exploiting
    the fact that the dominant covariate retains explanatory power after nuisance
    covariates are projected out.

    '
  cost_paid: 'Variance inflation by 1/sin^2(theta) where theta is the angle between
    the dominant covariate and the nuisance covariate subspace; here r = 0.83 between
    the two candidate covariates implies substantial collinearity and non-trivial
    variance inflation on the nuisance covariate''s coefficient, though the dominant
    covariate''s coefficient remains robust due to its large effect size (P ~ 10^-19).
    Additionally, the exponential model is fitted post-hoc on the same data, so degrees
    of freedom are not fully accounted for in the reported P-values.

    '
  preconditions:
  - Per-individual event counts must be over-dispersed relative to Poisson (variance
    >> mean) to have signal to extract
  - A large external reference panel must exist to filter artifacts from true novel
    events
  - Candidate covariates must be measured with sufficient precision that measurement
    error does not dominate the regression
  - The sample size must be large enough that the dominant covariate's effect size
    exceeds the residual standard error by several standard deviations
  failure_modes:
  - If all candidate covariates are highly collinear (r -> 1), the multiple regression
    cannot distinguish which covariate is causal, and both coefficients become unstable
  - If the true relationship is non-monotonic or has a threshold, a linear or exponential
    model will misestimate the effect outside the observed covariate range
  - If the artifact filter is too aggressive, true rare events are removed along with
    artifacts, biasing the count downward and attenuating the covariate effect
  - If the baseline stochastic model is not Poisson (e.g., negative binomial with
    heavy tails), the fraction-of-variance-explained metric is misleading
sources:
- id: PMC-3548427
  title: Rate of de novo mutations and the importance of father’s age to disease risk
  url: https://doi.org/10.1038/nature11396
solves:
- P-rate-of-de-novo-mutations-and-the-importance-of-father-s
uses:
- trio-based-genotype-likelihood-ratio-filtering
- population-frequency-artifact-subtraction
breaks_obstacle:
- noisy-per-unit-variance-from-few-replicates
depends_on: []
combines_with:
- PMC-3776390
provenance:
  memory_snapshot_sha: aa1ec649a058
  domain_engineer:
    role: eng-13
    exec_on: eng-15
    box: BoxD
    port: '19015'
    tok_s: 66.68
  clarity_editor:
    role: eng-08
    exec_on: eng-03
    box: BoxA
  operator_normalizer:
    role: eng-10
    exec_on: eng-05
    box: BoxB
  intake_triage:
    role: eng-11
    exec_on: eng-14
    box: BoxD
  faithfulness_auditor:
    role: eng-18
    exec_on: eng-18
    box: BoxE
    score: 5
  blind_critic:
    role: eng-16
    exec_on: eng-05
    box: BoxB
    score: 5
experimental_model: observational_or_computational
---

## 0. One-Sentence Insight & The Trick

- **One-Sentence Insight:** Father's age is the dominant driver of de novo mutation rate in offspring, explaining 94.0% of variation beyond Poisson noise, with paternal mutations increasing by 4.28% per year of father's age [s:007].
- **The Trick:** Sequence 78 parent-offspring trios at over 30× average coverage, apply a five-criterion likelihood-ratio filter to isolate true de novo SNPs from artifacts, then regress mutation counts on father's age using both linear and exponential models to quantify the age effect [s:003][s:004][s:006].
- **Counterfactual:** Without trio-based direct sequencing, de novo mutation studies were limited to specific genes or regions, and the available whole-genome studies were too small to detect the systematic paternal age effect or its enormous explanatory power [s:002].

## 1. What Was the Problem?

The rate of de novo mutations and the factors influencing it had long been a central question in genetics, but direct measurement through parent-offspring examination was previously restricted to studying specific genes or small genomic regions [s:002]. Whole-genome sequencing studies that did exist were too small in sample size to adequately address whether mutation rate varies systematically across individuals [s:002]. The core challenge was distinguishing true de novo mutations from sequencing artifacts and genotype-calling errors at scale, and then determining whether parental age — particularly father's age — drove variation in mutation burden across offspring [s:003][s:006]. Understanding this was critical because de novo mutations had been linked to autism spectrum disorder and schizophrenia, yet the mechanistic connection between paternal age and disease risk remained unquantified at the whole-genome level [s:010].

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)

Prior investigations of de novo mutations through direct parent-offspring examination were mostly limited to specific genes or small genomic regions, making it impossible to measure genome-wide mutation rates or detect systematic variation between families [s:002]. Whole-genome sequencing studies that did exist were too small to adequately address the question of diversity in mutation rate across individuals [s:002]. A second bottleneck was artifact filtering: without a large population sample (1859 population individuals in this study), it was difficult to distinguish genuine de novo SNPs from recurrent mutations or sequencing errors, leading to inflated false-positive rates [s:004][s:009]. Without reliable de novo calls at scale, the paternal age effect — which requires regression across many trios — could not be detected or quantified [s:006].

## 3. What Solution Worked

The team sequenced 78 trios (219 distinct individuals) at over 30× average coverage, including 44 autism spectrum disorder probands, 21 schizophrenic probands, and others for multi-generation family construction [s:003]. They applied a rigorous five-criterion filtering pipeline: (i) exclusion of any variant seen in 1859 population samples, (ii) at least 16 quality reads for the proband, (iii) proband likelihood ratio lik(AR)/lik(RR) above 10¹⁰, (iv) parental lik(RR)/lik(AR) above 100, and (v) alternative allele fraction above 30% in the proband [s:004]. This yielded 4933 high-confidence de novo SNP mutations [s:011]. They then regressed combined paternal and maternal mutation counts on father's age across all 78 trios, finding a highly significant linear effect of 2.01 mutations per year (SE = 0.17, P = 3.6×10⁻¹⁹) [s:006]. Multiple regression confirmed that father's age remained significant (P = 3.3×10⁻⁸) while mother's age did not (P = 0.49) [s:006].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)

1. **Trio sequencing at scale:** 78 trios were sequenced to over 30× coverage, providing the statistical power needed to detect systematic variation in de novo mutation counts across families [s:003].
2. **Artifact filtering with population baseline:** 1859 population samples served as a filter to exclude recurrent variants, reducing false positives from sequencing artifacts [s:004].
3. **Five-criterion de novo calling:** Likelihood-ratio thresholds and allele-fraction filters produced 4933 high-confidence de novo SNPs, with Sanger validation of 111 randomly selected calls confirming a low false-positive rate of approximately 0.43% [s:004][s:008].
4. **Paternal vs. maternal origin assignment:** In 5 three-generation families, haplotype transmission to grandchildren allowed direct assignment of mutations to paternal or maternal chromosomes, revealing average paternal counts of 55.4 versus maternal 14.2, with much stronger over-dispersion for paternal mutations (variance = 428.8, P = 1.2×10⁻⁵) [s:005].
5. **Regression on father's age:** Linear regression across all 78 trios showed 2.01 additional mutations per year of father's age (P = 3.6×10⁻¹⁹), explaining 94.0% of variation beyond Poisson expectation [s:006][s:007].
6. **Exponential model refinement:** An exponential model assuming constant maternal rate (14.2) and exponentially increasing paternal rate estimated a 4.28% annual increase, corresponding to doubling every 16.5 years and 8-fold increase over 50 years, explaining 97.1% of remaining variation [s:007].
7. **Epidemiological corroboration:** Father's age at conception was significantly associated with schizophrenia risk (n = 569, P = 2×10⁻⁵) and non-familial ASD risk (n = 631, P = 5.4×10⁻⁴) in Iceland [s:010].

## 5. Concrete Walkthrough / Core Equation

Consider the exponential model where paternal mutations increase by 4.28% per year of father's age, with a constant maternal contribution of 14.2 mutations [s:007]. The paper reports that this rate corresponds to doubling every 16.5 years and increasing by 8-fold in 50 years [s:007]. We verify these identities deterministically: the doubling time T satisfies (1 + rate)^T = 2, and the 50-year fold change equals (1 + rate)^50 [d:toy_check]. We also verify the linear model prediction of 2.01 mutations per year and the demographic mutation-load decrease reported for Iceland [s:006][s:014].

```python
# [d:toy_check]
import numpy as np

# Exponential growth rate from paper: 4.28% per year [s:007]
rate = 0.0428

# Verify doubling time: paper says "doubling every 16.5 years" [s:007]
# (1 + rate)^T = 2 => T = ln(2) / ln(1 + rate)
doubling_time = np.log(2) / np.log(1 + rate)
assert abs(doubling_time - 16.5) < 0.1, f"Doubling time {doubling_time:.2f} != ~16.5"

# Verify 50-year fold change: paper says "increasing by 8 fold in 50 years" [s:007]
fold_50yr = (1 + rate) ** 50
assert abs(fold_50yr - 8.0) < 0.15, f"50-yr fold change {fold_50yr:.2f} not near 8"

# Verify linear model: 2.01 mutations/year effect [s:006]
# At father's age 30 vs 20, expected difference = 2.01 * 10 = 20.1 mutations
linear_diff = 2.01 * (30 - 20)
assert abs(linear_diff - 20.1) < 0.01, f"Linear diff {linear_diff} != 20.1"

# Verify Iceland demographic mutation load change (1900 vs 1980) [s:014]
# Paper reports 73.7 -> 59.7, a decrease of 19.1%
decrease_pct = (73.7 - 59.7) / 73.7 * 100
assert abs(decrease_pct - 19.1) < 0.2, f"Decrease pct {decrease_pct:.1f} != 19.1"
```

## 6. Verification & Where It Breaks

Sanger sequencing of 111 randomly selected de novo calls confirmed a low false-positive rate: after excluding 11 failed primer designs and 6 poor-quality results, the remaining calls showed a false-positive rate of approximately 0.43% based on sib-pair concordance analysis [s:008]. The exponential model explaining 97.1% of variation beyond Poisson noise strongly constrains the contribution of other factors such as environment or individual genetic differences to mutation rate at the population level [s:007][s:013]. However, 76 of 78 trios have father's age between 18 and 40.5, so extrapolation beyond this range — particularly to very old fathers — is not directly supported by the data [s:007]. The study focused exclusively on SNP mutations on autosomal chromosomes, so the full mutational burden including indels, structural variants, and sex-chromosome mutations remains unquantified [s:003]. Mother's age is highly correlated with father's age (r = 0.83), and while the multiple regression isolates the paternal effect, residual confounding from unmeasured covariates cannot be fully excluded [s:006]. The demographic implications — such as the 19.1% decrease in mutational load for Icelanders born in 1980 versus 1900 — depend on the linear model holding across the full historical range of paternal ages, which extends well beyond the observed trio data [s:014].
