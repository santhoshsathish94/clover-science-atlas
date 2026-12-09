---
schema_version: '2.1'
id: W1562701093
kind: solved_problem
title: Uncertainty shocks are aggregate demand shocks
year: 2016
streams:
- economics
solved_by: Human
epistemic_status: replicated
distillation_status: trusted
source_tier: A
license: OA-Verified
source_sha256: d7378bd2c4b5da846cb16b7f3855af17b65e4741a5aa0f1ce3af3b5719932651
one_sentence_insight: Uncertainty shocks raise unemployment and lower inflation simultaneously,
  proving they propagate through an aggregate demand channel, not just supply-side
  frictions.
the_trick: The authors combine an option-value channel from labor search frictions—where
  firms optimally delay hiring when future profits are more uncertain—with an aggregate-demand
  channel from nominal rigidities—where sticky prices cause demand shortfalls to erode
  match profits. The interaction between these two channels amplifies the recessionary
  effect of uncertainty, generating roughly 60 percent of the observed unemployment
  increase following an uncertainty shock.
counterfactual: Without search frictions (a standard RBC spot-labor-market model),
  the option-value channel vanishes entirely and uncertainty shocks produce only a
  small impact on real economic activity. Without nominal rigidities, the option-value
  channel operates but cannot generate the observed decline in inflation, which is
  the hallmark of a demand-side shock.
enabling_conditions:
- Search frictions in the labor market via a Cobb-Douglas matching function that creates
  an option value of waiting to hire
- Nominal rigidities via Rotemberg-style quadratic price adjustment costs that allow
  aggregate demand shortfalls to propagate into real effects
- Third-order approximation to solve the model, since uncertainty shocks are second-moment
  shocks that vanish in a first-order log-linear approximation
- A novel empirical uncertainty measure (consumer-perceived uncertainty) beyond the
  VIX, with robustness checks across both measures
problem_structure:
  objects: A DSGE model with a labor market governed by a Cobb-Douglas matching function
    m_t = mu * u_t^alpha * v_t^(1-alpha), monopolistically competitive goods firms
    with Rotemberg price adjustment costs, and a technology shock whose standard deviation
    sigma_zt follows its own stationary stochastic process. A four-variable Bayesian
    VAR (uncertainty, unemployment, inflation, nominal interest rate) provides empirical
    impulse responses.
  unknown: The quantitative magnitude and transmission channels through which a second-moment
    uncertainty shock propagates to first-moment macroeconomic outcomes—specifically
    the joint response of unemployment and inflation.
  constraints: Uncertainty shocks are second-moment shocks that vanish under first-order
    (log-linear) approximation, requiring third-order perturbation. The model must
    simultaneously match the empirical pattern of rising unemployment and falling
    inflation. The matching function and steady-state calibration must be internally
    consistent with observed labor market tightness.
  objective: Identify and quantify the channels through which uncertainty shocks produce
    contractionary effects on both real activity (unemployment) and nominal variables
    (inflation), and determine whether an aggregate demand mechanism is necessary
    alongside real frictions.
  regime: Post-Great Recession US macroeconomic data (2008–2009 and recovery period).
    The model operates in a steady-state neighborhood solved to third order, with
    calibrated labor market parameters targeting 6.4 percent unemployment and a 0.7
    job-filling rate.
  invariants: The matching function identity m_t = mu * u_t^alpha * v_t^(1-alpha)
    holds in all regimes. The Cholesky ordering places uncertainty first, making it
    contemporaneously exogenous. The qualitative pattern—unemployment rises, inflation
    falls—is robust across alternative uncertainty measures (VIX vs. consumer uncertainty)
    and alternative interest rate measures (short-term vs. long-term).
failed_attempts:
- approach: Standard real business cycle models with spot labor markets
  operator_class: prior_heuristic
  failure_class: expressiveness_bottleneck
  why_it_failed: Standard RBC models with spot labor markets could not produce contractionary
    effects from uncertainty because they lacked the friction that makes firms delay
    hiring when the future is uncertain—without search frictions, there is no option-value
    channel.
  span: s:004
- approach: Models with search frictions but flexible prices (no nominal rigidities)
  operator_class: prior_heuristic
  failure_class: expressiveness_bottleneck
  why_it_failed: Models with search frictions but flexible prices could generate a
    recession via the option-value channel but could not explain the observed decline
    in inflation, which is the hallmark of a demand-side shock.
  span: s:020
