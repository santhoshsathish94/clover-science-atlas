---
schema_version: '2.1'
id: W3123957507
kind: solved_problem
title: 'Resurrecting the (C)CAPM: A Cross‐Sectional Test When Risk Premia Are Time‐Varying'
year: 2001
streams:
- economics
solved_by: Human
epistemic_status: replicated
distillation_status: trusted
source_tier: A
license: OA-Verified
source_sha256: a314528a2d4ad274ee9123df1bfbce02cdd59b419dc5f7f0ae9e3ce68f968b5c
one_sentence_insight: The CAPM and CCAPM fail empirically only because prior tests assumed constant risk
  premia; allowing those premia to vary with an observable conditioning variable recovers roughly 70 percent
  cross-sectional explanatory power.
the_trick: Replace the constant-coefficient stochastic discount factor with a conditional version whose
  coefficients are linear functions of an observable conditioning variable, then algebraically expand
  the product into an unconditional three-factor model with a scaled interaction term. This converts an
  intractable conditional estimation problem into a standard Fama-MacBeth cross-sectional regression with
  constant coefficients.
counterfactual: Without the algebraic expansion trick, testing conditional models requires estimating
  the full joint conditional distribution of returns and the discount factor, whose parameter count is
  infeasible given typical sample sizes. The conditional model remains theoretically correct but empirically
  untestable.
enabling_conditions:
- An observable proxy for the log consumption-wealth ratio (cay-hat) constructed from consumption, asset
  wealth, and labor income
- Linearity of the time-varying coefficients in the conditioning variable, which keeps the expanded model
  to three constant-coefficient factors
- Availability of Fama-MacBeth cross-sectional regression machinery and Shanken corrections for standard
  errors
problem_structure:
  objects: Stochastic discount factor (pricing kernel) M_{t+1}, excess returns R_{e,t+1}, conditioning
    variable z_t, and cross-sectional average returns on 25 size/book-to-market portfolios.
  unknown: The correct specification of the pricing kernel that explains cross-sectional variation in
    average asset returns, specifically whether time-varying risk premia restore the CAPM and CCAPM.
  constraints: The pricing kernel must be a linear function of tradable factors; the conditioning variable
    must be observable (human capital is unobservable); sample size is limited to 141 quarterly observations
    per portfolio, ruling out highly parameterized GMM approaches.
  objective: Maximize cross-sectional R-squared in explaining average returns across 25 portfolios, or
    equivalently, identify a pricing kernel that is not rejected by cross-sectional tests.
  regime: Finite-sample quarterly time series (1963–1998, 141 observations) with 25 cross-sectional portfolios;
    large-N, moderate-T panel regime.
  invariants: The algebraic identity between the conditional linear factor model and the unconditional
    scaled multifactor model holds exactly regardless of the conditioning variable's distribution; the
    number of factors in the expanded model equals one plus the number of linear terms in the coefficient
    specification.
failed_attempts:
- approach: Unconditional static CAPM with constant risk premia
  operator_class: prior_heuristic
  failure_class: non_identifiability_or_confounding
  why_it_failed: The static CAPM treated risk premia as constant over time, but empirical evidence documented
    substantial time-variation in expected excess returns; ignoring this variation caused the model to
    explain virtually none of the cross-sectional return variation, roughly 1 percent R-squared on 25
    portfolios.
  span: s:003
- approach: Unconditional consumption CAPM (CCAPM)
  operator_class: prior_heuristic
  failure_class: non_identifiability_or_confounding
  why_it_failed: The intertemporal consumption CAPM, despite incorporating time-varying investment opportunities
    in theory, was also tested with constant-coefficient specifications and proved empirically disappointing,
    failing cross-sectional tests just as badly as the static CAPM.
  span: s:003
- approach: Direct estimation of fully conditional pricing kernel models
  operator_class: prior_heuristic
  failure_class: combinatorial_blowup
  why_it_failed: Properly testing conditional models would require estimating the full joint conditional
    distribution of asset returns and the discount factor, but the number of parameters in any reasonably
    flexible conditional specification is typically infeasible given the sample sizes commonly encountered.
  span: s:005
- approach: Using the theoretically ideal conditioning variable (log consumption-aggregate wealth ratio)
    directly
  operator_class: prior_heuristic
  failure_class: missing_observable
  why_it_failed: The theoretically ideal conditioning variable requires observing human capital, which
    is unobservable, making direct use of the log consumption-aggregate wealth ratio impossible without
    constructing a proxy from observable components.
  span: s:006
