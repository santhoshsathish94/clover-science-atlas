---
schema_version: '2.1'
id: W2025823513
kind: solved_problem
title: The quest for prosperity without inflation
year: 2003
streams:
- economics
solved_by: Human
epistemic_status: replicated
distillation_status: trusted
source_tier: A
license: OA-Verified
source_sha256: 46626266026e6b0ded1626ed9208afdf06bff84e06db2c7f50f0797cdb839c69
raw_observation:
  what_was_getting_in_the_way: Policymakers and researchers assumed they knew the true values of inflation
    and the output gap when setting interest rates, but both were measured with considerable noise—especially
    potential output, whose real-time estimates contained systematic one-sided errors that were virtually
    impossible to detect without hindsight [s:011][s:018].
  what_changed: Orphanides constructed a database of data available to policymakers in real time from
    1965 to 1993 (not revised data), estimated a two-equation VAR model of output and inflation, and ran
    counterfactual simulations substituting activist policy rules for actual federal funds rate settings
    under both perfect-information and realistic noisy-information assumptions [s:004][s:014][s:015].
  what_moved: Under perfect information the Taylor rule appeared to deliver remarkably good stabilization—output
    gaps never exceeding 3 percent in absolute value during the 1982 recession versus actual gaps more
    than twice as large—but once real-time measurement noise was incorporated, all promising results vanished
    and inflation under the revised Taylor rule became significantly worse than actual experience, exceeding
    8 percent as late as 1990 [s:016][s:019].
one_sentence_insight: The apparent success of activist monetary policy rules is illusory because it depends
  on unrealistic informational assumptions; when policymakers face the same noisy real-time data they
  actually faced, activist rules produce worse outcomes than.
the_trick: Decompose the policy rule response into an intended component and a noise term—equation (7)
  shows that reacting to measured inflation and the output gap introduces inadvertent deviations equal
  to −(1+γ)x_t + δz_t—then simulate with the noise made explicit using real-time data vintages [s:012][s:018].
  By constructing a database of data available to policymakers in real time from 1965 to 1993, the analysis
  captures the actual information set the Federal Reserve faced, replacing the unrealistic perfect-information
  assumption with the noisy observations policymakers actually had [s:004][s:014].
counterfactual: Had policymakers followed the Taylor rule using only real-time information, the Great
  Inflation would not have been averted; indeed, actual policy in the late 1960s and 1970s was indistinguishable
  from the Taylor rule, and the Volcker disinflation was belatedly tighter than the rule prescribed [s:019][s:020].
  Without the real-time data decomposition, any evaluation of activist rules would overstate their stabilization
  benefits and miss the true source of the Great Inflation [s:007][s:012].
enabling_conditions:
- A two-equation VAR model with recursive ordering (output, inflation, federal funds rate) estimated on
  quarterly data from 1960:1 to 1993:4 with four lags, where policy changes influence inflation and output
  with a lag of at least one quarter [s:013][s:014].
- A real-time data vintage database capturing the actual information set available to policymakers from
  1965 to 1993, including CEA estimates of potential output considered official from 1961 until 1981 [s:014][s:017].
- The assumption that measurement noise is exogenous to policy choice, paralleling the usual invariance
  of structural shocks to policy choice [s:019].
problem_structure:
  objects: A two-equation VAR model of output and inflation with the federal funds rate as the policy
    instrument; a Taylor-type policy rule mapping observed inflation and output gap deviations to interest
    rate settings; real-time data vintages versus final revised data for inflation, potential output,
    and the output gap.
  unknown: The true stabilization performance of activist monetary policy rules under realistic informational
    assumptions, and the decomposition of policy response into intended and noise-driven components.
  constraints: Inflation and the output gap are measured with considerable noise; potential output is
    unobservable and must be estimated in real time; real-time estimates contain systematic one-sided
    measurement errors; the recursive VAR ordering assumes inflation does not contemporaneously influence
    output [s:011][s:013][s:018].
  objective: Determine whether activist policy rules (Taylor rule and its revised version) would have
    delivered better output and inflation stabilization than actual discretionary policy, under both perfect-information
    and realistic noisy-information assumptions [s:007][s:015].
  regime: Quarterly U.S. macroeconomic data from 1960:1 to 1993:4, with real-time data vintages available
    from 1965 to 1993; simulations use historical values up to 1965Q4 as initial conditions [s:014][s:015].
  invariants: The decomposition of the policy rule response into intended and noise components is algebraically
    exact; the structural VAR identification relies on the recursive ordering and the lag structure of
    monetary policy transmission; the measurement noise is assumed invariant to policy choice [s:012][s:013][s:019].
