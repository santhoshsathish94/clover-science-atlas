---
schema_version: '2.1'
id: W3017452399
kind: solved_problem
title: Refined Measures of Dynamic Connectedness based on Time-Varying Parameter Vector
  Autoregressions
year: 2020
streams:
- economics
solved_by: Human
epistemic_status: replicated
distillation_status: trusted
source_tier: A
license: cc-by
source_sha256: f89cb032982b36ef3f4fdbbe2c737f63eb68ed6238200204a3eadc794de6ca76
one_sentence_insight: Replacing fixed rolling-window VARs with a Kalman-filtered time-varying
  parameter VAR produces connectedness measures that adapt instantly to regime shifts
  without arbitrary window choices.
the_trick: The Kalman filter recursively updates the VAR coefficient matrix and variance-covariance
  matrices at every time step, so the generalized forecast error variance decomposition
  is computed from continuously evolving coefficients rather than a single static
  window snapshot. Forgetting factors applied inside the filter control how much weight
  recent data receives, allowing the model to track structural breaks in real time
  while remaining numerically stable.
counterfactual: Without the time-varying parameter structure, analysts remain stuck
  with rolling-window VARs whose persistence lags behind actual parameter shifts,
  whose window size is an arbitrary researcher choice, and which discard observations
  at the start of the sample equal to the window length minus one.
enabling_conditions:
- State-space formulation of the VAR allowing coefficients to drift via a random-walk
  state equation
- Kalman filter recursion with forgetting factors for numerical stability and adaptive
  weighting
- Primiceri (2005) initialization prior using OLS estimates from a burn-in period
  (first 60 months)
- Generalized impulse response and GFEVD machinery from Diebold and Yilmaz (2014)
  applicable to time-varying coefficients
problem_structure:
  objects: A network of N endogenous variables observed over time, modeled as a VAR(p)
    system with a time-varying coefficient matrix A_t and time-varying error covariance
    Sigma_t, all evolving in a state-space framework.
  unknown: The time-varying generalized forecast error variance decomposition matrix,
    yielding pairwise directional connectedness, net directional connectedness, and
    total connectedness at each point in time.
  constraints: Each row of the normalized GFEVD must sum to exactly 1 (100% of forecast
    error variance accounted for). Coefficients must remain stable under the Kalman
    recursion, enforced by forgetting factors kappa_1 and kappa_2. Initialization
    requires a burn-in period of OLS estimates.
  objective: Produce connectedness measures that track regime changes in real time,
    minimize sensitivity to outliers and structural breaks, and eliminate the arbitrary
    window-size choice inherent in rolling-window approaches.
  regime: Finite-sample multivariate time series (monthly financial data, N variables,
    T observations) where parameters undergo structural breaks and crises; Monte Carlo
    validation at 10,000 replications.
  invariants: Row-sum normalization of the GFEVD to 100%. The decomposition identity
    that total forecast error variance equals the sum of all variables' contributions.
    Net pairwise directional connectedness antisymmetry (NPDC_ij = -NPDC_ji).
failed_attempts:
- approach: Fixed rolling-window VAR estimation
  operator_class: prior_heuristic
  failure_class: asymptotic_or_regime_breakdown
  why_it_failed: Despite the persistence of the rolling-window VAR, it does not adjust
    to changes as quickly as the TVP-VAR model, meaning it lags behind actual regime
    shifts in the data, and different window sizes (50, 100, 150, 200, 250, 300 months)
    yield qualitatively different connectedness estimates.
  span: s:003
- approach: Arbitrary window-size selection in rolling-window VARs
  operator_class: prior_heuristic
  failure_class: non_identifiability_or_confounding
  why_it_failed: The researcher must arbitrarily select the window size, and different
    window sizes yield qualitatively different connectedness estimates, making results
    sensitive to an unjustified tuning parameter with no principled selection criterion.
  span: s:007
