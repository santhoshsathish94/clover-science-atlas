---
schema_version: '2.1'
id: PMC-4137411
kind: solved_problem
title: Most genetic risk for autism resides with common variation
year: 2014
streams:
- neuroscience
solved_by: Human
epistemic_status: replicated
distillation_status: trusted
source_tier: A
license: OA-Verified
source_sha256: 88189bec70d189b9836f4f3d9bd9a0e981230a9cf066a7ee8d030ac9207af48a
raw_observation:
  what_was_getting_in_the_way: Rare de novo mutations were easy to spot individually, but nobody knew
    how much of autism's genetic burden came from common variation versus rare variation at the population
    level [s:002]. Twin studies kept inflating heritability toward 100% by assuming identical-twin similarity
    was purely additive genetics, ignoring non-additive and de novo contributions [s:005].
  what_changed: The authors compared heritability estimated from unrelated individuals (captures common
    variation only) against heritability estimated from related individuals (captures common plus rare
    inherited variation), using treelet covariance smoothing to clean up noisy relatedness estimates [s:008][s:009][s:010].
  what_moved: Common-variant heritability was 49.4% (SE=9.6), total narrow-sense heritability including
    relatives reached 52.4% (SE=9.5), and de novo CNVs plus loss-of-function mutations explained only
    2.6% of variance in liability [s:009][s:010][s:012].
one_sentence_insight: Most heritable variance in autism liability traces to common variation of small
  individual effect, while rare de novo mutations contribute modestly at the population level.
the_trick: By restricting the analysis to unrelated individuals, the genetic relationship matrix captures
  only common-variant heritability; by then including relatives with treelet covariance smoothing to reduce
  noise in pairwise relatedness, the estimate picks up rare inherited variation too. The gap between these
  two numbers directly measures how much rare inherited variation adds on top of common variation. A separate
  liability-model calculation on de novo mutation rates from the Simons Simplex Collection then quantified
  the de novo contribution independently.
counterfactual: Without the population-based Swedish registry and the ability to estimate relatedness
  from genotyped SNPs, the partition between common and rare variation would remain speculative rather
  than empirically bounded [s:006][s:008][s:010]. Twin-study assumptions alone cannot separate additive
  from non-additive genetic effects, so heritability estimates would stay inflated and uninformative about
  the actual architecture.
enabling_conditions:
- Population-based Swedish medical birth register and National Patient Register providing ascertainment-free
  case-control sampling
- High-density genotyping (531,906 SNPs) enabling SNP-based kinship estimation and GCTA mixed-model variance
  partitioning
- Treelet covariance smoothing to reduce noise in pairwise relatedness estimates from SNP genotypes for
  distantly related individuals
- Classical liability-scale transformation requiring a population prevalence parameter (0.3% for strict
  autism)
- Independent de novo mutation rate data from the Simons Simplex Collection for CNVs and loss-of-function
  mutations
problem_structure:
  objects: A population of individuals each carrying a liability score for autism, a set of SNPs genotyped
    across individuals, a genetic relationship matrix (GRM) encoding pairwise relatedness, and de novo
    mutation rates (CNV and loss-of-function) from simplex families.
  unknown: The proportion of population-level variance in autism liability attributable to common variation
    versus rare inherited variation versus de novo mutations, expressed on the liability scale.
  constraints: Phenotypic variance must be partitioned into additive genetic, non-additive genetic, de
    novo, shared environment, and non-shared environment components. The GRM from SNP genotypes is noisy
    for distant relatives. Liability-scale transformation depends on a population prevalence parameter.
    Additive effects are assumed to dominate.
  objective: Estimate the fraction of liability variance explained by common-variant heritability, total
    narrow-sense heritability, and de novo mutations, and show that common variation dominates at the
    population level.
  regime: Large population-based sample (3,046 individuals) with strict diagnostic criteria, moderate
    SNP density (531,906 markers), and a low-prevalence disorder (0.3%) requiring liability-scale correction.
  invariants: The difference between common-variant and total narrow-sense heritability (~3%) is insensitive
    to prevalence assumptions. Common-variant heritability is distributed roughly uniformly across chromosomes,
    consistent with polygenic architecture.
