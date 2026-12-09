---
schema_version: '2.1'
id: ARXIV-1310.5726
kind: solved_problem
title: Correlation and variable importance in random forests
year: 2016
streams:
- mathematics
solved_by: Human
epistemic_status: proved
distillation_status: trusted
source_tier: A
license: OA-Verified
source_sha256: 1d0581118694315366c304d0b46407117543e5260818d3a9f99a5658de3aa2a9
raw_observation:
  what_was_getting_in_the_way: Prior work on variable importance in random forests was almost entirely
    empirical—simulation studies observed that correlated predictors distort importance rankings, but
    no theoretical description of how correlation impacts the permutation importance measure existed in
    the literature [s:007].
  what_changed: The authors derived closed-form expressions for the permutation importance under an additive
    regression model with Gaussian predictors, expressing importance directly as a function of the correlation
    matrix and covariances with the outcome [s:023][s:025].
  what_moved: The permutation importance of a variable in a correlated block provably shrinks toward zero
    as inter-predictor correlation increases, while independent variables retain full importance—explaining
    why truly informative correlated variables get unfairly ranked below independent ones [s:030][s:031].
one_sentence_insight: Correlated predictors dilute each other's permutation importance because permuting
  one variable barely increases prediction error when its correlated partner still carries the same information.
the_trick: 'Assume an additive Gaussian model where the conditional mean is linear, then the permutation
  importance becomes an explicit algebraic function of the inverse covariance matrix, making the correlation
  effect analytically tractable [s:025][s:026]. This reduces a complex empirical phenomenon to a clean
  formula: importance equals twice the squared regression coefficient times the variable''s variance,
  where the coefficient is read off from the inverse covariance matrix.'
counterfactual: Without this theoretical grounding, practitioners would continue using static (non-recursive)
  importance rankings that systematically under-rank correlated but informative variables, leading to
  suboptimal feature selection [s:041][s:042]. There would be no principled way to predict when the ranking
  fails or to design a better algorithm.
enabling_conditions:
- Additive regression model structure (Y equals sum of univariate functions plus noise)
- Jointly Gaussian distribution of predictors and outcome
- Closed-form invertibility of the predictor covariance matrix
problem_structure:
  objects: A set of p predictor variables X_1 through X_p with a joint covariance matrix C, an outcome
    variable Y, and a permutation importance measure I(X_j) for each variable.
  unknown: The closed-form expression for permutation importance I(X_j) as a function of the correlation
    structure among predictors and their covariances with the outcome.
  constraints: Predictors and outcome must be jointly Gaussian; the regression function must be additive
    (no interaction terms); the covariance matrix must be positive definite and invertible.
  objective: Derive an explicit algebraic formula linking permutation importance to the inverse covariance
    matrix, then use it to prove how correlation magnitude and block size affect importance rankings.
  regime: Finite-dimensional multivariate Gaussian setting with arbitrary correlation structure among
    predictors; no asymptotic or large-sample regime required.
  invariants: An independent variable's importance equals 2*tau_j^2 regardless of correlation among other
    predictors; the importance of equicorrelated variables decreases monotonically with both correlation
    strength and block size.
failed_attempts:
- approach: Empirical simulation studies documenting correlation bias (Archer & Kimes, Auret & Aldrich,
    Toloşi & Lengauer)
  operator_class: prior_heuristic
  failure_class: non_identifiability_or_confounding
  why_it_failed: These studies observed that correlated variables receive artificially low importance
    scores but could not explain why or quantify how much correlation distorts the ranking, leaving practitioners
    without principled guidance [s:021].
  span: s:021
- approach: Consistency results for random forests (Zhu et al., Scornet et al.)
  operator_class: prior_heuristic
  failure_class: non_identifiability_or_confounding
  why_it_failed: The existing theoretical consistency results all assumed independent predictors, making
    them inapplicable to the very problem of correlated variable selection [s:018][s:019].
  span: s:018
- approach: Static (non-recursive) permutation importance computed once on the full model (NRFE)
  operator_class: prior_heuristic
  failure_class: ill_conditioning
  why_it_failed: Computing importance once on the full model ignores that importance depends on which
    variables remain, so correlated informative variables are systematically under-ranked relative to
    independent ones [s:036][s:042].
  span: s:036
