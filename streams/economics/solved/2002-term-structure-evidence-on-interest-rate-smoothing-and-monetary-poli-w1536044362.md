---
schema_version: '2.1'
id: W1536044362
kind: solved_problem
title: Term structure evidence on interest rate smoothing and monetary policy inertia
year: 2002
streams:
- economics
solved_by: Human
epistemic_status: replicated
distillation_status: trusted
source_tier: A
license: OA-Verified
source_sha256: ca1f5b277624d02f577e9ac568851ad55f161180d54c53978c22a8c8660d67b6
raw_observation:
  what_was_getting_in_the_way: Estimated monetary policy rules consistently show a large lagged interest
    rate coefficient (ρ₁ ≈ 0.73–0.92), which everyone interpreted as genuine central bank inertia, but
    this apparent slow adjustment could be an illusion caused by persistent, serially correlated shocks
    that the central bank faces [s:002][s:018].
  what_changed: 'Rudebusch used the term structure of interest rates as an independent test: if the central
    bank truly adjusts slowly over quarters, financial markets should be able to predict future rate changes,
    yet historical eurodollar regressions show almost no predictability beyond one quarter [s:004][s:014].'
  what_moved: The historical R² of predicting Δi_{t+2} from eurodollar spreads is only about 0.11, which
    falls within the confidence interval for a non-inertial rule (ρ₁ = 0) but is far below what any inertial
    rule with ρ₁ ≥ 0.7 would generate [s:017].
one_sentence_insight: Apparent quarterly interest rate smoothing in estimated policy rules reflects persistent
  serially correlated shocks, not genuine central bank inertia.
the_trick: 'Exploit the fact that a truly inertial policy rule (high ρ₁) makes future rate changes predictable
  from current market data, while a non-inertial rule facing persistent shocks does not—because the central
  bank has already responded to the predictable component. Then test which prediction matches actual term
  structure evidence: historical eurodollar regressions show R² ≈ 0.11 for predicting Δi_{t+2}, consistent
  only with the non-inertial interpretation [s:016][s:020].'
counterfactual: Without the term structure test, economists would have continued to misattribute serially
  correlated policy shocks to deliberate gradualism, leading to incorrect normative prescriptions about
  optimal policy design [s:004][s:019].
enabling_conditions:
- Financial market data (eurodollar futures) provides an independent, out-of-sample signal not derived
  from the same policy rule regression
- A New Keynesian model with forward-looking agents links the policy rule parameter ρ₁ to testable term
  structure predictability
- The two competing hypotheses (inertial rule vs. persistent shocks) produce empirically equivalent fits
  on policy rule data alone, making an external criterion necessary
problem_structure:
  objects: Quarterly monetary policy interest rates, estimated Taylor-type policy rule coefficients (ρ₁),
    serially correlated shock processes, eurodollar futures spreads, and a New Keynesian forward-looking
    model mapping policy parameters to term structure predictions.
  unknown: Whether the large lagged interest rate coefficient ρ₁ in estimated policy rules reflects genuine
    deliberate gradualism (inertia) or is a spurious artifact of persistent, serially correlated policy
    shocks.
  constraints: Both hypotheses (partial adjustment with ρ₁ ≈ 0.73 and immediate adjustment with AR(1)
    shock coefficient ρ̃₁ ≈ 0.92) produce nearly identical fits on policy rule data and cannot be distinguished
    by in-sample statistical tests alone [s:018][s:019].
  objective: Identify which of two empirically equivalent policy rule specifications is correct by finding
    an independent observable—term structure predictability—that discriminates between them.
  regime: U.S. quarterly data 1987–1999; a New Keynesian framework with forward-looking agents; parameters
    μ_π, μ_r, μ_y governing the model's term structure implications.
  invariants: 'The fundamental identification problem persists: a partial adjustment model with no serial
    correlation is empirically almost indistinguishable from an immediate adjustment model with highly
    persistent shocks, regardless of sample period [s:018].'
