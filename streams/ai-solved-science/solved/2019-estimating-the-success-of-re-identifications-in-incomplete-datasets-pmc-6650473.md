---
schema_version: '2.1'
id: PMC-6650473
kind: solved_problem
title: Estimating the success of re-identifications in incomplete datasets using generative
  models
year: 2019
streams:
- ai-solved-science
solved_by: AI+Human
epistemic_status: replicated
distillation_status: trusted
source_tier: A
license: cc-by
source_sha256: 44ee14e33f3220a3795d4adf89f2e78703a8845ed75c63ba60c7cfbe3318b090
one_sentence_insight: A generative Gaussian copula model can accurately estimate whether
  a specific individual in a heavily incomplete anonymized dataset would be correctly
  re-identified, achieving AUC scores of 0.84 to 0.97 across 210 populations.
the_trick: Decompose the joint distribution over d attributes into separable marginal
  distributions (fit per-attribute via maximum likelihood with BIC selection) and
  a latent Gaussian copula covariance matrix inferred pairwise by minimizing the distance
  between empirical and model-based mutual information. This reduces the dependency
  structure to only d(d−1)/2 parameters, making it feasible to estimate individual
  uniqueness ξ_x from samples as small as 0.1% of the population without enumerating
  the full attribute space.
counterfactual: Without this decomposition, estimating uniqueness from a 1% sample
  would require combinatorially intractable enumeration over all attribute combinations,
  and population-level uniqueness alone underestimates individual risk by 39% in Brier
  Score because it assigns the same score to every individual regardless of how distinctive
  they actually are.
enabling_conditions:
- Marginal distributions are well-approximated by a small family (categorical, logarithmic,
  negative binomial) selectable via BIC
- Pairwise mutual information is estimable from small samples with permutation-based
  bias correction
- The Gaussian copula provides a good approximation of inter-attribute dependency
  with only d(d−1)/2 parameters
- Individual uniqueness can be computed from the joint density via numerical integration
  without full population enumeration
problem_structure:
  objects: A population of n individuals each described by d categorical or count
    attributes X₁,…,X_d; a released random sample of size m ≪ n; the joint probability
    distribution p(x) over the attribute space; marginal CDFs F_j; a latent Gaussian
    copula covariance matrix Σ.
  unknown: Individual uniqueness ξ_x (probability that record x is unique in the full
    population) and correctness κ_x (probability that a re-identification match is
    the correct person), for each record x in the released sample.
  constraints: Only a small random sample (as low as 0.1%) of the full population
    is observed; the full joint distribution is unknown; attribute space is large
    and combinatorial; dependency structure must be captured with at most d(d−1)/2
    parameters; Σ must be symmetric positive definite.
  objective: Minimize prediction error (MAE for population uniqueness, maximize AUC
    for individual uniqueness) of ξ_x and κ_x estimated from the incomplete sample,
    validated against ground-truth full-population values.
  regime: Sampling fractions from 0.1% to 100% of populations ranging from 7,108 to
    9 million individuals with 2 to 47 attributes; the critical regime is small-sample
    (m ≪ n) where marginal estimation uncertainty dominates.
  invariants: Marginal distributions sum to one per attribute; the copula covariance
    matrix Σ is symmetric positive definite; individual uniqueness ξ_x is bounded
    in [0,1]; population uniqueness equals the expectation of individual uniqueness
    over all possible records.
failed_attempts:
- approach: Population-level uniqueness estimation (expected percentage of unique
    records)
  operator_class: prior_heuristic
  failure_class: non_identifiability_or_confounding
  why_it_failed: Population uniqueness assigns the same score to every individual,
    ignoring that some people are far more distinctive than others due to rare attribute
    combinations, making it a poor predictor of whether a specific individual would
    be correctly re-identified.
  span: s:025
- approach: Direct individual uniqueness estimation from incomplete samples without
    copula decomposition
  operator_class: prior_heuristic
  failure_class: combinatorial_blowup
  why_it_failed: Computing the joint probability p(x) over d attributes requires modeling
    the full dependency structure, which becomes intractable when only a small sample
    of the population is available and the attribute space is large, exhibiting unpredictably
    large over- and under-estimation errors.
  span: s:032
- approach: Full joint distribution modeling without marginal-copula separation
  operator_class: prior_heuristic
  failure_class: asymptotic_or_regime_breakdown
  why_it_failed: Without separating marginals from the copula, the number of parameters
    needed to model the full joint distribution grows exponentially with the number
    of attributes, making estimation impossible from small samples where only d(d−1)/2
    dependency parameters are identifiable.
  span: s:013
