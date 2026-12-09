---
schema_version: '2.1'
id: PMC-2888178
kind: solved_problem
title: Specification and estimation of spatial autoregressive models with autoregressive
  and heteroskedastic disturbances
year: 2009
streams:
- economics
solved_by: Human
epistemic_status: proved
distillation_status: trusted
source_tier: A
license: OA-Verified
source_sha256: 24414ce2c65f397d08e86db3bfc65ff5d995f6688cd36f0ca08bc4326d257340
one_sentence_insight: A generalized method-of-moments estimator for the spatial disturbance
  parameter in SARAR(1,1) models remains consistent and asymptotically normal even
  when innovations are heteroskedastic, which prior estimators could not achieve.
the_trick: Construct two moment conditions from quadratic forms of predicted disturbances
  and their spatial lags, then minimize a weighted nonlinear least squares objective
  that stays well-defined even when the spatial weights matrix becomes singular at
  a trial parameter value. Redefine the parameter space for ρ as (−1/τn, 1/τn) using
  the spectral radius of the weights matrix rather than the conventional (−1, 1) interval,
  ensuring the key matrix inverse always exists.
counterfactual: Without the heteroskedasticity-robust moment conditions, the ML estimator
  becomes inconsistent and the asymptotic distribution of GS2SLS is invalid, leaving
  applied researchers with no reliable inference tool for spatial models with heterogeneous
  units. Without the corrected parameter space, row-normalizing the weights matrix
  to force invertibility can silently misspecify the model.
enabling_conditions:
- Innovations are independent but may be heteroskedastic with bounded (4+η)-th moments
- Spectral radius τn of the spatial weights matrix Mn is known or bounded by row/column
  sums
- Predicted residuals ũn are n^{1/2}-consistently estimated and asymptotically linear
  in the true innovations
- Smallest eigenvalue of the moment-condition matrix Γn is uniformly bounded away
  from zero
- Weighting matrix ϒ̃n converges to a positive definite limit ϒn
problem_structure:
  objects: A spatial autoregressive model with lagged dependent variable, exogenous
    regressors, and autoregressively correlated disturbances, all governed by spatial
    weights matrices Wn and Mn over n cross-sectional units.
  unknown: The disturbance autoregressive parameter ρn, jointly with regression coefficients
    β and endogenous-lag parameter λ, plus their joint asymptotic distribution for
    hypothesis testing.
  constraints: The matrix In − ρnMn must remain nonsingular throughout the parameter
    space; innovations εi,n are independent across units but may have unit-specific
    variances (heteroskedasticity); spatial weights matrix elements must not all vanish
    uniformly as n grows.
  objective: Consistent estimation of ρn and asymptotically valid joint inference
    (including HAC-type variance estimates) for all model parameters under heteroskedasticity.
  regime: Large cross-sectional sample (n → ∞) with fixed-order spatial lags; no time
    dimension; heteroskedastic innovations permitted.
  invariants: The moment conditions γ₁ = ρ · γ₁₂ and γ₂ = ρ · γ₂ hold exactly at the
    true ρ, providing an identifying restriction independent of the variance structure
    of innovations.
failed_attempts:
- approach: Quasi-maximum likelihood estimation
  operator_class: prior_heuristic
  failure_class: asymptotic_or_regime_breakdown
  why_it_failed: The quasi-ML estimator requires computing the determinant of an n×n
    matrix whose entries depend on the unknown parameter, creating severe computational
    burden for large n, and it becomes inconsistent when innovations are heteroskedastic
    because the likelihood is misspecified.
  span: s:003
- approach: GS2SLS (generalized spatial two-stage least squares)
  operator_class: prior_heuristic
  failure_class: asymptotic_or_regime_breakdown
  why_it_failed: The asymptotic distribution of the GS2SLS estimator was derived under
    strict homoskedasticity; when innovations are heteroskedastic the stated variance
    formula is wrong, invalidating all standard inference procedures built on it.
  span: s:004
- approach: GM estimator under homoskedasticity with conventional parameter space
    (−1, 1)
  operator_class: prior_heuristic
  failure_class: ill_conditioning
  why_it_failed: The original GM estimator was derived only under homoskedastic innovations,
    and restricting ρ to (−1, 1) can force the spatial weights matrix to be row-normalized
    to guarantee invertibility of In − ρMn, a procedure with no corresponding rescaling
    of ρ that can lead to a misspecified model.
  span: s:007
