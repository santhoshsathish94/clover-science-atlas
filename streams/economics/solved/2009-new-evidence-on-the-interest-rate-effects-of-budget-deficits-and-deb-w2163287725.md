---
schema_version: '2.1'
id: W2163287725
kind: solved_problem
title: New Evidence on the Interest Rate Effects of Budget Deficits and Debt
year: 2009
streams:
- economics
solved_by: Human
epistemic_status: replicated
distillation_status: trusted
source_tier: A
license: OA-Verified
source_sha256: 06f4a58f45ea5c41caa9654f6462544e5910f9a06cc18ee7b73810088c64ae84
raw_observation:
  what_was_getting_in_the_way: Automatic fiscal stabilizers raise deficits during recessions while monetary
    easing simultaneously lowers long-term interest rates, creating a spurious negative correlation between
    deficits and rates that masks the true positive partial effect of deficits on interest rates [s:002].
  what_changed: Laubach regressed expected future long-term interest rates (5–14 years ahead, extracted
    from the zero-coupon yield curve) on CBO and OMB five-year-ahead projections of the deficit-to-GDP
    and debt-to-GDP ratios, rather than on contemporaneous or actual deficit and debt figures [s:005].
  what_moved: A one percentage point increase in the projected deficit-to-GDP ratio was estimated to raise
    long-term interest rates by roughly 25 basis points, and a one percentage point increase in the projected
    debt-to-GDP ratio raised future rates by about 4 to 5 basis points, both statistically significant
    [s:003].
one_sentence_insight: Using forward-looking fiscal projections as the regressor cleanly separates the
  causal effect of fiscal policy on interest rates from the confounding influence of the business cycle
  and monetary policy [s:002].
the_trick: Replace contemporaneous deficit and debt data — which are entangled with the cycle — with long-horizon
  expected values published by CBO and OMB, which reflect market participants' forward-looking information
  about future fiscal policy [s:006]. By anchoring the dependent variable (forward interest rates 5–14
  years ahead) to the same future horizon as the fiscal projections, the regression aligns timing so that
  cyclical noise in today's deficit does not contaminate the estimated coefficient. Adding Ramsey-model
  controls for trend growth and risk aversion prevents omitted-variable bias from leaking into the fiscal
  coefficients.
counterfactual: Without this identification strategy, the negative cyclical correlation between deficits
  and rates would have led researchers to conclude that deficits lower interest rates, or to find ambiguous
  and imprecise estimates, as prior literature had [s:002]. The endogeneity problem — deficits, debt,
  and rates all driven by the same macro forces — would remain unsolved.
enabling_conditions:
- Availability of long-horizon (5-year-ahead) official fiscal projections from CBO and OMB that serve
  as credible proxies for market expectations
- Existence of a zero-coupon yield curve from which forward rates 5–14 years ahead can be cleanly extracted
- Theoretical scaffolding from the Ramsey model (r = σg + θ) identifying the correct non-fiscal controls
  (trend growth, risk aversion) to include
- Sufficient time-series length of overlapping projection vintages to support Newey-West inference with
  meaningful variation
problem_structure:
  objects: Expected future long-term nominal or real interest rates (forward rates 5–14 years ahead from
    the zero-coupon yield curve), projected deficit-to-GDP and debt-to-GDP ratios (CBO/OMB 5-year-ahead
    forecasts), trend growth projections, and equity premium (dividend share of national income).
  unknown: The causal partial effect (regression coefficients) of projected deficit-to-GDP and debt-to-GDP
    ratios on expected future long-term real interest rates, holding trend growth and risk aversion constant.
  constraints: Contemporaneous deficit and debt data are endogenous to the business cycle and monetary
    policy, so they cannot serve as regressors without bias. The Ramsey model imposes that trend growth
    and risk aversion must enter any interest rate regression. Fiscal projections must be forward-looking
    to break the cyclical confound.
  objective: Identify and estimate the causal, positive partial effect of fiscal deficits and debt on
    long-term interest rates, free from cyclical and monetary-policy confounds, and verify consistency
    with neoclassical growth model predictions.
  regime: U.S. post-war quarterly data with overlapping CBO/OMB projection vintages; sample robustness
    checked post-1987 (Volcker era). The problem lives in the regime where automatic stabilizers and monetary
    easing are active simultaneously.
  invariants: The Ramsey-model identity r = σg + θ holds across specifications, implying trend growth
    and risk aversion are always relevant controls. The sign of the deficit coefficient remains positive
    and large across all robustness checks (mid-year updates omitted, post-1987 subsample, nominal vs.
    real rates, instrumented equity premium, deficit decomposition).