operator_interface:
  requires:
  - A time-varying coefficient model whose coefficients are linear in a single conditioning variable
  - An observable proxy for the theoretically ideal conditioning variable (constructed from measurable
    aggregates sharing a common stochastic trend)
  - Sufficient cross-sectional breadth (many test assets) to identify the expanded factor structure via
    cross-sectional regression
  produces:
  - An unconditional multifactor model with constant coefficients and an interaction factor, testable
    by standard cross-sectional regression
  - A tractable parameterization that replaces infeasible joint conditional estimation with a small set
    of constant-coefficient factors
  conflicts_with:
  - When the true coefficient dependence on the conditioning variable is strongly nonlinear, the linear
    specification produces sign-flipping coefficients and mis-specified risk prices
  - When the conditioning variable proxy is a poor predictor of future returns, the interaction factor
    adds noise without explanatory gain
operator_card:
  operator_class: dimensional_lifting
  abstract_form: 'Lift a time-varying-coefficient model into a higher-dimensional unconditional model
    by treating the product of the conditioning variable and the original factor as a new independent
    factor, thereby converting a conditional specification with intractably many parameters into an unconditional
    specification with a small number of constant-coefficient factors.

    '
  before_state: 'A stochastic discount factor (or analogous pricing kernel) whose coefficients vary over
    time as linear functions of a conditioning variable, requiring estimation of a full joint conditional
    distribution that is infeasible given available sample sizes.

    '
  obstacle: 'The parameter count of any reasonably flexible conditional specification exceeds what the
    sample can support, and the theoretically ideal conditioning variable is unobservable, blocking direct
    estimation of the conditional model.

    '
  transformation: 'Substitute linear-in-z coefficient functions into the conditional model and algebraically
    expand, producing an unconditional model with three constant-coefficient factors (constant, scaling
    variable, interaction term). Replace the unobservable ideal conditioning variable with a constructed
    observable proxy from measurable aggregates.

    '
  invariant_exploited: 'Exact algebraic identity: a bilinear expansion (a_0 + a_1 z)(1) + (b_0 + b_1 z)
    R equals a_0 + a_1 z + b_0 R + b_1 z R, which is a lossless reparameterization—no approximation is
    introduced by the expansion itself.

    '
  cost_paid: 'One additional factor is added to the model (the interaction term), consuming one degree
    of freedom. The linear specification of coefficient dependence on z is an approximation that can produce
    sign-flipping coefficients and whose risk-price coefficients lose the straightforward conditional-covariance
    interpretation. The observable proxy for the ideal conditioning variable introduces measurement error
    relative to the unobservable target.

    '
  preconditions:
  - Coefficient time-variation is approximately linear in a single conditioning variable
  - An observable proxy exists that correlates with the theoretically ideal conditioning variable
  - Cross-sectional breadth (many test assets) is available to identify the expanded factor structure
  failure_modes:
  - Strongly nonlinear dependence of coefficients on the conditioning variable causes the linear specification
    to misfit, with coefficients changing sign spuriously
  - The interaction factor's risk-price coefficients lack a clean conditional-covariance interpretation,
    limiting economic interpretability
  - If the observable proxy is a poor predictor of future returns, the interaction factor adds noise rather
    than explanatory power
  - Limited sample size constrains estimation precision and rules out more flexible GMM approaches
sources:
- id: W3123957507
  title: 'Resurrecting the (C)CAPM: A Cross‐Sectional Test When Risk Premia Are Time‐Varying'
  url: https://doi.org/10.1086/323282
solves:
- P-resurrecting-the-c-capm-a-cross-sectional-test-when-risk
uses:
- conditional-linear-factor-expansion
- observable-proxy-construction
breaks_obstacle:
- infeasible-conditional-parameter-count
- unobservable-conditioning-variable
depends_on: []
combines_with: []
provenance:
  memory_snapshot_sha: c242ec5bdd91
  domain_engineer:
    role: eng-03
    exec_on: eng-00
    box: BoxA
    port: '19000'
    tok_s: 64.99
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
    exec_on: eng-17
    box: BoxE
  faithfulness_auditor:
    role: eng-18
    exec_on: eng-00
    box: BoxA
    score: 5
  blind_critic:
    role: eng-16
    exec_on: eng-00
    box: BoxA
    score: 5
---

## 0. One-Sentence Insight & The Trick

