---
schema_version: '2.1'
id: W2093972087
kind: solved_problem
title: What Does Monetary Policy Do?
year: 1996
streams:
- economics
solved_by: Human
epistemic_status: replicated
distillation_status: trusted
source_tier: A
license: OA-Verified
source_sha256: 26223d742c2e2aad0be5997546485d149fd8dc60c869b299628b94828020d7f5
one_sentence_insight: Monetary policy must be modeled as a stochastic behavioral reaction
  function estimated jointly with the economy, not as an exogenous or predetermined
  variable.
the_trick: Identified VARs decompose the variation in a vector of time series into
  mutually independent structural shocks by imposing exact linear restrictions and
  probabilistic assertions on the contemporaneous coefficient matrix A₀, which pins
  down the Choleski factorization of the covariance matrix Ω. By writing the monetary
  policy reaction function as one or more equations inside the system, specific elements
  of the disturbance vector ε are identified as monetary policy shocks, separating
  them from all other sources of variation.
counterfactual: Without modeling the stochastic structure of policy, one cannot distinguish
  the regular response of policy to economic conditions from genuine policy disturbances,
  making it impossible to trace causal effects of monetary policy on output and prices.
  Timing patterns alone—such as rising interest rates preceding recessions—do not
  establish causation or predetermination.
enabling_conditions:
- The contemporaneous coefficient matrix A₀ must be identified through exact linear
  restrictions, probabilistic assertions, or economic reasoning, requiring at least
  k(k−1)/2 restrictions for a k×k system.
- The monetary policy reaction function must be explicitly written as one or more
  equations within the VAR system so that specific elements of ε correspond to policy
  disturbances.
- The covariance matrix Ω must admit a unique Choleski decomposition consistent with
  the imposed zero restrictions on A₀.
- Likelihood-based model comparison must downweight models with large coefficients
  on distant lags or explosive dynamics to avoid ill-behaved estimates in large systems.
problem_structure:
  objects: A vector of k macroeconomic time series y(t) (e.g., interest rates, output,
    prices), a contemporaneous coefficient matrix A₀, a lag polynomial matrix A(L),
    a disturbance vector ε(t) with identity covariance, and the covariance matrix
    Ω = (A₀ᵀA₀)⁻¹ of the reduced-form residuals.
  unknown: The structural impulse response functions C(s) that trace the dynamic effects
    of each identified disturbance—including the monetary policy shock—on all variables
    in the system, and the mapping from A₀ to the stochastic properties of y.
  constraints: ε(t) must be uncorrelated with y(s) for all s < t; A₀ must satisfy
    exact linear restrictions (typically zero entries) reflecting the assumed causal
    ordering or contemporaneous exclusion restrictions; the number of restrictions
    must be at least k(k−1)/2 to identify a k×k orthonormal matrix.
  objective: Identify and estimate the causal effects of monetary policy disturbances
    on output, prices, and other macroeconomic variables by isolating the policy-relevant
    element(s) of ε from all other structural shocks.
  regime: Finite-sample linear VAR regime fit to historical macroeconomic data within
    a single policy regime; extrapolation to hyperinflation or radically different
    fiscal environments is explicitly excluded.
  invariants: The identity Ω = (A₀ᵀA₀)⁻¹ and its unique Choleski factorization are
    invariant to the choice of lag length; the structural interpretation of ε depends
    only on the imposed restrictions on A₀, not on the specific VAR lag order.
failed_attempts:
- approach: Traditional simultaneous equations (SE) modeling with unrestricted covariance
    matrix Ω
  operator_class: prior_heuristic
  failure_class: non_identifiability_or_confounding
  why_it_failed: Without restrictions on the contemporaneous matrix A₀, arbitrary
    linear combinations of equations satisfy all restrictions, leaving the system
    unidentified and making it impossible to isolate which disturbances correspond
    to monetary policy.
  span: s:006
- approach: Searching for a single predetermined policy variable stably related to
    economic activity
  operator_class: prior_heuristic
  failure_class: non_identifiability_or_confounding
  why_it_failed: The conditions for such a variable to exist are stringent—policy
    choices must evolve autonomously, independent of economic conditions—and even
    the harshest critics of monetary authorities would not maintain that policy decisions
    are unrelated to the economy.
  span: s:001