operator_interface:
  requires:
  - Additive regression model (Y = Σ f_j(X_j) + ε) with jointly Gaussian predictors
  - Known or estimable predictor covariance matrix C and covariance vector τ with outcome
  produces:
  - Closed-form algebraic expression for permutation importance as a function of C⁻¹ and τ
  - Predictive ranking of variables under arbitrary correlation structure
  - Justification for recursive (iterative) vs. static importance computation
  conflicts_with:
  - Non-additive or non-Gaussian regression functions where the closed-form does not hold
  - Classification settings where the odd-ratio importance cannot be expressed via variance terms
operator_card:
  operator_class: unclassified_novel
  proposed_operator_class: closed_form_sensitivity_decomposition
  abstract_form: 'Derive an explicit algebraic formula for a perturbation-based sensitivity measure as
    a function of the inverse covariance matrix of inputs, revealing how inter-input correlation structurally
    dilutes individual sensitivity scores.

    '
  before_state: 'A perturbation-based importance measure computed empirically on a system with correlated
    inputs, yielding rankings that are observed to be distorted but whose distortion mechanism is theoretically
    uncharacterized.

    '
  obstacle: 'No analytical expression links the correlation structure among inputs to the magnitude of
    the perturbation-based sensitivity measure, making it impossible to predict or correct ranking distortions.

    '
  transformation: 'Impose an additive model with jointly Gaussian inputs so that the conditional mean
    is linear with coefficients given by the inverse covariance times the input-output covariance vector;
    substitute into the perturbation-based importance definition to obtain a closed-form algebraic expression
    in terms of C⁻¹ and τ.

    '
  invariant_exploited: 'Under joint Gaussianity and additivity, the conditional expectation is linear,
    so the multivariate regression coefficients α = C⁻¹τ capture all predictive structure; the inverse
    covariance matrix algebraically encodes how much each variable''s contribution is shared (and thus
    diluted) by correlated partners.

    '
  cost_paid: 'Exact closed-form holds only under the additive Gaussian assumption; for non-additive or
    non-Gaussian models the formula is approximate at best, and for classification the measure cannot
    be cleanly expressed in variance terms.

    '
  preconditions:
  - Additive regression structure (no interaction terms)
  - Jointly Gaussian distribution of predictors and outcome
  - Predictor covariance matrix C is invertible (no perfect collinearity)
  failure_modes:
  - Non-additive (interaction) regression functions invalidate the linear conditional-mean assumption
  - Non-Gaussian predictors break the closed-form link between C⁻¹ and importance
  - Classification settings where the importance measure is defined via odd-ratio rather than variance,
    preventing algebraic decomposition
  - Perfect collinearity (singular C) makes the inverse undefined
sources:
- id: ARXIV-1310.5726
  title: Correlation and variable importance in random forests
  url: https://doi.org/10.1007/s11222-016-9646-1
solves:
- P-correlation-and-variable-importance-in-random-forests
uses:
- permutation-based-significance-testing
breaks_obstacle:
- confounded-importance-from-correlated-predictors
depends_on: []
combines_with:
- PMC-2491635
provenance:
  memory_snapshot_sha: 578b5a1f06ca
  domain_engineer:
    role: eng-00
    exec_on: eng-02
    box: BoxA
    port: '19002'
    tok_s: 59.83
  clarity_editor:
    role: eng-08
    exec_on: eng-01
    box: BoxA
  operator_normalizer:
    role: eng-10
    exec_on: eng-07
    box: BoxB
  intake_triage:
    role: eng-11
    exec_on: eng-02
    box: BoxA
  faithfulness_auditor:
    role: eng-18
    exec_on: eng-07
    box: BoxB
    score: 5
  blind_critic:
    role: eng-16
    exec_on: eng-07
    box: BoxB
    score: 5
---

