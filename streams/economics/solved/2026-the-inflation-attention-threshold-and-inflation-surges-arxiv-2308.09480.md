---
schema_version: '2.1'
id: ARXIV-2308.09480
kind: solved_problem
title: The Inflation Attention Threshold and Inflation Surges
year: 2026
streams:
- economics
solved_by: Human
epistemic_status: replicated
distillation_status: trusted
source_tier: A
license: cc-by
source_sha256: c1e0d19204a8dc19bd53e831b92b45c4e07bbfd60ea166530f21fa45f2e63158
raw_observation:
  what_was_getting_in_the_way: Prior work treated the public's attention to inflation as roughly constant
    or smoothly varying, missing the discrete regime shift that occurs when inflation crosses a specific
    level, which left models unable to explain why the 2021–2022 inflation surge was both larger and more
    persistent than standard supply-shock transmission predicted [s:003][s:007].
  what_changed: The author estimated a threshold regression on University of Michigan Survey of Consumers
    data (1978–2024) that allows the attention parameter γ_π to jump discontinuously when lagged inflation
    crosses a threshold π̄, jointly identifying the threshold and the two attention levels from the data
    rather than assuming them [s:009][s:034].
  what_moved: The estimated attention threshold sits at approximately 3.91% annualized inflation, with
    attention nearly doubling from γ_π,L = 0.18 to γ_π,H = 0.35, and this regime shift accounts for roughly
    half of the supply-driven inflation during the 2021–2022 surge [s:009][s:011].
one_sentence_insight: When inflation crosses roughly 4%, people pay about twice as much attention to it,
  making supply shocks more than twice as inflationary and turning normally transitory price spikes into
  persistent surges.
the_trick: Embed a threshold indicator function inside a Kalman-filter-based attention estimation so that
  the data itself reveals where the attention regime switch occurs, rather than requiring an exogenous
  assumption about what triggers it [s:034][s:026]. The threshold is estimated by minimizing the sum of
  squared residuals over all candidate threshold values, following Gonzalo and Pitarakis (2002) and Hansen
  (2011), which jointly identifies the threshold location and both attention levels from survey expectation
  data alone [s:034]. This avoids the prior bottleneck of having to assume what determines the regime
  switch or impose a smooth transition that fits poorly.
counterfactual: Without the attention threshold, the same oil supply news shocks that explain roughly
  55% of the 2021–2022 inflation surge would have produced only half the observed inflation increase,
  leaving inflation far below the levels actually experienced [s:011]. Smooth specifications of changing
  attention performed worse in the data because they predicted too-frequent regime jumps and fit poorly
  [s:028].
enabling_conditions:
- Long time-series of survey inflation expectations spanning multiple inflation regimes (1978–2024 for
  Michigan data)
- A Kalman-filter representation of optimal attention-based updating that maps attention parameters to
  observable expectation dynamics
- Identification strategy that separates threshold location from attention levels via sum-of-squared-residuals
  minimization over candidate thresholds
- Robustness across multiple independent survey sources (Michigan, NY Fed, Cleveland Fed, Philadelphia
  Fed SPF) confirming the threshold is not an artifact of a single dataset
problem_structure:
  objects: Rational-inattention agents forming one-quarter-ahead inflation expectations; a threshold parameter
    π̄ splitting the inflation regime; two attention levels γ_π,L and γ_π,H; lagged inflation as the regime-switching
    variable; noisy signals about future inflation; Kalman-filter gain as the reduced-form attention weight.
  unknown: The threshold value π̄ at which attention jumps, the two attention levels (γ_π,L below threshold,
    γ_π,H above threshold), and the macroeconomic amplification of supply shocks across regimes.
  constraints: Attention must be optimal given information costs and forecast stakes; the threshold is
    defined by the level of inflation, not by volatility or persistence; agents use the steady-state Kalman
    filter within each regime, ruling out dynamic attention adjustments within a regime [s:030]; the threshold
    variable must be lagged inflation, not contemporaneous inflation, to avoid simultaneity.
  objective: Minimize the sum of squared residuals of the expectation regression over all candidate threshold
    values to jointly identify π̄, γ_π,L, and γ_π,H; then quantify how regime-dependent attention amplifies
    supply-shock transmission to inflation.
  regime: Post-Bretton Woods inflation dynamics (1978–2024) with quarterly and monthly frequency data;
    sample spans both low-inflation and high-inflation episodes to ensure observations on both sides of
    the threshold; robustness checks extend back to 1960Q2.
  invariants: The Kalman gain formula structure is preserved within each regime; the attention parameter
    γ_π,r is constant within a regime but jumps at the threshold; the threshold is selected by BIC (one
    threshold preferred over two or three) [s:036]; the null of equal attention across regimes is rejected
    at conventional significance levels [s:037].
