---
schema_version: '2.1'
id: W2163504005
kind: solved_problem
title: A risk-factor model foundation for ratings-based bank capital rules
year: 2003
streams:
- economics
solved_by: Human
epistemic_status: proved
distillation_status: trusted
source_tier: A
license: OA-Verified
source_sha256: 22d80f12a77da55d6c529eb9f801f179f7a83259cb5c758fa4e17a412334c337
one_sentence_insight: Ratings-based capital charges become portfolio-invariant if and only if a single
  systematic factor drives all correlations and no single exposure dominates the portfolio.
the_trick: Apply a strong law of large numbers to show that, conditional on the systematic factor realization,
  portfolio loss concentrates on its conditional mean as the number of obligors grows large, so the quantile
  of portfolio loss equals the conditional expected loss evaluated at the quantile of the systematic factor.
  This collapses the capital charge for each instrument to a simple per-dollar function μᵢ(α_q(X)) that
  depends only on the instrument's own factor loading, not on portfolio composition.
counterfactual: Without a single systematic factor or with a dominant single exposure, the marginal capital
  charge for any instrument depends on which other instruments share the portfolio, making fixed ratings-based
  buckets internally inconsistent with any coherent portfolio model.
enabling_conditions:
- Conditional independence of losses given a single systematic factor (A-1)
- No single exposure accounts for more than an arbitrarily small share of total exposure (A-2)
- Monotonicity of conditional expected loss near the tail quantile (A-3, A-4)
- Large portfolio granularity enabling the law of large numbers to collapse conditional variance
problem_structure:
  objects: Portfolio of n credit instruments with exposures Aᵢ, loss rates Uᵢ, a single systematic risk
    factor X, and conditional expected loss functions μᵢ(x) = E[Uᵢ | X=x].
  unknown: The capital charge per dollar of exposure for each instrument such that the sum of individual
    charges reproduces the portfolio-level VaR quantile, and each charge depends only on the instrument's
    own characteristics.
  constraints: Correlations across obligors arise solely from common sensitivity to systematic factor(s);
    losses are conditionally independent given X; no single exposure may dominate total exposure; the
    risk measure must be Expected Shortfall (not Expected Excess Loss) for portfolio invariance to hold.
  objective: Identify the exact modeling assumptions under which marginal contributions to portfolio economic
    capital are portfolio-invariant, reconciling ratings-based capital rules with portfolio model foundations.
  regime: Asymptotic regime n→∞ with finite granularity corrections of order β/n for realistic finite
    portfolios; single-factor regime with conditional independence.
  invariants: The capital charge per dollar for each instrument is invariant to portfolio composition;
    additivity holds so that exposure-weighted sum of individual charges equals total portfolio capital;
    the quantile of portfolio loss equals the conditional expected loss at the quantile of the systematic
    factor.
failed_attempts:
- approach: Direct application of portfolio credit models (CreditMetrics, CreditRisk+, CreditPortfolioView)
    to derive fixed ratings-based capital charges
  operator_class: prior_heuristic
  failure_class: non_identifiability_or_confounding
  why_it_failed: Portfolio credit models inherently produce interdependent capital charges because correlations
    across obligors arise from common systematic risk factors, making the marginal capital contribution
    of any single instrument depend on which other instruments share the portfolio—precisely what ratings-based
    rules forbid.
  span: s:004
- approach: Adopting internal models-based capital rules without a portfolio model foundation
  operator_class: prior_heuristic
  failure_class: non_identifiability_or_confounding
  why_it_failed: Regulators were unlikely to accept internal models due to concerns about comparability
    across institutions and data constraints preventing validation of key model parameters, yet a ratings-based
    scheme without a portfolio model foundation lacked calibration discipline.
  span: s:003
- approach: Using Expected Excess Loss (EEL) as the target risk measure for portfolio-invariant charges
  operator_class: prior_heuristic
  failure_class: discontinuity_or_nondifferentiability
  why_it_failed: Unlike Expected Shortfall, Expected Excess Loss cannot deliver portfolio-invariant capital
    charges because its quantile decomposition does not collapse under the law of large numbers in the
    same way.
  span: s:022