failed_attempts:
- approach: Evaluating activist policy rules under perfect-information assumptions using final revised
    data
  operator_class: prior_heuristic
  failure_class: missing_observable
  why_it_failed: Prior evaluations assumed policymakers could observe the true current values of inflation
    and the output gap, ignoring that both are measured with considerable noise and that potential output
    is unobservable and must be estimated in real time with systematic one-sided errors [s:011][s:018].
  span: s:011
- approach: Attributing the Great Inflation solely to discretionary management or dynamic inconsistency
    without accounting for measurement noise
  operator_class: prior_heuristic
  failure_class: non_identifiability_or_confounding
  why_it_failed: Blame was attributed to discretionary management, political bias, or incorrect analysis
    exploiting a non-existent tradeoff, but without incorporating real-time measurement noise, any evaluation
    would overstate stabilization benefits and miss the source of the Great Inflation [s:006][s:007][s:012].
  span: s:006
- approach: Relying on CEA real-time estimates of potential output as reliable indicators of the output
    gap
  operator_class: prior_heuristic
  failure_class: missing_observable
  why_it_failed: The CEA estimates of potential output, considered official from 1961 until 1981, contained
    systematic one-sided measurement errors—especially during the 1960s and 1970s—and changes in trend
    productivity growth were virtually impossible to ascertain in real time [s:008][s:017][s:018].
  span: s:018
operator_interface:
  requires:
  - A feedback control rule whose response depends on noisy observations of target variables
  - A database of real-time (vintage) data capturing the information set actually available to the decision-maker
    at each decision epoch
  - A structural model (e.g., VAR) linking observed variables to true latent states with estimable dynamics
  - A known or estimable decomposition of measurement error into signal and noise components
  produces:
  - A decomposition of the control response into an intended component (based on true states) and an inadvertent
    noise-amplification term
  - A counterfactual performance bound showing whether the control rule outperforms a baseline under realistic
    information constraints
  - Quantified inflation of control error proportional to measurement noise variance and control aggressiveness
  conflicts_with:
  - When measurement noise is endogenous to the control policy (policy actions systematically alter the
    measurement process)
  - When the structural model is unstable over the simulation horizon (regime changes invalidate estimated
    dynamics)
  - When the control rule is designed to be robust to measurement noise by construction (e.g., integral
    control with low-pass filtering)
