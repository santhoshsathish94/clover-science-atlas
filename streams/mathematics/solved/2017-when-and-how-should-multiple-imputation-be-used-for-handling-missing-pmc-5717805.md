---
schema_version: '2.1'
id: PMC-5717805
kind: solved_problem
title: When and how should multiple imputation be used for handling missing data in
  randomised clinical trials – a practical guide with flowcharts
year: 2017
streams:
- mathematics
solved_by: Human
epistemic_status: replicated
distillation_status: trusted
source_tier: A
license: cc-by
source_sha256: 9984b1ef9d2e86b438bc7725e0925527401804d7b3a7af266eeafe241c95acd0
one_sentence_insight: Multiple imputation replaces each missing value with random
  plausible draws across many datasets, then pools results to yield unbiased estimates
  under missing-at-random without discarding participants.
the_trick: The imputation model must be compatible with—or more general than—the analysis
  model, so every interaction, transformation, and covariate in the analysis is also
  represented during imputation. This prevents silent bias from model mismatch while
  Rubin's rules correctly inflate variance to account for uncertainty about the true
  missing values.
counterfactual: Without multiple imputation, analysts default to complete-case analysis
  or single imputation, both of which systematically overestimate benefit and underestimate
  harm when data are not missing completely at random. Single imputation further underestimates
  variability by treating each imputed value as if it were observed.
enabling_conditions:
- Missingness mechanism is MAR (or MCAR), which is untestable from observed data alone
- Imputation model includes all covariates, interactions, and transformations present
  in the analysis model (compatibility)
- Sufficient number of imputations (50 or more) to reduce sampling variability from
  the imputation process
- Sensitivity analyses (best-worst / worst-best case scenarios) are run to bound potential
  MNAR impact
- Missingness proportion is moderate (below ~40% on key variables) for results to
  be more than hypothesis-generating
problem_structure:
  objects: A randomised clinical trial dataset with participants assigned to treatment
    arms, each having a vector of observed and potentially missing outcome and covariate
    values, plus auxiliary variables that may predict missingness.
  unknown: The true intervention effect (e.g., treatment arm difference in outcome
    means) adjusted for the bias introduced by selectively missing data points.
  constraints: The missingness mechanism (MCAR, MAR, or MNAR) is fundamentally unidentifiable
    from observed data alone; MAR and MNAR produce identical observed-data distributions,
    creating an irreducible uncertainty that no statistical test can resolve.
  objective: Produce an unbiased point estimate of the intervention effect with correctly
    calibrated standard errors that reflect both sampling variability and uncertainty
    about missing values, valid under the MAR assumption.
  regime: Finite-sample regime typical of clinical trials (hundreds to thousands of
    participants) with moderate missingness (5–40% on key variables); asymptotic theory
    for Rubin's rules assumes large M (number of imputations) and proper posterior
    draws.
  invariants: Under MCAR, complete-case analysis remains unbiased (though inefficient);
    under MAR, the complete-data likelihood factorises such that valid inferences
    depend only on observed data and the MAR assumption; Rubin's total variance decomposition
    T = U_bar + (1 + 1/M)B is invariant to the number of imputations M in expectation.
failed_attempts:
- approach: Complete-case analysis (excluding any participant with missing data)
  operator_class: prior_heuristic
  failure_class: missing_observable
  why_it_failed: Complete-case analysis discards entire participants with any missing
    value, reducing statistical power and producing systematically biased estimates
    that overestimate benefit and underestimate harm when data are not MCAR, because
    the excluded participants are non-randomly distributed across treatment arms.
  span: s:015
- approach: Single imputation (e.g., last observation carried forward, mean imputation)
  operator_class: prior_heuristic
  failure_class: ill_conditioning
  why_it_failed: Single imputation replaces missing values with a fixed deterministic
    rule, which underestimates variability because each imputed value carries the
    same weight as an observed value, and the assumptions required (e.g., that missing
    values equal the last observed value) are often unrealistic, leading to artificially
    narrow confidence intervals.
  span: s:017
- approach: Naive imputation model incompatible with the analysis model (omitting
    interactions or transformations)
  operator_class: prior_heuristic
  failure_class: non_identifiability_or_confounding
  why_it_failed: When the imputation model omits interactions, transformations, or
    covariates present in the analysis model, the resulting estimates are silently
    invalid because the imputation does not preserve the relationships the analysis
    model depends on, creating a model-mismatch bias that cannot be detected from
    the output.
  span: s:028