operator_interface:
  requires:
  - A d-dimensional attribute vector per record with known marginal distribution families
    (categorical, logarithmic, or negative binomial)
  - A sample of at least ~50 records from the target population to fit marginals and
    pairwise dependencies
  - Attribute space of moderate dimensionality d so that d(d-1)/2 pairwise parameters
    remain estimable from the sample
  produces:
  - Per-record uniqueness score ξ_x ∈ [0,1] and correctness score κ_x ∈ [0,1] from
    a fitted generative model, without requiring the full population
  - A calibrated joint density p(x) over the full attribute space parameterized by
    separable marginals and a copula covariance matrix
  conflicts_with:
  - Sampling fractions below ~0.1% where marginal estimation uncertainty dominates
    and copula parameters become unreliable
  - Dependency structures that are strongly non-Gaussian or higher-order (beyond pairwise),
    where the Gaussian copula assumption fails to capture the true joint
operator_card:
  operator_class: problem_reduction_or_unified_interface
  abstract_form: 'Decompose a high-dimensional joint distribution into separable per-coordinate
    marginal distributions and a low-parameter latent Gaussian copula, reducing the
    problem of estimating individual-level uniqueness from a combinatorially intractable
    joint enumeration to a tractable product of marginal CDFs coupled through a d(d−1)/2
    correlation matrix.

    '
  before_state: 'A population of n individuals described by d attributes, where only
    a small random sample (as low as 0.1%) is observed. The joint distribution p(x)
    over the full attribute space is unknown, and the goal is to predict whether a
    specific individual''s record can be re-identified. Prior methods can only estimate
    population-level aggregate uniqueness, assigning the same score to every individual.

    '
  obstacle: 'Computing the joint probability p(x) over d attributes requires modeling
    the full dependency structure, which is combinatorially intractable when only
    a small sample is available and the attribute space is large. Population-level
    uniqueness is a poor predictor of individual risk because it ignores heterogeneity
    in attribute distinctiveness, underestimating individual risk by 39% in Brier
    Score.

    '
  transformation: 'Factor the joint density as a Gaussian copula C_Σ applied to marginal
    CDFs F_j: p(x) = C_Σ(F_1(x_1), ..., F_d(x_d)). Fit each marginal independently
    by maximum likelihood (selecting among categorical, logarithmic, negative binomial
    via BIC). Infer the copula covariance Σ pairwise by minimizing Euclidean distance
    between empirical and model-based mutual information, with permutation-based small-sample
    bias correction, then project onto the set of symmetric positive definite matrices.
    From the fitted model, compute individual uniqueness ξ_x = (1 − p(x))^(n−1) and
    correctness κ_x accounting for ties.

    '
  invariant_exploited: 'Sklar''s theorem guarantees that any multivariate distribution
    can be decomposed into its marginals and a copula, so the dependency structure
    is fully captured by the copula alone. The Gaussian copula requires only d(d−1)/2
    parameters for the full dependency structure, making it estimable from small samples.
    Mutual information is a monotone function of pairwise correlation in the Gaussian
    case, enabling pairwise decomposition of the full covariance estimation.

    '
  cost_paid: 'The Gaussian copula assumption restricts dependency modeling to pairwise
    correlations and cannot capture higher-order or strongly non-Gaussian interactions.
    At very small sampling fractions (<0.1%), marginal estimation uncertainty dominates
    total error. The method requires numerical integration (Gauss-Hermite quadrature)
    for continuous attributes and a projection step to enforce positive definiteness,
    adding computational overhead proportional to d² per record.

    '
  preconditions:
  - Each attribute's marginal distribution is well-approximated by one of a known
    parametric family (categorical, logarithmic, negative binomial)
  - The sample size is at least ~50 records to enable stable marginal and pairwise
    dependency estimation
  - Pairwise (not higher-order) dependency structure is a sufficient approximation
    of the true joint distribution
  - The population size n is known or estimable
  failure_modes:
  - At sampling fractions below 0.1%, marginal estimation error dominates and uniqueness
    predictions become unreliable
  - When true inter-attribute dependencies are strongly non-Gaussian or involve higher-order
    interactions beyond pairwise, the Gaussian copula systematically misestimates
    the joint density
  - When fewer than 50 records are available, the model refuses to estimate population
    uniqueness at all
  - For very high-dimensional attribute spaces (large d), the d(d−1)/2 pairwise parameters
    may still be unestimable from the available sample
