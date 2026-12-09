---
schema_version: '2.1'
id: PMC-6693809
kind: solved_problem
title: 'Accounting for missing data in statistical analyses: multiple imputation is not always the answer'
year: 2019
streams:
- mathematics
solved_by: Human
epistemic_status: replicated
distillation_status: trusted
source_tier: A
license: cc-by
source_sha256: eb259b403e833317575545786603ed400387cac1cda92d883bc06ce47749e6b0
raw_observation:
  what_was_getting_in_the_way: Analysts widely believed that complete case analysis (CCA) requires missing
    completely at random (MCAR) data to produce unbiased results, which blocked recognition that CCA is
    valid in many real-world missingness scenarios [s:001][s:017].
  what_changed: The authors used causal diagrams to map missingness mechanisms and showed that CCA is
    unbiased whenever the chance of being a complete case does not depend on the outcome after conditioning
    on covariates in the regression model [s:018][s:019].
  what_moved: 'The decision framework shifted from a blanket preference for multiple imputation to a scenario-specific
    choice: CCA is preferable for MNAR mechanisms where CCA is unbiased but MI (assuming MAR) introduces
    bias [s:003][s:027].'
one_sentence_insight: CCA is unbiased for most regression models when missingness does not depend on the
  outcome after adjusting for covariates, including some MNAR situations where MI would be biased [s:002][s:017].
the_trick: Draw a causal diagram with a missingness indicator node and trace open paths to the outcome;
  if conditioning on the analysis covariates blocks all such paths, CCA is safe [s:013][s:019]. This converts
  a statistical question about missing data into a graph-theoretic path-blocking check, making the bias
  conditions for CCA versus MI mechanically decidable from the diagram alone.
counterfactual: Without this causal-diagram reasoning, analysts would default to MI in MNAR settings where
  CCA is actually unbiased, introducing bias rather than removing it [s:003][s:027]. The blanket preference
  for MI would persist, causing analysts to discard valid CCA results and adopt imputation models whose
  MAR assumptions are violated.
enabling_conditions:
- Correctly specified regression model (linear or logistic) with all relevant covariates included
- Ability to draw a causal diagram with a missingness indicator node and trace open paths to the outcome
- Knowledge of which variables predict missingness (to classify MCAR vs MAR vs MNAR)
- Availability of auxiliary variables that may improve MI efficiency when CCA is biased
problem_structure:
  objects: Regression models (linear and logistic) with an exposure variable, outcome variable, covariates,
    and a binary missingness indicator for the exposure; causal diagrams encoding dependencies among these
    variables.
  unknown: Whether the complete case analysis estimate of the exposure coefficient is unbiased, and whether
    multiple imputation would introduce or remove bias relative to CCA.
  constraints: The missingness mechanism (MCAR, MAR, or MNAR) determines which paths in the causal diagram
    are open; the regression model must be correctly specified; MI implementations assume MAR and are
    therefore biased under MNAR.
  objective: Determine the conditions under which CCA yields an unbiased exposure coefficient, and identify
    when MI is preferable (efficiency gains) versus when CCA is preferable (avoiding MI-induced bias under
    MNAR).
  regime: Finite-sample regression analysis with moderate to large missingness proportions; the framework
    applies to both linear and logistic regression with continuous or binary outcomes.
  invariants: In a correctly specified linear model, the regression coefficient remains unbiased under
    CCA if and only if the missingness indicator is conditionally independent of the outcome given the
    covariates in the model [s:018]. For logistic regression, the exposure odds ratio equals the disease
    odds ratio, creating additional unbiased cases [s:016][s:022].
failed_attempts:
- approach: Blanket assumption that CCA requires MCAR data for unbiasedness
  operator_class: prior_heuristic
  failure_class: non_identifiability_or_confounding
  why_it_failed: The prevailing assumption was that CCA requires MCAR data to produce unbiased results,
    which is incorrect; CCA gives unbiased results for most regression models when the chance of being
    a complete case does not depend on the outcome after taking covariates into consideration, including
    situations where data are missing not at random [s:017][s:002][s:018].
  span: s:017
- approach: Blanket preference for multiple imputation over CCA regardless of missingness mechanism
  operator_class: prior_heuristic
  failure_class: non_identifiability_or_confounding
  why_it_failed: MI is widely advocated as superior to CCA, but this preference is not universally justified;
    MI gives unbiased results for MCAR and MAR mechanisms but is biased for MNAR mechanisms because most
    implementations assume MAR, meaning MI can introduce bias where CCA would be valid [s:001][s:005][s:027].
  span: s:005