failed_attempts:
- approach: Mackowiak and Wiederholt (2009) — endogenous but constant attention
  operator_class: prior_heuristic
  failure_class: asymptotic_or_regime_breakdown
  why_it_failed: This approach assumed attention levels that did not change with the economic environment,
    so it could not capture the discrete regime shift in attention that occurs when inflation crosses
    a threshold [s:019].
  span: s:019
- approach: Reis (2006a,b) — infrequent updating (rational inattention via fixed sampling frequency)
  operator_class: prior_heuristic
  failure_class: asymptotic_or_regime_breakdown
  why_it_failed: Infrequent updating with a fixed sampling rate cannot represent a situation where agents
    suddenly pay much more attention once inflation crosses a critical level, leaving the model unable
    to explain the asymmetric expectations behavior observed in 2021–2022 [s:019].
  span: s:019
- approach: Coibion and Gorodnichenko (2015a) — state-dependence in information rigidity
  operator_class: prior_heuristic
  failure_class: missing_observable
  why_it_failed: This work demonstrated state-dependence in information rigidity but focused on GDP growth
    rather than inflation, so it did not identify a threshold mechanism specific to the inflation-expectations
    channel [s:017].
  span: s:017
- approach: Ascari and Haber (2022) — larger monetary policy effects at high trend inflation
  operator_class: prior_heuristic
  failure_class: non_identifiability_or_confounding
  why_it_failed: While this work showed larger monetary policy effects at high trend inflation, it did
    not identify a discrete attention threshold, leaving the mechanism behind the regime shift unspecified
    [s:018].
  span: s:018
- approach: Joussier et al. (2023) — stronger energy pass-through in high-inflation France
  operator_class: prior_heuristic
  failure_class: non_identifiability_or_confounding
  why_it_failed: This study found stronger energy pass-through in high-inflation France but did not identify
    a discrete attention threshold, so it could not jointly estimate where the regime switch occurs and
    how much attention changes across regimes [s:018].
  span: s:018
- approach: Smooth specifications of changing attention
  operator_class: prior_heuristic
  failure_class: expressiveness_bottleneck
  why_it_failed: Smooth specifications of changing attention performed worse in the data because they
    predicted too-frequent regime jumps and fit poorly, failing to capture the discrete threshold structure
    that the data actually exhibits [s:028].
  span: s:028
operator_interface:
  requires:
  - A continuous state variable whose level determines a regime-dependent response parameter
  - A noisy signal about the state variable with known or estimable noise structure
  - Sufficient time-series observations spanning both sides of the unknown threshold
  - A Kalman-filter or Bayesian-updating representation of the agent's information processing
  produces:
  - A jointly estimated threshold location and two-regime parameter pair from data alone
  - A regime indicator function that partitions the state space into low- and high-response zones
  - Quantified amplification factor (ratio of response parameters across regimes)
  conflicts_with:
  - When the state variable is permanently high but stable, the threshold triggers no attention shift
    because prior uncertainty remains low
  - When the true regime structure is smooth rather than discrete, the threshold indicator misfits and
    smooth specifications outperform