- **One-Sentence Insight:** The static CAPM and consumption CAPM fail empirically not because the underlying theory is wrong, but because prior tests ignored time-varying risk premia; once you allow the pricing kernel's coefficients to fluctuate with a conditioning variable, the conditional (C)CAPM explains nearly 70 percent of cross-sectional return variation on 25 Fama-French portfolios, compared to roughly 1 percent for the unconditional static CAPM [s:008].
- **The Trick:** Replace the constant-coefficient stochastic discount factor $M_{t+1} = a + b R_{e,t+1}$ with a conditional version $M_{t+1} = a_t + b_t R_{e,t+1}$ where $a_t$ and $b_t$ are linear functions of a conditioning variable $z_t$, then algebraically expand this into an unconditional three-factor model with a scaled interaction term $z_t R_{e,t+1}$, which can be tested with standard cross-sectional regressions [s:011].
- **Counterfactual:** Without this scaling trick, testing conditional models would require estimating the full joint conditional distribution of returns and the discount factor—a task whose parameter count is "typically infeasible given the sample sizes commonly encountered" [s:005].

## 1. What Was the Problem?

The CAPM of Sharpe (1964) and Lintner (1965) had long been a pillar of academic finance, but mounting evidence showed it was "simply inconsistent with numerous empirical regularities of cross-sectional asset pricing data" [s:003]. Most damning, the CAPM displayed virtually no power to explain the cross-section of average returns on assets sorted by book-to-market equity ratios [s:003]. The intertemporal consumption CAPM (CCAPM), which was supposed to remedy the static nature of the CAPM by incorporating time-varying investment opportunities, also proved disappointing empirically [s:003]. Both models were rejected repeatedly in cross-sectional tests. The core puzzle was not merely that these models failed, but why they failed so consistently and so badly, especially given their strong theoretical foundations [s:004].

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)

Previous tests treated risk premia as constant over time, but a large and growing body of empirical work documented time-variation in expected excess returns [s:004]. If risk premia vary, then the parameters in the stochastic discount factor will vary according to changing investor expectations of future excess returns, meaning the CAPM becomes a linear function of the market return with time-varying weights [s:004]. The bottleneck was methodological: to properly test conditional models, one would need to estimate the full joint conditional distribution of asset returns and the discount factor, but the number of parameters in any reasonably flexible conditional specification is "typically infeasible given the sample sizes commonly encountered" [s:005]. Additionally, the theoretically ideal conditioning variable—the log consumption-aggregate wealth ratio—requires observing human capital, which is unobservable [s:006]. Prior work lacked both a tractable estimation strategy for conditional models and a practical proxy for the key conditioning variable.

## 3. What Solution Worked

Lettau and Ludvigson specify the pricing kernel as a conditional linear factor model where the coefficients $a_t$ and $b_t$ are linear functions of a conditioning variable $z_t$, then expand this into an unconditional scaled multifactor model: $M_{t+1} = a_0 + a_1 z_t + b_0 R_{e,t+1} + b_1(z_t R_{e,t+1})$ [s:011]. This reformulation converts a conditional model into a testable unconditional three-factor model with constant coefficients, estimable via standard Fama-MacBeth cross-sectional regressions [s:011]. The conditioning variable they use is $\widehat{cay}_t$, an observable proxy for the log consumption-aggregate wealth ratio, constructed as $\widehat{cay}_t = c^*_t - 0.31 a^*_t - 0.59 y^*_t$ from consumption, asset wealth, and labor income [s:019]. Applied to the 25 Fama-French size/book-to-market portfolios, the scaled consumption CAPM explains nearly 70 percent of cross-sectional variation in average returns, about as well as the Fama-French three-factor model, in stark contrast to the roughly 1 percent explained by the unconditional static CAPM [s:008].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)