operator_card:
  operator_class: feedback_or_homeostatic_control
  abstract_form: 'A feedback control rule that appears to stabilize a system under perfect information
    is decomposed into an intended response and a noise-amplification term; substituting realistic noisy
    observations for true states reveals that the control rule''s apparent stabilization is an artifact
    of information assumptions, and the noise term grows with control aggressiveness.

    '
  before_state: 'A feedback control rule is specified to respond linearly to deviations of target variables
    from desired values. Under perfect information (true states known exactly), simulations show the rule
    achieves excellent stabilization—output deviations bounded, target variable tracking desired path
    closely.

    '
  obstacle: 'The target variables the controller observes are noisy measurements of true latent states.
    The measurement errors are systematic and one-sided (not zero-mean white noise), making them undetectable
    without hindsight. The controller''s response to noisy observations introduces inadvertent deviations
    proportional to both the measurement error and the control gain, amplifying rather than damping disturbances.

    '
  transformation: 'Decompose the realized control response into (1) an intended component based on true
    states and (2) a noise term equal to the sum of control gains times measurement errors. Replace perfect-information
    observations with real-time vintage data to make the noise term explicit. Re-simulate the control
    rule under both information regimes and compare outcomes.

    '
  invariant_exploited: 'Linearity of the control rule: the response to noisy observations decomposes additively
    into the response to true states plus the response to measurement errors. This additive decomposition
    is exact for linear rules and exposes the noise-amplification channel that perfect-information simulations
    hide.

    '
  cost_paid: 'Requires construction of a real-time data vintage database (significant archival effort).
    Requires a structural model whose stability over the simulation horizon must be assumed. The counterfactual
    simulations are conditional on the estimated model being correct; model misspecification compounds
    with measurement noise. The noise-amplification bound is tight only for linear rules; nonlinear rules
    require higher-order analysis.

    '
  preconditions:
  - The control rule is linear (or linearizable) in the observed variables
  - Measurement errors in observed variables are exogenous to the control policy (not systematically altered
    by policy actions)
  - A structural model of the system dynamics is estimable and stable over the evaluation period
  - Real-time data vintages are available (or can be reconstructed) to capture the actual information
    set at each decision epoch
  failure_modes:
  - If measurement noise is endogenous to policy (policymakers' actions alter the measurement process),
    the additive decomposition no longer isolates the noise channel cleanly
  - If the structural model undergoes regime change during the simulation period, counterfactual simulations
    become unreliable
  - If the control rule is highly nonlinear, the linear decomposition into intended and noise components
    breaks down and higher-order interaction terms dominate
  - If real-time data vintages are unavailable or incomplete, the noise term cannot be made explicit and
    the analysis reverts to the misleading perfect-information baseline
sources:
- id: W2025823513
  title: The quest for prosperity without inflation
  url: https://doi.org/10.1016/s0304-3932(03)00028-x
solves:
- P-the-quest-for-prosperity-without-inflation
uses:
- real-time-data-vintage-construction
- noisy-feedback-decomposition
- counterfactual-policy-simulation
breaks_obstacle:
- perfect-information-assumption-in-feedback-evaluation
- unobservable-target-variable-measurement-error
depends_on: []
combines_with: []
provenance:
  memory_snapshot_sha: a58d3466bc56
  domain_engineer:
    role: eng-03
    exec_on: eng-03
    box: BoxA
    port: '19003'
    tok_s: 65.53
  clarity_editor:
    role: eng-08
    exec_on: eng-03
    box: BoxA
  operator_normalizer:
    role: eng-10
    exec_on: eng-03
    box: BoxA
  intake_triage:
    role: eng-11
    exec_on: eng-03
    box: BoxA
  faithfulness_auditor:
    role: eng-18
    exec_on: eng-02
    box: BoxA
    score: 5
  blind_critic:
    role: eng-16
    exec_on: eng-02
    box: BoxA
    score: 5
---

## 0. One-Sentence Insight & The Trick

- **What Was Getting In The Way:** Policymakers and researchers assumed they knew the true values of inflation and the output gap when setting interest rates, but both were measured with considerable noise—especially potential output, whose real-time estimates contained systematic one-sided errors that were virtually impossible to detect without hindsight [s:011][s:018].
- **What Changed:** Orphanides constructed a database of data available to policymakers in real time from 1965 to 1993 (not revised data), estimated a two-equation VAR model of output and inflation, and ran counterfactual simulations substituting activist policy rules for actual federal funds rate settings under both perfect-information and realistic noisy-information assumptions [s:004][s:014][s:015].
- **What Moved:** Under perfect information, the Taylor rule appeared to deliver remarkably good stabilization—output gaps never exceeding 3 percent in absolute value during the 1982 recession versus actual gaps more than twice as large—but once real-time measurement noise was incorporated, all promising results vanished and inflation under the revised Taylor rule became significantly worse than actual experience, exceeding 8 percent as late as 1990 [s:016][s:019].
- **One-Sentence Insight:** The apparent success of activist monetary policy rules is illusory because it depends on unrealistic informational assumptions; when policymakers face the same noisy real-time data they actually faced, activist rules produce worse outcomes than simple prudent policies [s:004][s:019].
- **The Trick:** Decompose the policy rule response into an intended component and a noise term—equation (7) shows that reacting to measured inflation and the output gap introduces inadvertent deviations equal to $-(1+\gamma)x_t + \delta z_t$—then simulate with the noise made explicit using real-time data vintages [s:012][s:018].
- **Counterfactual:** Had policymakers followed the Taylor rule using only real-time information, the Great Inflation would not have been averted; indeed, actual policy in the late 1960s and 1970s was indistinguishable from the Taylor rule, and the Volcker disinflation was belatedly tighter than the rule prescribed [s:019][s:020].

## 1. What Was the Problem?

The Great Inflation of the 1970s and early 1980s posed a persistent puzzle: despite decades of macroeconomic research and policy attention, inflation accelerated dramatically without any obvious long-run tradeoff between inflation and unemployment being exploited [s:006]. By several accounts, blame was attributed to discretionary management of the economy, a built-in inflationary bias from political concerns or dynamic inconsistency, or incorrect economic analysis that attempted to exploit a non-existent long-run inflation-unemployment tradeoff [s:006]. The straightforward conclusion was that a rule focused on maintaining reasonable price stability—constant money growth, stable price level, or stable nominal income growth—would have averted the Great Inflation [s:006]. However, by the late 1990s, a new generation of activist policy rules had emerged, most notably John Taylor's rule, which prescribed setting the short-term nominal interest rate in response to both inflation and the output gap [s:009][s:010]. These rules promised effective output stabilization without inflation, offering flexibility while avoiding the excesses of discretionary fine-tuning [s:004]. The problem was whether these activist rules would actually have performed better than simple prudent policies, and whether their apparent advantages survived realistic assumptions about the information available to policymakers [s:007].

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)

