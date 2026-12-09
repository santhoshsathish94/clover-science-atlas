---
schema_version: '2.1'
id: W2605537144
kind: solved_problem
title: The Transmission of Monetary Policy Shocks
year: 2021
streams:
- economics
solved_by: Human
epistemic_status: replicated
distillation_status: trusted
source_tier: A
license: OA-Verified
source_sha256: 80196f0acf7b9fb1ca50bfad97fc4944ac2b6856566960901b503848e91ed99b
raw_observation:
  what_was_getting_in_the_way: Market-based monetary surprises are contaminated by central bank private
    information, making them predictable and autocorrelated, which biases impulse responses [s:007].
  what_changed: The authors orthogonalize market surprises against central bank forecasts and past surprises
    to isolate true exogenous shocks [s:010].
  what_moved: Identified monetary tightening becomes unequivocally contractionary with no price or output
    puzzles, with F-statistic dropping to 2.225 versus 3.572 for the Gertler-Karadi instrument and R-squared
    falling to 0.033 versus 0.140 [s:018].
one_sentence_insight: Informational rigidities and model misspecification compound to create false puzzles
  in monetary transmission [s:002].
the_trick: Build an informationally-robust instrument by orthogonalizing intraday federal funds futures
  surprises against Greenbook central bank forecasts and lagged surprises, stripping out the signalling
  channel where policy announcements leak private macroeconomic information [s:010]. Then estimate impulse
  responses via Bayesian Local Projections whose priors are centered on iterated VAR coefficients, with
  a hyperparameter λ(h) controlling how tightly the data must stay near the VAR-implied path versus freely
  departing from it [s:020]. This dual strategy simultaneously removes information leakage from the instrument
  and tames the bias-variance tradeoff in the estimator.
counterfactual: Without informationally-robust instruments, policy rate hikes conflate exogenous shocks
  with endogenous responses to future inflation, producing spurious price and output puzzles [s:016].
  The signalling channel can strongly influence measured transmission if not accounted for, making even
  the sign of responses depend on methodological choices [s:016].
enabling_conditions:
- Greenbook central bank forecasts for output, inflation, and unemployment are available for orthogonalization
  [s:011]
- Intraday federal funds futures data within 30-minute FOMC announcement windows provides high-frequency
  surprise measures [s:011]
- Pre-sample VAR estimates exist to construct informative priors for Bayesian Local Projections [s:022]
- Information asymmetries between central bank and public are moderate enough that orthogonalization is
  feasible [s:016]
problem_structure:
  objects: Time-series of monetary policy surprises measured as intraday federal funds futures movements
    around FOMC announcements, central bank macroeconomic forecasts (Greenbook), and macro outcomes (output,
    inflation, unemployment) [s:010].
  unknown: The causal impulse response functions of output and prices to a truly exogenous monetary policy
    shock, free from central bank information contamination [s:005].
  constraints: Market surprises must be orthogonal to central bank private forecasts and to their own
    past values; the estimator must balance VAR efficiency against Local Projection robustness under model
    misspecification [s:008].
  objective: Identify and estimate the true contractionary effect of monetary tightening on output and
    prices without sign reversals or puzzles [s:009].
  regime: Post-Volcker U.S. monetary policy era with FOMC announcement-driven variation; finite-sample
    regime where classical VAR misspecification and LP variance both bite [s:008].
  invariants: The sign and significance of the contractionary response to a properly identified monetary
    shock should be invariant across identification strategies once information leakage is removed [s:009].
failed_attempts:
- approach: High-frequency market-based instruments (e.g., Gertler-Karadi federal funds futures surprises)
  operator_class: prior_heuristic
  failure_class: non_identifiability_or_confounding
  why_it_failed: These instruments are predictable and autocorrelated, indicating sluggish expectation
    adjustment, and correlate with central banks' private macroeconomic forecasts, revealing a signalling
    channel that contaminates the shock measure [s:007].
  span: s:007
- approach: Classical VARs for impulse response estimation
  operator_class: prior_heuristic
  failure_class: ill_conditioning
  why_it_failed: Classical VARs produce efficient estimates but suffer bias under misspecification arising
    from lag order choices, insufficient information sets, unmodelled moving averages, and nonlinearities
    [s:008].
  span: s:008