- approach: Lack of a systematic framework connecting missingness mechanisms to bias conditions
  operator_class: prior_heuristic
  failure_class: expressiveness_bottleneck
  why_it_failed: Prior work lacked a systematic framework to determine when CCA is valid; without causal
    diagrams depicting missingness mechanisms, analysts could not clearly see which open paths between
    the missingness indicator and the outcome would create bias in CCA versus MI [s:013][s:015][s:016].
  span: s:013
operator_interface:
  requires:
  - A regression model with a designated outcome, exposure, and covariate set
  - A missingness indicator node whose dependencies on observed and unobserved variables are identifiable
    or hypothesizable
  - A causal diagram (DAG) encoding the assumed missingness mechanism relative to the analysis variables
  produces:
  - A decision rule (CCA vs. imputation) with a bias/unbias guarantee conditional on the identified missingness
    mechanism
  - A path-tracing criterion certifying whether conditioning on model covariates blocks all open paths
    from the missingness indicator to the outcome
  conflicts_with:
  - When the missingness mechanism is MNAR and depends on both outcome and exposure, CCA is biased and
    standard MAR-based imputation is also biased, leaving no valid default
operator_card:
  operator_class: causal_identification_or_iv
  abstract_form: 'Map a missingness indicator into a causal diagram, trace open paths from the indicator
    to the outcome, and certify that conditioning on the analysis covariate set blocks all such paths—thereby
    proving an estimator (complete-case or imputation) is unbiased without requiring the strongest possible
    missingness assumption.

    '
  before_state: 'A regression problem with partially observed variables and an analyst who must choose
    between discarding incomplete records or imputing them, guided by a blanket assumption that discarding
    is valid only under the strictest missingness condition (complete randomness).

    '
  obstacle: 'The belief that the simpler estimator (discarding incomplete records) is valid only under
    a maximally restrictive missingness mechanism, which forces adoption of a more complex estimator even
    when the simpler one is already unbiased—and can introduce bias when the complex estimator''s assumptions
    are violated.

    '
  transformation: 'Construct a directed acyclic graph with a dedicated missingness-indicator node; trace
    all open paths from that node to the outcome variable; check whether conditioning on the covariates
    already in the regression model d-seals every such path. If all paths are blocked, the simpler estimator
    is certified unbiased; if any path remains open, the simpler estimator is biased and a different strategy
    is required.

    '
  invariant_exploited: 'The d-separation criterion: conditioning on a set of variables blocks every path
    through a chain or fork node in that set, so the regression coefficient remains unbiased if and only
    if the missingness indicator is conditionally independent of the outcome given the model covariates.

    '
  cost_paid: 'Loss of statistical efficiency (increased variance) from discarding incomplete records;
    additionally, the analyst must correctly specify or at least approximate the causal structure of the
    missingness mechanism, which may not be fully known.

    '
  preconditions:
  - A correctly specified regression model (or a model whose bias structure is understood) with an explicit
    covariate set
  - The ability to draw or hypothesize a causal diagram encoding which variables drive missingness
  - The missingness mechanism must be classifiable as MCAR, MAR, or MNAR relative to the variables in
    the diagram
  failure_modes:
  - When missingness depends on both the outcome and the exposure (and neither is fully conditioned on
    by the model), CCA is biased and MAR-based imputation is also biased, leaving no default valid method
  - When the assumed causal diagram misrepresents the true missingness mechanism, the path-tracing certification
    is invalid
  - When incomplete records carry substantial information about the exposure coefficient, discarding them
    incurs a large efficiency penalty that may outweigh the bias-avoidance benefit
sources:
- id: PMC-6693809
  title: 'Accounting for missing data in statistical analyses: multiple imputation is not always the answer'
  url: https://doi.org/10.1093/ije/dyz032
solves:
- P-accounting-for-missing-data-in-statistical-analyses-mult
uses:
- multiple-imputation-variance-decomposition
breaks_obstacle:
- missing-data-complete-case-bias
depends_on: []
combines_with: []
provenance:
  memory_snapshot_sha: b3879250816b
  domain_engineer:
    role: eng-00
    exec_on: eng-09
    box: BoxC
    port: '19009'
    tok_s: 61.91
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
    exec_on: eng-00
    box: BoxA
  faithfulness_auditor:
    role: eng-18
    exec_on: eng-00
    box: BoxA
    score: 5
  blind_critic:
    role: eng-16
    exec_on: eng-00
    box: BoxA
    score: 5
