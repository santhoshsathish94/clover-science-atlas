---
schema_version: '2.1'
id: PMC-3701793
kind: solved_problem
title: Principled missing data methods for researchers
year: 2013
streams:
- mathematics
solved_by: Human
epistemic_status: replicated
distillation_status: trusted
source_tier: A
license: cc-by
source_sha256: e83e2f7b85d3d1a20b76f647e1795d3466a7126233bd3192353d2e4aa6816baf
raw_observation:
  what_was_getting_in_the_way: Most statistical procedures are designed for complete data, so a data set
    with missing values must be edited into a "complete" data set before analysis, and failing to edit
    it properly makes the data unsuitable for the procedure and the analyses vulnerable to violations
    of assumptions [s:007].
  what_changed: The authors demonstrated three principled methods—multiple imputation, full information
    maximum likelihood, and the expectation-maximization algorithm—on a real-world data set and contrasted
    their results against the complete data set and listwise deletion [s:002].
  what_moved: The pooled standard error from MI explicitly incorporates between-imputation uncertainty
    on top of within-imputation uncertainty, so it is larger than the SE from a single-imputation method
    such as mean substitution, giving honest rather than artificially tight estimates [s:019].
one_sentence_insight: Principled missing-data methods work by modeling the conditions under which data
  went missing instead of pretending the missing cells do not exist [s:002].
the_trick: Generate m plausible values for each unobserved data point, analyze the m completed data sets
  separately, then pool the m estimates with Rubin's combining formulae so that the extra uncertainty
  from imputation inflates the standard error correctly [s:019]. The pooled variance T = Ū + (1 + 1/m)B
  adds a between-imputation component B on top of the average within-imputation variance Ū, which is the
  mechanism that prevents artificially tight confidence intervals [s:026][s:027].
counterfactual: Had the authors stuck with listwise deletion or pairwise deletion, they would have reproduced
  the prevailing practice in which 97% of studies showing missing data used those ad hoc methods, notorious
  for biased and/or inefficient estimates [s:004]. Without the between-imputation variance term, the analyst
  would report confidence intervals that are artificially narrow, overstating precision and increasing
  false-positive rates.
enabling_conditions:
- The missing-data mechanism must be MCAR or MAR; MNAR requires the researcher to explicitly model the
  missingness process [s:016][s:015].
- The researcher must diagnose the proportion, mechanism, and pattern of missing data before choosing
  an imputation method [s:009].
- The Markov chain used in MCMC imputation must converge, verified via trace and autocorrelation plots
  [s:042].
- The number of imputations m must be large enough to control Monte Carlo error, especially when the fraction
  of missing information is high [s:041].
problem_structure:
  objects: A data matrix with observed entries Y_obs and unobserved entries Y_mis, a missingness indicator
    matrix R, and a parameter vector θ governing the joint distribution of Y and R.
  unknown: The population parameter θ (e.g., regression coefficients, means) that would have been estimated
    from a fully observed data set.
  constraints: The missingness mechanism must satisfy MCAR or MAR for principled methods to yield unbiased
    estimates; multivariate normality is assumed by regression and MCMC imputation but is robust at large
    sample sizes with low missing rates [s:032].
  objective: Produce unbiased point estimates and correctly calibrated standard errors (accounting for
    imputation uncertainty) for the target parameter θ.
  regime: Finite-sample regime typical of educational and psychological studies with 15–20% item non-response
    rates [s:004]; asymptotic properties of Rubin's rules hold as m → ∞ but finite-m corrections are needed
    in practice [s:038].
  invariants: The pooled point estimate Q̄ equals the average of the m individual estimates regardless
    of the imputation method; the total variance T always decomposes into within-imputation variance plus
    a between-imputation inflation factor [s:026][s:027].
failed_attempts:
- approach: Listwise deletion (LD)
  operator_class: prior_heuristic
  failure_class: missing_observable
  why_it_failed: Listwise deletion discards every row containing any missing value, which throws away
    observed data on other variables, reduces sample size, decreases statistical power, and produces biased
    estimates whenever the missingness is not MCAR [s:004][s:007].
  span: s:004