sources:
- id: PMC-6650473
  title: Estimating the success of re-identifications in incomplete datasets using
    generative models
  url: https://doi.org/10.1038/s41467-019-10933-3
solves:
- P-estimating-the-success-of-re-identifications-in-incomple
uses:
- maximum-likelihood-marginal-fitting
- pairwise-mutual-information-copula-inference
- positive-semidefinite-projection
breaks_obstacle:
- individual-level-risk-from-population-aggregate
depends_on: []
combines_with: []
provenance:
  memory_snapshot_sha: 83ad340006bd
  domain_engineer:
    role: eng-02
    exec_on: eng-02
    box: BoxA
    port: '19002'
    tok_s: 52.19
  clarity_editor:
    role: eng-08
    exec_on: eng-07
    box: BoxB
  operator_normalizer:
    role: eng-10
    exec_on: eng-06
    box: BoxB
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
experimental_model: physical_or_computational_experiment
---

## 0. One-Sentence Insight & The Trick

- **One-Sentence Insight:** A generative copula-based method can accurately estimate the likelihood of a specific person to be correctly re-identified, even in a heavily incomplete dataset, obtaining AUC scores for predicting individual uniqueness ranging from 0.84 to 0.97 across 210 populations [s:002].
- **The Trick:** Model the joint distribution of attributes using a latent Gaussian copula that specifies marginal distributions and the dependency structure separately, requiring only d(d − 1)/2 parameters for the dependency structure and no hyperparameter [s:013].
- **Counterfactual:** Without modeling individual characteristics, the best theoretically achievable prediction using only population uniqueness is outperformed by 39% in Brier Score, emphasizing the importance of modeling individuals' characteristics [s:025].

## 1. What Was the Problem?

Anonymization has been the main means of addressing privacy concerns in sharing medical and socio-demographic data, yet numerous supposedly anonymous datasets have recently been released and re-identified [s:003][s:007]. Statistical disclosure control researchers argue that because datasets are always incomplete, journalists and researchers can never be sure they have re-identified the right person even if they found a match, providing strong plausible deniability [s:008]. No rigorous method existed to quantify the actual likelihood that a specific re-identification attempt would succeed, even when the released dataset is a tiny random sample of the full population [s:010]. Modern data protection laws such as GDPR consider that each and every person in a dataset has to be protected for the dataset to be considered anonymous, making individual-level re-identification risk estimation essential [s:006].

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)

Prior approaches could estimate population uniqueness but could not predict whether a specific individual would be correctly re-identified [s:025][s:032]. Existing approaches to estimate individual uniqueness exhibited unpredictably large over- and under-estimation errors [s:032]. The fundamental bottleneck was computational: computing the joint probability p(x) over d attributes requires modeling the full dependency structure, which becomes computationally intractable when only a small sample of the population is available and the attribute space is large [s:013][s:042]. A recent work quantified the correctness of individual re-identification in incomplete hospital data using complete population frequencies, but required external data and assumed this external data to be complete [s:032].

## 3. What Solution Worked

The authors propose a generative graphical model based on Gaussian copulas that decomposes the joint distribution p(x) into separable marginal distributions Ψ and a covariance matrix Σ capturing inter-attribute dependencies [s:013][s:014]. Marginals are fit per-attribute using maximum likelihood over categorical, logarithmic, and negative binomial distributions, selected by BIC [s:015][s:037]. The copula covariance matrix is inferred pairwise by minimizing the Euclidean distance between empirical and model-based mutual information, then projected onto the set of symmetric positive definite matrices [s:015][s:038][s:039]. From the trained model, individual uniqueness ξ_x is computed as the likelihood for this record to be unique in the complete population, and correctness κ_x is derived from uniqueness [s:012]. The model achieves a mean absolute error of 0.028 ± 0.026 on USA population uniqueness and predicts individual uniqueness with a mean AUC of 0.89 on USA populations and 0.93 across all corpora [s:020][s:024].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)

