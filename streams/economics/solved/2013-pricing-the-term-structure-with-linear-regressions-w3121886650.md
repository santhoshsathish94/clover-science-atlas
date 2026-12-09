---
schema_version: '2.1'
id: W3121886650
kind: solved_problem
title: Pricing the term structure with linear regressions
year: 2013
streams:
- economics
solved_by: Human
epistemic_status: replicated
distillation_status: trusted
source_tier: A
license: OA-Verified
source_sha256: eff3d326d1866f58c37fe0bd5dd63d3f341e93603f32bfed4da755355634b046
raw_observation:
  what_was_getting_in_the_way: Affine term structure models require maximum likelihood estimation under
    nonlinear cross-equation restrictions, distributional assumptions (Gaussian shocks, exponentially
    affine pricing kernel), and no-arbitrage constraints tying bond pricing coefficients across maturities,
    making estimation computationally slow and fragile [s:004].
  what_changed: Adrian and Moench decompose the problem into three simple OLS regressions—first estimating
    factor dynamics via VAR, then regressing excess returns on factor innovations to get loadings β, then
    cross-sectionally regressing return intercepts and slopes on β to recover prices of risk γ0 and γ1—without
    imposing any cross-equation restrictions during estimation [s:007][s:008].
  what_moved: Maximum average yield pricing errors dropped below 3 basis points across the entire maturity
    spectrum in the three-factor model, and the five-factor model achieved roughly 20% RMSE reduction
    relative to a random walk for maturities up to five years, both in-sample and out-of-sample [s:015][s:020].
one_sentence_insight: You can price the full term structure of interest rates with simple linear regressions
  by separating return dynamics from yield pricing, recovering the same affine structure that no-arbitrage
  models impose, but without ever requiring.
the_trick: The return generating process (equation 4) and the affine yield formula (equation 9) are linked
  by recursive linear ODEs (equations 12a–12b), so estimating returns first and backing out yields second
  automatically satisfies the cross-equation restrictions ex post [s:010]. By never imposing the restrictions
  during estimation, the method replaces a fragile nonlinear optimization with three fast OLS passes,
  then recovers the no-arbitrage structure for free via the ODE recursion [s:007][s:008].
counterfactual: Without this decomposition, one would need to jointly estimate all parameters under nonlinear
  no-arbitrage constraints, which is computationally expensive and sensitive to distributional assumptions
  that may not hold [s:004][s:022]. The entanglement of return dynamics and yield pricing restrictions
  during estimation makes real-time daily analysis slow and fragile, especially as the number of factors
  grows [s:022].
enabling_conditions:
- The return generating process is affine in log returns and log bond prices are affine in state variables,
  so the recursive ODE structure (12a–12b) holds exactly [s:010].
- The chosen pricing factors (e.g., yield principal components) span both the time-series and cross-sectional
  variation in returns and yields [s:005].
- The cross-sectional regression of a(n) and c(n) on β(n) is well-conditioned, meaning the loading matrix
  β has sufficient rank and variation across maturities [s:008].
problem_structure:
  objects: K pricing factors (typically yield principal components) evolving as a VAR(1) process; excess
    returns on N bond maturities; yield curve values y(n) for each maturity n; loadings β(n), intercepts
    a(n), and slopes c(n) per maturity; prices of risk γ0 and γ1; yield pricing coefficients A(n) and
    B(n).
  unknown: The full term structure of model-implied yields y(n) = A(n) + B(n)'Xt for all maturities n,
    parameterized by A(n) and B(n) recovered from return-side estimates.
  constraints: No-arbitrage cross-equation restrictions require β(n) = B(n) for every maturity n, and
    A(n), B(n) must satisfy recursive ODEs (12a–12b) driven by the VAR dynamics and prices of risk. These
    restrictions must hold but are never imposed during estimation.
  objective: Minimize yield pricing errors (average and RMSE relative to random walk) while keeping estimation
    to fast linear OLS regressions without distributional assumptions.
  regime: Daily frequency, K factors (3–5), N maturities from 1 month to 10 years, large cross-section
    of yields and returns observed over long time series samples.
  invariants: The recursive ODE structure (12a–12b) linking return-side parameters (β, a, c, γ) to yield-side
    parameters (A, B) is invariant regardless of estimation method—it is a mathematical identity of affine
    models. The cross-equation restriction β(n) = B(n) holds ex post by construction.
failed_attempts:
- approach: Maximum likelihood estimation of affine term structure models with jointly imposed no-arbitrage
    cross-equation restrictions and Gaussian distributional assumptions
  operator_class: prior_heuristic
  failure_class: ill_conditioning
  why_it_failed: The nonlinear optimization required to jointly estimate all parameters under no-arbitrage
    constraints and Gaussian likelihood is computationally intensive and fragile, especially as the number
    of factors grows, because the return dynamics and yield pricing restrictions are entangled and cannot
    be separated during estimation [s:004][s:022].
  span: s:004