- approach: Pairwise deletion (PD)
  operator_class: prior_heuristic
  failure_class: missing_observable
  why_it_failed: Pairwise deletion uses all available pairs for each statistic but can produce an inconsistent
    covariance matrix (not positive semi-definite) because different subsets of data contribute to different
    entries, leading to biased and inefficient estimates [s:004].
  span: s:004
- approach: Single-imputation methods (e.g., mean substitution)
  operator_class: prior_heuristic
  failure_class: ill_conditioning
  why_it_failed: Filling in missing values with a single guess such as the mean collapses the uncertainty
    about the imputed values into zero, producing artificially small standard errors and overstating the
    precision of the estimates [s:019].
  span: s:019
- approach: Ignoring missing data entirely (no method applied)
  operator_class: prior_heuristic
  failure_class: missing_observable
  why_it_failed: Of 46 articles with missing data published in the Journal of Educational Psychology (2009–2010),
    17 (37%) did not apply any method to deal with the missing data, leaving analyses vulnerable to violations
    of assumptions and biased parameter estimates [s:005][s:007].
  span: s:005
operator_interface:
  requires:
  - A dataset with partially unobserved entries and a declared missingness mechanism (MCAR or MAR) that
    can be justified from observed data alone
  - A base statistical estimator that accepts complete-data input and returns a point estimate plus its
    within-estimate variance
  - A specified imputation model (regression or MCMC-based) whose conditional distribution P(Y_mis | Y_obs,
    θ) is estimable from observed data
  produces:
  - A pooled point estimate equal to the average of m complete-data estimates, with total variance decomposed
    into within- and between-imputation components via Rubin's combining rules
  - A fraction-of-missing-information diagnostic λ and relative-efficiency metric RE quantifying the cost
    of finite imputations
  conflicts_with:
  - When the missingness mechanism is MNAR (missingness depends on the unobserved value itself), the imputation
    model is misspecified and pooled estimates are biased
  - When the Markov chain used for imputation fails to converge, the draws are not valid posterior samples
    and all downstream pooling is invalid
operator_card:
  operator_class: randomized_or_monte_carlo_sampling
  abstract_form: 'Replace each unobserved entry with m stochastic draws from its conditional distribution
    given observed data, analyze each completed dataset independently, then pool the m estimates and inflate
    the variance by the between-imputation dispersion to account for the uncertainty introduced by the
    draws.

    '
  before_state: 'A dataset with partially unobserved entries and a base estimator designed exclusively
    for complete-data input; applying the estimator naively (e.g., by discarding incomplete records) loses
    information and introduces bias.

    '
  obstacle: 'The base estimator requires a fully observed input vector, but the observed data contain
    unobserved entries whose values are unknown; ad hoc single-value substitutions (mean, deletion) either
    discard information or collapse the uncertainty they represent, yielding artificially tight standard
    errors and biased point estimates.

    '
  transformation: '(1) For each of m iterations, draw plausible values for every unobserved entry from
    P(Y_mis | Y_obs, θ^(t)), producing m complete datasets. (2) Apply the base estimator to each dataset,
    obtaining m point estimates Q_i and m within-imputation variances U_i. (3) Pool via Rubin''s rules:
    Q̄ = (1/m) Σ Q_i, T = Ū + (1 + 1/m) B, where B = (1/(m−1)) Σ (Q_i − Q̄)².

    '
  invariant_exploited: 'The law of total variance: Var(θ) = E[Var(θ|Y_obs)] + Var(E[θ|Y_obs]), which decomposes
    total uncertainty into within-imputation (average conditional variance) and between-imputation (variance
    of conditional means) components, ensuring the pooled variance is honest rather than artificially
    deflated.

    '
  cost_paid: 'm-fold computational cost of running the base estimator m times; Monte Carlo error in the
    pooled variance that decreases as O(1/m), requiring larger m when the fraction of missing information
    λ is high; reliance on the MAR assumption which is untestable from observed data alone.

    '
  preconditions:
  - The missingness mechanism must be MCAR or MAR (missingness depends only on observed data, not on the
    unobserved values themselves)
  - The imputation model must be at least as rich as the analysis model (no omitted interactions or nonlinearities
    in the imputation step)
  - The Markov chain (if MCMC-based imputation is used) must have converged, verifiable via trace plots
    and autocorrelation functions
  failure_modes:
  - Under MNAR, the conditional distribution P(Y_mis | Y_obs) is misspecified, producing systematically
    biased pooled estimates regardless of m
  - If the imputation model is simpler than the analysis model (e.g., omitting interactions), the between-imputation
    variance B underestimates true uncertainty, yielding anti-conservative standard errors
  - Naïve rounding of imputed categorical values introduces bias; continuous imputation without rounding
    is required for unbiased results
  - When m is too small relative to λ, Monte Carlo error in the variance estimate is large and statistical
    power is reduced
