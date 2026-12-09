---
schema_version: '2.1'
id: PMC-4285179
kind: solved_problem
title: 'The use of propensity score methods with survival or time‐to‐event outcomes: reporting measures
  of effect similar to those used in randomized experiments'
year: 2013
streams:
- mathematics
solved_by: Human
epistemic_status: replicated
distillation_status: trusted
source_tier: A
license: cc-by-nc-nd
source_sha256: 61ead8aaf0d3f63941f63ce6a42cf52f6b51c99b8c394007222b4207f09ee218
one_sentence_insight: Propensity score matching and inverse probability weighting can be correctly adapted
  to time-to-event data to produce marginal survival curves and hazard ratios that replicate randomized
  trial reporting.
the_trick: 'Use the propensity score to construct a synthetic sample—via matching or weighting—where the
  distribution of measured baseline covariates is independent of treatment assignment, mimicking randomization.
  Then apply standard survival analysis machinery (Kaplan–Meier, Cox model) on this synthetic sample,
  but with crucial modifications: use stratified log-rank tests and robust variance estimators for matched
  data, and weighted Cox models for IPTW, so that the resulting hazard ratios are marginal (population-level)
  rather than conditional (individual-level).'
counterfactual: Without this approach, analysts conflate conditional and marginal effects by applying
  covariate-adjusted Cox models or standard log-rank tests to matched samples, yielding biased marginal
  hazard ratios and artificially low type I error rates because hazard ratios are non-collapsible and
  matched subjects have correlated outcomes.
enabling_conditions:
- No unmeasured confounding—all variables influencing treatment selection must be measured and included
  in the propensity score model.
- Correct specification of the propensity score model using subject-matter expertise and literature to
  select prognostic covariates.
- Use of stratified (not standard) log-rank tests and robust variance estimators that account for clustering
  within matched sets.
- For IPTW, propensity scores bounded away from zero and one, or use of stabilized/trimmed weights to
  prevent instability.
problem_structure:
  objects: Observed baseline covariates X_i, binary treatment assignment Z_i, time-to-event outcome T_i
    with censoring indicator, propensity score e_i = Pr(Z_i=1|X_i), and survival/censoring functions for
    each treatment arm.
  unknown: The marginal hazard ratio (relative effect) and marginal survival curves (absolute effect)
    for the treated versus untreated populations in the target study population.
  constraints: Treatment assignment is confounded by measured baseline covariates; hazard ratios are non-collapsible
    so conditional and marginal effects diverge even without confounding; matched subjects have correlated
    outcomes requiring cluster-aware inference; IPTW weights can become unstable near propensity score
    boundaries.
  objective: Estimate unbiased marginal (population-average) measures of treatment effect on time-to-event
    outcomes—both relative (marginal hazard ratio) and absolute (marginal survival curves, absolute risk
    reduction, number needed to treat)—from observational data.
  regime: Finite observational cohort with time-to-event outcomes and right-censoring; the regime where
    confounding by measured covariates is present but no unmeasured confounding is assumed.
  invariants: After correct propensity score adjustment (matching or IPTW), the distribution of measured
    baseline covariates is balanced across treatment groups, making the synthetic sample invariant to
    measured confounding—treatment assignment is effectively independent of covariates.
failed_attempts:
- approach: Conventional covariate-adjusted Cox regression (conditioning on baseline covariates in a multivariable
    Cox model)
  operator_class: prior_heuristic
  failure_class: non_identifiability_or_confounding
  why_it_failed: Covariate adjustment in a Cox model estimates a conditional hazard ratio, but hazard
    ratios are non-collapsible, meaning the conditional measure does not equal the marginal measure even
    in the absence of confounding, so the reported effect does not correspond to the population-level
    marginal hazard ratio that decision-makers need.
  span: s:016
- approach: Standard (unstratified) log-rank test applied to propensity-score-matched samples
  operator_class: prior_heuristic
  failure_class: non_identifiability_or_confounding
  why_it_failed: Matched subjects have correlated outcomes due to their similar propensity scores, but
    the standard log-rank test assumes independence between subjects, resulting in artificially low type
    I error rates and invalid inference.
  span: s:027