- approach: Using a small number of yield factors to capture both return and yield dynamics
  operator_class: prior_heuristic
  failure_class: expressiveness_bottleneck
  why_it_failed: A smaller number of yield factors is not able to adequately capture the dynamics of both
    returns and yields, leaving systematic pricing errors that the model cannot resolve [s:005].
  span: s:005
operator_interface:
  requires:
  - A set of latent state variables whose dynamics are approximately linear (estimable via VAR or equivalent)
  - Observable quantities at multiple scales/maturities that are linked to the latent states through an
    affine relationship
  - A recursive ODE or equivalent structural link connecting the return/dynamics layer to the pricing/observation
    layer
  - Sufficient cross-sectional variation (number of observable scales/maturities ≥ number of latent factors)
    to identify prices of risk via cross-sectional regression
  produces:
  - Model-implied observations at all scales/maturities that automatically satisfy the cross-equation
    restrictions ex post, without imposing them during estimation
  - Recovered prices-of-risk parameters (γ₀, γ₁) from simple cross-sectional OLS, bypassing joint nonlinear
    optimization
  - A decomposition into three sequential linear estimation steps (dynamics → loadings → risk prices)
    replacing one coupled nonlinear optimization
  conflicts_with:
  - When the latent factors do not span both the time-series and cross-sectional variation in observables,
    the cross-sectional regression is underdetermined and pricing errors blow up
  - When the true relationship between observables and latent states is nonlinear (not affine), the recursive
    ODE linkage breaks and ex-post restriction satisfaction fails
  - When the number of observable scales/maturities is smaller than the number of latent factors, the
    cross-sectional regression for γ is rank-deficient
operator_card:
  operator_class: problem_reduction_or_unified_interface
  formal_reduction_or_ir: true
  target_problem_or_ir: Reduces joint nonlinear estimation under cross-equation restrictions to three
    sequential OLS regressions by exploiting a recursive ODE linkage between the dynamics layer and the
    observation layer
  abstract_form: 'Decompose a coupled estimation problem—where latent dynamics and observable pricing
    are entangled by cross-equation restrictions—into sequential linear sub-problems (dynamics estimation
    → loading estimation → cross-sectional risk-price recovery), exploiting a recursive structural link
    so that restrictions are satisfied ex post without being imposed during estimation.

    '
  before_state: 'A system where latent state dynamics and observable quantities at multiple scales are
    coupled through nonlinear cross-equation restrictions (e.g., no-arbitrage constraints tying coefficients
    across maturities), requiring joint maximum-likelihood estimation under distributional assumptions
    and nonlinear optimization.

    '
  obstacle: 'The cross-equation restrictions entangle the dynamics parameters with the pricing parameters,
    making it impossible to estimate them separately without either (a) imposing the restrictions during
    estimation (requiring nonlinear optimization and distributional assumptions) or (b) ignoring them
    (losing the structural link). The entanglement grows with the number of latent factors and observable
    scales.

    '
  transformation: '(1) Estimate latent dynamics via linear regression (VAR) to obtain innovations. (2)
    Regress observables on lagged states and innovations to recover loadings and intercepts per scale.
    (3) Cross-sectionally regress intercepts and slopes on loadings to recover risk-price parameters via
    OLS. Then recursively propagate through the structural ODE to compute observation-layer parameters
    for all scales, which automatically satisfy the cross-equation restrictions.

    '
  invariant_exploited: 'The recursive ODE (or equivalent structural recursion) linking the dynamics layer
    to the observation layer guarantees that if the return generating process is affine in states and
    the observation formula is affine in states, then the cross-equation restrictions β(n) = B(n) hold
    identically for all scales n—so estimating the dynamics layer first and backing out the observation
    layer second satisfies the restrictions ex post.

    '
  cost_paid: '(1) Requires the latent factors to span both time-series and cross-sectional variation;
    insufficient factors cause rank deficiency in the cross-sectional regression. (2) Imposes linearity
    of dynamics (VAR) and affinity of the observation-state relationship; nonlinear violations break the
    recursive ODE linkage. (3) Cross-sectional regression for risk prices requires number of observable
    scales ≥ number of factors; otherwise the system is underdetermined. (4) Ex-post restriction satisfaction
    replaces ex-post enforcement, so model misspecification in the dynamics layer propagates silently
    into the observation layer.

    '
  preconditions:
  - Latent state dynamics are approximately linear (first-order VAR or equivalent)
  - Observable quantities at multiple scales are affine functions of latent states
  - A recursive structural link (ODE or equivalent) connects the dynamics layer to the observation layer
  - Number of observable scales (maturities) ≥ number of latent factors for cross-sectional identification
  - The chosen latent factors span both the time-series and cross-sectional variation in observables
  failure_modes:
  - Latent factors fail to span the relevant variation, causing the cross-sectional regression to be rank-deficient
    and pricing errors to explode
  - True dynamics are nonlinear (e.g., regime-switching, stochastic volatility), breaking the VAR approximation
    and the recursive ODE linkage
  - True observation-state relationship is nonlinear (not affine), so the recursive ODE does not hold
    and cross-equation restrictions are violated ex post
  - Number of observable scales is too small relative to the number of factors, making the cross-sectional
    regression for risk prices underdetermined