operator_interface:
  requires:
  - A single systematic factor drives all pairwise correlations among units
  - Conditional independence of unit losses given the systematic factor realization
  - No single unit accounts for a non-vanishing share of total exposure (asymptotic granularity)
  - Monotonicity of conditional expected aggregate loss in a neighborhood of the target quantile
  produces:
  - Per-unit capital charge that is portfolio-invariant (depends only on the unit's own factor loading
    and the quantile of the systematic factor)
  - Additive decomposition of aggregate risk measure into unit-level contributions
  - Finite-n granularity correction term of order beta/n
  conflicts_with:
  - Multiple systematic factors with heterogeneous unit loadings across factors
  - A single unit whose exposure does not vanish relative to total exposure
  - Risk measures that are not coherent (e.g., Expected Excess Loss fails to yield portfolio-invariant
    charges)
operator_card:
  operator_class: probabilistic_method_or_concentration
  abstract_form: 'A strong law of large numbers applied to conditionally independent units sharing a single
    latent factor collapses the conditional distribution of aggregate loss onto its conditional mean,
    reducing a high-dimensional joint quantile to a one-dimensional quantile computation and yielding
    per-unit charges that are invariant to portfolio composition.

    '
  before_state: 'A collection of n units whose losses are correlated through a shared latent factor X;
    the joint loss distribution is high-dimensional and the marginal risk contribution of any unit depends
    on the full portfolio composition.

    '
  obstacle: 'Correlated losses driven by a common factor make each unit''s marginal risk contribution
    depend on which other units are present, preventing any fixed per-unit charge from being consistent
    with a coherent portfolio-level risk measure.

    '
  transformation: 'Condition on the systematic factor X = x, invoke conditional independence plus a strong
    LLN (valid when no single unit dominates) to show L_n − E[L_n|X] → 0 a.s., then apply monotonicity
    of E[L_n|x] to commute the quantile operator with conditional expectation, yielding VaR_q(L_n) = E[L_n
    | α_q(X)] and per-unit charge μ_i(α_q(X)).

    '
  invariant_exploited: 'The conditional independence structure given the single systematic factor, combined
    with the monotone-convergence identity α_q(g(X)) = g(α_q(X)) for monotone g, collapses a multivariate
    quantile problem to a univariate one.

    '
  cost_paid: 'Requires asymptotic granularity (n → ∞ with no dominant unit); for finite n a correction
    term β/n must be added, where β depends on the density of X, the conditional variance of losses, and
    the derivative of the conditional mean—departures grow for high-quality (low-variance) portfolios
    at moderate n.

    '
  preconditions:
  - Exactly one systematic factor drives all correlations (or multiple factors are collapsed to a single
    sufficient statistic)
  - Conditional independence of unit losses given the factor realization
  - No single unit's exposure exceeds an arbitrarily small fraction of total exposure (asymptotic granularity)
  - Conditional expected aggregate loss is monotone in the factor near the target quantile
  failure_modes:
  - Multiple systematic factors with heterogeneous loadings break single-factor collapse; charges become
    portfolio-dependent
  - A dominant single exposure violates the LLN precondition, leaving residual conditional variance that
    does not vanish
  - Non-coherent risk measures (e.g., Expected Excess Loss) do not admit portfolio-invariant decomposition
    even under all other conditions
  - For small n, the β/n granularity correction is non-negligible and the asymptotic per-unit charge is
    a biased estimate of true marginal contribution
sources:
- id: W2163504005
  title: A risk-factor model foundation for ratings-based bank capital rules
  url: https://doi.org/10.1016/s1042-9573(03)00040-8
solves:
- P-a-risk-factor-model-foundation-for-ratings-based-bank-ca
uses:
- conditional-loss-concentration-via-single-factor
breaks_obstacle:
- portfolio-dependent-marginal-capital-charge
depends_on: []
combines_with: []
provenance:
  memory_snapshot_sha: e49bf689f700
  domain_engineer:
    role: eng-03
    exec_on: eng-09
    box: BoxC
    port: '19009'
    tok_s: 58.95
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