failed_attempts:
- approach: Regressing interest rates on contemporaneous actual deficit and debt data
  operator_class: prior_heuristic
  failure_class: non_identifiability_or_confounding
  why_it_failed: Deficits, debt, and interest rates are all simultaneously determined by the business
    cycle, monetary policy, and other macroeconomic forces, making it nearly impossible to isolate the
    causal direction from deficits to rates [s:002].
  span: s:002
- approach: Using cyclically adjusted deficits or short-horizon forecasts as fiscal regressors
  operator_class: prior_heuristic
  failure_class: non_identifiability_or_confounding
  why_it_failed: These approaches still suffered from imprecision or failed to capture the forward-looking
    nature of interest rate determination, producing statistically significant but imprecise estimates
    ranging from 40 to 55 basis points per percentage point of deficit-to-GDP, or finding insignificant
    effects at longer maturities [s:004].
  span: s:004
- approach: Elmendorf-style regressions using DRI forecasts at maturities up to five years
  operator_class: prior_heuristic
  failure_class: non_identifiability_or_confounding
  why_it_failed: Elmendorf found statistically significant effects at maturities up to five years of about
    50 basis points, but effects on long-term interest rates were smaller and statistically insignificant,
    leaving the long-horizon fiscal effect unresolved [s:004].
  span: s:004
- approach: Omitting Ramsey-model controls for trend growth and risk aversion from the interest rate regression
  operator_class: prior_heuristic
  failure_class: non_identifiability_or_confounding
  why_it_failed: Without controlling for these non-fiscal determinants, fiscal variable coefficients could
    absorb spurious correlations driven by omitted growth or risk-premium variation, biasing the estimated
    fiscal effect [s:010].
  span: s:010
operator_interface:
  requires:
  - A confounding variable that drives both the original regressor and the outcome in opposite directions
  - A forward-looking proxy for the regressor that embeds market or agent expectations about future policy
  - A theoretical model specifying which non-target covariates must enter the regression alongside the
    proxy
  - Outcome variable observable at a horizon aligned with the proxy's forecast horizon
  produces:
  - An unbiased partial-effect estimate of the target regressor on the outcome, purged of the confounding
    channel
  - Coefficients robust to horizon alignment and to omission of mid-period data updates
  conflicts_with:
  - When no forward-looking proxy exists for the confounded regressor
  - When the confounding variable has no systematic cyclical or structural pattern (pure noise confound)
  - When the theoretical model omits key non-fiscal determinants, causing residual omitted-variable bias
operator_card:
  operator_class: causal_identification_or_iv
  abstract_form: 'Replace a contemporaneous regressor that is endogenously correlated with the outcome
    through a shared confounder with a forward-looking projection of that regressor, whose forecast horizon
    is aligned with the outcome''s horizon, thereby breaking the contemporaneous confounding channel while
    preserving the causal signal.

    '
  before_state: 'A regressor X and an outcome Y are both driven by a common confounder Z (e.g., a cyclical
    or structural force), producing a spurious correlation between X and Y that obscures or reverses the
    true partial effect of X on Y.

    '
  obstacle: 'Simultaneous determination: X, Y, and Z are jointly determined, so regressing Y on X yields
    a biased coefficient that conflates the causal effect with the confounding channel through Z.

    '
  transformation: 'Substitute X with X̂, a forward-looking projection of X generated by an external forecasting
    agent whose information set is not mechanically driven by the current phase of Z. Align the outcome
    Y at a horizon matching X̂''s forecast horizon. Augment the regression with theoretically motivated
    control variables derived from a structural model to absorb remaining non-target variance.

    '
  invariant_exploited: 'Temporal orthogonality: the forward-looking projection X̂ is uncorrelated with
    the contemporaneous realization of the confounder Z, because X̂ encodes expectations about a future
    period rather than the current state. This breaks the contemporaneous X–Z–Y confounding triangle without
    requiring an external instrument.

    '
  cost_paid: 'Forecast error in X̂ attenuates the estimated coefficient toward zero (classical measurement-error
    bias in reverse). The proxy''s horizon must be long enough to escape the confounder''s cycle but short
    enough that the forecast remains informative. Additional control variables consume degrees of freedom
    and require theoretical justification to avoid overfitting.

    '
  preconditions:
  - A forward-looking proxy for the endogenous regressor exists and is published by an agent whose information
    set is not mechanically tied to the current confounder state
  - The outcome is observable or extractable at a horizon aligned with the proxy's forecast horizon
  - A structural or theoretical model identifies which non-target covariates must be included to prevent
    omitted-variable bias
  - The confounder operates primarily through contemporaneous channels, not through persistent structural
    channels that also contaminate the forward-looking proxy
  failure_modes:
  - If the forward-looking proxy is itself contaminated by the confounder (e.g., the forecasting agent's
    projections are mechanically driven by the same cyclical force), the identification fails
  - If the confounder has a persistent structural component that propagates into the future horizon of
    the proxy, temporal orthogonality is violated
  - If the theoretical model for control variables is misspecified, residual omitted-variable bias remains
  - If the forecast horizon is too long, the proxy becomes too noisy and attenuation bias dominates