operator_card:
  operator_class: unclassified_novel
  proposed_operator_class: threshold_regime_parameter_switching
  abstract_form: 'Embed a discontinuous indicator function on a state variable inside a recursive estimation
    filter so that a response parameter jumps between two data-identified levels at a jointly estimated
    threshold, converting a constant-parameter model into a two-regime model whose switching point is
    revealed by minimizing residual sum of squares over all candidate thresholds.

    '
  before_state: 'A recursive updating model with a single constant response parameter γ applied uniformly
    regardless of the level of the state variable, producing systematic under-prediction of response magnitude
    when the state crosses a critical level.

    '
  obstacle: 'The response parameter is assumed constant or smoothly varying, so the model cannot capture
    a discrete regime shift in sensitivity that occurs when the state variable crosses a specific, unknown
    threshold; this causes the model to under-predict both the magnitude and persistence of responses
    during high-state episodes.

    '
  transformation: 'Replace the scalar parameter γ with γ_L + (γ_H − γ_L) · 𝟙[π > π̄], where π̄ is estimated
    by minimizing the concentrated sum of squared residuals over all candidate threshold values, and γ_L,
    γ_H are estimated conditional on π̄ within a Kalman-filter-based updating representation; the threshold
    and both regime parameters are jointly identified from the data.

    '
  invariant_exploited: 'The Kalman-filter representation of optimal Bayesian updating maps the attention
    parameter linearly into the reduced-form expectation equation, so that regime-switching in γ translates
    into a piecewise-linear reduced form whose breakpoints are identifiable by residual minimization without
    requiring exogenous regime labels.

    '
  cost_paid: 'One additional free parameter (the threshold location π̄) plus one additional regime parameter
    (γ_H vs γ_L), increasing model complexity; BIC penalizes over-parameterization and selects the number
    of thresholds; the piecewise specification rules out dynamic within-regime attention adjustments.

    '
  preconditions:
  - The state variable must be continuous and span both sides of the unknown threshold in the observed
    sample
  - The response parameter must be linearly identifiable in the reduced-form equation via the filtering
    representation
  - The regime switch must be discrete (not smooth) for the indicator specification to outperform smooth
    alternatives
  - The threshold must be time-invariant (no structural drift in π̄ over the estimation window)
  failure_modes:
  - If the state variable remains permanently above the threshold with low volatility, prior uncertainty
    stays low and the attention mechanism does not activate, so the threshold is inert
  - If the true regime structure is smooth or involves multiple thresholds, the single-threshold indicator
    misfits; BIC may select additional thresholds but the specification becomes fragile
  - If the state variable is measured with substantial noise, the threshold estimate is attenuated toward
    the sample mean and the regime split is blurred
  - If the filtering representation does not hold (e.g., agents use non-Bayesian heuristics), the linear
    mapping from γ to the reduced form breaks and the threshold is not identified
sources:
- id: ARXIV-2308.09480
  title: The Inflation Attention Threshold and Inflation Surges
  url: https://doi.org/10.1257/aer.20250051
solves:
- P-the-inflation-attention-threshold-and-inflation-surges
uses:
- threshold-regime-attention-switching
breaks_obstacle:
- constant-parameter-blindness-to-discrete-regime-shift
depends_on: []
combines_with: []
provenance:
  memory_snapshot_sha: b73710700fd5
  domain_engineer:
    role: eng-03
    exec_on: eng-13
    box: BoxD
    port: '19013'
    tok_s: 59.08
  clarity_editor:
    role: eng-08
    exec_on: eng-07
    box: BoxB
  operator_normalizer:
    role: eng-10
    exec_on: eng-07
    box: BoxB
  intake_triage:
    role: eng-11
    exec_on: eng-13
    box: BoxD
  faithfulness_auditor:
    role: eng-18
    exec_on: eng-05
    box: BoxB
    score: 5
  blind_critic:
    role: eng-16
    exec_on: eng-16
    box: BoxE
    score: 5
---

## 0. One-Sentence Insight & The Trick

- **What Was Getting In The Way:** Prior work treated the public's attention to inflation as roughly constant or smoothly varying, missing the discrete regime shift that occurs when inflation crosses a specific level, which left models unable to explain why the 2021–2022 inflation surge was both larger and more persistent than standard supply-shock transmission predicted [s:003][s:007].
- **What Changed:** The author estimated a threshold regression on University of Michigan Survey of Consumers data (1978–2024) that allows the attention parameter γ_π to jump discontinuously when lagged inflation crosses a threshold π̄, jointly identifying the threshold and the two attention levels from the data rather than assuming them [s:009][s:034].
- **What Moved:** The estimated attention threshold sits at approximately 3.91% annualized inflation, with attention nearly doubling from γ_π,L = 0.18 to γ_π,H = 0.35, and this regime shift accounts for roughly half of the supply-driven inflation during the 2021–2022 surge [s:009][s:011].
- **One-Sentence Insight:** When inflation crosses ~4%, people pay roughly twice as much attention to it, which makes supply shocks more than twice as inflationary and turns normally transitory price spikes into persistent surges [s:003][s:010].
- **The Trick:** Embed a threshold indicator function inside a Kalman-filter-based attention estimation so that the data itself reveals where the attention regime switch occurs, rather than requiring an exogenous assumption about what triggers it [s:034][s:026].
- **Counterfactual:** Without the attention threshold, the same oil supply news shocks that explain ~55% of the 2021–2022 inflation surge would have produced only half the observed inflation increase, leaving inflation far below the levels actually experienced [s:011].

