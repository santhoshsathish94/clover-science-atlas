---
schema_version: '2.1'
id: W3121401171
kind: solved_problem
title: 'Illiquidity and stock returns: cross-section and time-series effects'
year: 2002
streams:
- economics
solved_by: Human
epistemic_status: replicated
distillation_status: trusted
source_tier: A
license: OA-Verified
source_sha256: 95d20ab6133fe1e8df1a639f0089d538dbcfab190fea4f076bce1d89e54ed48c
one_sentence_insight: Stock expected return rises with illiquidity, and this holds
  both cross-sectionally across stocks and over time via market-level illiquidity
  fluctuations.
the_trick: Replace hard-to-obtain microstructure measures (bid-ask spreads, order-flow
  slopes) with a single daily-data ratio—ILLIQ, the average daily ratio of absolute
  stock return to dollar volume—computable for most stock markets over long time series.
  This simple proxy captures price impact per dollar traded using only publicly available
  daily return and volume data, enabling both cross-sectional and time-series tests
  that were previously impossible.
counterfactual: Without this simple proxy, researchers would remain confined to intra-day
  transaction and quote data that is largely unavailable in most markets and not available
  for long time periods even in the U.S., making time-series tests of the illiquidity-return
  relationship impossible.
enabling_conditions:
- Daily return and dollar volume data available for most stock markets over long time
  series
- ILLIQ validated against known proxies (negatively correlated with dollar volume,
  market cap, price, turnover)
- Fama-MacBeth cross-sectional regression methodology providing robust coefficient
  estimates over 408 months
- Mean-adjustment of ILLIQ to isolate within-year cross-sectional variation from year-to-year
  market-level variation
- Autoregressive model for expected market illiquidity enabling time-series prediction
problem_structure:
  objects: Daily stock returns, dollar trading volumes, and derived illiquidity ratios
    per stock per year; market-level aggregate illiquidity (AILLIQ); stock characteristics
    including beta, size, dividend yield, past returns, turnover, and total risk (SDRET).
  unknown: Whether expected stock excess return is an increasing function of illiquidity,
    both cross-sectionally (across stocks) and over time (market-level illiquidity
    fluctuations predicting future excess returns).
  constraints: Only daily return and volume data available (no intra-day microstructure
    data for most markets); NYSE stocks only to avoid NASDAQ market-maker volume distortions;
    stocks below $5 excluded due to minimum tick noise; illiquidity measure must be
    computable over long time series for time-series tests.
  objective: Establish that stock expected return is positively and significantly
    related to illiquidity, controlling for risk proxies like beta and total risk,
    and demonstrate this relationship holds in both cross-section and time series.
  regime: Large cross-section of NYSE stocks over 34 years (1964–1997), 408 monthly
    observations; annual market-level aggregates for time-series analysis; daily data
    aggregated to annual averages.
  invariants: ILLIQ remains positively and significant after controlling for beta,
    size, dividend yield, past returns, dollar volume, turnover, and total risk; effect
    is stable across two 17-year subperiods (1964–1980 and 1981–1997); illiquidity
    premium is distinct from risk premium.
failed_attempts:
- approach: Intra-day microstructure measures (bid-ask spreads, effective spreads,
    price impact slopes from Kyle-type models, probability of information-based trading)
  operator_class: prior_heuristic
  failure_class: missing_observable
  why_it_failed: These fine-grained microstructure measures require transaction-by-transaction
    and quote data that is largely unavailable in most markets globally, and even
    in the U.S. such data does not extend over long time periods, making time-series
    tests impossible.
  span: s:008
- approach: Amivest liquidity ratio (sum of daily volume divided by sum of absolute
    return)
  operator_class: prior_heuristic
  failure_class: expressiveness_bottleneck
  why_it_failed: The Amivest liquidity ratio existed but lacked the intuitive interpretation
    of measuring the average daily association between a unit of volume and the price
    change, making it less interpretable as a direct measure of price impact per dollar
    traded.
  span: s:011
- approach: Cross-sectional-only tests of the Amihud-Mendelson (1986) hypothesis
  operator_class: prior_heuristic
  failure_class: non_identifiability_or_confounding
  why_it_failed: Prior tests examined only the cross-sectional relationship across
    stocks, leaving untested whether over time expected market illiquidity positively
    affects ex ante stock excess return, and stock excess return had been considered
    solely as compensation for risk, ignoring a potential compensation component for
    illiquidity.
  span: s:004