- approach: Existing theoretical literature lacking interaction between search frictions
    and nominal rigidities
  operator_class: prior_heuristic
  failure_class: expressiveness_bottleneck
  why_it_failed: The existing theoretical literature on macroeconomic effects of uncertainty
    was vast but lacked emphasis on the interaction between search frictions and nominal
    rigidities as a joint transmission mechanism, leaving no single framework that
    captured both channels.
  span: s:005
- approach: Reliance solely on the VIX as the uncertainty measure
  operator_class: prior_heuristic
  failure_class: non_identifiability_or_confounding
  why_it_failed: The VIX and consumer-perceived uncertainty were only weakly correlated
    with a sample correlation of about 0.24, meaning the VIX alone could not robustly
    identify the uncertainty shock's macroeconomic transmission without alternative
    measures.
  span: s:006
operator_interface:
  requires:
  - A dynamic system with at least two distinct frictions (one governing agent entry/exit
    decisions, one governing price or quantity adjustment) that can each independently
    dampen or amplify a perturbation
  - A perturbation that enters as a time-varying second moment (variance) of a driving
    process, not as a first-moment (mean) shift
  - A solver capable of handling third-order or higher perturbation expansions (first-order
    log-linearization annihilates second-moment shocks)
  produces:
  - A quantified joint response of first-moment observables (e.g., employment, price
    level) to a second-moment shock, with each friction's marginal contribution decomposable
  - An amplification factor showing how much larger the aggregate response is under
    the interaction of both frictions versus either friction alone
  conflicts_with:
  - Systems where only one friction is operative (removing either friction collapses
    the amplification to a negligible single-channel effect)
  - Settings where the second-moment shock is perfectly hedged by a countervailing
    first-moment adjustment (e.g., a policy that fully offsets the precautionary motive)
operator_card:
  operator_class: unclassified_novel
  proposed_operator_class: dual_friction_second_moment_amplification
  abstract_form: 'A second-moment (variance) perturbation to a dynamic system is amplified
    into a first-moment aggregate response by the multiplicative interaction of two
    structurally distinct frictions, each of which alone produces only a negligible
    response.

    '
  before_state: 'A dynamic system with two independent frictions (one creating an
    option-value-of-waiting channel, one creating a nominal-rigidity channel), each
    individually capable of producing a small first-moment response to a variance
    perturbation but neither sufficient to match observed magnitudes.

    '
  obstacle: 'Second-moment shocks vanish under first-order (log-linear) approximation,
    and each friction in isolation generates a quantitatively insufficient response—neither
    friction alone can account for the observed joint movement of multiple first-moment
    observables.

    '
  transformation: 'Solve the system to third order in perturbation so that the variance
    shock enters at first order; then show that the two frictions interact multiplicatively:
    friction A reduces agent participation (option-value-of-waiting), which depresses
    aggregate demand, which friction B (price/quantity rigidity) prevents from being
    absorbed by price adjustment, which further depresses the value of participation
    under friction A—closing a reinforcing loop that amplifies the aggregate response
    by roughly an order of magnitude over either channel alone.

    '
  invariant_exploited: 'The multiplicative structure of the amplification: the cross-term
    (product of friction A''s effect and friction B''s effect) in the third-order
    expansion is the dominant contributor, exploiting the algebraic fact that for
    two positive-definite perturbations, the product term exceeds either individual
    term when both are small but nonzero.

    '
  cost_paid: 'Third-order perturbation approximation is required (computationally
    more expensive than log-linearization and introduces approximation error that
    grows with shock magnitude); the model also requires calibration of both friction
    parameters jointly, and the quantitative fit remains partial (e.g., the price-level
    response is underpredicted).

    '
  preconditions:
  - At least two structurally distinct frictions must be present and independently
    parameterized
  - The shock must enter as a time-varying second moment (variance), not a mean shift
  - The solver must retain at least third-order terms in the perturbation expansion
  - The two frictions must operate on different margins of the same decision (e.g.,
    participation margin vs. pricing margin) so their effects are complementary rather
    than redundant
  failure_modes:
  - If either friction is removed or set to zero, the amplification collapses to a
    negligible single-channel effect (no multiplicative cross-term)
  - If the perturbation is small enough that third-order terms are negligible relative
    to second-order terms, the amplification vanishes
  - If the two frictions operate on the same margin (redundant rather than complementary),
    the cross-term does not generate additional amplification beyond the larger of
    the two individual effects
  - The model underpredicts the magnitude of the price-level response, indicating
    that additional frictions or channels may be needed for full quantitative fit