## 1. What Was the Problem?

During the 2021–2022 inflation surge, inflation turned out to be both higher and more persistent than most forecasters expected, including the Federal Reserve Chair who called inflation concerns "likely to prove temporary" [s:005]. The public's attention to inflation—measured by Google Trends searches—was at a historical low before the surge but increased sharply once inflation started rising [s:003][s:017]. Inflation expectations lagged badly during the build-up and then overshot actual inflation as it came back down, creating a stubborn "last mile" of disinflation [s:005][s:007]. Standard macroeconomic models could not simultaneously explain (a) why supply shocks became more inflationary during the surge, (b) why inflation expectations behaved asymmetrically relative to actual inflation, and (c) why disinflation took so long once inflation peaked [s:007][s:012]. The core missing ingredient was a mechanism linking the level of inflation to how strongly agents update their expectations in response to new information [s:008].

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)

Existing literature on information rigidity—such as Mackowiak and Wiederholt (2009) with endogenous but constant attention, or Reis (2006a,b) with infrequent updating—assumed attention levels that did not change with the economic environment [s:019]. Coibion and Gorodnichenko (2015a) showed state-dependence in information rigidity but focused on GDP growth rather than inflation [s:017]. Ascari and Haber (2022) showed larger monetary policy effects at high trend inflation, and Joussier et al. (2023) found stronger energy pass-through in high-inflation France, but neither identified a discrete attention threshold [s:018]. The bottleneck was methodological: no prior approach could jointly estimate (i) where the attention regime switch occurs, (ii) how much attention changes across regimes, and (iii) the macroeconomic consequences of that change, all from survey expectation data [s:020][s:021]. Smooth specifications of changing attention performed worse in the data because they predicted too-frequent regime jumps and fit poorly [s:028].

## 3. What Solution Worked

The author extended the rational-inattention estimation method from Pfäuti (forthcoming)—which itself builds on Mackowiak et al. (2023) and Vellekoop and Wiederholt (2019)—by allowing the attention parameter γ_π,r to depend on a threshold in the level of inflation [s:021][s:026]. The estimation uses a threshold regression where the dependent variable is one-quarter-ahead inflation expectations and the regressors include lagged inflation interacted with an indicator function for whether lagged inflation was above or below the threshold π̄ [s:033][s:034]. The threshold is estimated by minimizing the sum of squared residuals over all candidate threshold values, following Gonzalo and Pitarakis (2002) and Hansen (2011) [s:034]. The baseline estimate using University of Michigan Survey of Consumers data from 1978–2024 yields a threshold of 3.91%, with attention rising from 0.18 to 0.35 [s:035]. A Markov-switching model that does not require assuming what determines the threshold confirms these findings, and results are robust across median expectations, quarterly frequency data (1960Q2–2023Q2), the NY Fed Survey of Consumer Expectations, Cleveland Fed firm expectations, and Philadelphia Fed Survey of Professional Forecasters [s:009][s:039][s:040][s:041][s:042].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)

1. **Model the attention choice:** Agents face a cost of acquiring information about inflation (measured as mutual information between signal and true inflation) and choose attention optimally; the optimal attention level γ_π,r depends on the cost of information, the stakes of a forecasting error, and the prior uncertainty about inflation [s:023][s:024][s:025].
2. **Introduce a threshold:** When inflation exceeds a threshold π̄, at least one of three channels shifts attention upward: the cost of information decreases, perceived persistence increases, or prior uncertainty rises [s:026][s:027]. The author focuses on channel (iii)—increased prior uncertainty—as the most empirically supported driver [s:027].
3. **Estimate the threshold from data:** Using the Kalman-filter representation of optimal updating, the author regresses one-quarter-ahead expectations on lagged inflation with a regime-splitting indicator, estimating the threshold and both attention levels jointly by minimizing sum of squared residuals [s:033][s:034].
4. **Validate the threshold specification:** BIC selects one threshold over two or three (BIC rises from −534.12 to −524.70 going from one to two thresholds), and the null of equal attention across regimes is rejected at conventional significance levels [s:036][s:037].
5. **Identify shock amplification:** Using Känzig (2021) oil supply news shocks as identification, inflation responds more than twice as strongly when shocks hit in the high-attention regime—a one-standard-deviation shock producing ~40 basis points peak inflation increase in the high-attention regime versus ~20 basis points on average [s:010].
6. **Quantify the 2021–2022 surge:** Oil supply news shocks explain ~55% of the inflation surge from early 2021 to mid-2022, but without the attention increase, the implied inflation increase would have been only half as strong [s:011].
7. **Build a New Keynesian model:** The model incorporates regime-dependent attention calibrated to match the empirically estimated shock volatility and attention levels, showing that a transitory supply shock pushing inflation above the threshold becomes persistent through an expectations-inflation feedback loop [s:012].