operator_interface:
  requires:
  - A pair of observable daily (or periodic) quantities—one capturing magnitude of
    response, the other capturing scale of activity—both available over a long enough
    time series to average
  - The ratio of these two quantities must be monotonically related to the latent
    construct of interest (higher ratio ⇒ higher latent illiquidity)
  - The latent construct must vary across both entities (cross-section) and over time
    (time-series) to enable dual testing
  produces:
  - A single scalar per entity per period that proxies a previously unobservable latent
    variable using only routinely recorded data
  - A testable monotone relationship between the proxy and expected return (or analogous
    outcome) in both cross-section and time-series
  conflicts_with:
  - When the numerator conflates the target signal with a dominant nuisance variable
    (e.g., volatility subsumes the ratio's information)
  - When the denominator's recording convention differs across entities (e.g., different
    market microstructure rules change the meaning of volume), breaking cross-entity
    comparability
operator_card:
  operator_class: change_of_representation
  abstract_form: 'Replace an unobservable latent property with a computable ratio
    of two routinely recorded quantities (absolute response magnitude to activity
    scale), averaged over a time window, thereby converting an intractable measurement
    problem into a tractable scalar proxy suitable for both cross-sectional and time-series
    regression.

    '
  before_state: 'A latent property of each entity (e.g., friction, cost, resistance)
    that governs its expected payoff is hypothesized but cannot be measured because
    the fine-grained data needed (transaction-level or quote-level observations) is
    unavailable for most entities and over most time periods.

    '
  obstacle: 'The only known measures of the latent property require high-frequency,
    entity-specific observational data that does not exist at scale or over long horizons,
    making any time-series test of the hypothesized relationship impossible.

    '
  transformation: 'Construct a daily ratio of |response| to activity-scale for each
    entity, average over a year to obtain a single annual scalar, then mean-adjust
    across entities within each year to separate cross-sectional variation from aggregate
    temporal variation; feed the scalar into a two-step procedure (autoregressive
    expectation model, then regression on outcome).

    '
  invariant_exploited: 'The ratio |response|/activity-scale is monotonically related
    to the latent friction under the assumption that higher friction produces larger
    price (or outcome) changes per unit of activity; this monotone relationship is
    invariant to the specific scale of volume or activity level, allowing entities
    of vastly different sizes to be compared on a common axis.

    '
  cost_paid: 'The numerator conflates the target signal with return volatility (or
    analogous noise), so the proxy is not a pure measure of the latent property; additionally,
    the proxy is only valid when the denominator''s recording convention is uniform
    across entities, and the autoregressive expectation model assumes naive one-step-ahead
    forecasting of the latent variable.

    '
  preconditions:
  - Two observable quantities per entity per period—one proportional to response magnitude,
    one proportional to activity scale—must be recorded uniformly across all entities
  - The time series of the ratio must be long enough (e.g., ≥ one year of daily observations)
    to average out transient noise
  - A control variable for the dominant nuisance (e.g., total volatility) must be
    available to verify the proxy is not subsumed by it
  failure_modes:
  - When the denominator's meaning shifts across entities (e.g., different trading
    conventions), the ratio loses cross-entity comparability
  - When the numerator is dominated by a nuisance variable (e.g., extreme volatility
    spikes), the proxy measures the nuisance rather than the latent friction
  - When entities are too small or too thinly traded, the ratio becomes numerically
    unstable or undefined (division by near-zero activity)
  - When the autoregressive model for expected aggregate level is misspecified (e.g.,
    structural breaks in the latent variable), the time-series test loses power or
    produces spurious significance
  dimension_preserving: true
  bijective: true
sources:
- id: W3121401171
  title: 'Illiquidity and stock returns: cross-section and time-series effects'
  url: https://doi.org/10.1016/s1386-4181(01)00024-6