Prior evaluations of activist policy rules relied on a critical but unrealistic assumption: that policymakers could observe the true current values of inflation and the output gap when setting the interest rate [s:011]. This assumption ignored the fact that both inflation and the output gap are measured with considerable noise, and the measurement of the economy's productive capacity presents notoriously complex problems [s:011]. When Taylor's rule was simulated using final revised data, it appeared to perform remarkably well—the 1982 recession would have produced an output gap smaller than 3 percent in absolute value rather than the actual gap more than twice as large [s:016]. But this apparent success was an artifact of perfect information. The real bottleneck was that the output gap depends on potential output, which is unobservable and must be estimated in real time [s:011][s:018]. Real-time estimates of potential output contained systematic one-sided measurement errors, especially during the 1960s and 1970s, and the bulk of the error came from mismeasurement of potential output rather than actual output [s:018]. Changes in the trend growth of productivity were clearly visible with hindsight but virtually impossible to ascertain in real time [s:008]. Without incorporating this measurement noise, any evaluation of activist rules would overstate their stabilization benefits and miss the source of the Great Inflation [s:007][s:012].

## 3. What Solution Worked

Orphanides constructed a database with data available to policymakers in real time from 1965 to 1993, capturing the actual information set the Federal Reserve faced when making policy decisions [s:004][s:014]. He estimated a two-equation VAR model with output first, inflation second, and the federal funds rate last, using quarterly data from 1960:1 to 1993:4 with four lags [s:013][s:014]. The model identified the evolution of output and inflation as linear functions of their own lags and lagged federal funds rates, with inflation taking the form of a traditional Phillips curve where the output gap replaces the unemployment gap [s:013]. He then ran counterfactual simulations substituting the original and revised Taylor rules for actual policy, first under perfect information and then under realistic informational assumptions using real-time data [s:015][s:019]. The key insight was that equation (7) decomposes the policy rule response into an intended component based on true inflation and the output gap, plus a noise term $-(1+\gamma)x_t + \delta z_t$ arising from measurement errors [s:012]. When the noise was made explicit using real-time data, the promising results of activist stabilization vanished entirely [s:019].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)

1. **Specify the policy rule family:** The short-term nominal interest rate deviation from neutral responds linearly to deviations of an intermediate target from its desired path: $R_t - R^*_t = \theta(X_t - X^*_t)$ [s:009]. Taylor's rule sets $R_t = 2 + \pi^a_t + 0.5(\pi^a_t - 2) + 0.5y_t$, with the revised version using coefficient 1.0 on the output gap [s:010].
2. **Introduce measurement noise:** Let $\tilde{\pi}^a_t$ and $\tilde{y}_t$ denote the policymaker's noisy observations, with errors $x_t$ and $z_t$ respectively [s:011]. The actual policy response becomes $R_t - R^*_t = \gamma(\pi^a_t - \pi^*) + \delta y_t - ((1+\gamma)x_t + \delta z_t)$, where the noise term is the bracketed expression [s:012].
3. **Estimate the structural model:** Using a recursive ordering (output, inflation, federal funds rate) with four lags, estimate equations (8) and (9) on quarterly data from 1960:1 to 1993:4 [s:013][s:014].
4. **Build real-time data vintages:** Construct the database of data available to policymakers in real time from 1965 to 1993, capturing the actual information set including CEA estimates of potential output that were considered "official" from 1961 until 1981 [s:014][s:017].
5. **Run perfect-information counterfactuals:** Simulate the Taylor rules using final revised data; results show remarkably good stabilization with output gaps never exceeding 3 percent in absolute value during the 1982 recession [s:015][s:016].
6. **Run realistic-information counterfactuals:** Substitute real-time data for the noisy observations; all promising results vanish, inflation under the revised Taylor rule becomes significantly worse than actual experience, and inflation would have exceeded 8 percent as late as 1990 [s:019].
7. **Decompose the Great Inflation:** Compare actual inflation to the perfect-information baseline; at the peak discrepancy in 1979–1980, actual inflation was about 7 percentage points higher than what perfect-information Taylor rule policy could have delivered [s:021].