- approach: Stratifying on matched sets in a Cox proportional hazards model
  operator_class: prior_heuristic
  failure_class: non_identifiability_or_confounding
  why_it_failed: Conditioning on matched sets in a Cox model treats each matched set as a separate stratum,
    which conditions on the matched pairs and results in biased estimation of the marginal hazard ratio
    rather than the population-level effect.
  span: s:028
- approach: Using covariate adjustment with the propensity score as a covariate in a Cox model
  operator_class: prior_heuristic
  failure_class: non_identifiability_or_confounding
  why_it_failed: Including the propensity score as a covariate in a Cox model still yields a conditional
    effect estimate, which does not equal the marginal hazard ratio due to non-collapsibility, leading
    to biased estimation of the population-level treatment effect.
  span: s:034
operator_interface:
  requires:
  - A scalar propensity score e(X) estimable from observed baseline covariates X
  - No unmeasured confounding (all variables influencing treatment selection are measured)
  - Correctly specified propensity score model (or sufficient flexibility to approximate true PS)
  - Outcome data structured as time-to-event with censoring indicators
  produces:
  - Marginal (population-level) survival curves free of baseline covariate imbalance
  - Marginal hazard ratios interpretable as population-average effects
  - Absolute risk differences and number-needed-to-treat estimable from weighted/matched samples
  conflicts_with:
  - Presence of unmeasured confounders correlated with both treatment and outcome
  - Extreme propensity scores near 0 or 1 causing weight instability in IPTW
  - Non-collapsible effect measures (e.g., hazard ratios) when conditional effects are the target rather
    than marginal effects
operator_card:
  operator_class: causal_identification_or_iv
  abstract_form: 'Construct a reweighted or matched pseudo-population in which the distribution of measured
    covariates is independent of treatment assignment, enabling identification of marginal (population-average)
    causal effects on time-to-event outcomes by eliminating confounding through the propensity score as
    a balancing score.

    '
  before_state: 'A sample of units with observed baseline covariates X, binary treatment Z, and time-to-event
    outcome T subject to censoring, where the conditional distribution of X given Z differs between treated
    and untreated groups (confounding by indication or selection).

    '
  obstacle: 'The target estimand is a marginal (population-level) causal effect, but the observed data-generating
    process confounds treatment with covariates. Conventional regression adjustment estimates conditional
    effects, which do not coincide with marginal effects when the effect measure is non-collapsible (e.g.,
    hazard ratios). Naive application of standard tests on matched samples ignores within-pair correlation,
    yielding inflated type I error.

    '
  transformation: 'Map each unit to its scalar propensity score e(X) = Pr(Z=1|X). Either (a) partition
    units into matched sets by proximity in e(X) and estimate group-specific survival functions within
    the matched sample using a stratified test and robust-variance Cox model, or (b) assign each unit
    weight w_i = Z_i/e_i + (1-Z_i)/(1-e_i) (or ATT variant) to construct a synthetic population where
    covariates are balanced across treatment arms, then estimate weighted survival curves and weighted
    Cox models.

    '
  invariant_exploited: 'The propensity score is a balancing score: conditional on e(X), treatment assignment
    is independent of observed baseline covariates (strong ignorability). This allows the marginal survival
    function in the target population to be recovered by reweighting or matching on e(X) without modeling
    the outcome-covariate relationship.

    '
  cost_paid: '(1) Reliance on correct specification of the propensity score model—misspecification introduces
    residual confounding. (2) IPTW variance inflation when propensity scores are extreme (weights proportional
    to 1/e or 1/(1-e) become large). (3) Loss of sample size under caliper matching when unmatched treated
    units are excluded, potentially biasing the ATT estimate. (4) The marginal hazard ratio remains non-collapsible,
    so it does not equal the conditional hazard ratio even in the absence of confounding—interpretation
    requires care.

    '
  preconditions:
  - Strong ignorability (no unmeasured confounding given X)
  - Positivity (0 < e(X) < 1 for all units, or trimming applied)
  - Consistency (SUTVA)—no interference between units and no hidden versions of treatment
  - Correct temporal ordering of covariates relative to treatment assignment
  failure_modes:
  - Unmeasured confounding correlated with both treatment and outcome invalidates identification entirely
  - Extreme propensity scores produce unstable IPTW weights with high variance; stabilized or trimmed
    weights mitigate but do not eliminate the problem
  - Caliper matching excludes treated units with no close controls, changing the estimand from ATE to
    ATT on a selected subpopulation
  - Stratifying a Cox model on matched sets (rather than using robust variance) conditions on the matched
    pair, reintroducing conditional-vs-marginal conflation and biasing the marginal hazard ratio
  - Misuse of the standard (unstratified) log-rank test on matched samples ignores within-pair correlation,
    producing artificially low type I error rates
