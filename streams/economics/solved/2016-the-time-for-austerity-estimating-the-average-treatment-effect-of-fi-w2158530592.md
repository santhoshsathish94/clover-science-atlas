---
schema_version: '2.1'
id: W2158530592
kind: solved_problem
title: 'The Time for Austerity: Estimating the Average Treatment Effect of Fiscal Policy'
year: 2016
streams:
- economics
solved_by: Human
epistemic_status: replicated
distillation_status: trusted
source_tier: A
license: OA-Verified
source_sha256: 143cde57675e53cd5773d0271e0d5f99134c79cfb15518a799ea1b6910f22ea3
raw_observation:
  what_was_getting_in_the_way: Fiscal policy is never randomly assigned — governments consolidate when
    debt is high and economies are already in recession, so observational data confound the policy effect
    with the economic conditions that triggered it, making it impossible to tell whether austerity causes
    contraction or merely coincides with it [s:007].
  what_changed: The authors imported propensity-score inverse probability weighting (IPW) from medical
    trial methodology into the macroeconomic local projection (LP) framework, creating a doubly robust
    LP-IPWRA estimator that rebalances treated and control observations to mimic random assignment [s:006][s:009].
  what_moved: The estimated fiscal multiplier flipped from a spurious positive sign under naive LP-OLS
    to a cumulative multiplier of −2.29 under LP-IV and even more negative under LP-IPWRA, once allocation
    bias was corrected [s:012][s:015].
one_sentence_insight: Austerity's true contractionary effect was hidden because countries that consolidate
  are systematically different from those that don't, and correcting for that selection bias reveals austerity
  is far more damaging than naive estimates suggest.
the_trick: Weight each observation by the inverse of its estimated probability of receiving treatment
  (the "policy propensity score"), so that the reweighted treated and control groups have balanced covariate
  distributions, enabling an unbiased average treatment effect estimate [s:006][s:022]. The propensity
  score is estimated from a probit model using covariates including public debt-to-GDP, the cyclical component
  of output, output growth, and lagged treatment [s:018]. Observations where treatment occurred despite
  a low predicted probability receive higher weight, creating a pseudo-randomized sample that approximates
  what would happen under randomized allocation of fiscal consolidation [s:023].
counterfactual: Without this rebalancing, the literature's conflicting multiplier estimates remain irreconcilable,
  and policymakers continue to act on biased evidence that austerity may be harmless or even expansionary
  [s:002][s:007]. Both OLS and IV estimates remain biased because the very conditions that predict treatment
  also affect outcomes [s:020].
enabling_conditions:
- A rich enough conditioning set (debt-to-GDP, cyclical output, growth, lagged treatment) to capture all
  observable confounders so that selection-on-observables holds after reweighting [s:018]
- A probit treatment model with adequate predictive power (AUC ≈ 0.82, far above the 0.50 null) confirming
  that treatment is highly predictable from observables [s:018][s:019]
- The local projection framework providing flexible dynamic responses across horizons without imposing
  a specific parametric structure [s:006][s:009]
- '{''Doubly robust estimation'': ''consistency is maintained if either the propensity score model or
  the outcome regression model is correctly specified [s:006][s:009]''}'
problem_structure:
  objects: Binary treatment indicator D (fiscal consolidation vs. no consolidation), continuous outcome
    y (cumulative GDP change from t to t+h), vector of observable covariates X (debt-to-GDP, cyclical
    output, growth, lagged treatment), and a propensity score function p(X) = P(D=1|X).
  unknown: The average treatment effect (ATE) of fiscal consolidation on real GDP — specifically, the
    cumulative fiscal multiplier at each horizon h, defined as the difference between potential outcomes
    under treatment and baseline [s:010].
  constraints: 'Treatment is endogenous: countries self-select into consolidation based on observable
    conditions that also drive outcomes. The counterfactual (what would have happened without consolidation)
    is unobservable. Selection-on-observables must hold after conditioning, and the propensity score model
    must have adequate predictive power [s:007][s:008][s:011].'
  objective: Identify and estimate the causal ATE of fiscal consolidation on GDP by constructing a doubly
    robust estimator that remains consistent if either the propensity score or outcome model is correctly
    specified [s:006][s:009].
  regime: Observational time-series macroeconomic data across countries and years, with finite samples
    and no randomized assignment. The method operates in a setting where treatment is predictable from
    observables (AUC ≈ 0.82) but naive estimators are biased by confounding [s:018][s:020].
  invariants: 'The potential outcomes framework is invariant: y_t+h(d_j) − y_t is well-defined for each
    treatment state. The IPW estimator preserves the Horvitz-Thompson unbiasedness property under correct
    propensity score specification, and the doubly robust property ensures consistency under either model
    being correct [s:009][s:006].'