failed_attempts:
- approach: Twin-study heritability estimation assuming monozygotic twin covariance reflects only additive
    genetic effects
  operator_class: prior_heuristic
  failure_class: non_identifiability_or_confounding
  why_it_failed: Early twin studies assumed that monozygotic twin similarity was purely additive genetic,
    ignoring non-additive and de novo contributions, which inflated heritability estimates toward 1 and
    made it impossible to separate common from rare variation [s:005].
  span: s:005
- approach: Genome-wide association studies for autism with small sample sizes
  operator_class: prior_heuristic
  failure_class: asymptotic_or_regime_breakdown
  why_it_failed: GWAS for autism had few significant findings because the studies were underpowered, mirroring
    early schizophrenia studies where replicable common-variant associations only emerged from tens of
    thousands of subjects [s:003].
  span: s:003
- approach: Swedish family study providing familial recurrence risks without SNP-based variance partitioning
  operator_class: prior_heuristic
  failure_class: missing_observable
  why_it_failed: The Swedish family study provided familial recurrence risks but did not directly partition
    common from rare inherited variation using genotyped SNPs, leaving the relative contributions of each
    source unquantified [s:007][s:008].
  span: s:008
- approach: Direct SNP-based relatedness estimation for distant relatives without smoothing
  operator_class: prior_heuristic
  failure_class: ill_conditioning
  why_it_failed: Estimating relationships from SNP genotypes alone was noisy, especially for distant relatives,
    which degraded heritability estimates unless smoothed via treelet covariance smoothing [s:010].
  span: s:010
operator_interface:
  requires:
  - A population-based sample with a binary or liability-scale phenotype and known population prevalence
    K
  - A dense SNP panel enabling construction of a genetic relationship matrix (GRM) among individuals
  - A mixed linear model framework (y = Xβ + g + e) with known covariance structure
  - Ability to classify pairwise relatedness (e.g., kinship threshold) to partition samples into unrelated
    vs. related subsets
  produces:
  - A partitioned estimate of total narrow-sense heritability on the liability scale, decomposed into
    common-variant and rare-inherited components
  - A bounded estimate of the variance explained by de novo mutations via the classical liability model
    applied to mutation rates
  - A validated relatedness matrix (via treelet covariance smoothing) suitable for heritability estimation
    in the presence of distant relatives
  conflicts_with:
  - Ascertainment-biased samples (e.g., simplex-only or multiplex-only) that distort prevalence and relatedness
    structure
  - Populations with strong cryptic relatedness below the kinship threshold that cannot be excluded, inflating
    common-variant heritability
  - Traits where non-additive (dominance, epistatic) genetic variance dominates, violating the additive
    GRM assumption
  - Situations where population prevalence K is poorly estimated, making liability-scale transformation
    unreliable