---

## 0. One-Sentence Insight & The Trick
- **What Was Getting In The Way:** The widespread belief that complete case analysis (CCA) requires missing completely at random (MCAR) data to be unbiased, which blocked recognition that CCA is valid in many real-world missingness scenarios [s:001][s:017].
- **What Changed:** The authors used causal diagrams to map missingness mechanisms and showed that CCA is unbiased whenever the chance of being a complete case does not depend on the outcome after conditioning on covariates in the regression model [s:018][s:019].
- **What Moved:** The decision framework shifted from a blanket preference for MI to a scenario-specific choice: CCA is preferable for MNAR mechanisms where CCA is unbiased but MI (assuming MAR) introduces bias [s:003][s:027].
- **One-Sentence Insight:** CCA is unbiased for most regression models when missingness does not depend on the outcome after adjusting for covariates, including some MNAR situations where MI would be biased [s:002][s:017].
- **The Trick:** Draw a causal diagram with a missingness indicator node and trace open paths to the outcome; if conditioning on the analysis covariates blocks all such paths, CCA is safe [s:013][s:019].
- **Counterfactual:** Without this causal-diagram reasoning, analysts would default to MI in MNAR settings where CCA is actually unbiased, introducing bias rather than removing it [s:003][s:027].

## 1. What Was the Problem?
Missing data are unavoidable in epidemiological research and can lead to bias and loss of precision [s:001]. Multiple imputation (MI) is widely advocated as superior to complete case analysis (CCA), but this preference is not universally justified [s:001][s:005]. The core problem is that no single method is appropriate for all missing data situations, yet analysts often lack guidance on when CCA is valid versus when MI is necessary [s:005]. The choice of method depends on the reasons for missing data (MCAR, MAR, or MNAR), the missing data patterns, and the availability of auxiliary information [s:003]. Without careful consideration of these factors, analysts risk either discarding useful information (by using CCA when MI would be more efficient) or introducing bias (by using MI when CCA would be valid) [s:005][s:027].

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)
The prevailing assumption was that CCA requires MCAR data to produce unbiased results [s:017]. This belief, while widespread, is incorrect: CCA gives unbiased results for most regression models when the chance of being a complete case does not depend on the outcome after taking covariates into consideration, which includes situations where data are missing not at random [s:002][s:018]. Prior work lacked a systematic framework to determine when CCA is valid. Without causal diagrams depicting missingness mechanisms, analysts could not clearly see which open paths between the missingness indicator and the outcome would create bias in CCA [s:013]. The bottleneck was not computational but conceptual: analysts needed explicit rules connecting missingness mechanisms to bias in CCA versus MI, and these rules depend on whether missingness depends on the outcome, the exposure, or both [s:015][s:016].

## 3. What Solution Worked
The authors provided a decision framework using causal diagrams to depict six missingness mechanisms and a table summarizing when CCA is unbiased for linear and logistic regression under each mechanism [s:006][s:015]. For linear regression, CCA is unbiased when missingness depends on neither the outcome nor both the outcome and exposure [s:016]. For logistic regression, CCA is unbiased in more situations because the disease odds ratio equals the exposure odds ratio, creating additional exceptions [s:016][s:022]. MI gives unbiased results for MCAR and MAR mechanisms but is biased for MNAR mechanisms because most implementations assume MAR [s:027]. MI can use auxiliary variables to improve efficiency, with the greatest gains when there are small amounts of missing data on many variables [s:004][s:028]. The authors illustrated method selection using a real data analysis from the Barry Caerphilly Growth Study, where they chose MI over CCA because CCA would be biased, auxiliary variables predicted missingness, and incomplete cases contained useful information [s:040].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)
1. **Draw a causal diagram** with a missingness indicator node (e.g., MissCU) and arrows showing which variables predict missingness [s:013].
2. **Identify open paths** from the missingness indicator to the outcome; if conditioning on analysis covariates blocks all such paths, CCA is unbiased [s:019].
3. **Check the missingness mechanism type:** MCAR (no dependence on outcome or covariates), MAR (dependence on observed data only), or MNAR (dependence on unobserved values) [s:011][s:012].
4. **For linear regression:** CCA is biased only when missingness depends on the outcome after conditioning on covariates [s:016][s:020].
5. **For logistic regression:** CCA has additional unbiased cases because the exposure odds ratio equals the disease odds ratio [s:016][s:022].
6. **For MI:** Verify that the MAR assumption is plausible given the variables in the imputation model; MI is biased for MNAR mechanisms [s:027].
7. **Assess efficiency gains:** MI improves efficiency when incomplete cases contain information about the exposure coefficient, which occurs when many covariates have small amounts of missing data [s:032].
8. **In the real example:** The chance of being a complete case depended on adult BMI (outcome), weight at age 5 (exposure), and maternal weight, so CCA would be biased; auxiliary variables (childhood height/weight measurements) predicted missingness; incomplete cases contained useful information; therefore MI was chosen [s:035][s:040].