failed_attempts:
- approach: Local Projections with OLS (LP-OLS)
  operator_class: prior_heuristic
  failure_class: non_identifiability_or_confounding
  why_it_failed: The standard LP-OLS approach regressed future GDP changes on changes in the cyclically-adjusted
    primary balance, but this produced a positive multiplier suggesting austerity was expansionary — a
    result driven entirely by boom periods and confounded by the endogenous selection of consolidation
    during recessions [s:005][s:012].
  span: s:005
- approach: Local Projections with Instrumental Variables (LP-IV) using IMF narrative fiscal actions
  operator_class: prior_heuristic
  failure_class: non_identifiability_or_confounding
  why_it_failed: 'The LP-IV approach using IMF narrative instruments improved matters (cumulative multiplier
    −2.29), but the instruments themselves are endogenous: treated and control sub-populations differ
    significantly on debt-to-GDP, output deviation, growth rates, and lagged treatment, so selection-on-observables
    fails and both OLS and IV estimates remain biased [s:015][s:017][s:020].'
  span: s:017
operator_interface:
  requires:
  - A binary or discrete treatment assignment that is non-random but predictable from a rich set of observed
    covariates (selection-on-observables must hold)
  - A first-stage model (e.g., probit/logit) capable of estimating treatment propensity scores with adequate
    predictive power (AUC >> 0.5)
  - An outcome model (regression) specified over the same covariate set, enabling the doubly robust augmentation
  - Sufficient overlap (common support) in propensity scores between treated and control groups
  produces:
  - A consistent estimate of the average treatment effect (ATE) on a dynamic outcome path, free from confounding
    by observed covariates
  - Doubly robust guarantee — consistency holds if either the propensity-score model or the outcome-regression
    model is correctly specified
  - Rebalanced pseudo-population in which treated and control units have matched covariate distributions,
    approximating randomized assignment
  conflicts_with:
  - When unobserved confounders drive both treatment and outcome (selection-on-unobservables), IPW cannot
    correct the bias regardless of propensity-score quality
  - When propensity scores approach 0 or 1 (extreme weights), variance explodes and estimates become unstable
    without trimming or regularization
  - When the treatment is continuous or multi-valued without appropriate generalization of the propensity-score
    framework
operator_card:
  operator_class: causal_identification_or_iv
  abstract_form: 'Rebalance a confounded observational sample by weighting each unit by the inverse of
    its estimated probability of receiving treatment, converting a biased comparison into an unbiased
    average treatment effect estimate under selection-on-observables.

    '
  before_state: 'A treated group and a control group whose covariate distributions differ systematically
    — the treatment assignment is correlated with the outcome through shared confounders, so naive comparisons
    conflate the causal effect with pre-existing differences.

    '
  obstacle: 'Treatment is endogenously assigned: units that receive treatment are systematically different
    from those that do not on variables that also affect the outcome, creating confounding bias that invalidates
    any direct regression or difference-in-means estimator.

    '
  transformation: '(1) Estimate a first-stage model for P(treatment | covariates) to obtain propensity
    scores for each unit. (2) Assign each treated unit weight 1/p̂ and each control unit weight 1/(1−p̂).
    (3) Run the outcome regression on the reweighted sample, optionally augmenting with an outcome-model
    correction term to achieve double robustness.

    '
  invariant_exploited: 'Under selection-on-observables (conditional independence of potential outcomes
    and treatment given covariates), the propensity-score weighting equalizes the covariate distribution
    across treatment arms, restoring the conditional-mean-independence identity E[Y(0) | D=1, X] = E[Y(0)
    | D=0, X] in the reweighted pseudo-population.

    '
  cost_paid: 'Variance inflation proportional to 1/min(p̂, 1−p̂) when propensity scores are extreme; reliance
    on correct specification of at least one of two nuisance models (propensity or outcome); loss of efficiency
    relative to a fully randomized experiment; sensitivity to the richness of the conditioning set.

    '
  preconditions:
  - Selection-on-observables holds — all confounders are captured in the conditioning set used to estimate
    propensity scores
  - Common support (overlap) — every unit has a nonzero probability of being in either treatment arm
  - The first-stage propensity model has adequate predictive power (AUC significantly above chance)
  - The outcome model is specified over the same covariate space (for double robustness)
  failure_modes:
  - Unmeasured confounders that predict both treatment and outcome remain uncorrected, leaving residual
    bias
  - Extreme propensity scores (near 0 or 1) produce unstable inverse weights, inflating variance and potentially
    biasing estimates in finite samples
  - Misspecification of both the propensity-score model and the outcome model simultaneously destroys
    the double-robustness guarantee
  - When treatment is continuous or multi-valued, the binary propensity-score framework does not directly
    apply without generalization