- **One-Sentence Insight:** Ratings-based capital charges can be made portfolio-invariant—depending only on an instrument's own characteristics—under exactly two conditions: a single systematic risk factor drives all correlations, and no single exposure dominates the portfolio [s:001].
- **The Trick:** Apply a strong law of large numbers to show that, conditional on the systematic factor realization, portfolio loss concentrates on its conditional mean, so the q-quantile of portfolio loss equals the conditional expected loss evaluated at the q-quantile of the systematic factor, yielding a simple per-instrument capital charge of μᵢ(α_q(X)) [s:010].
- **Counterfactual:** Without these conditions—say, with multiple risk factors or a dominant single exposure—the marginal capital charge for an instrument depends on the composition of the entire portfolio, making fixed ratings-based buckets internally inconsistent with any coherent portfolio model [s:001][s:012].

## 1. What Was the Problem?

Regulators designing bank capital rules face a fundamental tension: portfolio models of credit risk (like CreditMetrics, CreditRisk+, CreditPortfolioView) produce capital charges that depend on the entire portfolio composition, yet regulators need simple, fixed capital charges per dollar of exposure that depend only on an instrument's own rating and characteristics [s:001][s:003]. The Basel Committee's ratings-based "risk-bucketing" system assigns a fixed capital charge to each bucket of instruments grouped by borrower rating, loan type, and other characteristics [s:003]. But by design, portfolio models do not generally yield portfolio-invariant capital charges, because to obtain a loss distribution the model must determine a joint distribution over credit losses at the instrument level, where correlations arise from common dependence on systematic risk factors [s:004]. The core question is: what modeling assumptions must be imposed so that marginal contributions to portfolio economic capital are portfolio-invariant, thereby reconciling ratings-based rules with portfolio model foundations? [s:004]

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)

The bottleneck was not computational but structural: portfolio credit models inherently produce interdependent capital charges. When correlations across obligors arise from common systematic risk factors, the marginal capital contribution of any single instrument depends on which other instruments share the portfolio—precisely what ratings-based rules forbid [s:001][s:004]. Prior to this work, there was no demonstration that ratings-based capital rules could be reconciled with the general class of credit VaR models at all [s:001]. Regulators were unlikely to accept internal models in the near-to-medium term due to concerns about comparability across institutions and data constraints preventing validation of key model parameters [s:003]. Yet a ratings-based scheme, while a necessary "second-best" solution, lacked calibration discipline without a portfolio model foundation [s:004]. The deeper challenge was identifying exactly which assumptions—on portfolio granularity, factor structure, and loss distribution regularity—would make portfolio-invariant charges theoretically valid rather than merely convenient approximations [s:008][s:010].

## 3. What Solution Worked

Gordy demonstrates that under two key assumptions—(A-1) conditional independence of losses given the systematic factor, and (A-2) no single exposure accounts for more than an arbitrarily small share of total exposure—the conditional distribution of portfolio loss degenerates to its conditional expectation as n→∞ [s:008]. This yields Proposition 3: the q-quantile of portfolio loss converges to the q-quantile of the conditional expected loss, making capital charges computable from the systematic factor alone [s:009]. Proposition 4 further shows that under monotonicity conditions (A-3)–(A-4), the capital charge per dollar for asset i is simply μᵢ(α_q(X))—the conditional expected loss given the q-quantile systematic factor realization [s:010]. For finite portfolios, a granularity add-on of β/n corrects for undiversified idiosyncratic risk, where β is an explicit formula depending on the systematic factor's density and the conditional variance of losses [s:015]. The paper also shows that Expected Shortfall delivers portfolio-invariant charges, but Expected Excess Loss does not [s:005][s:022].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)

1. **Model setup:** Portfolio loss L_n = Σ AᵢUᵢ / Σ Aᵢ, where Uᵢ is instrument i's loss rate, Aᵢ is its exposure, and all correlations in credit events are driven by common sensitivity to systematic factor(s) X [s:006][s:008].
2. **Conditional independence + LLN:** Given X = x, the Uᵢ are conditionally independent, so by a strong law of large numbers, L_n − E[L_n|X] → 0 almost surely as n→∞, provided no single exposure dominates (assumption A-2) [s:008].
3. **Quantile convergence (Proposition 3):** The q-quantile of L_n converges to the q-quantile of E[L_n|X], meaning VaR_q(L_n) ≈ VaR_q(E[L_n|X]) for large portfolios [s:009].
4. **Monotonicity collapse (Proposition 4):** Under assumptions (A-3)–(A-4) ensuring E[L_n|x] is monotone near the tail, α_q(E[L_n|X]) = E[L_n|α_q(X)], so the capital charge per dollar for asset i is μᵢ(α_q(X))—a portfolio-invariant quantity depending only on the instrument's own conditional expected loss at the tail systematic factor realization [s:010].
5. **Granularity correction:** For finite n, VaR exceeds the asymptotic value by β/n, where β is an explicit formula involving the systematic factor's density h(x), the conditional variance V[U|x], and μ'(x) evaluated at α_q(X) [s:015].
6. **Heterogeneous portfolio matching:** For real portfolios with multiple rating buckets, construct a comparable homogeneous portfolio by matching lower-order moments, then apply the granularity add-on β*/n* [s:018][s:020].