sources:
- id: PMC-3701793
  title: Principled missing data methods for researchers
  url: https://doi.org/10.1186/2193-1801-2-222
solves:
- P-principled-missing-data-methods-for-researchers
uses:
- multiple-imputation-variance-decomposition
breaks_obstacle:
- imputation-analysis-model-incompatibility
depends_on: []
combines_with: []
provenance:
  memory_snapshot_sha: e3f7ff280c76
  domain_engineer:
    role: eng-00
    exec_on: eng-00
    box: BoxA
    port: '19000'
    tok_s: 62.48
  clarity_editor:
    role: eng-08
    exec_on: eng-08
    box: BoxC
  operator_normalizer:
    role: eng-10
    exec_on: eng-04
    box: BoxB
  intake_triage:
    role: eng-11
    exec_on: eng-11
    box: BoxC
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
- **What Was Getting In The Way:** Most statistical procedures are designed for complete data, so a data set with missing values must be edited into a "complete" data set before analysis, and failing to edit it properly makes the data unsuitable for the procedure and the analyses vulnerable to violations of assumptions [s:007].
- **What Changed:** The authors demonstrated three principled methods—multiple imputation (MI), full information maximum likelihood (FIML), and the expectation-maximization (EM) algorithm—on a real-world data set and contrasted their results with those from the complete data set and from listwise deletion (LD) [s:002].
- **What Moved:** The pooled standard error from MI explicitly incorporates between-imputation uncertainty on top of within-imputation uncertainty, so it is larger than the SE from a single-imputation method such as mean substitution, giving honest rather than artificially tight estimates [s:019].
- **One-Sentence Insight:** Principled missing-data methods work by modeling the conditions under which data went missing instead of pretending the missing cells do not exist [s:002].
- **The Trick:** Generate m plausible values for each unobserved data point, analyze the m completed data sets separately, then pool the m estimates with Rubin's combining formulae so that the extra uncertainty from imputation inflates the standard error correctly [s:019].
- **Counterfactual:** Had the authors stuck with LD or pairwise deletion, they would have reproduced the prevailing practice in which 97% of studies showing missing data used those ad hoc methods, notorious for biased and/or inefficient estimates [s:004].