- approach: Pure Local Projections without regularization
  operator_class: prior_heuristic
  failure_class: asymptotic_or_regime_breakdown
  why_it_failed: Local Projections are robust to misspecification but have high estimation variance, and
    theoretical gains from direct methods are rarely realized in practice due to estimation uncertainty
    [s:008].
  span: s:008
- approach: Romer-Romer narrative instrument
  operator_class: prior_heuristic
  failure_class: non_identifiability_or_confounding
  why_it_failed: The narrative Romer-Romer instrument remains orthogonal by construction but still shows
    predictability with an F-statistic of 3.372, indicating residual confounding [s:017].
  span: s:017
operator_interface:
  requires:
  - A noisy observable signal contaminated by an agent's private information about the target variable
  - Access to a second, partially overlapping information set (e.g., a privileged forecaster's projections)
    against which to residualize
  - A known or estimable temporal structure (AR coefficients) linking the contaminating signal to the
    target
  - Sufficient data to estimate a prior over impulse-response or coefficient space (e.g., via a reduced-form
    model)
  produces:
  - An orthogonalized innovation series uncorrelated with the contaminating information set
  - Unbiased dynamic response estimates (impulse responses) free from endogenous-reaction confounding
  - A regularized coefficient path interpolating between a high-bias/low-variance structured model and
    a low-bias/high-variance unrestricted model
  conflicts_with:
  - When the privileged information set is unavailable or fully public (orthogonalization becomes vacuous)
  - When information asymmetry is so extreme that the residualized signal has negligible variance (weak-instrument
    regime)
  - When the contaminating channel operates through nonlinearities not captured by linear projection
operator_card:
  operator_class: orthogonalization_or_nuisance_cancellation
  abstract_form: 'Residualize a noisy treatment signal against a correlated nuisance predictor set (private
    forecasts + own lags) to isolate the exogenous innovation, then regularize the resulting dynamic response
    estimates via Bayesian shrinkage toward a structured-model prior.

    '
  before_state: 'A treatment variable whose observed variation mixes true exogenous shocks with predictable
    components driven by an agent''s private information about future states, producing autocorrelated
    and endogenous-contaminated signals.

    '
  obstacle: 'The treatment signal is correlated with the agent''s private information set, so naive regression
    of outcomes on the treatment conflates causal effects with anticipatory responses, biasing impulse
    responses in both sign and magnitude.

    '
  transformation: '(1) Project the raw treatment signal orthogonally onto the complement of the span of
    (a) the privileged agent''s forecast variables and (b) lagged treatment innovations, yielding a residualized
    exogenous shock series. (2) Estimate dynamic responses via a Bayesian projection framework whose prior
    mean is derived from a structured (VAR) model''s iterated coefficients and whose prior tightness λ(h)
    controls the bias-variance tradeoff between the structured and unrestricted estimators.

    '
  invariant_exploited: 'Orthogonality condition: the residualized shock is constructed to be uncorrelated
    with the nuisance information set by construction (linear projection annihilates the collinear component).
    The Bayesian prior exploits the algebraic identity B_LP(h) = B_VAR^h linking structured-model coefficients
    to multi-step response functions.

    '
  cost_paid: 'Variance inflation from residualization (analogous to 1/sin²θ Frisch–Waugh–Lovell inflation
    when the nuisance predictor is highly collinear with the treatment). Requires external data on the
    privileged information set (e.g., confidential forecasts). The Bayesian regularization introduces
    prior sensitivity controlled by λ(h); misspecification of the structured model propagates into the
    prior mean.

    '
  preconditions:
  - A measurable, partially overlapping privileged information set exists and is observable to the researcher
  - The contaminating component is linearly predictable from the nuisance variables (or well-approximated
    by a linear projection)
  - A structured reduced-form model (e.g., VAR) is estimable on a pre-sample to construct informative
    priors
  - The treatment signal has sufficient residual variance after orthogonalization (not a weak instrument)
  failure_modes:
  - When the privileged information set is unobservable or fully public, orthogonalization is vacuous
    and the original bias persists
  - When information asymmetry is extreme, the residualized signal has near-zero variance, entering a
    weak-instrument regime with unreliable inference
  - When the true contaminating channel is nonlinear (e.g., threshold or signalling effects), linear projection
    fails to fully remove the bias
  - When the structured model used to construct priors is severely misspecified, the Bayesian shrinkage
    pulls estimates toward incorrect prior means