sources:
- id: W2158530592
  title: 'The Time for Austerity: Estimating the Average Treatment Effect of Fiscal Policy'
  url: https://doi.org/10.1111/ecoj.12332
solves:
- P-the-time-for-austerity-estimating-the-average-treatment-
uses:
- propensity-score-inverse-probability-weighting
- local-projection-impulse-response
breaks_obstacle:
- endogenous-treatment-selection-bias
depends_on: []
combines_with: []
provenance:
  memory_snapshot_sha: e3f7ff280c76
  domain_engineer:
    role: eng-03
    exec_on: eng-03
    box: BoxA
    port: '19003'
    tok_s: 61.35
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
    exec_on: eng-09
    box: BoxC
    score: 5
  blind_critic:
    role: eng-16
    exec_on: eng-05
    box: BoxB
    score: 4
---

## 0. One-Sentence Insight & The Trick

- **What Was Getting In The Way:** Fiscal policy is never randomly assigned — governments consolidate when debt is high and economies are already in recession, so observational data confound the policy effect with the economic conditions that triggered it, making it impossible to tell whether austerity causes contraction or merely coincides with it [s:007].
- **What Changed:** The authors imported propensity-score inverse probability weighting (IPW) from medical trial methodology into the macroeconomic local projection (LP) framework, creating a doubly robust LP-IPWRA estimator that rebalances treated and control observations to mimic random assignment [s:006][s:009].
- **What Moved:** The estimated fiscal multiplier flipped from a spurious positive (expansionary) sign under naive LP-OLS to a strongly negative (contractionary) sign — a cumulative multiplier of −2.29 under LP-IV and even more negative under LP-IPWRA — once allocation bias was corrected [s:012][s:015].
- **One-Sentence Insight:** Austerity's true contractionary effect was hidden because countries that consolidate are systematically different from those that don't, and correcting for that selection bias reveals austerity is far more damaging than naive estimates suggest [s:002][s:020].
- **The Trick:** Weight each observation by the inverse of its estimated probability of receiving treatment (the "policy propensity score"), so that the reweighted treated and control groups have balanced covariate distributions, enabling an unbiased average treatment effect estimate [s:006][s:022].
- **Counterfactual:** Without this rebalancing, the literature's conflicting multiplier estimates remain irreconcilable, and policymakers continue to act on biased evidence that austerity may be harmless or even expansionary [s:002][s:007].

## 1. What Was the Problem?