operator_card:
  operator_class: partialling_out
  abstract_form: 'Estimate total narrow-sense heritability from a related sample using a smoothed relatedness
    matrix, then subtract the heritability estimated from unrelated individuals alone to isolate the contribution
    of common variation, with the residual attributable to rare inherited and de novo sources.

    '
  before_state: 'A population-based cohort with a binary phenotype, dense genotype data, and known pairwise
    relatedness (noisy for distant relatives). Total heritability is confounded: the GRM captures both
    common and rare inherited variation simultaneously, and de novo mutation contributions are unquantified
    at the population level.

    '
  obstacle: 'The genetic relationship matrix estimated from SNP genotypes conflates common-variant and
    rare-inherited additive effects into a single heritability estimate, making it impossible to determine
    how much liability variance each source explains without a second, independent estimate that excludes
    rare inherited variation.

    '
  transformation: '(1) Estimate h²_common from a mixed linear model restricted to unrelated individuals
    (kinship < threshold), where the GRM captures only common-variant additive effects. (2) Estimate h²_total
    from the same model on the full sample (including relatives), using treelet covariance smoothing to
    reduce noise in pairwise relatedness estimates for distant relatives. (3) The difference h²_total
    − h²_common isolates the rare-inherited component. (4) Apply the classical liability model to de novo
    mutation rates to compute the variance explained by de novo events, yielding a complete partition
    of genetic variance.

    '
  invariant_exploited: 'Additive genetic variance is linearly decomposable: V_A = V_common + V_rare_inherited.
    The GRM estimated from unrelated individuals is orthogonal (by construction) to rare inherited covariance,
    so the difference between related and unrelated heritability estimates isolates the rare component
    without requiring direct genotyping of rare variants. Treelet covariance smoothing exploits the low-rank
    structure of true relatedness to denoise pairwise kinship estimates.

    '
  cost_paid: 'Variance inflation from Frisch–Waugh–Lovell-type residualization: the difference estimate
    h²_total − h²_common has compounded standard errors from two independent mixed-model fits. Treelet
    smoothing introduces a bias-variance tradeoff in relatedness estimation. Liability-scale transformation
    requires a point estimate of population prevalence K, and estimates are sensitive to its accuracy.
    De novo mutation variance depends on ascertained (non-population-based) mutation rate data, introducing
    external-sample bias.

    '
  preconditions:
  - Population-based (non-ascertained) sample with registry-confirmed phenotype diagnoses
  - Dense SNP array (≥500K markers) enabling reliable GRM construction
  - Known or well-estimated population prevalence K for liability-scale transformation
  - Additive genetic model assumed to dominate (non-additive effects negligible or absorbed)
  - Ability to compute pairwise kinship and apply a threshold to define "unrelated"
  failure_modes:
  - If cryptic relatedness exists below the kinship exclusion threshold, common-variant heritability is
    inflated and the common-vs-rare partition is biased
  - If population prevalence K is misspecified, liability-scale heritability estimates are systematically
    shifted
  - If non-additive genetic variance (dominance, epistasis) is substantial, the additive GRM model misattributes
    variance, corrupting both estimates
  - If de novo mutation rates are drawn from an ascertained sample (e.g., simplex families), the variance-explained
    estimate may not generalize to the full population
  - Treelet covariance smoothing may over-smooth for very distant relatives, collapsing true relatedness
    signal toward zero and underestimating total heritability
sources:
- id: PMC-4137411
  title: Most genetic risk for autism resides with common variation
  url: https://doi.org/10.1038/ng.3039
solves:
- P-most-genetic-risk-for-autism-resides-with-common-variati
uses:
- allelic-series-dose-response-validation
breaks_obstacle:
- genetic-heterogeneity-masking-common-variant-signal
depends_on: []
combines_with: []
provenance:
  memory_snapshot_sha: c094de846f0f
  domain_engineer:
    role: eng-15
    exec_on: eng-15
    box: BoxD
    port: '19015'
    tok_s: 68.38
  clarity_editor:
    role: eng-08
    exec_on: eng-15
    box: BoxD
  operator_normalizer:
    role: eng-10
    exec_on: eng-15
    box: BoxD
  intake_triage:
    role: eng-11
    exec_on: eng-17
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
---

## 0. One-Sentence Insight & The Trick
- **What Was Getting In The Way:** The allelic spectrum of autism was uncertain because rare de novo mutations were easy to identify while the aggregate effect of common variation was less substantiated, leaving unclear how much of liability variance each source explained [s:002].
- **What Changed:** The authors used a Swedish population-based sample, estimated SNP-based heritability with GCTA on unrelated individuals, then included relatives with treelet covariance smoothing to separate common from total narrow-sense heritability [s:008][s:009][s:010].
- **What Moved:** Common-variant heritability was estimated at 49.4% (SE=9.6), total heritability including relatives reached 52.4% (SE=9.5), and de novo CNVs plus LoF mutations explained only 2.6% of variance in liability [s:009][s:010][s:012].
- **One-Sentence Insight:** Most heritable variance in autism liability traces to common variation of small individual effect, while rare de novo mutations, though impactful for specific individuals, contribute modestly to population-level variance [s:002][s:014].
- **The Trick:** Comparing heritability from unrelated individuals (captures common variation only) versus related individuals (captures common plus rare inherited variation) isolates the relative contribution of each source [s:010][s:021].
- **Counterfactual:** Without the population-based Swedish registry and the ability to estimate relatedness from genotyped SNPs, the partition between common and rare variation would remain speculative rather than empirically bounded [s:006][s:008][s:010].