sources:
- id: W2163287725
  title: New Evidence on the Interest Rate Effects of Budget Deficits and Debt
  url: https://doi.org/10.1162/jeea.2009.7.4.858
solves:
- P-new-evidence-on-the-interest-rate-effects-of-budget-defi
uses:
- forward-looking-proxy-substitution-for-confounded-regressor
- theory-anchored-regressor-selection
breaks_obstacle:
- endogeneity-from-simultaneous-determination
depends_on: []
combines_with: []
provenance:
  memory_snapshot_sha: a7743cbef512
  domain_engineer:
    role: eng-03
    exec_on: eng-14
    box: BoxD
    port: '19014'
    tok_s: 71.63
  clarity_editor:
    role: eng-08
    exec_on: eng-02
    box: BoxA
  operator_normalizer:
    role: eng-10
    exec_on: eng-14
    box: BoxD
  intake_triage:
    role: eng-11
    exec_on: eng-14
    box: BoxD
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

- **What Was Getting In The Way:** Automatic fiscal stabilizers raise deficits during recessions while monetary easing simultaneously lowers long-term interest rates, creating a spurious negative correlation between deficits and rates that masks the true positive partial effect of deficits on interest rates [s:002].
- **What Changed:** Laubach regressed expected future long-term interest rates (forward rates 5 to 14 years ahead, extracted from the zero-coupon yield curve) on CBO and OMB five-year-ahead projections of the deficit-to-GDP and debt-to-GDP ratios, rather than on contemporaneous or actual deficit and debt figures [s:005][s:007].
- **What Moved:** A one percentage point increase in the projected deficit-to-GDP ratio was estimated to raise long-term interest rates by roughly 25 basis points, and a one percentage point increase in the projected debt-to-GDP ratio raised future rates by about 4 to 5 basis points, both statistically significant [s:003].
- **One-Sentence Insight:** Using forward-looking fiscal projections as the regressor cleanly separates the causal effect of fiscal policy on interest rates from the confounding influence of the business cycle and monetary policy [s:002].
- **The Trick:** Replace contemporaneous deficit and debt data — which are entangled with the cycle — with long-horizon expected values published by CBO and OMB, which reflect market participants' forward-looking information about future fiscal policy [s:006].
- **Counterfactual:** Without this identification strategy, the negative cyclical correlation between deficits and rates would have led researchers to conclude that deficits lower interest rates, or to find ambiguous and imprecise estimates, as prior literature had [s:002].

## 1. What Was the Problem?