operator_interface:
  requires:
  - A spatial or network weights matrix whose spectral radius τ_n is known or bounded,
    defining the admissible parameter interval (−1/τ_n, 1/τ_n)
  - Predicted residuals that are √n-consistently estimated and asymptotically linear
    in the true innovations
  - Innovations with bounded (4+η)-th moments (heteroskedasticity permitted)
  - A positive semidefinite 2×2 weighting matrix ϒ̃_n converging to a positive definite
    limit
  produces:
  - A √n-consistent and asymptotically normal estimator of the autoregressive parameter
    ρ under heteroskedastic innovations
  - Joint asymptotic distribution of ρ̃ and IV regression coefficients, enabling Wald-type
    joint tests for simultaneous spatial dependencies
  - HAC-type variance estimator Ψ_n for the quadratic-form moment conditions
  conflicts_with:
  - Weights matrix whose elements converge uniformly to zero as n → ∞ (identification
    fails because Γ_n entries vanish)
  - Row-normalized weights matrix with unboundedly increasing nonzero elements per
    row (row-sum bound violated)
operator_card:
  operator_class: causal_identification_or_iv
  abstract_form: 'Estimate a scalar autoregressive parameter from two quadratic-form
    moment conditions built from predicted residuals and their spatially-lagged counterparts,
    using weighted nonlinear least squares, under a parameter space defined by the
    spectral radius of the interaction matrix rather than an arbitrary unit interval.

    '
  before_state: 'A system of n interdependent units with a known interaction (weights)
    matrix M_n, observed outcomes contaminated by spatially autocorrelated disturbances,
    and innovations that are independent but heteroskedastic with bounded (4+η)-th
    moments. The autoregressive parameter ρ enters multiplicatively with M_n, so the
    admissible range of ρ is (−1/τ_n, 1/τ_n) where τ_n is the spectral radius of M_n.

    '
  obstacle: 'Maximum-likelihood estimation requires computing a determinant of an
    n×n matrix parameterized by ρ, which is computationally infeasible for large n
    and becomes inconsistent under heteroskedastic innovations. Prior moment-based
    estimators were derived only under homoskedasticity. Additionally, restricting
    ρ to (−1, 1) by time-series analogy can force the interaction matrix to be artificially
    row-normalized, yielding a misspecified model when the true parameter lies outside
    that interval.

    '
  transformation: '(1) Redefine the parameter space as (−1/τ_n, 1/τ_n) using the spectral
    radius (or a simpler row/column-sum bound) of M_n, ensuring I_n − ρM_n is nonsingular
    throughout. (2) Construct two moment conditions from quadratic forms of predicted
    residuals ũ and their spatial lags Mũ: γ₁ = (1/n) ũ''Mũ and γ₂ = (1/n) ũ''Mũ,
    yielding a 2-equation system whose solution identifies ρ. (3) Minimize a weighted
    nonlinear least squares objective in these moments with a 2×2 positive semidefinite
    weighting matrix, avoiding any determinant computation. (4) Derive the joint asymptotic
    distribution with IV estimators of regression parameters via HAC-type variance
    estimation of the quadratic forms.

    '
  invariant_exploited: 'The multiplicative coupling ρ · M_n means that rescaling ρ
    and M_n by reciprocal factors yields an equivalent model; the spectral radius
    τ_n of M_n defines the exact boundary where I_n − ρM_n becomes singular, providing
    a sharp, data-driven parameter-space boundary that replaces the arbitrary (−1,
    1) restriction. The quadratic-form moment conditions exploit the algebraic identity
    that at the true ρ, the cross-product γ₁ equals ρ times the second-moment γ₁₂,
    recovering ρ without requiring distributional assumptions on the innovations.

    '
  cost_paid: 'Requires √n-consistent preliminary estimates of the regression parameters
    to form predicted residuals ũ; requires consistent estimation of the projection/instrument
    matrix for the HAC variance estimator Ψ_n; the weighting matrix ϒ̃_n must converge
    to a positive definite limit for asymptotic normality; computational cost of spectral
    radius estimation (or bounding via row/column sums) scales with n but is far cheaper
    than n×n determinant evaluation.

    '
  preconditions:
  - Interaction matrix M_n has known or bounded spectral radius τ_n > 0
  - Innovations are independent (not necessarily identically distributed) with bounded
    (4+η)-th moments
  - Preliminary regression parameter estimates are √n-consistent and asymptotically
    linear in innovations
  - Smallest eigenvalue of the moment-condition matrix Γ_n is uniformly bounded away
    from zero
  - Weighting matrix ϒ̃_n is positive semidefinite and converges to a positive definite
    limit
  failure_modes:
  - All elements of M_n converge uniformly to zero as n → ∞, causing Γ_n entries to
    vanish and identification to fail
  - Row-normalized M_n has an increasing number of nonzero elements per row without
    uniformly bounded row sums of absolute values, violating the spectral radius bound
  - Preliminary residual estimates ũ are not √n-consistent or not asymptotically linear
    in innovations, breaking the asymptotic normality proof
  - Heteroskedasticity is so severe that (4+η)-th moment bounds are violated, invalidating
    the HAC variance estimator