## 1. What Was the Problem?
Missing data are a rule rather than an exception in quantitative research, with a missing rate of 15% to 20% common in educational and psychological studies [s:004]. A survey of quantitative studies published from 1998 to 2004 in 11 education and psychology journals found that 36% of studies had no missing data, 48% had missing data, and about 16% could not be determined [s:004]. The impact of missing data on quantitative research can be serious, leading to biased estimates of parameters, loss of information, decreased statistical power, increased standard errors, and weakened generalizability of findings [s:002]. Ignoring cases with missing data leads to loss of information which in turn decreases statistical power and increases standard errors [s:007]. Most statistical procedures are designed for complete data, so before a data set with missing values can be analyzed it needs to be edited in some way into a "complete" data set [s:007]. The paper focuses on item non-response, where a respondent misses one or two questions on a survey but answered the rest, and notes that a researcher must address the proportion of missing data, the missing data mechanisms, and patterns of missing data before choosing an appropriate procedure [s:009].

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)
Among studies that showed evidence of missing data, 97% used listwise deletion (LD) or pairwise deletion (PD), and these two methods are ad hoc and notorious for biased and/or inefficient estimates in most situations [s:004]. The APA Task Force on Statistical Inference explicitly warned against their use [s:004]. A review of quantitative studies in the Journal of Educational Psychology between 2009 and 2010 found that of 46 articles with missing data, 17 (or 37%) did not apply any method to deal with the missing data, 13 (or 28.3%) used LD or PD, 12 (or 26.1%) used FIML, four (or 8.7%) used EM, and three (or 6.5%) used MI [s:005]. Only two of the 29 articles that dealt with missing data explained their rationale, and one article misinterpreted FIML as an imputation method [s:005]. Several practices still prevailed from a decade earlier: not explicitly acknowledging missing data, not describing the approach used, and not testing assumptions associated with missing data methods [s:006]. The deeper bottleneck is that most statistical procedures are designed for complete data, and failing to edit the data properly makes analyses vulnerable to violations of assumptions [s:007].

## 3. What Solution Worked
The paper demonstrates three principled methods: multiple imputation (MI), full information maximum likelihood (FIML), and the expectation-maximization (EM) algorithm, applied to a real-world data set, with results contrasted against the complete data set and listwise deletion [s:002]. MI works in three steps: (1) impute missing data m times to produce m complete data sets; (2) analyze each data set using a standard statistical procedure; and (3) combine the m results into one using formulae from Rubin or Schafer [s:020]. For univariate or monotone missing patterns, the regression method imputes missing values using observed data on earlier variables to predict missing values on later ones [s:022]. For arbitrary missing patterns, the MCMC method draws samples in two steps: an I-step drawing from P(Ymis|Yobs, θ(t)) and a P-step drawing θ(t+1) from its posterior, iterating between them [s:025]. The pooled point estimate is the average of the m estimates, and the pooled variance is the weighted sum of within-imputation variance and between-imputation variance [s:026][s:027]. These methods are applicable under either MCAR or MAR, but not under MNAR [s:016].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)
1. **Diagnose the missing data problem.** Address three aspects before choosing a procedure: the proportion of missing data, the missing data mechanism (MCAR, MAR, or MNAR), and the pattern (univariate, monotone, or arbitrary) [s:009].
2. **Verify the mechanism assumption.** MAR means the probability of missingness depends only on observed data, not on the missing values themselves, after controlling for observed data [s:011]. MCAR is a special case where missingness depends on neither observed nor missing data [s:014]. MNAR occurs when missingness depends on the missing value itself and requires the researcher to specify and incorporate the missing mechanism into the analysis [s:015].
3. **Choose the imputation method by pattern.** For univariate or monotone patterns, use the regression method; for arbitrary patterns, use MCMC [s:021].
4. **Run the MCMC imputation.** Alternate between the I-step (draw Ymis from P(Ymis|Yobs, θ(t))) and the P-step (draw θ(t+1) from its posterior), starting from an initial guess θ(0) [s:025].
5. **Analyze each completed data set separately** using the researcher's chosen statistical procedure, yielding m sets of parameter estimates [s:026].
6. **Pool the m estimates.** The pooled point estimate is the average of the m estimates; the pooled variance combines within-imputation variance and between-imputation variance, with a correction factor for finite m [s:026][s:027].
7. **Assess convergence.** Visually examine the trace plot and autocorrelation function plot; if the Markov chain does not converge, imputed values are not random samples from the posterior and results are invalid [s:042].