## 1. What Was the Problem?
Autism is a neurodevelopmental disorder with striking deficits in social communication and a genetic architecture mixing de novo and inherited variation [s:003]. Rare variants, especially de novo mutations, were well-documented and easy to characterize, but their contribution to population-level variance in liability was unclear [s:002][s:003]. Common variation, individually of small effect, had substantial impact en masse according to recent studies, yet the relative contribution of common versus rare variation to overall heritability remained unresolved [s:002]. Early twin studies placed autism heritability close to 1, but these relied on dubious assumptions that monozygotic twin similarity reflects only additive genetic effects and ignores non-additive and de novo contributions [s:005]. Two recent studies estimated heritability from common variation at roughly 50% and 17%, creating a conundrum about autism's true genetic architecture [s:004]. The bottleneck was distinguishing total narrow-sense heritability from that due specifically to common variation, and quantifying how much variance de novo mutations explain at the population level versus individual liability [s:002][s:014].

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)
Early twin studies assumed monozygotic twin covariance reflected only additive genetic effects, ignoring non-additive and de novo contributions, which inflated heritability estimates toward 1 [s:005]. A recent large twin study using the same assumptions yielded only 38% heritability, suggesting the assumptions themselves were the problem rather than the data [s:005]. Genome-wide association studies for autism had few significant findings, mirroring early underpowered studies for schizophrenia where replicable common-variant associations only emerged from tens of thousands of subjects [s:003]. Genetic scores built from many common variants predicted liability reliably for schizophrenia, but translating this to autism required estimating how much variance common variation actually explains [s:003]. The Swedish family study provided familial recurrence risks but did not directly partition common from rare inherited variation using genotyped SNPs [s:007][s:008]. Estimating relationships from SNP genotypes alone was noisy, especially for distant relatives, which degraded heritability estimates unless smoothed [s:010]. Without a population-based sample free from simplex/multiplex ascertainment bias and a method to separate common from total narrow-sense heritability, the relative contributions of rare and common variation remained speculative [s:011][s:014].

## 3. What Solution Worked
The authors used the PAGES Swedish epidemiological sample, a population-based cohort with strict autism diagnoses from national registries, avoiding simplex/multiplex ascertainment bias [s:006][s:017]. They genotyped 3046 subjects (466 autism cases, 2580 controls) on the Illumina HumanOmniExpressExome BeadChip, analyzed 531,906 SNPs, and controlled for population structure using seven ancestry dimensions [s:008][s:018]. To estimate heritability from common variation, they used GCTA on essentially unrelated individuals (kinship < 0.025), yielding 49.4% (SE=9.6) [s:009][s:021]. To estimate total narrow-sense heritability including rare inherited variation, they included relatives, smoothed the genetic relationship matrix using treelet covariance smoothing to reduce noise in pairwise relatedness estimates, and obtained 52.4% (SE=9.5) [s:010][s:021]. The difference of approximately 3% between these estimates was insensitive to prevalence assumptions [s:010]. They then applied the classical liability model to de novo CNV and loss-of-function mutation rates from the Simons Simplex Collection, finding these mutations explained 2.6% of variance in liability despite 14% of subjects carrying them [s:012][s:026]. A meta-analysis combining PAGES and Autism Genome Project data yielded h² = 51.4% (SE=5.2) for common variants, contrasting with total h² = 54% (SE=5) from the Swedish family study [s:024].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)
1. **Population-based sampling eliminated ascertainment bias:** The Swedish medical birth register and National Patient Register provided all autism cases, and controls were recruited from the general population matched by county, gender, and birth year, avoiding the simplex/multiplex bias that fluctuates heritability estimates [s:011][s:017].
2. **Strict diagnostic criteria ensured phenotype homogeneity:** Cases were identified using ICD-9 code 299A or ICD-10 codes F84.0–F84.1 from the Swedish National Patient Register, with prevalence of 30 cases per 10,000 for strict autism [s:017].
3. **High-density genotyping with population structure control:** 531,906 SNPs were analyzed on 3046 subjects, with seven significant ancestry dimensions used as covariates to control for subtle population structure [s:008][s:018][s:020].
4. **GCTA mixed linear model partitioned variance:** The model y = Xβ + g + e, where g is the vector of random additive genetic effects associated with SNPs, partitioned phenotypic variation into additive genetic effects and random error, with heritability transformed to the liability scale as a function of population prevalence K [s:020].
5. **Unrelated individuals isolated common-variant heritability:** By excluding 151 individuals with kinship greater than 5th-degree relatives, the GRM captured only common variation, yielding 49.4% heritability [s:009][s:021].
6. **Treelet covariance smoothing refined relatedness estimates:** Including relatives introduced noise in pairwise relatedness from SNP genotypes, so treelet covariance smoothing improved estimates for distantly related individuals, raising heritability to 52.4% [s:010][s:021].
7. **Simulation validated the smoothing procedure:** Using phased HapMap 3 genomes from CEU and TSI populations, they generated 100 independent five-generation pedigrees to assess accuracy of the treelet smoothing approach [s:021].
8. **Liability model quantified de novo mutation impact:** Applying the classical liability model to de novo CNV rates (75 in 858 probands versus 19 in 863 sibling controls, relative risk=4.25) and LoF mutation rates (72 versus 32, relative risk=2.42) from the Simons Simplex Collection, they calculated that de novo CNVs explained 1.46% and LoF mutations 1.11% of variance in liability [s:025][s:026].
9. **Meta-analysis combined independent samples:** A weighted average of PAGES (h² = 49.4%, SE = 9.5) and Autism Genome Project (h² = 52.3%, SE = 6.2) data produced h² = 51.4% (SE = 5.2) for common variants, with 95% confidence interval 41.0–61.8 [s:024].
10. **Heritability distribution matched polygenic expectation:** Common variation imparting heritability was distributed roughly uniformly across chromosomes, with significant correlation between heritability per chromosome and chromosome size (r=0.49, p-value=0.018), consistent with polygenic inheritance [s:009].