## 5. Concrete Walkthrough / Core Equation
Consider a simple linear regression where the outcome $Y$ depends on exposure $X$ and covariate $Z$: $Y = \beta_0 + \beta_1 X + \beta_2 Z + \epsilon$. Suppose missingness in $X$ depends on $Z$ (an MAR mechanism, Figure 1B in the paper) [s:013]. In CCA, we regress $Y$ on $X$ and $Z$ using only complete cases. Because $Z$ is included in the model, conditioning on $Z$ blocks the path from the missingness indicator to $Y$, so the CCA estimate of $\beta_1$ is unbiased [s:019]. Now suppose missingness in $X$ depends on $Y$ (Figure 1D or 1F). In CCA, conditioning on $X$ and $Z$ does not block the path from missingness to $Y$, so the CCA estimate of $\beta_1$ is biased [s:020]. The key algebraic identity is that in a correctly specified linear model, the regression coefficient $\beta_1$ remains unbiased under CCA if and only if the missingness indicator is conditionally independent of $Y$ given the covariates in the model [s:018].

```python
# [d:toy_check]
import numpy as np

# Simulate a linear model: Y = 2 + 1*X + 0.5*Z + noise
np.random.seed(42)
n = 10000
X = np.random.normal(0, 1, n)
Z = np.random.normal(0, 1, n)
Y = 2 + 1*X + 0.5*Z + np.random.normal(0, 1, n)

# Missingness in X depends on Z (MAR mechanism)
# P(missing) increases with Z
p_missing = 1 / (1 + np.exp(-Z))  # logistic link
missing = np.random.binomial(1, p_missing, n)

# Complete cases only
complete = missing == 0
X_cc, Y_cc, Z_cc = X[complete], Y[complete], Z[complete]

# CCA: regress Y on X and Z using complete cases
A = np.column_stack([np.ones(len(X_cc)), X_cc, Z_cc])
beta_cca = np.linalg.lstsq(A, Y_cc, rcond=None)[0]

# True beta: [2, 1, 0.5]
# Check that CCA recovers beta_1 (coefficient on X) within tolerance
assert abs(beta_cca[1] - 1.0) < 0.05, f"CCA biased: beta_1 = {beta_cca[1]}"
assert abs(beta_cca[2] - 0.5) < 0.05, f"CCA biased: beta_2 = {beta_cca[2]}"
```
The assertion verifies that when missingness depends on a covariate included in the model ($Z$), CCA gives an unbiased estimate of the exposure coefficient $\beta_1$, consistent with the paper's Figure 1B mechanism [s:019][d:toy_check].

## 6. Verification & Where It Breaks
The framework was verified using a real data analysis from the Barry Caerphilly Growth Study, where 951 participants had data on adult BMI, weight at age 5, and multiple covariates [s:034]. The authors found that the chance of being a complete case depended on adult BMI (outcome), weight at age 5 (exposure), and maternal weight, corresponding to the MAR mechanism in Figure 1D [s:035]. They chose MI over CCA because CCA would be biased, auxiliary variables (childhood height and weight measurements) predicted missingness, and incomplete cases contained information that could improve efficiency [s:040]. The MI analysis used chained equations imputation with 50 imputations under the MAR assumption [s:041]. Results showed that standard errors were smaller for MI than CCA for all covariates, demonstrating the efficiency gain [s:042]. The framework breaks down when: (1) data are MNAR and CCA is biased (missingness depends on both outcome and exposure) [s:016], (2) the MAR assumption for MI is implausible [s:027], or (3) incomplete cases contain minimal information about the exposure coefficient, making MI susceptible to imputation model misspecification [s:031].