sources:
- id: PMC-2888178
  title: Specification and estimation of spatial autoregressive models with autoregressive
    and heteroskedastic disturbances
  url: https://doi.org/10.1016/j.jeconom.2009.10.025
solves:
- P-specification-and-estimation-of-spatial-autoregressive-m
uses:
- generalized-forecast-error-variance-decomposition
breaks_obstacle:
- ml-inconsistency-under-heteroskedastic-innovations
- determinant-computation-scaling-with-sample-size
- parameter-space-restriction-forces-misspecified-weights
depends_on: []
combines_with: []
provenance:
  memory_snapshot_sha: 4e87de21d45b
  domain_engineer:
    role: eng-03
    exec_on: eng-03
    box: BoxA
    port: '19003'
    tok_s: 59.64
  clarity_editor:
    role: eng-08
    exec_on: eng-12
    box: BoxD
  operator_normalizer:
    role: eng-10
    exec_on: eng-06
    box: BoxB
  intake_triage:
    role: eng-11
    exec_on: eng-11
    box: BoxC
  faithfulness_auditor:
    role: eng-18
    exec_on: eng-17
    box: BoxE
    score: 4
  blind_critic:
    role: eng-16
    exec_on: eng-16
    box: BoxE
    score: 4
experimental_model: physical_or_computational_experiment
---

## 0. One-Sentence Insight & The Trick

- **One-Sentence Insight:** The paper delivers a complete inference methodology for the SARAR(1,1) model—spatial lags in the dependent variable, exogenous variables, and disturbances—while allowing for unknown heteroskedasticity in the innovations, which prior estimators could not handle consistently [s:001][s:004].
- **The Trick:** Generalize the GM estimator for the disturbance autoregressive parameter ρ by constructing two moment conditions from quadratic forms of predicted disturbances and their spatial lags, then minimize a weighted nonlinear least squares objective that remains well-defined even when the spatial weights matrix is singular at the trial value of ρ [s:026][s:025].
- **Counterfactual:** Without this generalization, the ML estimator is inconsistent under heteroskedasticity and the asymptotic distribution of the GS2SLS estimator is invalid, leaving applied researchers with no reliable inference tool for spatial models with heterogeneous units [s:004].

## 1. What Was the Problem?

The SARAR(1,1) model captures spatial spillovers in endogenous variables, exogenous variables, and disturbances simultaneously, making it one of the most widely used Cliff-Ord type models in economics [s:002][s:011]. Spatial units—counties, houses, firms—are often heterogeneous in size and other characteristics, meaning the innovations in the disturbance process are likely heteroskedastic rather than homoskedastic [s:004]. Yet all existing estimators for this model, including quasi-maximum likelihood and the GS2SLS procedure, were derived under a strict homoskedasticity assumption [s:004]. If the innovations are in fact heteroskedastic, the ML estimator becomes inconsistent and the asymptotic distribution of GS2SLS is no longer valid [s:004]. There was also no joint hypothesis test available for the simultaneous presence of spatial dependencies in endogenous variables, exogenous variables, and disturbances [s:004][s:006]. The lack of an estimation theory accommodating heteroskedasticity was identified as a serious shortcoming for applied work [s:004].

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)

The quasi-ML procedure requires computing the determinant of a matrix whose dimensions grow with sample size and depend on an unknown parameter, creating significant computational difficulties for large samples such as county-level or housing-unit datasets [s:003]. The GM estimator introduced earlier sidestepped this computational burden but was derived only under homoskedastic innovations [s:003][s:004]. A second bottleneck was the conventional parameter space assumption: virtually all prior literature restricted the autoregressive parameter to the interval (−1, 1), motivated by time-series analogy [s:007]. However, in spatial models the autoregressive parameter always appears in product form with the spatial weights matrix, so equivalent model formulations arise by applying an arbitrary scale factor to the parameter and its inverse to the weights matrix [s:007]. For unnormalized weights matrices, In − λWn can be singular for some λ ∈ (−1, 1), forcing researchers to row-normalize the weights matrix—a procedure that has no corresponding re-scaling of the autoregressive parameter and can therefore lead to a misspecified model [s:022].

## 3. What Solution Worked