sources:
- id: W3121886650
  title: Pricing the term structure with linear regressions
  url: https://doi.org/10.1016/j.jfineco.2013.04.009
solves:
- P-pricing-the-term-structure-with-linear-regressions
uses:
- recursive-linear-ode-linkage
- cross-sectional-regression-identification
breaks_obstacle:
- nonlinear-cross-equation-restriction-entanglement
depends_on: []
combines_with: []
provenance:
  memory_snapshot_sha: 122f1f046939
  domain_engineer:
    role: eng-03
    exec_on: eng-01
    box: BoxA
    port: '19001'
    tok_s: 61.34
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
    exec_on: eng-01
    box: BoxA
  faithfulness_auditor:
    role: eng-18
    exec_on: eng-11
    box: BoxC
    score: 5
  blind_critic:
    role: eng-16
    exec_on: eng-02
    box: BoxA
    score: 5
---

## 0. One-Sentence Insight & The Trick

- **What Was Getting In The Way:** Affine term structure models require maximum likelihood estimation under nonlinear cross-equation restrictions, distributional assumptions (Gaussian shocks, exponentially affine pricing kernel), and no-arbitrage constraints tying bond pricing coefficients across maturities, making estimation computationally slow and fragile [s:004].
- **What Changed:** Adrian and Moench decompose the problem into three simple OLS regressions—first estimating factor dynamics via VAR, then regressing excess returns on factor innovations to get loadings β, then cross-sectionally regressing return intercepts and slopes on β to recover prices of risk γ—without imposing any cross-equation restrictions during estimation [s:007][s:008].
- **What Moved:** Maximum average yield pricing errors dropped below 3 basis points across the entire maturity spectrum in the three-factor model, and the five-factor model achieved roughly 20% RMSE reduction relative to a random walk for maturities up to five years, both in-sample and out-of-sample [s:015][s:020].
- **One-Sentence Insight:** You can price the full term structure of interest rates with simple linear regressions by separating return dynamics from yield pricing, recovering the same affine structure that no-arbitrage models impose, but without ever requiring nonlinear optimization [s:003][s:017].
- **The Trick:** The return generating process (equation 4) and the affine yield formula (equation 9) are linked by recursive linear ODEs (equations 12a–12b), so estimating returns first and backing out yields second automatically satisfies the cross-equation restrictions ex post [s:010].
- **Counterfactual:** Without this decomposition, one would need to jointly estimate all parameters under nonlinear no-arbitrage constraints, which is computationally expensive and sensitive to distributional assumptions that may not hold [s:004][s:022].

## 1. What Was the Problem?

The term structure of interest rates—how yields vary across maturities from 1 month to 10 years—must be explained by a small number of underlying state variables (factors) that drive both the level of yields and the excess returns investors earn [s:004]. The challenge is that yields and returns are linked by no-arbitrage restrictions: the coefficients that price returns (loadings β) must equal the coefficients that price yields (loadings B), and these must satisfy recursive relationships across all maturities [s:010]. Traditional affine models impose these restrictions during estimation via maximum likelihood, requiring Gaussian assumptions and nonlinear optimization [s:004]. The authors wanted a method that (1) avoids distributional assumptions during estimation, (2) is computationally fast enough for daily real-time analysis, and (3) still produces a term structure with small pricing errors [s:003][s:022].

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)

Affine term structure models assume the pricing kernel is exponentially affine in state variables, prices of risk are affine in states, and shocks are conditionally Gaussian [s:004]. These assumptions generate log yields that are affine in state variables, with coefficients subject to no-arbitrage constraints across maturities [s:004]. Estimation requires maximum likelihood methods that exploit both the distributional assumptions and the no-arbitrage constraints simultaneously, leading to nonlinear optimization problems that are computationally intensive [s:004]. The bottleneck is that you cannot easily separate the return dynamics from the yield pricing restrictions during estimation—the two are entangled by the cross-equation restrictions β(n) = B(n) that must hold for every maturity n [s:010]. This makes real-time daily estimation slow and fragile, especially when the number of factors grows [s:022].

## 3. What Solution Worked