The quantitative effects of government debt and deficits on long-term real interest rates were deeply contested, with economic theory offering different answers depending on assumptions about household planning horizons and whether deficits reflect spending changes or shifts in tax timing [s:002]. Empirical evidence was equally ambiguous because isolating the fiscal effect from other influences on interest rates — especially the business cycle — was extremely difficult [s:002]. The core identification problem was that automatic stabilizers cause deficits to rise during recessions, while the Federal Reserve simultaneously eases monetary policy, pushing long-term rates down [s:002]. This means deficits and interest rates could appear negatively correlated even if the true partial effect of deficits on rates is positive [s:002]. Prior empirical studies using actual deficit data or short-horizon forecasts produced results that were statistically significant but imprecise, ranging from 40 to 55 basis points per percentage point of deficit-to-GDP, or finding insignificant effects at longer maturities [s:004]. The paper needed a method that could cleanly separate the causal impact of fiscal policy on interest rates from all other confounding factors [s:002].

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)

The fundamental bottleneck was endogeneity: deficits, debt, and interest rates are all simultaneously determined by the business cycle, monetary policy, and other macroeconomic forces, making it nearly impossible to isolate the causal direction from deficits to rates [s:002]. Prior studies attempted to address this by using cyclically adjusted deficits or short-horizon forecasts, but these approaches still suffered from imprecision or failed to capture the forward-looking nature of interest rate determination [s:004]. For example, Elmendorf found statistically significant effects at maturities up to five years of about 50 basis points using DRI forecasts, but effects on long-term interest rates were smaller and statistically insignificant [s:004]. Canzoneri, Cumby, and Diba (2002) used 5-year-ahead and 10-year-ahead CBO projections of cumulative deficits and studied their effects on yield spreads, producing estimates of similar magnitude but considerably more precision than earlier work [s:004]. The key missing ingredient was a systematic regression framework that simultaneously controlled for trend growth and risk aversion — both theoretically important determinants of interest rates in the Ramsey model — while using long-horizon fiscal projections as the primary fiscal regressors [s:005]. Without controlling for these non-fiscal determinants, fiscal variable coefficients could absorb spurious correlations driven by omitted growth or risk-premium variation [s:010].

## 3. What Solution Worked

Laubach's solution was to regress expected future nominal or real interest rates — specifically forward rates 5 to 14 years ahead, extracted from the zero-coupon yield curve — on CBO and OMB five-year-ahead projections of the deficit-to-GDP ratio and the debt-to-GDP ratio, while also including trend growth (proxied by CBO's five-year-ahead real GDP growth projections) and the equity premium (as a proxy for risk aversion) as additional regressors [s:005][s:007]. The Ramsey model with CES utility provided the theoretical scaffolding: the real interest rate equals σg + θ, where g is trend growth, σ is relative risk aversion, and θ is the rate of time preference, implying that both growth and risk aversion should enter any interest rate regression [s:005]. The coefficient on the deficit-to-GDP ratio came out at 0.29 with a large t-statistic, meaning a one percentage point increase in the projected deficit-to-GDP ratio raises long-term rates by roughly 25 basis points [s:008]. The coefficient on the debt-to-GDP ratio was also highly significant, at about 4 to 5 basis points per percentage point [s:003]. Crucially, these estimates were robust: they survived omitting mid-year updates, restricting the sample to post-1987 data, using nominal instead of real rates, instrumenting the equity premium, and decomposing deficits into primary deficits and total outlays [s:008][s:009][s:010][s:011].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)

1. **Identify the confound:** The business cycle simultaneously drives deficits up (via automatic stabilizers) and interest rates down (via monetary easing), creating a spurious negative correlation that obscures the true positive effect of deficits on rates [s:002].
2. **Replace contemporaneous data with forward-looking projections:** Use CBO and OMB five-year-ahead projections of the deficit-to-GDP and debt-to-GDP ratios as regressors, because these projections reflect market participants' expectations about future fiscal policy and are not mechanically driven by the current phase of the cycle [s:005][s:006].
3. **Anchor the dependent variable far into the future:** Use forward interest rates 5 to 14 years ahead, extracted from the zero-coupon yield curve, so that the fiscal projections and the interest rate expectations are aligned in the same future horizon [s:007].
4. **Control for non-fiscal determinants of rates:** Include CBO's five-year-ahead trend growth projections and the equity premium (dividend share of national income) as regressors, consistent with the Ramsey model prediction that r = σg + θ [s:005][s:007].
5. **Estimate with Newey-West standard errors:** Apply heteroskedasticity and serial correlation corrections (lag truncation of 3 for CBO, 2 for OMB) to ensure valid inference [s:008].
6. **Verify robustness:** Confirm that results hold when omitting mid-year updates, restricting to post-1987 data, using nominal yields with inflation expectations, instrumenting the equity premium, or decomposing deficits into primary deficit and total outlays [s:008][s:009][s:010][s:011].
7. **Cross-check against theory:** Show that the estimated 25 basis point deficit effect is consistent with the 4-to-5 basis point debt effect under plausible assumptions about persistence and crowding out (c ≈ 0.6, k ≈ 2.5), using the neoclassical growth model's capital-output relationship [s:012][s:013].