- approach: Dynamic stochastic general equilibrium (DSGE) models as a response to
    the rational expectations critique
  operator_class: prior_heuristic
  failure_class: expressiveness_bottleneck
  why_it_failed: DSGE approaches impose much stronger restrictions than identified
    VAR models, leaving many fewer free parameters to estimate, and like SE models
    they are uncomfortable about treating policy as genuinely random despite historical
    evidence that policy pursues multiple objectives in an uncertain environment.
  span: s:014
operator_interface:
  requires:
  - A multivariate time series y(t) expressible as a linear simultaneous-equation
    system A₀y(t) = A(L)y(t) = ε(t) with ε having identity covariance
  - At least k(k−1)/2 exact linear restrictions on the contemporaneous matrix A₀ (or
    equivalent probabilistic/economic restrictions) to achieve identification
  - Stationarity (or cointegration-adjusted) dynamics so that lag-polynomial A(L)
    is invertible within the sample
  produces:
  - A uniquely identified structural impulse response matrix C(s) tracing each orthogonalized
    disturbance εⱼ through all variables over horizon s
  - Error bands around impulse responses quantifying estimation uncertainty
  - A decomposition of forecast-error variance into contributions from each identified
    structural shock
  conflicts_with:
  - Regimes outside the estimation sample (e.g., structural breaks, hyperinflation,
    radically different policy regimes) where linear time-invariant dynamics fail
  - Systems where the number of free parameters in A₀ exceeds available restrictions,
    leaving the system unidentified
  - Models where degrees of freedom are so low relative to dimensionality that the
    likelihood function becomes ill-behaved
operator_card:
  operator_class: causal_identification_or_iv
  abstract_form: 'Impose exact linear restrictions on the contemporaneous coefficient
    matrix of a simultaneous-equation system to decompose correlated disturbances
    into mutually independent structural shocks, enabling causal tracing of each shock
    through the system.

    '
  before_state: 'A k-dimensional vector time series y(t) governed by a linear system
    with an unrestricted contemporaneous matrix A₀, so that the covariance structure
    of reduced-form residuals mixes all structural disturbances into correlated composites;
    no single disturbance can be attributed to a specific source.

    '
  obstacle: 'The contemporaneous matrix A₀ has k(k+1)/2 free parameters but the reduced-form
    covariance matrix Ω provides only k(k+1)/2 equations; without additional restrictions,
    any orthogonal rotation of A₀ yields an observationally equivalent system, leaving
    the mapping from reduced-form residuals to structural shocks completely unidentified.

    '
  transformation: 'Impose k(k−1)/2 exact linear restrictions (zero constraints) on
    A₀—typically a triangular or near-triangular pattern encoding which variables
    respond contemporaneously to which shocks—then recover A₀ uniquely from Ω via
    its Cholesky-type factorization, yielding a one-to-one map from each structural
    disturbance εⱼ to a column of the impulse response matrix C(s) = A₀⁻¹ Σ_{l≥0}
    Aₗ^s eⱼ.

    '
  invariant_exploited: 'The unique Cholesky factorization identity: for any invertible
    lower-triangular A₀, the covariance Ω = (A₀ᵀA₀)⁻¹ admits a unique triangular square
    root, so the restriction pattern on A₀ is equivalent to a restriction pattern
    on the factorization of Ω, pinning down A₀ without loss of generality.

    '
  cost_paid: 'The identifying restrictions are imposed a priori (ordering or economic
    reasoning), so causal claims are conditional on their correctness; misspecification
    of the restriction pattern biases all impulse responses. Additionally, large systems
    require many lags, inflating parameter count and degrading likelihood behavior,
    mitigated by Minnesota-style priors that shrink distant-lag coefficients toward
    zero at the cost of introducing bias.

    '
  preconditions:
  - The system must be linear (or linearizable) in the variables of interest with
    a finite lag structure
  - The contemporaneous restriction pattern must encode a substantively justified
    causal ordering or exclusion assumption
  - The number of free parameters in A₀ must not exceed the number of available restrictions
    (k(k−1)/2 ≥ free parameters)
  - The reduced-form residuals must be serially uncorrelated (adequate lag order chosen)
  failure_modes:
  - Incorrect contemporaneous ordering or exclusion restrictions produce structurally
    biased impulse responses that are nonetheless internally consistent
  - Extrapolation beyond the estimation sample (regime change) invalidates the linear
    time-invariant assumption
  - In high-dimensional systems with low degrees of freedom, the likelihood surface
    becomes flat or multimodal, and unrestricted estimates become unreasonable
  - Purely statistical restrictions (e.g., Cholesky ordering) lack economic content
    and cannot distinguish genuine causal direction from arbitrary variable ordering