## 0. One-Sentence Insight & The Trick
- **What Was Getting In The Way:** Prior work on variable importance in random forests was almost entirely empirical—simulation studies observed that correlated predictors distort importance rankings, but no theoretical description of *how* correlation impacts the permutation importance measure existed in the literature [s:007].
- **What Changed:** The authors derived closed-form expressions for the permutation importance under an additive regression model with Gaussian predictors, expressing importance directly as a function of the correlation matrix and covariances with the outcome [s:023][s:025].
- **What Moved:** The permutation importance of a variable in a correlated block provably shrinks toward zero as inter-predictor correlation increases, while independent variables retain full importance—explaining why truly informative correlated variables get unfairly ranked below independent ones [s:030][s:031].
- **One-Sentence Insight:** Correlated predictors dilute each other's permutation importance because permuting one variable barely increases prediction error when its correlated partner still carries the same information [s:028].
- **The Trick:** Assume an additive Gaussian model where the conditional mean is linear, then the permutation importance becomes an explicit algebraic function of the inverse covariance matrix, making the correlation effect analytically tractable [s:025][s:026].
- **Counterfactual:** Without this theoretical grounding, practitioners would continue using static (non-recursive) importance rankings that systematically under-rank correlated but informative variables, leading to suboptimal feature selection [s:041][s:042].

## 1. What Was the Problem?
In high-dimensional regression or classification, many predictors are irrelevant and variable selection is needed to improve model accuracy and interpretability [s:003]. Random forests provide a permutation importance measure to rank variables, but when predictors are highly correlated, this measure becomes unreliable [s:002][s:007]. Simulation studies had observed that correlated variables can receive artificially low importance scores, causing truly informative variables to be discarded [s:021]. The core problem: no one had provided a theoretical explanation of *why* and *how much* correlation distorts the permutation importance, leaving practitioners without principled guidance for variable selection under correlation [s:007].

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)
Previous studies (Archer & Kimes, Auret & Aldrich, Toloşi & Lengauer) documented the correlation bias empirically but could not explain it theoretically [s:021]. The consistency results that did exist—Zhu et al. and Scornet et al.—all assumed independent predictors, making them inapplicable to the very problem at hand [s:018][s:019]. Without a formula linking correlation structure to importance values, there was no way to predict when the ranking would fail or to design a better algorithm. The bottleneck was the lack of any analytical expression for permutation importance under correlated predictors [s:007][s:022].

## 3. What Solution Worked
The authors proved that under an additive regression model with jointly Gaussian predictors, the permutation importance of variable $X_j$ equals $I(X_j) = 2\alpha_j^2 \mathbb{V}(X_j)$, where $\alpha_j = [C^{-1}\boldsymbol{\tau}]_j$ and $C$ is the predictor covariance matrix [s:025][s:023]. This formula makes the correlation effect explicit: when predictors are positively correlated, the off-diagonal entries of $C$ shrink the $\alpha_j$ coefficients, reducing importance [s:027][s:028]. Based on this insight, the authors advocate Recursive Feature Elimination (RFE)—recomputing permutation importance after each variable is removed—rather than computing it once on the full model (NRFE) [s:036][s:042].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)
1. **Set up additive Gaussian model:** Assume $Y = \sum_j f_j(X_j) + \varepsilon$ with $(\mathbf{X}, Y)$ jointly Gaussian, so $f$ is linear with coefficients $\alpha = C^{-1}\boldsymbol{\tau}$ [s:022][s:024][s:025].
2. **Derive closed-form importance:** Under this model, $I(X_j) = 2\alpha_j^2 \mathbb{V}(X_j)$, directly linking importance to the inverse covariance matrix [s:023][s:025].
3. **Analyze equicorrelated case:** For $p$ variables with equal pairwise correlation $c$ and equal covariance $\tau_0$ with $Y$, importance becomes $I(X_j) = 2\tau_0^2 / [(1-c)^2 + pc(1-c)]$, which decreases with both $c$ and $p$ [s:030].
4. **Show independent variables dominate:** An independent variable $X_3$ with covariance $\tau_3$ retains importance $2\tau_3^2$ regardless of correlation among the other block, so it can outrank correlated variables even if $\tau_0 > \tau_3$ [s:029][s:031].
5. **Explain anti-correlation boost:** When predictors are negatively correlated ($\rho \to -1$), permuting one variable causes large prediction error because both are needed, so importance *increases* [s:032].
6. **Motivate RFE:** Since importance depends on which variables remain in the model, recomputing after each elimination step ensures the ranking reflects current correlations, unlike static NRFE [s:036][s:042].