## 5. Concrete Walkthrough / Core Equation

Consider a simplified version of the regression Laubach estimates: expected future real interest rate = β₁ × (projected deficit-to-GDP ratio) + β₂ × (projected debt-to-GDP ratio) + β₃ × (trend growth) + β₄ × (equity premium) + constant [s:005]. The key identity to verify is the consistency check between the deficit coefficient and the debt coefficient under the neoclassical growth model. Laubach shows that with k ≈ 2.5 (capital-output ratio) and c ≈ 0.6 (share of debt increase not offset by foreign capital inflows), a one percentage point increase in the debt-to-GDP ratio raises the real interest rate by about 2.1 basis points, which is "only half of the effect reported in the regressions" using the debt-to-GDP ratio [s:013]. The regression estimate for the debt-to-GDP coefficient is about 4 to 5 basis points per percentage point [s:003], and the deficit-to-GDP coefficient is 0.29 (roughly 25 basis points) [s:008]. [d:toy_check]

```python
# [d:toy_check]
import numpy as np

# Regression coefficient on deficit-to-GDP ratio from Table 2, CBO full sample
beta_deficit = 0.29  # [s:008]

# Regression coefficient on debt-to-GDP ratio: "about 4 to 5 basis points"
beta_debt_low_bps = 4.0   # [s:003]
beta_debt_high_bps = 5.0  # [s:003]

# Theoretical debt effect from neoclassical growth model cross-check
theoretical_debt_bps = 2.1  # [s:013]

# Verify: theoretical debt effect is "only half" the regression estimate
# (Laubach: "This is only half of the effect reported in the regressions")
midpoint_regression_bps = (beta_debt_low_bps + beta_debt_high_bps) / 2.0
ratio = theoretical_debt_bps / midpoint_regression_bps
assert 0.4 < ratio < 0.6, f"Ratio {ratio:.2f} should be ~0.5 per [s:013]"

# Verify: deficit coefficient is large and positive (0.29 per [s:008])
assert beta_deficit > 0.20, "Deficit coefficient should be ~0.29 per [s:008]"

# Verify: c/k ratio used in theoretical calculation
c = 0.6  # crowding-out parameter [s:013]
k = 2.5  # capital-output ratio [s:013]
assert abs(c / k - 0.24) < 0.01, "c/k should equal 0.24"
```

## 6. Verification & Where It Breaks

The estimates are remarkably robust across multiple dimensions. Omitting mid-year CBO updates eliminates serial correlation in residuals without materially changing the fiscal coefficients [s:008]. Restricting the sample to post-1987 data (after the most intense phase of disinflation) yields a slightly larger deficit coefficient with a very high t-statistic, and nearly identical debt coefficients [s:009]. Using nominal yields with expected inflation as an additional regressor shows the inflation coefficient is always estimated to be larger than 1, consistent with Feldstein (1976)'s argument that taxes on nominal returns require nominal rates to rise more than one-for-one with expected inflation [s:009]. Instrumenting the equity premium with its lagged value reduces the equity premium t-statistic to 1.7 but leaves the fiscal variable results robust [s:010]. Decomposing deficits into primary deficit and total outlays shows the deficit coefficient remains large while the outlays coefficient is negative but statistically insignificant, rejecting strict Ricardian equivalence [s:011]. The main limitation is that the identification relies on CBO and OMB projections being reasonable proxies for market expectations — the paper acknowledges that both agencies made large forecast errors, though argues the projections use most available information [s:006]. The theoretical consistency check with the neoclassical growth model yields a debt effect of about 2.1 basis points, which is "only half of the effect reported in the regressions," suggesting the model provides a plausible but not exact quantitative match [s:013].