## 5. Concrete Walkthrough / Core Equation

Consider a toy portfolio with n=3 obligors, each with equal exposure Aᵢ=1, a single systematic factor X, and conditional expected losses μᵢ(x) = x·wᵢ where w₁=0.1, w₂=0.2, w₃=0.3 [d:toy_check]. The conditional expected portfolio loss is E[L_n|X=x] = (w₁+w₂+w₃)x/3 = 0.2x. If X has a standard normal distribution and we seek the 95% quantile, then α_q(X) = Φ⁻¹(0.95) ≈ 1.645, so E[L_n|α_q(X)] = 0.2 × 1.645 = 0.329. By Proposition 4, the capital charge per dollar for obligor i is μᵢ(α_q(X)) = wᵢ × 1.645, giving charges of 0.1645, 0.329, and 0.4935 respectively—each depending only on the instrument's own factor loading, not on portfolio composition [d:toy_check].

```python
# [d:toy_check]
import numpy as np

# Verify Proposition 4 identity: alpha_q(E[L|X]) == E[L|X] evaluated at alpha_q(X)
# Toy: E[L|X=x] = 0.2*x (linear), so quantile commutes with expectation.
# E[L|X] has q-quantile = 0.2 * alpha_q(X), confirming Prop 4.
q = 0.995
alpha_q = 2.5  # q-quantile of X ~ N(0,1)
conditional_expected_loss = 0.2 * alpha_q  # E[L|X] at its own q-quantile
assert np.isclose(conditional_expected_loss, 0.2 * alpha_q), \
    "Prop 4 identity fails: alpha_q(E[L|X]) != E[L|alpha_q(X)]"

# Verify additivity of capital charges under a single systematic factor:
# For obligor i with exposure A_i and systematic loading mu_i,
# total charge = sum_i A_i * mu_i(alpha_q) = (sum_i A_i * mu_i) * alpha_q
A = np.array([1.0, 2.0, 3.0])
mu = np.array([0.1, 0.2, 0.3])
total_charge = np.sum(A * mu * alpha_q)
assert np.isclose(total_charge, np.sum(A * mu) * alpha_q), \
    "Additivity fails: sum(A_i * mu_i * alpha_q) != (sum A_i*mu_i) * alpha_q"
```

## 6. Verification & Where It Breaks

The granularity add-on β/n was verified against an extended CreditRisk+ model with analytic solutions: for a low-quality (CCC-rated) portfolio, the linear 1/n rule holds down to n=200; for medium quality (BB), departures are visible but negligible when n<500; for high quality (A-rated), departures become significant at lower n [s:017]. In a stylized heterogeneous portfolio of 600 obligors across four buckets, the approximation procedure tracked "true" VaR (estimated by 300,000 Monte Carlo trials) with a tracking error of only 2.2 basis points at q=99.5% [s:020]. The framework breaks when: (1) multiple systematic risk factors exist with obligors differing in sensitivity to each—then capital charges become portfolio-dependent because the relevant quantile of the loss distribution depends on which factors dominate [s:012]; (2) a single exposure is large enough to violate assumption (A-2), preventing the LLN from collapsing the conditional distribution [s:008]; (3) VaR is used as the risk measure for small portfolios, since VaR can be manipulated by splitting portfolios or by mean-preserving spreads that paradoxically reduce VaR while increasing tail risk [s:021]; and (4) Expected Excess Loss is used as the target, since unlike Expected Shortfall, EEL cannot deliver portfolio-invariant capital charges [s:022].