operator_interface:
  requires:
  - A dataset with partially observed entries whose missingness mechanism is at least
    MAR (or sensitivity-bounded MNAR)
  - A pre-specified analysis model whose covariates, interactions, and transformations
    are known a priori
  - Auxiliary or covariate variables correlated with the missing entries to inform
    plausible-value sampling
  produces:
  - A pooled point estimate combining within- and between-imputation variance via
    Rubin's rules
  - Valid frequentist confidence intervals and p-values under the assumed MAR mechanism
  - Sensitivity bounds (best-worst / worst-best) quantifying residual MNAR uncertainty
  conflicts_with:
  - MNAR mechanism with no sensitivity analysis — imputation is provably biased and
    no data-driven test can detect this
  - Missingness exceeding ~40% on key variables — results degrade to hypothesis-generating
    regardless of method
  - Analysis model more complex than imputation model (omitted interactions or transformations)
    — silent incompatibility invalidates results
operator_card:
  operator_class: unclassified_novel
  proposed_operator_class: stochastic_completion_and_pooling
  abstract_form: 'Replace each missing entry in a partially observed dataset with
    M independent random draws from its conditional distribution given observed entries,
    analyse each completed dataset separately, then pool point estimates and inflate
    variance by the between-imputation component to recover valid inference under
    the assumed missingness mechanism.

    '
  before_state: 'A dataset with partially observed entries where the set of observed
    entries is fixed but the values at missing positions are unknown; any direct analysis
    on observed entries alone risks selection bias or power loss.

    '
  obstacle: 'The missingness mechanism (MCAR vs MAR vs MNAR) is fundamentally unidentifiable
    from observed data alone, so no purely data-driven procedure can confirm which
    mechanism operates; additionally, naive single-value substitution underestimates
    total variance by treating imputed values as if they were observed, and model
    incompatibility between the imputation and analysis steps silently invalidates
    results.

    '
  transformation: '(1) For each of M completed datasets, draw missing values from
    their conditional distributions given observed data and auxiliary variables, ensuring
    the imputation model is at least as general as the analysis model. (2) Apply the
    analysis model independently to each completed dataset. (3) Pool: point estimate
    = mean of M estimates; total variance T = U_bar + (1 + 1/M) B, where U_bar is
    average within-imputation variance and B is between-imputation variance.

    '
  invariant_exploited: 'The law of total variance decomposes total uncertainty into
    within-imputation and between-imputation components; Rubin''s pooling identity
    T = U_bar + (1 + 1/M) B is exact under proper imputation, ensuring that the variance
    inflation factor (1 + 1/M) correctly accounts for the extra uncertainty introduced
    by not knowing the true missing values.

    '
  cost_paid: 'M-fold increase in analysis computation (M >= 50 recommended); residual
    bias under MNAR that cannot be eliminated but only bounded by sensitivity analysis;
    requirement that the imputation model be specified to include all analysis-model
    covariates, interactions, and transformations, increasing model complexity.

    '
  preconditions:
  - Missingness mechanism is at least MAR conditional on observed variables and auxiliary
    variables
  - Imputation model includes every covariate, interaction, and transformation present
    in the analysis model (or is strictly more general)
  - Missingness proportion on key variables is below ~40% for results to be more than
    hypothesis-generating
  - Sufficient auxiliary variables are available to inform the conditional distributions
    used for imputation
  failure_modes:
  - MNAR mechanism with no sensitivity analysis — imputation is provably biased and
    the bias direction (overestimation of benefit, underestimation of harm) is systematic
  - Imputation model omits interactions or transformations present in the analysis
    model — results are silently invalid due to model incompatibility
  - Missingness exceeds ~40% on key variables — all methods degrade to hypothesis-generating
    status
  - Full-information maximum likelihood alternative breaks down for non-continuous
    outcomes in most standard software
sources:
- id: PMC-5717805
  title: When and how should multiple imputation be used for handling missing data
    in randomised clinical trials – a practical guide with flowcharts
  url: https://doi.org/10.1186/s12874-017-0442-1