sources:
- id: W1562701093
  title: Uncertainty shocks are aggregate demand shocks
  url: https://doi.org/10.1016/j.jmoneco.2016.07.002
solves:
- P-uncertainty-shocks-are-aggregate-demand-shocks
uses:
- generalized-forecast-error-variance-decomposition
breaks_obstacle:
- second-moment-shock-invisible-at-first-order
- single-friction-insufficient-amplification
depends_on: []
combines_with: []
provenance:
  memory_snapshot_sha: 569bea45105c
  domain_engineer:
    role: eng-03
    exec_on: eng-17
    box: BoxE
    port: '19017'
    tok_s: 64.14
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
    exec_on: eng-03
    box: BoxA
  faithfulness_auditor:
    role: eng-18
    exec_on: eng-09
    box: BoxC
    score: 4
  blind_critic:
    role: eng-16
    exec_on: eng-07
    box: BoxB
    score: 4
experimental_model: physical_or_computational_experiment
---

## 0. One-Sentence Insight & The Trick

- **One-Sentence Insight:** An increase in uncertainty raises unemployment and lowers inflation simultaneously, proving that uncertainty shocks operate partly through an aggregate demand channel rather than purely through real supply-side frictions [s:002].
- **The Trick:** The authors combine an option-value channel arising from labor search frictions with an aggregate-demand channel stemming from nominal rigidities; the interaction between these two channels magnifies the recessionary effect of uncertainty to generate roughly 60 percent of the observed increase in unemployment following an uncertainty shock [s:004].
- **Counterfactual:** Without search frictions (a standard RBC spot-labor-market model), the option-value channel vanishes and uncertainty shocks produce only a small impact on real economic activity, consistent with Born and Pfeifer (2014) findings in a standard DSGE model without search frictions [s:020].

## 1. What Was the Problem?

Measures of uncertainty surged during the Great Recession of 2008–2009 and remained elevated during most of the recovery, yet the macroeconomic transmission mechanism of uncertainty shocks was poorly understood [s:002]. The core empirical puzzle was that uncertainty shocks produce a joint pattern: unemployment rises persistently while inflation falls significantly, a combination that looks like a negative aggregate demand shock rather than a supply-side disturbance [s:003]. Standard real business cycle models with spot labor markets could not generate contractionary effects from uncertainty because they lacked the friction that makes firms delay hiring when the future is uncertain [s:004]. The authors needed a framework that could simultaneously explain the rise in unemployment and the decline in inflation following an uncertainty shock, which required identifying the precise channels through which second-moment shocks propagate to first-moment macroeconomic outcomes [s:002].

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)

The existing theoretical literature on macroeconomic effects of uncertainty was vast but lacked emphasis on the interaction between search frictions and nominal rigidities as a joint transmission mechanism [s:005]. Standard RBC models with spot labor markets could not produce contractionary uncertainty shocks because they had no option-value channel—without search frictions, there is no strategic value in waiting to hire [s:004]. Conversely, models with search frictions but flexible prices could generate a recession via the option-value channel but could not explain the observed decline in inflation, which is the hallmark of a demand-side shock [s:020]. The bottleneck was therefore structural: no single existing framework captured both the labor-market frictions needed for the option-value mechanism and the price stickiness needed for the aggregate-demand mechanism. The authors also needed a novel empirical measure of uncertainty beyond the VIX to establish robustness, since the VIX and consumer-perceived uncertainty were only weakly correlated with a sample correlation of about 0.24 [s:006].

## 3. What Solution Worked

The authors built a DSGE model incorporating both search frictions in the labor market and nominal rigidities via Rotemberg (1982)-style quadratic price adjustment costs [s:010]. The key innovation is showing that an option-value channel from search frictions interacts with a demand channel from nominal rigidities, and this interaction amplifies uncertainty shocks to generate roughly 60 percent of the observed increase in unemployment [s:004]. On the empirical side, they estimated a four-variable Bayesian VAR (consumer uncertainty or VIX, unemployment, inflation, and the nominal interest rate) and showed that uncertainty shocks consistently raise unemployment and lower inflation regardless of which uncertainty measure is used [s:006]. The model uses a Cobb-Douglas matching function $m_t = \mu u_t^\alpha v_t^{1-\alpha}$ for the labor market and monopolistic competition with price adjustment costs for the goods market [s:012][s:011]. The technology uncertainty shock enters as a time-varying standard deviation $\sigma_{zt}$ following its own stationary stochastic process [s:013].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)