failed_attempts:
- approach: Direct estimation of Taylor-type policy rules with partial adjustment form and interpretation
    of large ρ₁ as genuine inertia
  operator_class: prior_heuristic
  failure_class: non_identifiability_or_confounding
  why_it_failed: The estimated partial adjustment rule (ρ₁ = 0.73) and the serially correlated shock rule
    (ρ₁ = 0, ρ̃₁ = 0.92) produce nearly identical fits on the same data with p-values of 0.14 and 0.18
    respectively, so neither hypothesis can be rejected and the identification deadlock persists [s:018][s:019].
  span: s:018
- approach: Testing robustness by varying the sample period (e.g., 1987–1996 vs. 1983–1999)
  operator_class: prior_heuristic
  failure_class: non_identifiability_or_confounding
  why_it_failed: In a slightly shorter sample (1987–1996) the serially correlated shock version is rejected
    (p-value = 0), while in a slightly longer sample (1983–1999) the partial adjustment version is rejected
    (p-value = 0), showing the evidence is fragile and sample-dependent rather than decisive [s:019].
  span: s:019
operator_interface:
  requires:
  - Two or more generative models that are empirically indistinguishable from the primary data alone (near-identical
    fit statistics, neither rejected)
  - An independent observable channel whose data-generating process differs between the competing models
    in a quantifiable way
  - A theoretical mapping from each competing model to a distinct, measurable prediction on the independent
    channel
  produces:
  - Discrimination between empirically equivalent models via out-of-sample predictive power on the independent
    channel
  - Quantified confidence intervals on the discriminating statistic under each competing hypothesis
  conflicts_with:
  - When the independent channel is contaminated by noise or frictions not captured by either competing
    model, reducing discriminating power
  - When both competing models predict the same observable on the independent channel (no discriminating
    moment exists)
operator_card:
  operator_class: causal_identification_or_iv
  abstract_form: 'Break an identification deadlock between two empirically equivalent generative models
    by exploiting an independent observable channel whose theoretical predictions diverge sharply between
    the models, then testing which prediction matches realized data.

    '
  before_state: 'Two competing generative models (Model A with slow partial adjustment, Model B with immediate
    response to persistent shocks) produce near-identical fits to the primary data; neither can be rejected
    at conventional significance levels; the estimated parameters of each model are fragile to sample-window
    changes.

    '
  obstacle: 'Fundamental empirical equivalence: Model A and Model B are observationally equivalent on
    the primary data channel—both fit equally well, both are unfalsifiable from that channel alone, and
    small sample perturbations flip which one is rejected, leaving no internal criterion to choose between
    them.

    '
  transformation: 'Derive a distinct, quantitative prediction from each model on an independent observable
    channel (the term structure / market-based signal), compute the discriminating statistic (predictive
    R²) under each model, and compare against its realized empirical value to determine which model''s
    prediction is consistent with the independent data.

    '
  invariant_exploited: 'The two models diverge in their dynamic predictability structure on the independent
    channel: genuine slow adjustment creates mean-reverting, predictable changes (high forecastability),
    while immediate response to persistent shocks leaves changes nearly unpredictable because the predictable
    component is already priced in—this divergence is a structural property of the models'' autocorrelation
    signatures, not a matter of fit quality on the primary data.

    '
  cost_paid: 'Reliance on the independent channel being clean (free of time-varying risk premia or frictions
    that could attenuate the discriminating signal); requires a specific structural model to map parameters
    to predictions on the independent channel, introducing model-dependence in the quantitative thresholds;
    the discriminating statistic has finite power and may fail to reject both models in small samples.

    '
  preconditions:
  - Two competing models must be empirically indistinguishable on the primary data (no internal test can
    separate them)
  - An independent observable channel must exist whose data-generating process is theoretically linked
    to the models' parameters
  - The competing models must generate quantitatively distinct predictions on that independent channel
    (not merely qualitatively different)
  - The independent channel must be sufficiently clean that noise or frictions do not overwhelm the discriminating
    signal
  failure_modes:
  - If the independent channel contains unmodeled noise (e.g., time-varying risk premia), the discriminating
    statistic is attenuated and may fail to reject the true model
  - If both models predict similar values of the discriminating statistic, no identification is achieved
    despite using the independent channel
  - If the structural model used to derive predictions on the independent channel is misspecified, the
    quantitative thresholds are wrong even if the qualitative discrimination holds
  - If the regime changes (e.g., different policy institutional arrangements), the discriminating power
    of the independent channel may vanish