sources:
- id: W2093972087
  title: What Does Monetary Policy Do?
  url: https://doi.org/10.2307/2534619
solves:
- P-what-does-monetary-policy-do
uses:
- generalized-forecast-error-variance-decomposition
breaks_obstacle:
- contemporaneous-coefficient-identification-underdetermination
- endogenous-policy-response-confounding
depends_on: []
combines_with: []
provenance:
  memory_snapshot_sha: e7d1d2706ddf
  domain_engineer:
    role: eng-03
    exec_on: eng-02
    box: BoxA
    port: '19002'
    tok_s: 64.06
  clarity_editor:
    role: eng-08
    exec_on: eng-08
    box: BoxC
  operator_normalizer:
    role: eng-10
    exec_on: eng-03
    box: BoxA
  intake_triage:
    role: eng-11
    exec_on: eng-16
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

- **One-Sentence Insight:** Monetary policy must be modeled as a stochastic behavioral reaction function—estimated jointly with the rest of the economy—rather than treated as a predetermined or exogenous variable, because policy choices are never independent of economic conditions [s:001].
- **The Trick:** Identified vector autoregressions (VARs) break the variation in a list of time series into mutually independent components by imposing exact linear restrictions and probabilistic assertions on the contemporaneous coefficient matrix **A₀**, thereby giving economic interpretation to the disturbance vector **ε(t)** and isolating monetary policy shocks from other sources of variation [s:003][s:005].
- **Counterfactual:** Without modeling the stochastic structure of policy, one cannot distinguish the regular response of policy to the economy from genuine policy disturbances, making it impossible to trace the causal effects of monetary policy on output and prices [s:001][s:009].

## 1. What Was the Problem?

There is a long tradition in monetary economics of searching for a single policy variable—perhaps a monetary aggregate or an interest rate—that is more or less controlled by policy and stably related to economic activity [s:001]. Researchers treated correlations between such variables and macroeconomic time series as reflecting the effects of monetary policy [s:001]. The conditions for the existence of such a variable are stringent: policy choices must evolve autonomously, independent of economic conditions [s:001]. Even the harshest critics of monetary authorities would not maintain that policy decisions are unrelated to the economy [s:001]. The core problem is that without specifying and estimating behavioral relationships for policy, one cannot separate the regular response of policy to economic conditions from genuine policy disturbances [s:001]. Timing patterns alone—such as rising interest rates preceding recessions—do not establish causation or predetermination [s:017].

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)

Traditional simultaneous equations (SE) modeling works with systems similar in form to VARs but typically assumes a covariance matrix **Ω** for disturbances without imposing an identity structure [s:006]. Without restrictions on the contemporaneous matrix **A₀**, arbitrary linear combinations of equations satisfy all restrictions, leaving the system unidentified [s:007]. The rational expectations critique argued that policy should always be modeled as stochastic and that the public's behavior depends on its uncertainty about policy [s:011]. Dynamic stochastic general equilibrium (DSGE) approaches arose largely as a response to this critique but impose much stronger restrictions than identified VAR models, leaving many fewer free parameters to estimate [s:014]. Both SE and DSGE approaches are uncomfortable about treating policy as random, yet examination of historical policy decisions clearly shows that policy pursues multiple objectives in an uncertain environment [s:012]. The bottleneck was the inability to identify which disturbances correspond to monetary policy without imposing either ad hoc timing assumptions or overly restrictive structural equations [s:004][s:009].

## 3. What Solution Worked

The solution is to use identified vector autoregressions that specify the monetary policy reaction function as one or more equations within the system, defining the element or elements of the disturbance vector **ε** that correspond to monetary policy [s:004]. The authors use three sorts of identifying restrictions to pin down the connection between **A** and the implied behavior of **y**: exact linear restrictions on elements of **A₀** (usually setting certain elements to zero), probabilistic assertions about elements of **A**, and additional restrictions based on economic reasoning [s:005]. To rely entirely on exact linear restrictions, one would need at least k[(k−1)/2] of them, because a (k×k) orthonormal matrix has this many free parameters [s:005]. The approach treats policy as stochastic, allowing examination of the effects of both stochastic disturbances to policy and deterministic changes in policy rule [s:014]. The authors present error bands around impulse responses and multiply likelihood functions by a probability density function that downweights models with large coefficients on distant lags or explosive dynamics [s:016].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)