1. **Model the joint distribution via copula decomposition.** The joint density p(x) is factored as a Gaussian copula C_Σ applied to marginal CDFs F_j, requiring only d(d − 1)/2 parameters for the dependency structure and no hyperparameter [s:013][s:014].
2. **Fit marginal distributions independently.** For each attribute X_j, fit categorical, logarithmic, or negative binomial distributions via maximum log-likelihood, selecting the best by BIC [s:015][s:037].
3. **Infer pairwise copula correlations.** For each pair (X_i, X_j), find the correlation parameter Σ_ij that minimizes the Euclidean distance between empirical mutual information and the mutual information of the inferred joint distribution, using a bounded Nelder–Mead minimization algorithm [s:038].
4. **Correct mutual information for small-sample bias.** Apply a permutation-based correction to adjusted mutual information to prevent overestimation of association strength in small samples [s:039].
5. **Project onto positive definite matrices.** Project the constructed Σ matrix onto the set of symmetric positive definite (SDP) matrices to ensure a valid copula [s:015][s:039].
6. **Compute individual uniqueness ξ_x.** Using the trained copula, compute the likelihood for this record to be unique in the population via numerical integration of the latent continuous joint density inside the hyper-rectangle defined by the d components [s:012][s:022].
7. **Derive correctness κ_x.** From uniqueness ξ_x and population size n, compute the likelihood for a matched record to be correctly re-identified, accounting for ties [s:012].
8. **Validate across 210 populations.** Test on five corpora (USA, MERNIS, ADULT, MIDUS, HDV) covering 2–47 attributes and 7,108–9M individuals, achieving MAE usually <0.050 across most sampling fractions down to 0.1% [s:016][s:018][s:021].

## 5. Concrete Walkthrough / Core Equation

Consider a toy population of n = 4 individuals with d = 2 binary attributes. We verify the population uniqueness formula from the paper: for a record x, uniqueness ξ_x = (1 − p(x))^(n−1), where p(x) is the joint probability of x under the model, and population uniqueness Ξ_X is the expected percentage of unique individuals computed as the mean of individual uniqueness [s:012][s:041]. Tx follows a binomial distribution B(p(x), n), so the expected uniqueness for record x is (1 − p(x))^(n−1) [s:041].

```python
# [d:toy_check]
import numpy as np

# Toy: n=4 individuals, d=2 binary attributes
# Verify uniqueness formula: xi_x = (1 - p(x))^(n-1)
# and population uniqueness = sum_x p(x) * (1-p(x))^(n-1)
# Using fixed joint probabilities for a 2x2 table

n = 4
# Fixed joint probabilities (sum to 1) for four cells
p11 = 0.15
p10 = 0.35
p01 = 0.10
p00 = 0.40

# Verify probabilities sum to 1
assert abs(p11 + p10 + p01 + p00 - 1.0) < 1e-12, "Probabilities must sum to 1"

# Individual uniqueness for each record type: xi = (1 - p)^(n-1)
xi_11 = (1 - p11) ** (n - 1)
xi_10 = (1 - p10) ** (n - 1)
xi_01 = (1 - p01) ** (n - 1)
xi_00 = (1 - p00) ** (n - 1)

# Population uniqueness: expected fraction of unique individuals
# = sum over all record types of p(x) * xi_x
population_uniqueness = (p11 * xi_11 + p10 * xi_10 +
                         p01 * xi_01 + p00 * xi_00)

# Verify: population uniqueness is between 0 and 1
assert 0 < population_uniqueness < 1, f"Uniqueness out of range: {population_uniqueness}"

# Verify formula consistency: xi_x = (1-p)^(n-1) for each cell
assert abs(xi_11 - (1 - p11)**(n-1)) < 1e-12, "xi_11 formula mismatch"
assert abs(xi_00 - (1 - p00)**(n-1)) < 1e-12, "xi_00 formula mismatch"

# Verify population uniqueness equals direct computation
expected = sum(p * (1 - p)**(n-1) for p in [p11, p10, p01, p00])
assert abs(population_uniqueness - expected) < 1e-12, "Population uniqueness mismatch"
```

## 6. Verification & Where It Breaks

The model was validated across 210 populations from five corpora spanning 7,108 to 9 million individuals and 2 to 47 attributes [s:016]. On the USA corpus (3,061,692 individuals), the model achieves MAE of 0.028 ± 0.026 for population uniqueness when trained on the full population, and 0.029 ± 0.015 when trained on only 1% of the population [s:020][s:021]. For individual uniqueness prediction, the model achieves mean AUC of 0.89 on USA populations and 0.93 across all corpora, with a false-discovery rate of 5.26% for predictions above 95% confidence [s:024]. The model outperforms the best theoretically achievable prediction using only population uniqueness by 39% in Brier Score [s:025]. The method breaks down at very small sampling fractions (below 0.1%), where error is largest and primarily driven by marginal estimation uncertainty rather than copula parameters [s:033]. When fewer than 50 records are available in the sample, the model does not estimate population uniqueness at all [s:019]. The Gaussian copula assumption may not capture all dependency structures, though the authors note it provides a good approximation for large sample spaces with few available records using only d(d − 1)/2 parameters [s:013].