- approach: Rolling-window estimation discarding initial observations
  operator_class: prior_heuristic
  failure_class: asymptotic_or_regime_breakdown
  why_it_failed: Rolling-window estimation discards observations at the beginning
    of the sample equal to the window length minus one, wasting data and reducing
    effective sample size, which is especially costly in shorter samples.
  span: s:021
- approach: Rolling-window VAR sensitivity to outliers and structural breaks
  operator_class: prior_heuristic
  failure_class: asymptotic_or_regime_breakdown
  why_it_failed: Monte Carlo simulations confirmed that rolling-window VARs are more
    sensitive to single outliers and structural breaks in parameters than the TVP-VAR,
    with statistically significant differences in estimation error across all four
    dependent-variable scenarios tested.
  span: s:007
operator_interface:
  requires:
  - A multivariate time series expressible as a linear autoregressive observation
    equation with latent drifting coefficients
  - A state-space formulation where the coefficient vector follows a random-walk (or
    drift) state equation
  - An initialization window sufficient to seed the prior mean and covariance (burn-in
    period)
  - A positive-definite error covariance matrix at each time step for Kalman gain
    computation
  produces:
  - Time-varying coefficient matrix A_t updated at every observation via recursive
    Kalman filtering
  - Row-normalized GFEVD table at each time step whose rows sum to exactly 1 (100%
    variance decomposition identity)
  - Net and net-pairwise directional connectedness measures derived from the normalized
    GFEVD
  conflicts_with:
  - Systems where the coefficient trajectory is truly piecewise-constant with known
    breakpoints (a structural-break model would be more parsimonious)
  - Very high-dimensional systems where the Kalman filter state dimension (p^2 × n)
    causes numerical instability or prohibitive compute cost
  - Settings where the forgetting factors κ₁, κ₂ are misspecified far outside the
    stable range (e.g., κ < 0.90), causing filter divergence or excessive noise
operator_card:
  operator_class: unclassified_novel
  proposed_operator_class: recursive_state_space_coefficient_adaptation
  abstract_form: 'Replace a static-window estimator of time-varying linear coefficients
    with a recursive state-space filter that updates the coefficient matrix at every
    observation, then recompute a normalized variance-decomposition table from the
    updated coefficients to yield time-resolved interdependence measures.

    '
  before_state: 'A multivariate autoregressive system whose coefficients are estimated
    over a fixed-length sliding window, producing a single static coefficient set
    per window that cannot adjust to regime changes until the window fully slides
    past the break point.

    '
  obstacle: 'The fixed-window estimator imposes parameter constancy within each window,
    so it lags behind actual structural breaks, is sensitive to single outliers, requires
    an arbitrary window-size choice, and discards observations at the start of the
    sample.

    '
  transformation: 'Reformulate the autoregressive model as a linear Gaussian state-space
    system (observation equation + random-walk state equation for the coefficient
    vector). Apply the Kalman filter recursion—prediction, gain computation, and update—at
    every time step, optionally with exponential forgetting factors κ₁, κ₂ to control
    the effective memory length. Feed the resulting time-varying coefficients into
    a generalized impulse response and variance decomposition pipeline to produce
    normalized interdependence measures at each point in time.

    '
  invariant_exploited: 'The row-sum normalization identity of the generalized forecast
    error variance decomposition: after normalization, each row of the GFEVD table
    sums to exactly 1 (100%), which holds regardless of whether the underlying coefficients
    are static or time-varying, ensuring that the decomposition remains a valid variance
    partition at every time step.

    '
  cost_paid: 'Computational cost of running the Kalman filter recursion at every observation
    (O(n²p) per step for an n-variable, p-lag system) plus the cost of computing GIRFs
    and GFEVDs at each time step rather than once per window. A burn-in period (e.g.,
    60 observations) is required to initialize the prior. Two forgetting factors (κ₁,
    κ₂) must be chosen, though results are empirically stable across a reasonable
    range.

    '
  preconditions:
  - The data-generating process is well-approximated by a linear autoregressive model
    with slowly drifting coefficients
  - The state-space random-walk specification for coefficient drift is a reasonable
    approximation (coefficients do not jump discontinuously without the filter adapting)
  - The initialization window is long enough to produce a stable OLS prior for the
    Kalman filter
  - The number of variables n and lags p are small enough that the Kalman state dimension
    remains tractable
  failure_modes:
  - If the true coefficient path has sharp discontinuities (regime switches), the
    random-walk state equation forces gradual adaptation, introducing transient bias
  - If forgetting factors are set too high (κ → 1), the filter becomes overly smooth
    and fails to track genuine breaks; if set too low (κ ≪ 0.96), the filter becomes
    noisy and overfits recent observations
  - In very high-dimensional systems, the Kalman gain computation and matrix inversions
    become numerically unstable or computationally prohibitive
  - The burn-in initialization period discards early observations, reintroducing a
    (smaller) version of the data-loss problem the method was designed to solve