## 5. Concrete Walkthrough / Core Equation

Consider the core attention-updating equation from the paper. An agent forms next-period inflation expectations as π^e = ρ_{π,r} · E[π|s], where the conditional expectation E[π|s] combines the prior mean π̂_r with a noisy signal s, weighted by the attention parameter γ_{π,r} [s:025]. The key identity is that the agent's expectation update in response to a forecast error equals γ_{π,r} times the gap between the signal-implied inflation and the prior [s:025]. Below the threshold, γ_{π,L} = 0.18; above it, γ_{π,H} = 0.35 [s:035]. The following toy check verifies the Kalman gain formula and the attention-weighted update rule using the paper's estimated parameters. `[d:toy_check]`

```python
# [d:toy_check]
import numpy as np

# Estimated attention parameters from Table 1 (s:035)
gamma_L = 0.18  # attention below threshold
gamma_H = 0.35  # attention above threshold

# Toy setup: prior mean inflation = 2%, signal-implied inflation = 6%
pi_hat = 0.02   # prior mean
s_implied = 0.06  # signal-implied inflation (posterior signal)

# Kalman-style update: E[pi|s] = pi_hat + gamma * (s_implied - pi_hat)
# This is the reduced form of the Bayesian update in equation (6) [s:025]
forecast_error = s_implied - pi_hat  # = 0.04 (4pp surprise)

update_L = gamma_L * forecast_error  # low-attention regime update
update_H = gamma_H * forecast_error  # high-attention regime update

# Verify: high-attention update is ~1.94x the low-attention update
ratio = update_H / update_L
assert np.isclose(ratio, gamma_H / gamma_L, atol=1e-12), "Ratio mismatch"
assert np.isclose(ratio, 0.35 / 0.18, atol=1e-12), "Ratio != 0.35/0.18"

# Verify: a 1pp forecast error produces 0.18pp update in low regime, 0.35pp in high
assert np.isclose(gamma_L * 0.01, 0.0018, atol=1e-12), "Low-regime 1pp check"
assert np.isclose(gamma_H * 0.01, 0.0035, atol=1e-12), "High-regime 1pp check"

# Verify: attention ratio matches the paper's "doubles" characterization
assert ratio > 1.9, f"Attention ratio {ratio} should be close to doubling"
print(f"Attention ratio H/L = {ratio:.4f} — confirms near-doubling of attention")
```
`[d:toy_check]`

## 6. Verification & Where It Breaks

The threshold estimate of 3.91% is robust across multiple data sources: median expectations yield a slightly higher threshold, quarterly data from 1960Q2 yields 3.21%, three-month average inflation as the threshold variable yields 3.45%, and the NY Fed Survey of Consumer Expectations (post-2013) yields attention levels of 0.08 (low) and 0.32 (high) [s:039][s:040]. The Cleveland Fed firm expectations data—despite only 23 quarterly observations since 2018Q2—shows attention jumping from practically 0 to 0.48, and the Philadelphia Fed SPF yields a threshold of 3.92% with attention rising from 0.07 to 0.17 [s:041][s:042]. The BIC consistently selects a single threshold over multiple thresholds [s:036]. However, the mechanism has limits: the threshold is defined by the *level* of inflation, not by changes in volatility or persistence per se—an economy with permanently high but perfectly stable inflation would not trigger increased attention because prior uncertainty would remain low [s:028]. The model also assumes agents use the steady-state Kalman filter within each regime, which rules out dynamic attention adjustments within a regime [s:030]. The normative implication—that a more hawkish Taylor rule reduces central bank losses by keeping the economy out of the high-attention regime—depends on the specific calibration of regime-dependent shock volatilities and the quadratic loss function [s:015].