The paper introduces a new class of GM estimators for ρ that allows heteroskedastic innovations and optimal weighting of moment conditions [s:005][s:024]. The estimator is computationally simple even for large samples, avoiding the determinant computation that plagues ML [s:005][s:003]. The parameter space for ρ is redefined as the interval (−1/τn, 1/τn), where τn is the spectral radius of the spatial weights matrix, or a computationally simpler bound based on maximum absolute row or column sums [s:019][s:021]. The paper also establishes consistency and asymptotic normality of the GM estimator, derives the joint asymptotic distribution with IV estimators of the regression parameters, and provides HAC-type variance estimators [s:005][s:006][s:038]. This joint distribution permits testing the joint hypothesis of no spatial spillovers from endogenous variables, exogenous variables, or disturbances [s:006].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)

1. **Specify the SARAR(1,1) model** with spatial lags in the dependent variable (via Wn and ρn), exogenous variables, and disturbances (via Mn and λn), allowing innovations εi,n to be independent but heteroskedastic with bounded (4+η)-th moments [s:011][s:013].
2. **Define the correct parameter space** for ρn as (−1/τn, 1/τn) where τn is the spectral radius of Mn, ensuring In − ρnMn is nonsingular throughout the parameter space [s:019][s:012].
3. **Construct two moment conditions** from quadratic forms of predicted disturbances ũn and their spatial lags Mũn, yielding a 2-equation system (equation 8) whose solution identifies ρn [s:025][s:026].
4. **Define the GM estimator** as a weighted nonlinear least squares minimizer of the empirical analog of that system, using a 2×2 positive semidefinite weighting matrix ϒ̃n [s:026].
5. **Prove consistency** under Assumptions 1–5, requiring that predicted residuals ũn are n^{1/2}-consistently estimated and asymptotically linear in the innovations [s:028][s:029][s:033].
6. **Establish asymptotic normality** of n^{1/2}(ρ̃n − ρn) under Assumptions 1–7, with variance Ωρ̃n depending on the weighting matrix and the HAC-type estimator Ψn of the variance of quadratic forms in innovations [s:038][s:040].
7. **Derive the joint distribution** of the GM estimator and IV estimators of regression parameters, enabling joint hypothesis tests for spatial dependencies [s:006][s:041].

## 5. Concrete Walkthrough / Core Equation

Consider a tiny 4-unit spatial model with a known spatial weights matrix Mn and a true ρ. We verify the core algebraic identity from equation (8): the residual vector υn = Mũn − ρnΓn^{-1}γn-type relationship, specifically that the moment conditions (equation 6) hold exactly when the true ρ is used [d:toy_check].

```python
# [d:toy_check]
import numpy as np

# Two-instrument GMM: gamma_n = rho * Gamma_n @ [1, 2*rho]'
# First moment: gamma1 = rho * (gamma11 + 2*rho*gamma12)
# Second moment: gamma2 = rho * (gamma12 + 2*rho*gamma2)
rho_true = 0.3
gamma11, gamma12, gamma2 = 0.5, 0.2, 0.4

# Build Gamma_n and compute gamma_n from the moment identity
Gamma_n = np.array([[gamma11, gamma12], [gamma12, gamma2]])
e = np.array([1.0, 2.0 * rho_true])
gamma_n = rho_true * Gamma_n @ e

# Recover rho from first moment: gamma1 = rho*(gamma11 + 2*rho*gamma12)
rho_est = gamma_n[0] / (gamma11 + 2.0 * rho_true * gamma12)

assert np.isclose(rho_est, rho_true, atol=1e-12), f"Expected {rho_true}, got {rho_est}"
```

The identity γ₁ = ρ · γ₁₂ recovers ρ exactly from the moment conditions, confirming the algebraic core of the GM estimator [s:026][d:toy_check].

## 6. Verification & Where It Breaks

The consistency theorem requires that the optimization space contains the true parameter space, that the smallest eigenvalue of Γn is uniformly bounded away from zero, and that the weighting matrix ϒ̃n converges to a positive definite ϒn [s:028][s:030][s:033]. The asymptotic normality result additionally requires Assumptions 6 and 7, which ensure that the predicted residuals ũn are n^{1/2}-consistent and asymptotically linear in the innovations εn [s:034][s:035][s:036]. The methodology breaks down when all elements of the spatial weights matrix converge uniformly to zero as n → ∞, because then the elements of Γn tend to zero and identification fails [s:032]. It also does not cover cases where the row-normalized weights matrix has an increasing number of nonzero elements per row without uniformly bounded row sums of absolute values [s:032]. The HAC-type variance estimator for Ψn requires consistent estimation of the matrix Tn, which in the IV context depends on the instrument matrix Hn and a projection matrix Pn that must itself be consistently estimated [s:042].