## 5. Concrete Walkthrough / Core Equation

The core equation is the decomposition of the policy rule response into intended and noise components [d:toy_check]. Consider a simplified Taylor rule where the interest rate deviation responds to inflation and the output gap: $R_t - R^*_t = \gamma(\pi_t - \pi^*) + \delta y_t$. If the policymaker observes noisy measures $\tilde{\pi}_t = \pi_t + x_t$ and $\tilde{y}_t = y_t + z_t$, then the actual policy response becomes $R_t - R^*_t = \gamma(\pi_t + x_t - \pi^*) + \delta(y_t + z_t) = \gamma(\pi_t - \pi^*) + \delta y_t + \gamma x_t + \delta z_t$. The noise term is $\gamma x_t + \delta z_t$. For the revised Taylor rule with $\gamma = 0.5$ and $\delta = 1.0$, if measurement errors are $x_t = 2$ (inflation overstated by 2 percentage points) and $z_t = -1.5$ (output gap overstated by 1.5 percentage points), the noise contribution is $0.5(2) + 1.0(-1.5) = 1.0 - 1.5 = -0.5$. This means the policymaker would set the interest rate 0.5 percentage points too low, inadvertently stimulating the economy based on false signals [d:toy_check].

```python
# [d:toy_check]
import numpy as np

# Taylor rule parameters (revised version)
gamma = 0.5  # coefficient on inflation gap
delta = 1.0  # coefficient on output gap

# True values
pi_true = 4.0  # true inflation rate
pi_star = 2.0  # target inflation
y_true = -1.0  # true output gap

# Measurement errors
x_error = 2.0   # inflation measurement error
z_error = -1.5  # output gap measurement error

# Noisy observations
pi_obs = pi_true + x_error
y_obs = y_true + z_error

# Intended policy response (if true values known)
intended_response = gamma * (pi_true - pi_star) + delta * y_true

# Actual policy response (using noisy observations)
actual_response = gamma * (pi_obs - pi_star) + delta * y_obs

# Noise term
noise_term = actual_response - intended_response

# Verify the decomposition
expected_noise = gamma * x_error + delta * z_error

assert np.isclose(noise_term, expected_noise), "Noise decomposition failed"
assert np.isclose(noise_term, -0.5), "Noise term should be -0.5"
```
[d:toy_check]

## 6. Verification & Where It Breaks

The analysis relies on a two-equation VAR model with a recursive ordering that places output first, inflation second, and the federal funds rate last, assuming inflation does not contemporaneously influence output [s:013]. This identification strategy works because policy changes influence inflation and output with a lag of at least one quarter [s:013]. The model is estimated on quarterly data from 1960:1 to 1993:4 using data available as of 1994:4, with inflation reflecting the quarterly change of the GDP deflator and the output gap measured as the difference between actual and potential output as a fraction of potential output [s:014]. The simulations use historical values up to 1965Q4 as initial conditions and estimated residuals from 1966:1 to 1993:4 [s:015]. A critical assumption is that the specific choice of policy would not significantly influence the noise pattern in the data, paralleling the usual invariance of structural shocks to policy choice [s:019]. The analysis breaks down if the measurement noise is not exogenous to policy—for instance, if policymakers' attempts to stabilize the economy systematically alter the measurement process. The approach also assumes the estimated VAR structure remains stable over the simulation period, which may not hold if the economy undergoes structural changes. Finally, the real-time data vintage is limited to what was publicly available from the Federal Reserve, and the starting date for output gap data availability was not accidental but reflected the Council of Economic Advisers' regular production of potential output estimates from 1961 until 1981 [s:017].