## 5. Concrete Walkthrough / Core Equation
Consider a toy data set with 5 observed values and 3 missing values, where we want to verify Rubin's pooling formula for the point estimate and total variance [d:toy_check]. Suppose we run m = 3 imputations and obtain point estimates Q₁ = 2.0, Q₂ = 3.0, Q₃ = 4.0, with within-imputation variances U₁ = 1.0, U₂ = 1.5, U₃ = 0.5 [d:toy_check]. Rubin's pooled estimate is Q̄ = (1/m) Σ Qᵢ, and the total variance is T = Ū + (1 + 1/m)B, where Ū = (1/m) Σ Uᵢ and B = (1/(m−1)) Σ (Qᵢ − Q̄)² [s:026][s:027]. The fraction of missing information λ = (1 + 1/m)B / T, which in the limit equals B/T [s:028][s:029]. The relative efficiency of imputing m times versus infinitely many times is RE = [1 + (1/m)·λ]⁻¹ [s:038]. Below is a deterministic numpy check of these exact algebraic identities [d:toy_check].

```python
# [d:toy_check]
import numpy as np

# Toy data: m=3 imputations
Q = np.array([2.0, 3.0, 4.0])       # point estimates per imputation
U = np.array([1.0, 1.5, 0.5])       # within-imputation variances
m = 3

# Rubin's pooled point estimate: Q_bar = (1/m) * sum(Q_i)
Q_bar = np.mean(Q)
assert np.isclose(Q_bar, 3.0), "Pooled estimate should be 3.0"

# Within-imputation variance: U_bar = (1/m) * sum(U_i)
U_bar = np.mean(U)
assert np.isclose(U_bar, 1.0), "U_bar should be 1.0"

# Between-imputation variance: B = (1/(m-1)) * sum((Q_i - Q_bar)^2)
B = np.sum((Q - Q_bar)**2) / (m - 1)
assert np.isclose(B, 1.0), "B should be 1.0"

# Total variance: T = U_bar + (1 + 1/m) * B
T = U_bar + (1 + 1/m) * B
assert np.isclose(T, 1.0 + (4/3) * 1.0), "T should be 7/3"

# Fraction of missing information: lambda = (1 + 1/m)*B / T
lam = (1 + 1/m) * B / T
assert np.isclose(lam, (4/3) / (7/3)), "lambda should be 4/7"

# Relative efficiency: RE = [1 + (1/m)*lambda]^{-1}
RE = 1.0 / (1.0 + (1/m) * lam)
assert np.isclose(RE, 1.0 / (1.0 + (1/3)*(4/7))), "RE check"
```

## 6. Verification & Where It Breaks
The three principled methods (MI, FIML, EM) are applicable under either MCAR or MAR, but not under MNAR [s:016]. Under MNAR, the missing mechanism must be specified by the researcher and incorporated into data analysis to produce unbiased parameter estimates, which is a formidable task not required by MAR or MCAR [s:015]. It is impossible to test whether the MAR condition holds given only the observed data, though one can examine its plausibility by a simple t-test of mean differences between the group with complete data and that with missing data [s:017]. The tenability of MCAR can be examined using Little's multivariate test, but results of these tests should not be interpreted as providing definitive evidence of either MCAR or MAR [s:017]. For MI, the regression and MCMC methods assume multivariate normality, though MI based on the multivariate normal model can provide valid estimates even when this assumption is violated, and the assumption is robust when sample size is large and the missing rate is low [s:032]. When imputing categorical variables, naïve rounding of imputed values does not provide desirable results for binary missing values; rounding led to biased estimates, whereas imputed values without rounding led to unbiased results [s:034]. The convergence of the Markov chain is one of the determinants of validity—if the chain does not converge, imputed values are not random samples from the posterior distribution and statistical results are invalid [s:042]. Finally, a simple recommendation for the number of imputations (e.g., m = 5) is inadequate; data sets with a large amount of missing information require more imputations to maintain power and control Monte Carlo error [s:041].