sources:
- id: PMC-4285179
  title: 'The use of propensity score methods with survival or time‐to‐event outcomes: reporting measures
    of effect similar to those used in randomized experiments'
  url: https://doi.org/10.1002/sim.5984
solves:
- P-the-use-of-propensity-score-methods-with-survival-or-tim
uses:
- counterfactual-potential-outcomes
breaks_obstacle:
- conditional-marginal-effect-conflation
depends_on: []
combines_with: []
provenance:
  memory_snapshot_sha: 0b03bc9910a8
  domain_engineer:
    role: eng-00
    exec_on: eng-03
    box: BoxA
    port: '19003'
    tok_s: 62.49
  clarity_editor:
    role: eng-08
    exec_on: eng-08
    box: BoxC
  operator_normalizer:
    role: eng-10
    exec_on: eng-10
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
---

## 0. One-Sentence Insight & The Trick
- **One-Sentence Insight:** Propensity score methods—specifically matching and inverse probability of treatment weighting (IPTW)—can be correctly applied to time-to-event outcomes to estimate marginal survival curves and marginal hazard ratios, replicating the measures of effect commonly reported in randomized controlled trials [s:002].
- **The Trick:** The key trick is to use propensity score methods to create a synthetic sample where the distribution of measured baseline covariates is independent of treatment assignment, thereby allowing direct comparison of outcomes between treated and untreated subjects as if in a randomized experiment [s:018][s:030].
- **Counterfactual:** Without this approach, analysts incorrectly apply conventional regression adjustment (which estimates conditional effects) or use inappropriate statistical tests on matched samples, yielding biased estimates of marginal hazard ratios and artificially low type I error rates [s:016][s:027][s:034].

## 1. What Was the Problem?
In medical and epidemiological studies, outcomes are frequently time-to-event in nature, and propensity score methods are often applied incorrectly when estimating the effect of treatment on such outcomes [s:002]. The CONSORT statement recommends that randomized controlled trials report both relative and absolute measures of treatment effect, including absolute reductions in the probability of an event occurring and the number needed to treat [s:003]. For RCTs with time-to-event outcomes, randomization ensures treatment assignment is unconfounded with baseline covariates, allowing direct comparison between treatment groups via Kaplan–Meier estimates and Cox proportional hazards models [s:004]. However, in observational studies, systematic differences in baseline characteristics between treated and untreated subjects prevent direct outcome comparisons [s:005]. The problem was that analysts were not replicating the analysis approach used in RCTs when applying propensity score methods to time-to-event data, leading to incorrect estimation of the measures of effect that are important for medical decision making [s:006].

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)
The fundamental bottleneck was conflating conditional and marginal treatment effects. Propensity score methods estimate marginal effects (population-level effects), whereas conventional regression adjustment estimates conditional effects (individual-level effects) [s:017]. Hazard ratios are not collapsible, meaning conditional and marginal measures do not coincide even in the absence of confounding [s:016]. When analysts used covariate adjustment with the propensity score in a Cox model, this resulted in biased estimation of marginal hazard ratios [s:034]. Additionally, when using propensity score matching, analysts frequently applied the log-rank test as if the matched samples were independent, but matched subjects have correlated outcomes due to their similar propensity scores [s:021][s:027]. This inappropriate use of the log-rank test results in artificially low type I error rates [s:027]. Furthermore, stratifying on matched sets in a Cox model results in biased estimation of marginal hazard ratios because one is conditioning on the matched pairs [s:028].