1. **Start with a conditional linear factor model.** The stochastic discount factor is $M_{t+1} = a_t + b_t R_{e,t+1}$, where $a_t$ and $b_t$ are time-varying and capture fluctuations in risk premia driven by investor expectations [s:010].
2. **Specify $a_t$ and $b_t$ as linear functions of a conditioning variable $z_t$.** Set $a_t = a_0 + a_1 z_t$ and $b_t = b_0 + b_1 z_t$, which is a tractable linear approximation to potentially complex state-dependence [s:011].
3. **Expand into an unconditional scaled multifactor model.** Substituting yields $M_{t+1} = a_0 + a_1 z_t + b_0 R_{e,t+1} + b_1(z_t R_{e,t+1})$, a three-factor model with constant coefficients that includes the interaction term $z_t R_{e,t+1}$ as an additional factor [s:011].
4. **Choose $\widehat{cay}_t$ as the conditioning variable.** The log consumption-aggregate wealth ratio $cay_t$ summarizes investor expectations of discounted future returns to the market portfolio, since consumption and aggregate wealth share a common stochastic trend but deviate in the short term based on changing return expectations [s:006]. Since human capital is unobservable, $\widehat{cay}_t$ is constructed from observable consumption, asset wealth, and labor income [s:018].
5. **Test via Fama-MacBeth cross-sectional regressions.** The unconditional three-factor model is estimated on 25 Fama-French portfolios using quarterly data from 1963 to 1998 (141 observations per portfolio), with Shanken (1992) corrections for standard errors [s:020][s:021].
6. **Result: the scaled consumption CAPM explains nearly 70 percent of cross-sectional return variation**, performing about as well as the Fama-French three-factor model and vastly better than the unconditional CAPM's roughly 1 percent [s:008].

## 5. Concrete Walkthrough / Core Equation

The core algebraic identity is the expansion of the conditional linear factor model into the scaled multifactor form. Consider a toy example with a single conditioning variable $z_t$ and a single fundamental factor $R_{e,t+1}$. We set $a_t = a_0 + a_1 z_t$ and $b_t = b_0 + b_1 z_t$, then verify that $M_{t+1} = a_t + b_t R_{e,t+1}$ equals $a_0 + a_1 z_t + b_0 R_{e,t+1} + b_1 z_t R_{e,t+1}$ [d:toy_check].

```python
# [d:toy_check]
import sympy as sp

# Define symbolic variables
a0, a1, b0, b1, z, Re = sp.symbols('a0 a1 b0 b1 z R_e')

# Conditional linear factor model: M = a_t + b_t * R_e
a_t = a0 + a1 * z
b_t = b0 + b1 * z
M_conditional = a_t + b_t * Re

# Expanded unconditional scaled multifactor form
M_expanded = a0 + a1 * z + b0 * Re + b1 * z * Re

# Verify algebraic identity
assert sp.simplify(M_conditional - M_expanded) == 0, "Identity failed"

# Numeric spot-check with fixed values
a0_v, a1_v, b0_v, b1_v, z_v, Re_v = 0.01, 0.02, 0.03, 0.04, 0.5, 0.10
M_num = (a0_v + a1_v * z_v) + (b0_v + b1_v * z_v) * Re_v
M_exp_num = a0_v + a1_v * z_v + b0_v * Re_v + b1_v * z_v * Re_v
assert abs(M_num - M_exp_num) < 1e-12, "Numeric check failed"
print(f"M_conditional = {M_num:.6f}, M_expanded = {M_exp_num:.6f} — identity holds")
```

The identity confirms that the conditional model with time-varying $a_t$ and $b_t$ is algebraically equivalent to an unconditional model with three constant-coefficient factors: the constant $a_0$, the scaling variable $z_t$, and the interaction $z_t R_{e,t+1}$ [s:011]. This is what makes the conditional model testable with standard cross-sectional regression methods.

## 6. Verification & Where It Breaks

The paper validates its approach through several checks. The forecasting pre-test shows that $\widehat{cay}_t$ has predictive power for asset returns and macroeconomic variables, serving as a meaningful conditioning variable [s:022]. The scaled consumption CAPM achieves roughly 70 percent cross-sectional $R^2$ on 25 Fama-French portfolios, compared to about 1 percent for the unconditional static CAPM, demonstrating a dramatic improvement [s:008]. The authors also test alternative scaling factors—the log dividend-price ratio and the default yield spread between BAA and AAA bonds—to check robustness [s:020]. However, the linear specification of $b_t = b_0 + b_1 z_t$ inherits properties of linear forecasting models, meaning $b_t$ may change sign from time to time, which is "purely a result of the linear regression specification" [s:013]. The individual risk-price coefficients $\lambda_j$ in the scaled multifactor model do not have the straightforward interpretation of risk prices in a conditional linear factor model, because the conditional covariance $\text{Cov}_t(f_{t+1}, f'_{t+1})$ is not estimated [s:013]. The sample is limited to 141 quarterly observations per portfolio, which constrains the econometric approach and rules out GMM methods that "did not deliver stable results" [s:020].