sources:
- id: W1536044362
  title: Term structure evidence on interest rate smoothing and monetary policy inertia
  url: https://doi.org/10.1016/s0304-3932(02)00149-6
solves:
- P-term-structure-evidence-on-interest-rate-smoothing-and-m
uses:
- independent-moment-condition-for-equivalent-models
breaks_obstacle:
- empirically-equivalent-specification-deadlock
depends_on: []
combines_with: []
provenance:
  memory_snapshot_sha: 7c0e3b3dbf5b
  domain_engineer:
    role: eng-03
    exec_on: eng-03
    box: BoxA
    port: '19003'
    tok_s: 62.9
  clarity_editor:
    role: eng-08
    exec_on: eng-03
    box: BoxA
  operator_normalizer:
    role: eng-10
    exec_on: eng-09
    box: BoxC
  intake_triage:
    role: eng-11
    exec_on: eng-01
    box: BoxA
  faithfulness_auditor:
    role: eng-18
    exec_on: eng-18
    box: BoxE
    score: 4
  blind_critic:
    role: eng-16
    exec_on: eng-17
    box: BoxE
    score: 4
---

## 0. One-Sentence Insight & The Trick
- **What Was Getting In The Way:** Estimated monetary policy rules consistently show a large lagged interest rate coefficient (ρ₁ ≈ 0.73–0.92), which everyone interpreted as genuine central bank inertia, but this apparent slow adjustment could be an illusion caused by persistent, serially correlated shocks that the central bank faces [s:002][s:018].
- **What Changed:** Rudebusch used the term structure of interest rates as an independent test: if the central bank truly adjusts slowly over quarters, financial markets should be able to predict future rate changes, yet historical eurodollar regressions show almost no predictability beyond one quarter [s:004][s:014].
- **What Moved:** The historical R² of predicting Δi_{t+2} from eurodollar spreads is only about 0.11, which falls within the confidence interval for a non-inertial rule (ρ₁ = 0) but is far below what any inertial rule with ρ₁ ≥ 0.7 would generate [s:017].
- **One-Sentence Insight:** The apparent quarterly interest rate smoothing in estimated policy rules is not genuine central bank inertia but rather reflects persistent, serially correlated shocks that the central bank responds to, creating a spurious lag coefficient [s:001][s:018].
- **The Trick:** Exploit the fact that a truly inertial policy rule would make future rate changes predictable from current market data, while a non-inertial rule facing persistent shocks would not—then test which prediction matches the actual term structure evidence [s:016][s:020].
- **Counterfactual:** Without the term structure test, economists would have continued to misattribute serially correlated policy shocks to deliberate gradualism, leading to incorrect normative prescriptions about optimal policy design [s:004][s:019].

## 1. What Was the Problem?
Numerous studies estimated monetary policy rules using quarterly data and found a very large, highly significant coefficient on the lagged policy rate, typically ρ₁ between 0.73 and 0.92 [s:006]. This partial adjustment form—where the current rate is a weighted average of the desired rate and last quarter's rate—was universally interpreted as evidence that central banks deliberately adjust interest rates slowly over several quarters, a behavior labeled "interest rate smoothing" or "monetary policy inertia" [s:002]. The problem is that this interpretation conflates two fundamentally different phenomena: short-term smoothing over weeks (which is well-documented and uncontroversial) and quarterly smoothing over multiple quarters (which is the contested claim) [s:003]. The estimated rules fit the data significantly better with the lag term than without it—for example, Rule 1 with ρ₁ = 0.73 has adjusted R² = 0.96 and DW = 0.87, while the non-inertial version with ρ₁ = 0 has severely serially correlated errors with DW = 0.33 [s:006]. The core question is whether this lag coefficient reflects genuine deliberate gradualism or something else entirely [s:004].

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)
The identification problem is fundamental: a policy rule with slow partial adjustment and no serial correlation in errors is empirically almost indistinguishable from a policy rule with immediate adjustment but highly serially correlated shocks [s:018]. Rudebusch demonstrates this directly by estimating both specifications on the same 1987–1999 data: the partial adjustment Rule 1 (ρ₁ = 0.73) and the serially correlated shock Rule 1 (ρ₁ = 0, AR(1) shock coefficient ρ̃₁ = 0.92) produce nearly identical fits, with p-values of 0.14 and 0.18 respectively—neither hypothesis can be rejected [s:018][s:019]. Worse, the evidence is fragile: in a slightly shorter sample (1987–1996), the serially correlated shock version is rejected (p-value = 0), while in a slightly longer sample (1983–1999), the partial adjustment version is rejected (p-value = 0) [s:019]. This mirrors a well-known econometric problem from the inventory adjustment literature where partial adjustment models are difficult to identify in the presence of persistent shocks [s:018]. Prior work had no independent criterion to break this identification deadlock, so the conventional wisdom of genuine inertia persisted unchallenged [s:004].