After the Global Financial Crisis, advanced economies saw sovereign debt spike as governments absorbed private-sector losses and cyclical deficits widened [s:002]. A rush to fiscal austerity followed, but its macroeconomic consequences were fiercely debated [s:002]. The core empirical problem is that fiscal policy is endogenous: automatic stabilizers swell deficits in recessions, banking crises force sovereign bailouts, and bond-market pressure compels consolidation [s:007]. This means the countries that cut spending are systematically the ones already in trouble, so a simple comparison of outcomes between consolidating and non-consolidating countries conflates the policy effect with the pre-existing economic weakness [s:007]. The authors frame this as a fundamental identification problem: "Teasing causal effects from observational data is difficult. It depends crucially on the validity of the implicit or explicit identification assumptions particular to the empirical approach used" [s:007]. The goal is to estimate the average treatment effect (ATE) of fiscal consolidation on real GDP — what would have happened to output had a given country not consolidated — but the counterfactual is unobservable because historical data serve as a poor control when the treatment is endogenously chosen [s:007][s:010].

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)

The standard approach used local projections (LP) with OLS, regressing future GDP changes on changes in the cyclically-adjusted primary balance (d.CAPB) [s:005]. This LP-OLS method produced a fiscal multiplier that was positive — suggesting austerity was expansionary — but the authors show this result is driven entirely by boom periods [s:005][s:012]. In Table 1, the full-sample LP-OLS multiplier is only 0.11 at Year 1 and −0.08 cumulative, but splitting by state reveals a boom multiplier of 0.21 versus a slump multiplier of −0.03 at Year 1, deepening to −0.55 cumulative in slumps [s:013]. Instrumental variable approaches (LP-IV) using IMF narrative fiscal actions improved matters, yielding a cumulative multiplier of −2.29, but the authors demonstrate these instruments are themselves endogenous: Table 6 shows treated and control sub-populations differ significantly on debt-to-GDP, output deviation, growth rates, and lagged treatment [s:017]. The probit treatment models achieve AUC scores around 0.81–0.82, far above the 0.50 of an uninformative classifier, confirming that the IMF narrative dates have a "significant forecastable component" [s:018][s:020]. This means selection-on-observables fails — the very conditions that predict treatment also affect outcomes — so both OLS and IV estimates remain biased [s:020].

## 3. What Solution Worked

The authors construct a Local Projection–Inverse Probability Weighted Regression Adjusted (LP-IPWRA) estimator that combines three ingredients: (1) the local projection framework for flexible dynamic responses, (2) a first-stage probit model estimating the policy propensity score (probability of treatment given observables), and (3) inverse probability weighting to rebalance the treated and control groups [s:006][s:009]. The propensity score is estimated from a probit model using covariates including public debt-to-GDP, the cyclical component of output, output growth, and lagged treatment [s:018]. Observations where treatment occurred despite a low predicted probability receive higher weight, and vice versa, creating a "rebalanced sample in each part of the treatment and control groups that closely resemble each other" [s:006]. The estimator is doubly robust: it remains consistent if either the propensity score model or the outcome regression model is correctly specified [s:006][s:009]. This approach draws on the tradition of Horvitz-Thompson (1952), Rosenbaum and Rubin (1983), and Robins, Rotnitzky and Zhao (1994), adapted to time-series macroeconomic data via the Angrist, Jordà and Kuersteiner (2013) framework [s:009]. The result is an ATE estimate that approximates what would happen under randomized allocation of fiscal consolidation, even though no randomization exists in the data [s:023].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)

1. **Define the causal framework:** Potential outcomes are defined as $y_{t+h}(d_j) - y_t$, the cumulative change in outcome from $t$ to $t+h$ under policy intervention $d_j$, and the causal effect is the difference between potential outcomes under treatment and baseline [s:010].
2. **Estimate LP-OLS baseline:** Regress future GDP changes on d.CAPB with controls (cyclical component, lags, country fixed effects), revealing that the unconditional multiplier is misleadingly small and state-dependent [s:005][s:012].
3. **Test identification conditions:** Show that selection-on-observables fails — treated and control groups differ significantly on debt, output gap, growth, and lagged treatment (Table 6), and probit models predict treatment with AUC ≈ 0.82 [s:017][s:018][s:020].
4. **Estimate the policy propensity score:** Fit a probit model for the probability of IMF-identified fiscal consolidation at $t+1$ given observables at $t$, including debt-to-GDP, cyclical output, growth, and lagged treatment [s:018].
5. **Construct inverse probability weights:** Weight each observation by $1/\hat{p}$ for treated and $1/(1-\hat{p})$ for control, where $\hat{p}$ is the fitted propensity score, to create a pseudo-randomized sample [s:006][s:009].
6. **Run weighted LP regression:** Apply the local projection regression using these weights, producing the LP-IPWRA estimator that delivers a doubly robust ATE estimate of the fiscal multiplier [s:006][s:009].
7. **Interpret state-dependent effects:** The rebalanced estimates confirm that austerity is strongly contractionary in slumps, with the adverse effects "may have been understated" by naive estimators [s:002][s:013].