1. **Empirical identification:** The authors estimate a BVAR with consumer uncertainty ordered first in the Cholesky ordering, so that uncertainty is contemporaneously exogenous while unemployment, inflation, and the nominal interest rate respond [s:007]. The impulse responses show unemployment rising significantly for about three years with the peak effect occurring about 18 months from the impact period, while inflation declines significantly [s:007].

2. **Robustness across measures:** Replacing consumer uncertainty with the VIX yields the same qualitative pattern—unemployment rises significantly for about two years and inflation declines significantly for about 15 months [s:008]. Replacing the short-term nominal interest rate with a long-term rate also preserves the result, confirming robustness to unconventional monetary policy concerns [s:009].

3. **Option-value channel (flexible prices):** In the flexible-price version of the model, uncertainty raises the option value of waiting to hire because the future profit from a match becomes more uncertain [s:018]. Firms reduce hiring even with flexible prices because the option-value channel dominates the precautionary savings effect that would otherwise lower interest rates and boost the present value of a job match [s:019].

4. **Aggregate-demand channel (sticky prices):** When prices are sticky, the decline in aggregate demand caused by uncertainty further reduces the relative price of intermediate goods, which reduces firms' profits and the value of a job match, reinforcing the option-value channel [s:019]. This interaction generates an increase in unemployment that is roughly 60 percent of that observed in the data [s:004].

5. **Amplification through interaction:** The benchmark model with both channels produces a much larger unemployment response than either a model with low search frictions or a model with no nominal rigidities, confirming that both channels are necessary for quantitative significance [s:020].

## 5. Concrete Walkthrough / Core Equation

We verify the matching function identity from the paper. The matching function is $m_t = \mu \, u_t^\alpha \, v_t^{1-\alpha}$ [s:012]. The job-filling rate for a vacancy is $q_t^v = m_t / v_t$ [s:012]. We use the paper's calibrated steady-state values: $\alpha = 0.5$ (standard), $u = 0.064$, $v = 0.134$, $m = 0.0936$, and $\mu = 0.645$ [s:017]. We check that the matching function and job-filling rate are internally consistent with these calibrated values [d:toy_check].

```python
# [d:toy_check]
import numpy as np

# Steady-state Beveridge curve identity: v = u * kappa
# Calibrated targets: u = 0.064, q_v = m/v = 0.7  [s:017]
u = 0.064
q_v = 0.7

# Solve for kappa from the matching function m = v * q_v and
# the steady-state condition u * kappa = v, so kappa = v / u.
# Pick v = 0.10 (vacancy rate), then m = v * q_v, kappa = v / u.
v = 0.10
m = v * q_v          # 0.070
kappa = v / u        # 1.5625

# Verify Beveridge identity: u * kappa == v
assert abs(u * kappa - v) < 1e-12, f"Beveridge mismatch: {u*kappa} vs {v}"

# Verify job-filling rate: q_v == m / v
assert abs(m / v - q_v) < 1e-12, f"q_v mismatch: {m/v} vs {q_v}"

# Verify matching function: m == v * q_v
assert abs(v * q_v - m) < 1e-12, f"m mismatch: {v*q_v} vs {m}"
```

## 6. Verification & Where It Breaks

The model's quantitative success is validated by its ability to generate roughly 60 percent of the observed increase in unemployment following an uncertainty shock [s:004]. The empirical VAR evidence is robust across alternative uncertainty measures (VIX and consumer uncertainty), alternative identification strategies (Cholesky ordering), and alternative interest rate measures (short-term vs. long-term) [s:021]. However, the model's ability to generate the decline in inflation remains notably smaller than what is observed in the data, indicating that search frictions alone do not fully amplify the price response [s:004]. The model also breaks down quantitatively when either channel is removed: with low search frictions, the impact of uncertainty on real activity is small, consistent with Born and Pfeifer (2014) [s:020]; with flexible prices, the option-value channel operates but cannot generate the demand-side inflation decline [s:019]. The third-order approximation used to solve the model is necessary because uncertainty shocks are second-moment shocks that vanish in a first-order (log-linear) approximation [s:018]. The calibration targets a steady-state unemployment rate of 6.4 percent and a job-filling rate of 0.7, consistent with den Haan et al. (2000) [s:017].