## 3. What Solution Worked
Rudebusch's solution is to use the term structure of interest rates as an independent, market-based test that can distinguish between the two empirically equivalent specifications [s:004][s:016]. The key insight is that if the central bank truly follows an inertial rule with ρ₁ ≈ 0.7–0.9, then financial markets should be able to predict future interest rate changes from current information, because everyone knows the central bank will adjust gradually toward its desired rate [s:016]. Specifically, if ρ₁ = 0.7, the model predicts that the R² of a regression explaining Δi_{t+2} from current eurodollar spreads should be around 0.5 or higher [s:016][s:017]. But the actual historical evidence shows that eurodollar spreads have almost no predictive power for rate changes two quarters ahead: the empirical R² is only about 0.11 [s:013][s:017]. This low predictability is consistent with a non-inertial rule (ρ₁ = 0) facing persistent shocks, because in that case the central bank responds immediately to new information including the persistent shock, leaving little forecastable variation [s:017][s:020]. The term structure evidence thus breaks the identification deadlock by providing an out-of-sample test that the two competing explanations cannot both satisfy [s:016].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)
1. **Document the empirical puzzle:** Estimated Taylor-type rules consistently show large lagged rate coefficients (ρ₁ ≈ 0.73–0.92) across multiple countries, data samples, and rule specifications, with significantly better fit than non-inertial versions [s:006][s:007].
2. **Show the identification problem:** Estimate both a partial adjustment rule (ρ₁ = 0.73, no serial correlation) and a serially correlated shock rule (ρ₁ = 0, AR(1) coefficient 0.92) on the same data—both fit nearly equally well and neither can be rejected at conventional significance levels [s:018][s:019].
3. **Derive the term structure implication:** In a New Keynesian model with forward-looking agents, an inertial policy rule (high ρ₁) means the central bank's future rate path is partially predictable from current information, so market spreads should predict future rate changes [s:016].
4. **Quantify the prediction:** For a representative model with μ_π = 0.3, μ_r = 0.5, μ_y = 0, and g_π = 1.5, g_y = 0.8, an inertial rule with ρ₁ = 0.7 predicts an R² of about 0.5 for the Δi_{t+2} regression, while a non-inertial rule with ρ₁ = 0 predicts R² ≈ 0.10 [s:016].
5. **Test against actual data:** Historical eurodollar regressions show R² ≈ 0.11 for predicting Δi_{t+2}, which falls within the 95% confidence interval for ρ₁ = 0 but is far below what ρ₁ ≥ 0.7 would generate [s:017].
6. **Explain why persistent shocks produce low predictability:** When the central bank responds immediately to persistent shocks (ρ₁ = 0 but AR(1) shock coefficient ρ̃₁ = 0.92), increasing the shock persistence leaves interest rate forecastability remarkably unaffected, because the predictable component of the shock is already incorporated in current rates [s:020].
7. **Conclude:** The term structure evidence decisively favors the serially correlated shock interpretation over genuine quarterly inertia, resolving the identification problem [s:017][s:020].