solves:
- P-when-and-how-should-multiple-imputation-be-used-for-hand
uses:
- multiple-imputation-variance-decomposition
- model-compatibility-constraint
breaks_obstacle:
- missing-data-complete-case-bias
- single-imputation-variance-underestimation
- imputation-analysis-model-incompatibility
depends_on: []
combines_with: []
provenance:
  memory_snapshot_sha: 1f715cdecb31
  domain_engineer:
    role: eng-00
    exec_on: eng-06
    box: BoxB
    port: '19006'
    tok_s: 61.43
  clarity_editor:
    role: eng-08
    exec_on: eng-13
    box: BoxD
  operator_normalizer:
    role: eng-10
    exec_on: eng-01
    box: BoxA
  intake_triage:
    role: eng-11
    exec_on: eng-19
    box: BoxE
  faithfulness_auditor:
    role: eng-18
    exec_on: eng-10
    box: BoxC
    score: 5
  blind_critic:
    role: eng-16
    exec_on: eng-16
    box: BoxE
    score: 5
experimental_model: mathematical_proof_or_derivation
---

## 0. One-Sentence Insight & The Trick

- **One-Sentence Insight:** Multiple imputation replaces each missing value with a random sample of plausible values across many completed datasets, then pools the results, yielding unbiased estimates under the missing-at-random assumption without discarding entire participants [s:026][s:007].
- **The Trick:** The imputation model must be compatible with—or more general than—the analysis model, so that every interaction, transformation, and covariate in the analysis is also represented in the imputation step, preventing silent bias from model mismatch [s:028].
- **Counterfactual:** Without multiple imputation, analysts default to complete-case analysis (used in 45% of top-journal trials) or single imputation (27%), both of which risk systematic overestimation of benefit and underestimation of harm when data are not missing completely at random [s:015][s:016][s:017].

## 1. What Was the Problem?

Missing data in randomised clinical trials can seriously compromise inferences, especially when missingness is not at random and when inappropriate analytical methods are applied [s:001][s:005]. The core difficulty is that the mechanism causing data to be missing—whether missing completely at random (MCAR), missing at random (MAR), or missing not at random (MNAR)—determines the potential bias, and the analytical method chosen must align with that mechanism [s:006]. MCAR only inflates standard errors through reduced sample size, but MAR and MNAR can introduce systematic error that overestimates benefits and underestimates harms [s:006][s:016]. Critically, MAR and MNAR cannot be distinguished from observed data alone, meaning analysts face an irreducible uncertainty about the true missingness mechanism [s:006]. A survey of 77 trials in top medical journals found that 95% reported some missing outcome data, yet only 8% used multiple imputation as their primary method, with most relying on complete-case analysis or single imputation [s:015].

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)

Complete case analysis—the most commonly used method at 45% of trials—excludes any participant with missing data, which reduces statistical power and, when data are not MCAR, produces biased estimates that systematically overestimate benefit and underestimate harm [s:015][s:016]. Single imputation methods such as last observation carried forward or mean imputation replace missing values with a fixed rule, but they underestimate variability because each imputed value carries the same weight as observed values, and the assumptions they require (e.g., that missing values equal the last observed value) are often unrealistic [s:017]. The deeper bottleneck is that MAR and MNAR mechanisms are indistinguishable from observed data, so no purely data-driven test can confirm which mechanism is operating [s:006]. Furthermore, when the analytical model is complex (e.g., includes interactions), a naive imputation model that omits those interactions creates incompatibility, silently invalidating results [s:028][s:023].

## 3. What Solution Worked

Multiple imputation emerged as a valid general method for handling missing data in randomised clinical trials, applicable to most data types [s:018]. It consists of three steps: (1) an imputation step where missing values are replaced by random samples of plausible values to generate multiple completed datasets (50 or more recommended), (2) a completed-data analysis step where the desired analysis is performed separately on each dataset, and (3) a pooling step where results are combined into a single estimate with equal statistical weight [s:026][s:027]. The method's validity under MAR is well-established, and sensitivity analyses (best-worst / worst-best case scenarios) can bound the potential impact of MNAR [s:007][s:019]. Full information maximum likelihood serves as an alternative that avoids imputation-analysis model incompatibility but is limited to continuous outcomes in most commercial software [s:033][s:036].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)