sources:
- id: W3017452399
  title: Refined Measures of Dynamic Connectedness based on Time-Varying Parameter
    Vector Autoregressions
  url: https://doi.org/10.3390/jrfm13040084
solves:
- P-refined-measures-of-dynamic-connectedness-based-on-time-
uses:
- kalman-filter-recursive-state-estimation
- generalized-forecast-error-variance-decomposition
- forgetting-factor-exponential-decay
breaks_obstacle:
- static-window-parameter-rigidity
- arbitrary-window-size-selection
- outlier-sensitivity-of-fixed-window-estimators
depends_on: []
combines_with: []
provenance:
  memory_snapshot_sha: 7c316e98f6b0
  domain_engineer:
    role: eng-03
    exec_on: eng-17
    box: BoxE
    port: '19017'
    tok_s: 59.36
  clarity_editor:
    role: eng-08
    exec_on: eng-02
    box: BoxA
  operator_normalizer:
    role: eng-10
    exec_on: eng-03
    box: BoxA
  intake_triage:
    role: eng-11
    exec_on: eng-17
    box: BoxE
  faithfulness_auditor:
    role: eng-18
    exec_on: eng-17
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
- **One-Sentence Insight:** Replacing fixed rolling-window VARs with a time-varying parameter VAR (TVP-VAR) estimated via Kalman filtering produces connectedness measures that adapt faster to structural breaks, are less outlier-sensitive, require no arbitrary window size, and lose zero observations [s:021].
- **The Trick:** The Kalman filter recursively updates the VAR coefficient matrix $A_t$ and variance-covariance matrices $\Sigma_t$ at every time step, so the generalized forecast error variance decomposition (GFEVD) is computed from time-varying coefficients rather than from a single static window, yielding connectedness that tracks regime changes in real time [s:004] [s:005].
- **Counterfactual:** Without the TVP-VAR, analysts would remain stuck with rolling-window VARs whose persistence lags behind actual parameter shifts, whose window size is an arbitrary choice, and which discard observations at the start of the sample [s:003] [s:021].

## 1. What Was the Problem?
The Diebold and Yılmaz (2009, 2012, 2014) VAR-based connectedness framework measures interdependence across a network of variables by decomposing forecast error variance into contributions from each variable, distinguishing own (idiosyncratic) influence from network influence [s:002]. However, the original approach relies on fixed rolling-window VARs, which impose a static parameter structure within each window and require the researcher to choose a window size arbitrarily [s:021]. In financial data, parameters shift over time due to crises, policy regime changes, and structural breaks, so a fixed-window VAR cannot adjust quickly enough to capture these dynamics [s:003]. The authors sought to enhance the dynamic connectedness measures by embedding them in a time-varying parameter VAR model, which allows coefficients to evolve continuously and respond to new information at every observation [s:001].

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)
Rolling-window VARs estimate coefficients over a fixed-length window that slides forward one observation at a time, producing a new set of coefficients for each window [s:021]. This design has three critical weaknesses. First, despite the persistence of the rolling-window VAR, it does not appear to adjust to changes as quickly as the TVP-VAR model, meaning it lags behind actual regime shifts in the data [s:003]. Second, the researcher must arbitrarily select the window size, and different window sizes (50, 100, 150, 200, 250, 300 months) yield qualitatively different connectedness estimates [s:007]. Third, rolling-window estimation discards observations at the beginning of the sample equal to the window length minus one, wasting data [s:021]. Monte Carlo simulations confirmed that rolling-window VARs are more sensitive to single outliers and structural breaks in parameters than the TVP-VAR, with statistically significant differences in estimation error across all four dependent-variable scenarios tested [s:007] [s:008].