## 5. Concrete Walkthrough / Core Equation
Consider a simplified liability model where total variance in liability V_total = V_A + V_DN, with V_A being additive genetic variance from common and inherited rare variation, and V_DN being variance from de novo mutations [d:toy_check]. Suppose V_A = 0.50 (50% heritability from common variation) and V_DN = 0.026 (2.6% from de novo mutations as reported in the paper) [s:009][s:012]. The fraction of total genetic variance due to de novo mutations is V_DN / (V_A + V_DN) = 0.026 / 0.526 ≈ 0.0494, or about 4.94% [d:toy_check]. This demonstrates that although de novo mutations are impactful for individual carriers, their contribution to population-level variance is modest compared to common variation [s:012][s:014].

```python
# [d:toy_check]
import numpy as np

# Variance components from the paper
V_A = 0.50  # Heritability from common variation (PAGES estimate: 49.4%)
V_DN = 0.026  # Variance from de novo mutations (CNVs + LoF)

# Total genetic variance
V_total = V_A + V_DN

# Fraction due to de novo mutations
fraction_dn = V_DN / V_total

# Verify the calculation
assert abs(fraction_dn - 0.0494) < 0.001, f"Expected ~0.0494, got {fraction_dn}"
assert V_total == 0.526, f"Expected total variance 0.526, got {V_total}"
print(f"De novo mutations explain {fraction_dn*100:.2f}% of genetic variance")
```

## 6. Verification & Where It Breaks
The heritability estimates were validated through multiple independent approaches: PAGES unrelated-individual analysis (49.4%), PAGES with relatives and treelet smoothing (52.4%), Swedish family study (54%), and meta-analysis of PAGES and Autism Genome Project (51.4%) [s:009][s:010][s:024]. The difference between common-variant and total narrow-sense heritability was approximately 3% and insensitive to prevalence assumptions, providing internal consistency [s:010]. Simulations using HapMap 3 phased genomes validated the treelet covariance smoothing procedure for estimating relatedness from SNP genotypes [s:021]. However, the estimates assume a simple model structure where genetic variance is partitioned into additive, non-additive, and de novo components, plus shared and non-shared environmental effects [s:015][s:029]. A recent California twin study found shared environment accounts for 55% of variance, contrasting with the Swedish results, possibly due to different populations, sampling bias, or stochastic model selection in small samples [s:015]. The de novo mutation contribution (2.6%) relies on the Simons Simplex Collection, which is ascertained for simplex families and may not represent the full population [s:012][s:025]. Recessive inheritance was estimated to add roughly 5% to total heritability, but this could be low based on theoretical and empirical grounds [s:013][s:014]. The prevalence of strict autism (0.3%) was required to transform observed-scale heritability to the liability scale, and estimates were somewhat sensitive to this parameter [s:009][s:010]. Finally, the analysis assumes additive genetic effects dominate, but non-additive effects (dominant, recessive, epistatic) could contribute substantially, and their partition remains challenging [s:014][s:029].