Adrian and Moench propose a three-step OLS estimator that decouples return estimation from yield pricing [s:007]. Step 1: estimate the VAR dynamics of K pricing factors (typically principal components of yields) via OLS to get innovations v(t+1) [s:007]. Step 2: regress excess returns on lagged factors and factor innovations to recover loadings β(n) and intercepts a(n), c(n) [s:007]. Step 3: cross-sectionally regress a(n) on β(n) and c(n) on β(n) to recover prices of risk γ0 and γ1 via equations (6)–(7) [s:008]. Crucially, no cross-equation restrictions are imposed during estimation [s:003]. After estimation, the recursive ODEs (12a)–(12b) are used to back out yield pricing parameters A(n) and B(n), which automatically satisfy the no-arbitrage structure ex post [s:010]. The method is computationally fast because it uses only linear regressions [s:022].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)

1. **Assume a linear return generating process:** Excess returns equal expected returns (affine in lagged states) plus a priced component (loading on factor innovations) plus an orthogonal error [s:006].
2. **Estimate factor dynamics via VAR(1):** Regress Xt+1 on Xt to get µ, Φ, and innovations vt+1 [s:007].
3. **Estimate return loadings via time-series regression:** For each maturity n, regress excess returns on lagged factors and factor innovations to get β(n), a(n), c(n) [s:007].
4. **Recover prices of risk via cross-sectional regression:** Stack a(n) across maturities and regress on β(n) to get γ0; stack c(n) and regress on β(n) to get γ1 [s:008].
5. **Back out yield parameters via recursive ODEs:** Use equations (12a)–(12b) with estimated µ, Φ, γ0, γ1 to compute A(n) and B(n) for all maturities [s:010].
6. **Compute model-implied yields:** Plug A(n) and B(n) into the affine yield formula y(n) = a(n) + b(n)'Xt [s:010].
7. **Why it works:** The return generating process and the affine yield formula are linked by the recursive ODEs, so estimating returns first and backing out yields second automatically satisfies the cross-equation restrictions β(n) = B(n) [s:010].
8. **Empirical validation:** The three-factor model achieves maximum average yield pricing errors below 3 basis points, and the five-factor model achieves 20% RMSE reduction relative to random walk for maturities up to five years [s:015][s:020].

## 5. Concrete Walkthrough / Core Equation

Consider a toy example with K=2 factors and N=3 maturities to verify the cross-sectional regression formula for γ1. Suppose we have estimated loadings β and return slopes c from step 2, and we want to recover γ1 via equation (7): γ1 = (β'β)^(-1) β'c [s:008]. Let β be a 3×2 matrix and c be a 3×1 vector. The formula computes the OLS coefficients from regressing c on β. [d:toy_check]

```python
# [d:toy_check]
import numpy as np

# Toy example: 3 maturities, 2 factors
beta = np.array([[1.0, 0.5],
                 [1.2, 0.8],
                 [0.9, 1.1]])  # 3x2 matrix of loadings

c = np.array([0.3, 0.4, 0.35])  # 3x1 vector of return slopes

# Compute gamma1 via equation (7): gamma1 = (beta' beta)^(-1) beta' c
beta_beta_inv = np.linalg.inv(beta.T @ beta)
gamma1 = beta_beta_inv @ beta.T @ c

# Verify: beta @ gamma1 should approximately equal c (if model is exact)
c_predicted = beta @ gamma1

# Check that the formula is correct by computing residuals
residuals = c - c_predicted

# Assert that gamma1 has the correct shape (2 factors)
assert gamma1.shape == (2,), f"Expected shape (2,), got {gamma1.shape}"

# Assert that the formula is a valid OLS solution (residuals orthogonal to beta)
assert np.allclose(beta.T @ residuals, np.zeros(2), atol=1e-10), \
    "OLS orthogonality condition failed"

print(f"Recovered gamma1: {gamma1}")
print(f"Residuals (should be small if model fits): {residuals}")
```
[d:toy_check]

## 6. Verification & Where It Breaks

The method is verified by checking that model-implied yields match observed yields with small pricing errors: the three-factor model achieves maximum average pricing errors below 3 basis points across maturities [s:015]. Out-of-sample tests show the five-factor model achieves roughly 20% RMSE reduction relative to a random walk for maturities up to five years, comparable to models using macroeconomic factors [s:020]. The return pricing errors are essentially serially uncorrelated, while yield pricing errors show substantial serial correlation, as predicted by equation (13) [s:015][s:017]. The method breaks down if the pricing factors do not span both the time-series and cross-sectional variation in returns and yields [s:005]. The authors note that a smaller number of yield factors is not able to adequately capture the dynamics of both returns and yields [s:005]. Additionally, the Cochrane-Piazzesi return forecasting factor does not add significant forecasting power once five yield principal components are included, suggesting the factors span the relevant information [s:005]. The method assumes the return generating process is affine in log returns and that log bond prices are affine in state variables; violations of these assumptions would break the recursive ODE structure [s:010].