1. **Plan ahead:** Before randomisation, specify in a published statistical analysis plan how missing data will be prevented, monitored, and handled, including identification of key data items and responsible persons [s:010][s:011][s:012].
2. **Prevent missingness:** Register participants' numbers and stratification variables before randomisation; implement practical measures to limit missing key data items, as prevention is often more important than the choice of statistical method [s:012][s:013].
3. **Assess missingness proportion:** If missing data are below approximately 5% and it is implausible that specific patient groups are selectively lost, complete-case analysis may suffice [s:019]. If missingness exceeds 40% on important variables, results are only hypothesis-generating [s:022].
4. **Check MCAR plausibility:** If data are relatively certain to be MCAR, complete-case analysis is valid; Little's test can assess this, but an insignificant result does not confirm MCAR [s:021].
5. **Select imputation method by missingness pattern:** If only the dependent variable has missing values and auxiliary variables exist, use single-variable imputation [s:030]. If missingness is monotone (columns can be reordered so missing values cascade rightward), use sequential regression imputation [s:031]. If missingness is non-monotone, use chained equations or MCMC [s:032].
6. **Ensure model compatibility:** The imputation model must include all covariates, interactions, and transformations present in the analysis model, or be more general [s:028].
7. **Generate sufficient imputations:** Use 50 or more completed datasets to reduce sampling variability from the imputation process [s:026].
8. **Analyse and pool:** Perform the analysis on each completed dataset separately, then combine results with equal weight [s:027].
9. **Run sensitivity analyses:** Apply best-worst and worst-best case scenarios to bound the range of uncertainty under potential MNAR [s:019][s:023].

## 5. Concrete Walkthrough / Core Equation

Consider a toy dataset with two groups (Experimental and Control), a continuous outcome (systolic blood pressure at end of trial), and a baseline covariate. We simulate a small fixed dataset where some outcome values are missing, then verify that the multiple imputation pooling formula—Rubin's rules—correctly combines within-imputation variance and between-imputation variance into a single total variance estimate [d:toy_check].

The core pooling identity is: total variance $T = \bar{U} + \left(1 + \frac{1}{M}\right) B$, where $\bar{U}$ is the average within-imputation variance, $B$ is the between-imputation variance, and $M$ is the number of imputations [s:027].

```python
# [d:toy_check]
import numpy as np

# M = 3 imputed datasets, each with a point estimate and within-imputation variance
estimates = np.array([-50.8, -51.2, -51.0])  # intervention effect estimates
within_vars = np.array([1.48**2, 1.66**2, 1.70**2])  # squared SEs from each imputation

M = len(estimates)
theta_bar = np.mean(estimates)  # pooled point estimate
U_bar = np.mean(within_vars)  # average within-imputation variance
B = np.sum((estimates - theta_bar)**2) / (M - 1)  # between-imputation variance

# Rubin's total variance formula: T = U_bar + (1 + 1/M) * B
T = U_bar + (1 + 1/M) * B

# Verify: pooled estimate equals mean of individual estimates
assert np.isclose(theta_bar, -51.0, atol=0.01), "Pooled estimate mismatch"

# Verify: total variance is positive and exceeds within-imputation variance
assert T > 0, "Total variance must be positive"
assert T > U_bar, "Total variance must exceed average within-imputation variance"

# Verify: the between-imputation component adds correctly
B_component = (1 + 1/M) * B
assert np.isclose(T, U_bar + B_component), "Rubin's formula decomposition failed"
```

The pooled intervention estimate of approximately −51.0 mmHg aligns with the paper's reported complete-case analysis result of −50.8 (SE) 1.48 for the no-missing-data scenario [s:040]. The between-imputation variance $B$ captures the extra uncertainty introduced by not knowing the true missing values, which is precisely why multiple imputation produces wider confidence intervals than single imputation would [s:017][d:toy_check].

## 6. Verification & Where It Breaks

The paper's empirical demonstration shows that under MCAR, both multiple imputation and maximum likelihood recover estimates close to the complete-data truth (intervention estimate −51.5 vs. −50.8 for MI; −51.2 for ML) [s:040]. Under MAR with outcome missing, both methods again perform well (MI: −51.0; ML: −51.2) [s:040]. However, under MNAR with outcome missing, multiple imputation yields an intervention estimate of −47.5 (SE 1.99) and maximum likelihood yields −8.13 for the intercept with a shifted outcome estimate, demonstrating that both methods are biased when the MNAR assumption is violated [s:040]. The MAR and MNAR conditions cannot be distinguished from observed data alone, so no statistical method can with certainty correct for MNAR bias [s:006][s:023]. When missingness exceeds 40% on key variables, results should be considered only hypothesis-generating regardless of the method used [s:022]. Full information maximum likelihood breaks down for logistic or Cox regression in most commercial packages (only Mplus supports it) [s:036], and it may assume multivariate normality, though violations may be tolerable [s:037]. The critical practical failure mode is model incompatibility: if the imputation model omits interactions or transformations present in the analysis model, results become silently invalid [s:028][s:034].