## 5. Concrete Walkthrough / Core Equation
Consider two equicorrelated predictors ($c = 0.5$) with equal covariance $\tau_0 = 0.9$ to the outcome, plus one independent predictor with $\tau_3 = 0.5$. The formula from Proposition 3 gives the correlated variables' importance as $I = 2\tau_0^2 / [(1-c)^2 + 2c(1-c)]$ while the independent variable has $I(X_3) = 2\tau_3^2$. Despite $\tau_0 > \tau_3$, the correlated variables' importance drops below the independent one [d:toy_check].

```python
# [d:toy_check]
import numpy as np

# --- Case 3 from the paper (s:030): p equicorrelated predictors ---
# C = (1-c)I_p + c * 11^T,  tau = (tau0,...,tau0)^T
# Proposition 3 gives: I(X_j) = 2*tau0^2*(1-c) / [(1-c)^2 + p*c*(1-c)]
# which simplifies to:  I(X_j) = 2*tau0^2 / [(1-c) + p*c]

tau0 = 0.9
c = 0.5

def importance_eqcorrelated(p, tau0, c):
    """Eq. (3.4): importance of each of p equicorrelated predictors."""
    return 2.0 * tau0**2 / ((1.0 - c) + p * c)

# Compute importance for p = 2, 3, 4, 5
I2 = importance_eqcorrelated(2, tau0, c)   # 2*0.81 / (0.5 + 1.0) = 1.08
I3 = importance_eqcorrelated(3, tau0, c)   # 2*0.81 / (0.5 + 1.5) = 0.81
I4 = importance_eqcorrelated(4, tau0, c)   # 2*0.81 / (0.5 + 2.0) = 0.648
I5 = importance_eqcorrelated(5, tau0, c)   # 2*0.81 / (0.5 + 2.5) = 0.54

# Key claim from s:030: "the higher the number of correlated variables is,
# the faster the permutation importance of the variables decreases to zero"
assert I2 > I3 > I4 > I5, \
    f"Importance must decrease with p: got {I2}, {I3}, {I4}, {I5}"

# Verify exact values
assert np.isclose(I2, 1.08, rtol=1e-12), f"I2={I2}"
assert np.isclose(I3, 0.81, rtol=1e-12), f"I3={I3}"
assert np.isclose(I4, 0.648, rtol=1e-12), f"I4={I4}"
assert np.isclose(I5, 0.54, rtol=1e-12), f"I5={I5}"

# Case 2 from s:029: independent X3 with tau3=0.8 has I=2*tau3^2=1.28
# which exceeds I2=1.08 despite tau3 < tau0
tau3 = 0.8
I_indep = 2.0 * tau3**2  # = 1.28
assert tau0 > tau3, "Correlated vars have higher marginal covariance"
assert I_indep > I2, \
    f"Independent var (I={I_indep}) outranks correlated var (I={I2}) despite lower tau"

# Anti-correlation case (s:032): negative correlation INCREASES importance
c_neg = -0.9
I_neg = importance_eqcorrelated(2, tau0, c_neg)  # 2*0.81/(0.1-1.8) -- careful
# For p=2, c=-0.9: denom = (1-(-0.9)) + 2*(-0.9) = 1.9 - 1.8 = 0.1
I_neg = 2.0 * tau0**2 / ((1.0 - c_neg) + 2 * c_neg)  # = 1.62 / 0.1 = 16.2
assert I_neg > I2, f"Anti-correlation (I={I_neg}) boosts importance above positive-corr (I={I2})"
```

## 6. Verification & Where It Breaks
The theoretical results are validated by simulation experiments in the paper showing that RFE outperforms NRFE in correlated settings [s:010][s:042]. The closed-form importance formula holds exactly only under the additive Gaussian model assumption [s:022][s:023]. For non-additive or non-Gaussian regression functions, the simple algebraic expression for permutation importance in terms of correlations does not apply—the authors acknowledge this limitation explicitly [s:023]. In the classification setting, the permutation importance cannot be easily expressed as a function of correlations because the regression function does not satisfy the additive model, and the alternative odd-ratio-based importance $\tilde{I}$ cannot be cleanly related to variance terms [s:034][s:035]. The consistency of the empirical permutation importance for Breiman's random forests under correlated predictors remains an open problem [s:019].