## 3. What Solution Worked
The solution involves two propensity score methods: propensity score matching and inverse probability of treatment weighting (IPTW) [s:002]. For matching, Kaplan–Meier survival curves are estimated for treated and untreated subjects in the matched sample, and the stratified log-rank test (not the standard log-rank test) is used to compare survival curves [s:027]. The relative change in hazard is estimated using a univariate Cox proportional hazards model with a robust variance estimator that accounts for clustering within matched sets, rather than stratifying on matched sets [s:028]. For IPTW, weights are constructed based on the propensity score to create a synthetic sample where baseline covariates are independent of treatment assignment [s:030]. Adjusted survival curves are estimated in the weighted sample, and a Cox proportional hazards model weighted by the inverse probability of treatment estimates causal effects [s:031]. These approaches allow estimation of both marginal survival curves and marginal hazard ratios [s:002].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)
1. **Define the propensity score** as the probability of receiving treatment conditional on observed baseline covariates: e_i = Pr(Z_i = 1 | X_i) [s:018].
2. **Select variables for the propensity score model** based on subject-matter expertise and literature review, seeking to include variables that are prognostic of the outcome [s:019].
3. **Choose matching or IPTW** based on whether the ATE or ATT is of primary interest: pair matching estimates the ATT, while IPTW with appropriate weights can estimate either the ATE or ATT [s:022][s:033].
4. **For matching:** Form matched sets of treated and untreated subjects with similar propensity scores, then estimate Kaplan–Meier curves for each group in the matched sample [s:020][s:027].
5. **Use the stratified log-rank test** (not standard log-rank) to compare survival curves in matched samples, accounting for the matched nature of the data [s:027].
6. **Estimate hazard ratios** using a univariate Cox model with robust variance estimation that accounts for clustering within matched sets, not stratification on matched sets [s:028].
7. **For IPTW:** Construct weights (e.g., w_i = Z_i/e_i + (1-Z_i)/(1-e_i) for ATE) to create a synthetic sample where covariates are independent of treatment [s:030].
8. **Estimate weighted survival curves** and use a weighted Cox proportional hazards model to estimate marginal hazard ratios [s:031].
9. **Assess balance** in baseline covariates between treated and untreated subjects after propensity score methods are applied [s:006].
10. **Report both absolute and relative measures** of treatment effect, including marginal survival curves and marginal hazard ratios [s:002].

## 5. Concrete Walkthrough / Core Equation
Let's construct a toy example demonstrating the propensity score weighting for ATE estimation. Consider 6 subjects with known propensity scores and treatment assignments [d:toy_check].

```python
# [d:toy_check]
import numpy as np

# Propensity scores and treatment assignments for 6 subjects
e = np.array([0.3, 0.5, 0.7, 0.4, 0.6, 0.8])  # propensity scores
Z = np.array([1, 0, 1, 0, 1, 0])  # treatment: 1=treated, 0=control

# IPTW weights for ATE estimation
# w_i = Z_i/e_i + (1-Z_i)/(1-e_i)
w_ate = Z/e + (1-Z)/(1-e)

# Verify weights are computed correctly
assert w_ate[0] == 1/0.3, "Treated subject weight should be 1/e"
assert w_ate[1] == 1/(1-0.5), "Control subject weight should be 1/(1-e)"
assert w_ate[2] == 1/0.7, "Treated subject weight should be 1/e"
assert w_ate[3] == 1/(1-0.4), "Control subject weight should be 1/(1-e)"
assert w_ate[4] == 1/0.6, "Treated subject weight should be 1/e"
assert w_ate[5] == 1/(1-0.8), "Control subject weight should be 1/(1-e)"

# Verify that weighted means of covariates would be balanced
# (In a real scenario, we'd check balance on actual covariates)
print("IPTW weights for ATE:", w_ate)
```

## 6. Verification & Where It Breaks
The critical assumption in propensity score analyses is no unmeasured confounding—that all variables influencing treatment selection have been measured [s:038]. Sensitivity analyses can examine how observed findings would change if an unmeasured confounder existed, determining a range of significance levels for the treatment effect under different assumptions about the unmeasured confounder [s:038]. For IPTW, very large weights can induce instability, particularly for treated subjects with very low propensity scores or untreated subjects with high propensity scores [s:032]. Stabilized weights or trimmed weights can address this instability [s:032]. For matching, caliper matching may result in incomplete matching, where some treated subjects are excluded because no untreated subjects exist within the specified caliper distance [s:024]. If unmatched treated subjects differ systematically from matched treated subjects, the estimate of the ATT may be biased [s:024]. There is a tradeoff between different types of bias: nearest neighbor or optimal matching eliminates bias from incomplete matching but may match more dissimilar subjects, while caliper matching eliminates more systematic differences but may introduce bias from incomplete matching [s:026].