solves:
- P-illiquidity-and-stock-returns-cross-section-and-time-ser
uses:
- ratio-of-magnitudes-as-proxy
- mean-adjustment-isolates-cross-sectional-from-temporal
- two-step-expectation-then-test
breaks_obstacle:
- high-dimensional-unobservable-quantity-blocks-empirical-test
- microstructure-data-unavailable-for-time-series
depends_on: []
combines_with: []
provenance:
  domain_engineer:
    role: eng-03
    exec_on: eng-03
    box: BoxA
    port: '19003'
    tok_s: 61.43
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
    exec_on: eng-09
    box: BoxC
  faithfulness_auditor:
    role: eng-18
    exec_on: eng-09
    box: BoxC
    score: 5
  blind_critic:
    role: eng-16
    exec_on: eng-16
    box: BoxE
    score: 5
experimental_model: physical_or_computational_experiment
---

## 0. One-Sentence Insight & The Trick

- **One-Sentence Insight:** Stock expected return is an increasing function of stock illiquidity, and this relationship holds not only across stocks in cross-section but also over time—expected market illiquidity positively affects ex ante stock excess return, implying an illiquidity premium that helps explain the equity premium puzzle [s:002][s:003].
- **The Trick:** Replace hard-to-obtain microstructure measures (bid-ask spreads, order-flow slopes) with a single daily-data ratio—ILLIQ, the average daily ratio of absolute stock return to dollar volume—computable for most stock markets over long time series [s:003][s:008].
- **Counterfactual:** Without this simple proxy, researchers would remain confined to intra-day transaction and quote data that is largely unavailable in most markets and not available for long time periods even in the U.S., making time-series tests of the illiquidity-return relationship impossible [s:008].

## 1. What Was the Problem?

The hypothesis that stock expected return increases with illiquidity was proposed by Amihud and Mendelson (1986), but prior tests examined only the cross-sectional relationship across stocks [s:003]. No study had tested whether, over time, expected market illiquidity positively affects ex ante stock excess return (the stock return in excess of the Treasury bill rate) [s:004]. Stock excess return, traditionally called "risk premium," had been considered solely as compensation for risk, ignoring a potential compensation component for illiquidity [s:004]. The gap was twofold: (1) no time-series test of the illiquidity-return link existed, and (2) existing illiquidity measures required microstructure data on transactions and quotes that was largely unavailable in most markets around the world, and even in the U.S. was not available for long time periods [s:008].

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)

Existing measures of illiquidity relied on intra-day continuous data on transactions and quotes—bid-ask spreads, effective spreads, price impact slopes from Kyle-type models, and the probability of information-based trading [s:006][s:008]. These fine-grained microstructure measures require transaction-by-transaction and quote data that is largely unavailable in most markets globally, and even in the U.S. such data does not extend over long time periods [s:008]. Without long time series, it was impossible to study whether market-level illiquidity fluctuates over time and whether those fluctuations predict future stock excess returns. The Amivest liquidity ratio (sum of daily volume divided by sum of absolute return) existed but lacked the intuitive interpretation of measuring the average daily association between a unit of volume and the price change [s:011]. The bottleneck was purely a data-availability problem: the right theoretical hypothesis existed, but no feasible empirical measure could support a time-series test.

## 3. What Solution Worked

The paper introduces ILLIQ, defined as the average daily ratio of absolute stock return to its dollar volume, averaged over a year [s:003][s:010]. This measure uses only daily return and volume data, which is readily available for most stock markets over long time series [s:008]. The paper then employs a two-step methodology: first, estimate expected market illiquidity via an autoregressive model on annual average illiquidity (AILLIQ); second, test whether ex ante stock excess return is an increasing function of expected illiquidity [s:038][s:039]. For cross-sectional tests, the paper uses the Fama-MacBeth (1973) method, regressing monthly stock returns on stock characteristics estimated from the prior year, producing 408 monthly coefficient estimates over 1964–1997 [s:016][s:032]. The ILLIQ variable is mean-adjusted to isolate within-year cross-sectional variation from year-to-year market-level variation [s:024][s:025].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)