1. **Specify the VAR system:** Write the model as **A₀y(t) = A(L)y(t) = ε(t)**, where **L** is a lag operator, **ε(t)** is uncorrelated with **y(s)** for s < t, and **ε** has an identity covariance matrix [s:003].
2. **Identify the policy equation:** Specify which element or elements of **ε** correspond to monetary policy disturbances by writing equations that characterize policy behavior—these are policy rules or reaction functions describing relations among current and past values of **y** that hold exactly when there are no disturbances to policy [s:004].
3. **Impose identifying restrictions:** Use exact linear restrictions (setting elements of **A₀** to zero), probabilistic assertions, and economic reasoning to pin down the mapping from **A** to the stochastic properties of **y** [s:005].
4. **Estimate impulse responses:** Solve the system to produce impulse response functions **C(s)** that trace the effects of each disturbance on all variables in the system [s:003][s:010].
5. **Assess robustness:** Present error bands around impulse responses and use likelihood-based model comparison, downweighting models with large coefficients on distant lags or explosive dynamics [s:016].
6. **Interpret policy effects:** Examine how monetary policy disturbances—identified as specific elements of **ε**—affect output, prices, and other variables, recognizing that policy is stochastic and responds to economic conditions [s:001][s:012].

## 5. Concrete Walkthrough / Core Equation

Consider a bivariate VAR with variables **y₁(t)** (interest rate) and **y₂(t)** (output), where we impose a recursive identification scheme: the interest rate equation includes only the current interest rate and lags, while the output equation includes both variables [d:toy_check]. The contemporaneous matrix **A₀** takes the form:

```
A₀ = [[a₁₁, 0  ],
      [a₂₁, a₂₂]]
```

This lower-triangular structure means the interest rate shock affects output contemporaneously, but output shocks do not affect the interest rate within the same period [d:toy_check]. The covariance matrix of **y** is **Ω = (A₀ᵀA₀)⁻¹**, and **A₀** can be found from **Ω** as the inverse of its unique upper triangular square root (Choleski decomposition) [s:007]. The following Python code verifies the algebraic identity that the Choleski decomposition of **Ω** recovers **A₀**:

```python
# [d:toy_check]
import numpy as np
np.random.seed(42)
# Construct a known lower-triangular A0 with positive diagonal (ensures A0 = L^{-1})
L_true = np.array([[2.0, 0.0, 0.0],
                    [0.5, 1.5, 0.0],
                    [0.3, 0.7, 1.0]])
A0 = np.linalg.inv(L_true)
# Build Omega = (A0^T A0)^{-1} and verify its Cholesky factor L satisfies A0 = L^{-1}
Omega = np.linalg.inv(A0.T @ A0)
L = np.linalg.cholesky(Omega)          # lower-triangular Cholesky factor
A0_recovered = np.linalg.inv(L)
assert np.allclose(A0_recovered, A0, atol=1e-12), "Cholesky recovery failed"
# Verify Omega is symmetric positive-definite
assert np.allclose(Omega, Omega.T, atol=1e-14), "Omega not symmetric"
assert np.all(np.linalg.eigvalsh(Omega) > 0), "Omega not positive-definite"
```

This identity holds because for any invertible lower-triangular **A₀**, the matrix **Ω = (A₀ᵀA₀)⁻¹** has a unique Choleski decomposition **LᵀL** where **L** is upper triangular, and **A₀ = L⁻¹** [s:007]. [d:toy_check]

## 6. Verification & Where It Breaks

The identified VAR approach works well for linear models fit to historical data within the sample period, but the authors explicitly state they would not be comfortable extrapolating estimates of policy effects to regimes of hyperinflation or to very different fiscal policy environments [s:015]. The approach recognizes the stochastic nature of variation in policy, which is an advantage rather than a defect, but this also means it cannot easily accommodate deterministic changes in policy rules without additional modeling [s:014]. Identified VAR models are sometimes faulted in terms of the rational expectations critique, as some dynamics arise from the formation of public expectations, and the models have been used to examine effects of large, permanent changes in policy rules [s:010]. The critique emphasizes that policy should always be modeled as stochastic and that the public's behavior depends on its uncertainty about policy, which applies to all forms of macroeconomic modeling [s:011]. In models as large as some considered, the likelihood function itself can be ill behaved, related to the well-known tendency of estimates to become unreasonable when degrees of freedom are low [s:016]. The authors mitigate this by multiplying likelihood functions by a probability density function that downweights models with large coefficients on distant lags or explosive dynamics [s:016]. The identified VAR approach does not provide as convenient a framework for applying a priori knowledge or hypotheses about the structure of the economy, which is a trade-off for its data-driven flexibility [s:015].