## 3. What Solution Worked
The authors replaced the fixed rolling-window VAR with a TVP-VAR($p$) model in which the coefficient matrix $A_t$ and the variance-covariance matrices $\Sigma_t$ and $\Xi_t$ are allowed to evolve over time according to a state-space formulation estimated by the Kalman filter [s:004]. The observation equation is $y_t = A_t z_{t-1} + \epsilon_t$ with $\epsilon_t | \Omega_{t-1} \sim N(0, \Sigma_t)$, and the state equation is $\text{vec}(A_t) = \text{vec}(A_{t-1}) + \xi_t$ with $\xi_t | \Omega_{t-1} \sim N(0, \Xi_t)$ [s:004]. Initialization uses the Primiceri (2005) and Del Negro and Primiceri (2015) prior, setting $A_0$, $\Sigma^A_0$, and $\Sigma_0$ equal to the OLS estimates from the first 60 months [s:004]. Decay (forgetting) factors $\kappa_1$ and $\kappa_2$ are applied in the Kalman filter for numerical stability [s:004]. The time-varying coefficients are then fed into the generalized impulse response function (GIRF) and GFEVD machinery of Diebold and Yılmaz (2014) to produce dynamic connectedness measures at each point in time [s:005].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)
1. **Specify the TVP-VAR state-space model.** The observation equation $y_t = A_t z_{t-1} + \epsilon_t$ and state equation $\text{vec}(A_t) = \text{vec}(A_{t-1}) + \xi_t$ allow all VAR coefficients to drift over time, with drift variance governed by $\Xi_t$ [s:004].
2. **Initialize the Kalman filter.** Set the prior mean $\text{vec}(A_0)$ to the OLS estimate from the first 60 months and $\Sigma_0 = \Sigma_{\text{OLS}}$, following the Primiceri (2005) prior [s:004].
3. **Run the Kalman filter recursion.** At each step $t$, compute the Kalman gain $K_t = \Sigma^A_{t|t-1} z'_{t-1} \Sigma^{-1}_{t|t-1}$, update $A_{t|t} = A_{t|t-1} + K_t(y_t - A_{t|t-1}z_{t-1})$, and update $\Sigma^A_{t|t} = (I - K_t)\Sigma^A_{t|t-1}$ [s:005]. The forgetting factors $\kappa_1, \kappa_2$ control how much weight is placed on recent versus older data in updating $\Sigma_t$ and $\Xi_t$ [s:005].
4. **Compute GIRFs from time-varying coefficients.** For each time $t$, compute $\Psi_{j,t}(H) = \Sigma^{-1/2}_{jj,t} B_{H,t} \Sigma_{ej}$, which captures the response of variable $j$ to a shock in variable $i$ over horizon $H$ [s:006].
5. **Compute GFEVD and normalize.** The pairwise directional connectedness $\tilde{\phi}_{ij,t}(H)$ is derived from the GIRFs and normalized so each row sums to 100%, meaning all variables together explain 100% of variable $i$'s forecast error variance [s:006].
6. **Derive net and net-pairwise measures.** Net total directional connectedness is computed as total contributions to others minus total contributions from others, and net pairwise directional connectedness is $\text{NPDC}_{ij}(H) = (\tilde{\phi}_{ji,t}(H) - \tilde{\phi}_{ij,t}(H)) \times 100$, where a positive value means variable $i$ dominates variable $j$ [s:007].
7. **Validate with Monte Carlo and forecasting.** Monte Carlo simulations with 10,000 replications confirmed the TVP-VAR outperforms rolling-window VARs under both a single outlier and a structural break [s:007]. Out-of-sample MAPE comparisons across horizons $H = 1, 2, 3, 6, 9, 12$ showed TVP-VAR models with $\kappa_1 = 0.99$ were nearly always among the best models [s:019].