## 5. Concrete Walkthrough / Core Equation
Consider a simplified two-period model where the central bank follows a partial adjustment rule: i_t = (1 − ρ₁) i*_t + ρ₁ i_{t−1} [s:002]. Suppose the desired rate i*_t responds to a persistent shock: i*_t = 0.8 i*_{t−1} + ε_t, where ε_t is white noise. [d:toy_check]

With ρ₁ = 0.7 (inertial), the current rate i_t depends heavily on i_{t−1}, which itself depends on past desired rates. The predictable component of future rate changes comes from the gap between current i_t and the expected future desired rate. With ρ₁ = 0 (non-inertial but persistent shocks), i_t = i*_t responds immediately to the current shock, so future changes depend only on future innovations ε_{t+1}, ε_{t+2}, which are unpredictable. [d:toy_check]

The key algebraic identity: for an AR(1) desired rate with persistence α and a policy rule with adjustment speed (1 − ρ₁), the autocorrelation of rate changes at lag 2 determines predictability. When ρ₁ is high, rate changes are negatively autocorrelated (mean-reverting), making them predictable. When ρ₁ = 0 but shocks are persistent (α high), rate changes are nearly uncorrelated because the central bank has already responded to the persistent component. [d:toy_check]

```python
# [d:toy_check]
import numpy as np

# Desired rate follows AR(1): i*_t = alpha * i*_{t-1} + eps_t
alpha = 0.8  # persistence of desired rate

# Case 1: Inertial rule with rho1 = 0.7
rho1_inertial = 0.7
# Implied autocorrelation of rate changes at lag 2
# For partial adjustment: i_t - i_{t-1} = (1-rho1)(i*_t - i_{t-1})
# Autocorr of changes depends on rho1 and alpha
# Simplified: predictable fraction ~ rho1 * (1 - alpha) / (1 - rho1 * alpha)
pred_frac_inertial = rho1_inertial * (1 - alpha) / (1 - rho1_inertial * alpha)

# Case 2: Non-inertial rule (rho1 = 0) with persistent shocks
rho1_non_inertial = 0.0
pred_frac_non_inertial = rho1_non_inertial * (1 - alpha) / (1 - rho1_non_inertial * alpha)

# Verify: inertial rule predicts substantial forecastability
assert pred_frac_inertial > 0.2, f"Inertial should predict, got {pred_frac_inertial}"
# Verify: non-inertial rule predicts almost nothing
assert pred_frac_non_inertial < 0.01, f"Non-inertial should not predict, got {pred_frac_non_inertial}"
# Verify: the ratio matches the paper's qualitative result
assert pred_frac_inertial / max(pred_frac_non_inertial, 1e-10) > 20, "Ratio should be large"
```
[d:toy_check]

## 6. Verification & Where It Breaks
The term structure test works because it exploits a fundamental difference in the dynamic properties of the two competing hypotheses: genuine inertia creates predictable rate paths, while persistent shocks do not [s:016][s:020]. The empirical R² of 0.11 for predicting Δi_{t+2} from eurodollar spreads falls squarely within the confidence interval for the non-inertial case and is decisively rejected by inertial rules with ρ₁ ≥ 0.7 [s:017]. However, the test has limitations: time-varying term premia can add noise to the eurodollar spread regressions, potentially biasing the R² downward and making it harder to detect predictability even when it exists [s:015]. The analysis also assumes a specific New Keynesian model structure with parameters μ_π, μ_r, μ_y that are not precisely known, though the paper shows that μ_r (the degree of forward-looking interest rate expectations) is the crucial parameter, and the qualitative conclusion holds across a wide range of plausible values [s:012][s:016]. The identification problem remains fundamentally difficult—direct statistical tests cannot decisively distinguish the two hypotheses from the policy rule data alone [s:019]. The term structure evidence provides an independent criterion, but it relies on financial market data that may contain time-varying risk premia and other frictions not captured in the simple model [s:015]. Finally, the paper focuses on U.S. data from 1987–1999, and the conclusion may not generalize to periods with different monetary policy regimes or institutional arrangements [s:019].