1. **Construct ILLIQ from daily data.** For each stock $i$ in year $y$, compute the average of $|R_{it}| / \text{DollarVolume}_{it}$ over all trading days, yielding a single illiquidity number per stock per year [s:010]. This captures the daily price response associated with one dollar of trading [s:003].
2. **Validate ILLIQ against known proxies.** ILLIQ is negatively correlated with dollar volume ($-0.668$), market capitalization ($-0.611$), price ($-0.459$), and turnover, confirming it captures illiquidity as expected [s:022]. It is also positively and strongly related to microstructure estimates of illiquidity [s:024].
3. **Run cross-sectional Fama-MacBeth regressions.** Regress monthly stock returns on mean-adjusted ILLIQ, beta, past returns, and other controls for each of 408 months (1964–1997), then average the coefficients and test significance [s:016][s:032]. The mean coefficient on ILLIQ is $0.131$ with $t = 5.73$, and remains positive and significant across subperiods ($0.204$, $t=4.78$; $0.123$, $t=6.04$) [s:034].
4. **Test time-series effect.** Estimate expected market illiquidity via an autoregressive model: $\ln\text{AILLIQ}_y^E = c_0 + c_1 \cdot \ln\text{AILLIQ}_{y-1}$, then regress annual market excess return on expected illiquidity, testing $f_1 > 0$ [s:039][s:040][s:042]. Results strongly support that expected market illiquidity positively affects ex ante stock excess return [s:004].
5. **Confirm illiquidity is distinct from risk.** When total risk (SDRET) is included in the cross-sectional model, its coefficient is insignificant and negative, while ILLIQ remains positive and significant, showing the illiquidity effect is not a risk proxy [s:035].

## 5. Concrete Walkthrough / Core Equation

Consider a toy market with two stocks over three days. Stock A trades frequently with large dollar volume and small absolute returns (liquid). Stock B trades infrequently with small dollar volume and large absolute returns (illiquid). We compute ILLIQ for each stock as the average of $|R_t| / \text{DollarVol}_t$ across days, then verify that the illiquid stock has a higher ILLIQ, consistent with the paper's finding that ILLIQ captures price impact per dollar traded [d:toy_check].

```python
# [d:toy_check]
import numpy as np

# Stock A: liquid (high volume, small price moves)
abs_ret_A = np.array([0.001, 0.002, 0.001])
dollar_vol_A = np.array([1e8, 1.2e8, 0.9e8])

# Stock B: illiquid (low volume, large price moves)
abs_ret_B = np.array([0.01, 0.015, 0.008])
dollar_vol_B = np.array([1e5, 0.8e5, 1.1e5])

# ILLIQ = mean(|return| / dollar_volume)
illiq_A = np.mean(abs_ret_A / dollar_vol_A)
illiq_B = np.mean(abs_ret_B / dollar_vol_B)

# Illiquid stock must have higher ILLIQ
assert illiq_B > illiq_A, "ILLIQ should be higher for the illiquid stock"

# Verify the ratio interpretation: ILLIQ ~ price impact per dollar traded
# For stock B, each dollar of trading moves price ~100x more than stock A
ratio = illiq_B / illiq_A
assert ratio > 10, f"ILLIQ ratio should be large, got {ratio}"

print(f"ILLIQ_A = {illiq_A:.2e}, ILLIQ_B = {illiq_B:.2e}, ratio = {ratio:.1f}")
print("Toy check passed: illiquid stock has higher ILLIQ.")
```

[d:toy_check]

## 6. Verification & Where It Breaks

The cross-sectional results are robust: ILLIQ's positive and significant coefficient survives inclusion of beta, size, dividend yield, past returns, dollar volume, turnover, and total risk (SDRET) [s:034][s:035]. The effect is stable across two 17-year subperiods (1964–1980 and 1981–1997) [s:034]. The time-series test confirms that expected market illiquidity positively affects ex ante stock excess return, supporting the existence of an illiquidity premium [s:004][s:038]. However, the measure has limitations: ILLIQ conflates price impact with return volatility in its numerator, though the paper shows SDRET does not subsume ILLIQ's effect [s:035]. The cross-sectional tests are confined to NYSE stocks to avoid microstructure differences with NASDAQ, where volume figures have a different meaning because trading is done almost entirely through market makers [s:016][s:018]. Stocks priced below $5 are excluded because the minimum tick of $1/8 adds noise to estimations [s:019][s:021]. The autoregressive model for expected market illiquidity assumes investors form expectations based solely on the prior year's realized illiquidity ($c_1 > 0$), which is a simplification of actual investor behavior [s:042].