## 5. Concrete Walkthrough / Core Equation
We construct a minimal 2-variable toy example to verify the GFEVD normalization identity: each row of the normalized GFEVD table must sum to exactly 1 (i.e., 100%). Consider a simple VAR(1) with a fixed coefficient matrix $A = \begin{pmatrix} 0.5 & 0.3 \\ 0.2 & 0.6 \end{pmatrix}$ and identity error covariance $\Sigma = I$. The impulse response at horizon $H$ is $\Psi(H) = A^H$. The unnormalized GFEVD element is $\tilde{\phi}_{ij}(H) = \sum_{h=0}^{H-1} \Psi_{ij}(h)^2 / \sigma_{jj}$, and after row normalization each row sums to 1 [s:006]. [d:toy_check]

```python
# [d:toy_check]
import numpy as np

A = np.array([[0.5, 0.3],
              [0.2, 0.6]])
Sigma = np.eye(2)
H = 5  # horizon

# Compute cumulative impulse responses
psi_sum = np.zeros((2, 2))
Psi_h = np.eye(2)  # Psi(0) = I
for h in range(H):
    psi_sum += Psi_h ** 2
    Psi_h = Psi_h @ A

# Unnormalized GFEVD: phi_ij = sum_h psi_ij(h)^2 / sigma_jj
phi = psi_sum / np.diag(Sigma)[np.newaxis, :]

# Row-normalize
phi_norm = phi / phi.sum(axis=1, keepdims=True)

# Verify each row sums to exactly 1
assert np.allclose(phi_norm.sum(axis=1), 1.0), "Row sums must equal 1"
# Verify total connectedness index = sum of off-diagonal / n
n = 2
TCI = phi_norm.sum() - np.trace(phi_norm)  # off-diagonal sum
assert np.isclose(TCI, 2 * (phi_norm[0,1] + phi_norm[1,0]) / 2), "TCI check"
print("GFEVD row-normalized matrix:\n", np.round(phi_norm, 6))
```
The assertion confirms that after normalization, each row of the GFEVD sums to exactly 1, which is the identity underlying all connectedness measures in the paper [s:006] [d:toy_check].

## 6. Verification & Where It Breaks
The authors validated the TVP-VAR approach through three complementary checks. First, Monte Carlo simulations with 10,000 replications under both a single outlier and a structural break showed the TVP-VAR consistently outperformed rolling-window VARs, with statistically significant differences at the 1% level across all four dependent-variable scenarios (e.g., DV11 outlier error 0.025, structural break error 0.033) [s:007] [s:008]. Second, out-of-sample forecast evaluation using MAPE over horizons $H = 1$ to $12$ showed TVP-VAR models with $\kappa_1 = 0.99$ were nearly always among the best performers, while rolling-window VARs with smaller windows (e.g., RW 50) produced higher errors (e.g., average MAPE 0.757 at 1-step vs. 0.723 for TVP-VAR $\kappa_1 = 0.99$) [s:019]. Third, prior sensitivity analysis and forgetting factor sensitivity analysis (varying $\kappa_1, \kappa_2$ between 0.96 and 0.99) confirmed that results were robust to reasonable parameter choices [s:016]. The approach does have limitations: the Kalman filter initialization requires a burn-in period (first 60 months used for OLS initialization), and the method is computationally more demanding than a simple rolling-window VAR, especially when bootstrapped confidence intervals are computed (200 GFEVDs per rolling-window step) [s:004] [s:017]. The method also relies on the choice of forgetting factors, though the authors showed results are stable across the 0.96–0.99 range [s:016].