sources:
- id: W2605537144
  title: The Transmission of Monetary Policy Shocks
  url: https://doi.org/10.1257/mac.20180124
solves:
- P-the-transmission-of-monetary-policy-shocks
uses:
- kl-projection-policy-improvement
breaks_obstacle:
- endogenous-policy-response-confounding
depends_on: []
combines_with: []
provenance:
  memory_snapshot_sha: 91f2857cc2b0
  domain_engineer:
    role: eng-03
    exec_on: eng-02
    box: BoxA
    port: '19002'
    tok_s: 59.47
  clarity_editor:
    role: eng-08
    exec_on: eng-18
    box: BoxE
  operator_normalizer:
    role: eng-10
    exec_on: eng-00
    box: BoxA
  intake_triage:
    role: eng-11
    exec_on: eng-07
    box: BoxB
  faithfulness_auditor:
    role: eng-18
    exec_on: eng-17
    box: BoxE
    score: 5
  blind_critic:
    role: eng-16
    exec_on: eng-05
    box: BoxB
    score: 4
---

## 0. One-Sentence Insight & The Trick
- **What Was Getting In The Way:** Market-based monetary surprises are predictable and autocorrelated because they leak central bank private information, contaminating identification of exogenous policy shocks [s:007].
- **What Changed:** The authors orthogonalize market surprises against central bank Greenbook forecasts and past surprises to isolate true exogenous policy shocks [s:010].
- **What Moved:** Identified monetary tightening becomes unequivocally contractionary with no evidence of price or output puzzles [s:002].
- **One-Sentence Insight:** Informational rigidities and model misspecification compound to create false puzzles in monetary transmission [s:002].
- **The Trick:** Use Bayesian Local Projections regularized by VAR priors to bridge the bias-variance tradeoff while filtering information leakage from instruments [s:020].
- **Counterfactual:** Without informationally-robust instruments, policy rate hikes conflate exogenous shocks with endogenous responses to future inflationary pressures [s:016].

## 1. What Was the Problem?
Dynamic responses of output and prices to monetary policy lack robustness across identification strategies, sample periods, and model specifications [s:005]. Most variation in monetary aggregates reflects systematic policy responses to economic conditions rather than random disturbances to the central bank's reaction function [s:005]. Isolating causal effects requires separating unexpected exogenous policy shifts from endogenous reactions to current or forecast economic states [s:005]. The central bank and private agents operate with non-nested information sets, creating different beliefs about the economy [s:006]. Previous studies report controversial results where even the sign of responses depends on methodological choices [s:005]. This uncertainty persists despite fifty years of empirical research and many methodological advances [s:005].

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)
High-frequency instruments used to identify monetary shocks are predictable and autocorrelated, indicating sluggish adjustment of expectations [s:007]. Market-based revisions following policy announcements correlate with central banks' private macroeconomic forecasts, revealing a signalling channel [s:007]. The authors formally test and reject the null of full information for all instruments for monetary policy shocks used in leading identification schemes [s:007]. Classical VARs produce efficient parameter estimates but suffer bias under misspecification, while Local Projections are robust but have high estimation variance [s:008]. Common misspecifications arise from lag order choices, insufficient information sets, unmodelled moving average components, and nonlinearities [s:008]. Empirical studies indicate theoretical gains from direct methods are rarely realized in practice due to high estimation uncertainty and over-parametrisation [s:008].