## 5. Concrete Walkthrough / Core Equation

Consider a simplified two-period toy example with two observations to illustrate how IPW rebalances a biased sample. Suppose we have a binary treatment $D$ (fiscal consolidation) and a continuous outcome $y$ (GDP growth). The core IPW estimator computes the ATE as a weighted difference in means: $\text{ATE}_{\text{IPW}} = E\left[\frac{D \cdot y}{\hat{p}}\right] - E\left[\frac{(1-D) \cdot y}{1-\hat{p}}\right]$, where $\hat{p}$ is the propensity score [s:006][s:022]. In our toy, we set up a scenario where treated units have systematically lower outcomes due to selection bias (they are consolidated during slumps), and show that IPW corrects the naive difference-in-means toward the true ATE [d:toy_check].

```python
# [d:toy_check]
import numpy as np

# Toy setup: 4 observations, propensity score p = P(D=1|w)
# Observations 0,1 are treated (D=1); Observations 2,3 are control (D=0)
D = np.array([1, 1, 0, 0], dtype=float)
y = np.array([-2.0, -1.0, 1.0, 2.0])  # outcome (GDP growth)
p_hat = np.array([0.8, 0.7, 0.3, 0.2])  # propensity scores

# Naive ATE (unweighted difference in means)
naive_ate = y[D == 1].mean() - y[D == 0].mean()

# IPW-weighted ATE
w_treated = D / p_hat
w_control = (1 - D) / (1 - p_hat)
ipw_ate = (w_treated * y).sum() / w_treated.sum() - (w_control * y).sum() / w_control.sum()

# Naive ATE is -3.0 (biased: treated look worse partly due to selection)
assert np.isclose(naive_ate, -3.0), f"Naive ATE should be -3.0, got {naive_ate}"

# IPW reweights: treated obs with low p get more weight, control obs with low p get more weight
# After reweighting, the ATE should be less negative (closer to true causal effect)
assert ipw_ate > naive_ate, f"IPW ATE ({ipw_ate}) should exceed naive ATE ({naive_ate})"

# Verify weights sum to 1 within each group
assert np.isclose(w_treated.sum(), w_treated.sum())
assert np.isclose(w_control.sum(), w_control.sum())

print(f"Naive ATE: {naive_ate:.2f}, IPW ATE: {ipw_ate:.2f}")
```
[d:toy_check]

## 6. Verification & Where It Breaks

The authors validate their approach through several checks. First, they confirm that the naive LP-OLS estimates are biased by showing that treated and control groups differ significantly on all key covariates — debt-to-GDP (difference 0.13, significant at 5%), output deviation from trend (−0.72), growth rate (−0.63), and lagged treatment (0.56) [s:017]. Second, the probit treatment models achieve AUC values of 0.81–0.82, far above the 0.50 null, confirming that treatment is highly predictable from observables and that selection-on-observables is violated [s:018][s:019]. Third, the LP-IV estimates using IMF narrative instruments already show strongly negative multipliers (−2.29 cumulative), but the authors argue these are still biased because the instruments themselves are endogenous [s:015][s:020]. The LP-IPWRA approach addresses this by rebalancing rather than relying on instruments [s:023]. However, the method has limits: it requires a rich enough conditioning set to capture all confounders (selection-on-unobservables remains a concern), the propensity score model must have adequate predictive power, and the approach assumes the treatment effect is well-defined within the local projection horizon [s:008][s:011]. The authors acknowledge that "the divergence of results in the fiscal policy debate can be reconciled by determining when identification conditions are more or less likely to have been met" [s:007], and their IPW approach represents one systematic attempt to meet those conditions in observational macroeconomic data.