## 3. What Solution Worked
The authors construct an informationally-robust instrument by orthogonalizing market surprises against central bank economic projections and past market surprises [s:010]. They introduce Bayesian Local Projections that span the model space between VARs and LPs with minimal restrictions on impulse response shapes [s:006]. The instrument uses intraday movements in federal funds futures within a 30-minute window around FOMC announcements [s:011]. Bayesian Local Projections regularize LP responses using priors centered on iterated VAR estimates while allowing data to select the optimal degree of departure from priors [s:020]. This approach finds monetary contraction is unequivocally and significantly recessionary with no evidence of puzzles [s:009].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)
1. Build monthly market surprises from daily federal funds futures movements within 30-minute windows around FOMC announcements [s:010].
2. Orthogonalize surprises against Greenbook forecasts for output, inflation, and unemployment to remove central bank private information [s:011].
3. Include lags of market surprises to filter past information leakage [s:011].
4. Estimate Local Projections with Normal-inverse Wishart priors informed by VAR coefficients estimated over a pre-sample [s:022].
5. Use hyperparameter λ(h) to regulate prior tightness and determine overall departure from VAR-based priors [s:022].
6. Map VAR coefficients to LP coefficients via B(h) = B^h to construct prior means for each horizon [s:022].
7. Test for predictability using regressions on own lags and central bank forecast revisions [s:017].
8. Verify instrument orthogonality through F-statistics showing reduced predictability compared to raw surprises [s:018].
9. Estimate impulse responses showing contractionary effects on output and prices without puzzles [s:009].
10. Document credit channel magnifying contraction through responses of both credit and financial markets [s:009].

## 5. Concrete Walkthrough / Core Equation
Consider a toy model where agents update beliefs about fundamentals x_t following an AR(1) process x_t = ρx_{t-1} + ξ_t [s:013]. At time t̄, agents receive noisy signals s_i,t = x_t + ν_i,t and update forecasts using Kalman gain K1 [s:014]. The central bank announces policy rate based on its forecast, providing a public signal [s:015]. Aggregate expectation revisions follow the Lemma formula: F̄x_t - F̲x_t = (1-K2)(1-K1)[prior belief error] + K2(1-K1)ξ_t + K2[ν_cb,t̄ - (1-K1)ρν_cb,t-1] + additional terms [s:015]. This equation shows how policy announcements trigger belief updates proportional to average forecast revisions [s:015]. The Kalman gains K1, K2 determine how much agents weight new signals versus prior beliefs [s:015].

```python
# [d:toy_check]
import numpy as np

# Toy Kalman gain calculation for belief update from Lemma [s:015]
K1 = 0.6   # Agent's Kalman gain at t̄ (pre-announcement)
K2 = 0.8   # Agent's Kalman gain at t̲ (post-announcement)
rho = 0.9  # AR coefficient for fundamentals
xi_t = 0.5  # Structural shock at time t
nu_cb_t = 0.3  # Central bank observational noise at t̄
nu_cb_prev = 0.2  # Previous period central bank noise

# Compute the two key terms from the Lemma formula [s:015]
# Term 1: K2(1-K1)ξ_t — shock transmission through post-announcement gain
term1 = K2 * (1 - K1) * xi_t
# Term 2: K2[ν_cb,t̄ - (1-K1)ρν_cb,t-1] — noise transmission
term2 = K2 * (nu_cb_t - (1 - K1) * rho * nu_cb_prev)

# Verify term1: 0.8 * 0.4 * 0.5 = 0.16
assert np.isclose(term1, 0.16), f"term1={term1}, expected 0.16"
# Verify term2: 0.8 * (0.3 - 0.4*0.9*0.2) = 0.8 * (0.3 - 0.072) = 0.8*0.228 = 0.1824
assert np.isclose(term2, 0.1824), f"term2={term2}, expected 0.1824"
# Verify K2 > K1 (post-announcement gain exceeds pre-announcement)
assert K2 > K1, "Post-announcement Kalman gain should exceed pre-announcement"
# Verify combined revision is positive (contractionary shock interpretation)
revision = term1 + term2
assert revision > 0, f"Combined revision={revision}, expected positive"
```

## 6. Verification & Where It Breaks
The informationally-robust instrument MPIt shows an R-squared of 0.033 in predictability regressions compared to 0.140 for the Gertler-Karadi instrument and 0.202 for the Romer-Romer narrative series [s:018]. The F-statistic for predictability of MPIt is 2.225, substantially lower than 3.572 for the Gertler-Karadi instrument [s:018]. Table 1 reports that the narrative instrument is orthogonal to central bank forecasts by construction, while the MPIt instrument achieves orthogonality through explicit projection [s:017]. The signalling channel can strongly influence transmission of monetary impulses and the central bank's ability to stabilize the economy if not accounted for [s:016]. A policy rate hike can be interpreted by informationally constrained agents either as a contractionary monetary shock or as an endogenous response to inflationary pressures, and these two scenarios imply profoundly different evolutions for macroeconomic aggregates [s:016].
