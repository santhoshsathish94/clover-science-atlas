---
schema_version: '2.1'
id: PMC-7467874
kind: solved_problem
title: 'COVID-19 and stock market volatility: An industry level analysis'
year: 2020
streams:
- economics
solved_by: Human
epistemic_status: replicated
distillation_status: trusted
source_tier: A
license: OA-Verified
source_sha256: 327296eadc54ddf65a88cca2d3f4b569512b386fd1241ec7110273d296e657b2
raw_observation:
  what_was_getting_in_the_way: Prior work treated the U.S. stock market as a single homogeneous entity,
    assuming aggregate index-level analysis captured all volatility dynamics, when in fact equity returns
    and volatility at the sector level are heterogeneous depending on each sector's exposure to pandemic
    risk [s:006]. Additionally, highly correlated economic variables created multi-collinearity that blocked
    structural linear models from cleanly identifying which indicators actually drove volatility changes
    [s:014].
  what_changed: The authors applied a Markov Switching AR(1) model to objectively identify the regime
    boundary (February 24, 2020) from low to high volatility, then decomposed risk into total, systematic,
    and idiosyncratic components across 30 industries using a two-year rolling window, and used three
    machine learning feature selection methods (CART-Variable Importance, Genetic Algorithm, Random Forest)
    to isolate the most influential economic indicators from a collinear set of 10 candidates [s:008][s:010][s:014].
  what_moved: Total risk increased significantly across all 30 industries (t-statistics all >2.0), with
    petroleum and natural gas showing the largest shift (increase of 3.92) and food production the smallest
    (0.70) [s:018]. The regression showed total risk increases by 4.03 percent per one percent increase
    in deaths versus a decrease of only 1.30 percent per one percent increase in recoveries, confirming
    a negativity bias roughly 2:1 in magnitude [s:028][s:032].
one_sentence_insight: Daily volatility changes in U.S. stock markets are driven more by pandemic news
  (deaths and recoveries) than by traditional economic indicators, and negative news is approximately
  twice as impactful as positive news [s:033].
the_trick: Using percentage of daily deaths as a proxy for negative news and percentage of daily recoveries
  as a proxy for positive news, then regressing daily risk changes on these alongside ML-selected economic
  indicators, cleanly separates the pandemic information channel from the macroeconomic channel [s:009][s:015].
  The MS-AR(1) regime identification removes arbitrary date selection, and the three-algorithm feature
  selection consensus (VIX, Fed Target Range, EPUI) resolves multi-collinearity among 10 economic indicators
  by requiring agreement across CART, GA, and Random Forest before any variable enters the regression
  [s:008][s:014].
counterfactual: Without the MS-AR(1) regime identification, the pre/post-COVID sample split would be arbitrary;
  without ML feature selection, multi-collinearity among 10 economic indicators would obscure which variables
  matter; without industry-level decomposition, the heterogeneous impact on defensive versus aggressive
  sectors would remain invisible [s:008][s:014][s:022].
enabling_conditions:
- Daily industry-level return data for 30 U.S. industries with sufficient granularity to compute rolling-window
  risk decomposition (M=503 observations per window)
- Daily pandemic reporting data (deaths and recoveries) available at sufficient frequency to construct
  percentage-change news proxies
- A collinear but economically meaningful set of 10 macro-financial indicators (VIX, WTI crude, Fed Target
  Range, LIBOR, EFFR, TED spread, High Yield Bond Index, EPUI, TERM, etc.) whose joint selection can be
  cross-validated by multiple ML algorithms
- A two-regime structure in volatility that is detectable by a Markov Switching model rather than requiring
  an exogenous break date
problem_structure:
  objects: Daily return series for 30 U.S. industry portfolios; a two-year rolling window (M=503) of those
    returns; time-varying CAPM betas regressed on the CRSP Value Weighted market index; 10 collinear macro-financial
    indicators; daily percentage-change series for pandemic deaths and recoveries.
  unknown: The structural break date separating low- and high-volatility regimes; the decomposition of
    total risk into systematic and idiosyncratic components per industry; the subset of economic indicators
    that independently explain daily risk changes; and the relative magnitude of pandemic-news coefficients
    versus economic-indicator coefficients.
  constraints: The 10 economic indicators are highly correlated with each other, creating severe multi-collinearity
    that prevents direct OLS identification [s:014]. The sample period is short (January 2–April 30, 2020),
    limiting asymptotic properties [s:007]. Industry-level heterogeneity in pandemic exposure means aggregate
    analysis masks sector-specific dynamics [s:006].
  objective: Identify which variables—pandemic news proxies or macroeconomic indicators—most strongly
    and independently explain daily changes in total, systematic, and idiosyncratic risk across 30 industries,
    and quantify the asymmetry between negative and positive news effects.
  regime: Short-sample daily-frequency financial econometrics during an acute regime shift (January–April
    2020), with a two-year rolling window for risk estimation and a two-regime Markov Switching structure
    for break identification.
  invariants: The negativity bias (|γ₃| > |γ₄|, deaths coefficient magnitude exceeding recoveries coefficient
    magnitude) holds universally across all 30 industries [s:032]. All 30 industries show t-statistics
    >2.0 for total risk increases between regimes, confirming the regime shift is not driven by a few
    outliers [s:018]. VIX, Fed Target Range, and EPUI are consistently selected by all three ML feature
    selection algorithms [s:014].
failed_attempts:
- approach: Aggregate index-level analysis treating the U.S. stock market as a single homogeneous entity
  operator_class: prior_heuristic
  failure_class: non_identifiability_or_confounding
  why_it_failed: Aggregate index-level analysis assumed homogeneity in stock market returns and volatility,
    but equity returns and volatility at the sector level are likely heterogeneous depending on the extent
    a particular sector is exposed to pandemic risk, meaning a single aggregate measure would mask which
    industries bore the most damage [s:006].
  span: s:006
- approach: Structural linear regression on all 10 economic indicators simultaneously without feature
    selection
  operator_class: prior_heuristic
  failure_class: ill_conditioning
  why_it_failed: The 10 economic indicators examined (VIX, WTI crude oil prices, Federal Target Range,
    Overnight LIBOR, Effective Federal Fund Rate, TED spread, High Yield Bond Index, EPUI, TERM, and others)
    were highly correlated with each other, making it impossible to build a structural linear model without
    severe multi-collinearity contaminating coefficient estimates [s:014].
  span: s:014
- approach: Prior pandemic studies (SARS, Ebola) examining stock market performance without industry-level
    risk decomposition or pandemic-news channel separation
  operator_class: prior_heuristic
  failure_class: missing_observable
  why_it_failed: Prior research on pandemics like SARS and Ebola had examined stock market performance,
    but few studies established a direct link between the pandemic and financial market volatility at
    the industry level, and no prior work had cleanly separated the information channel of pandemic news
    (deaths, recoveries) from the macroeconomic channel (interest rates, oil prices, credit spreads) in
    explaining daily volatility changes [s:004][s:005][s:006].
  span: s:005
operator_interface:
  requires:
  - A time series exhibiting at least two distinct statistical regimes (different mean or variance) separated
    by an unknown breakpoint
  - A set of candidate explanatory variables that are mutually correlated (multi-collinear)
  - A target variable decomposable into multiple additive components (e.g., total = systematic + idiosyncratic)
  - Two or more proxy signals encoding opposing-valence information about a common exogenous shock
  produces:
  - An objectively identified regime boundary (structural break date) without arbitrary date selection
  - A reduced set of non-redundant explanatory variables selected by consensus of multiple independent
    feature-selection algorithms
  - Component-wise regime-shift estimates per sub-unit, revealing heterogeneous exposure
  - A signed asymmetry ratio quantifying relative impact of negative vs. positive shock news
  conflicts_with:
  - When the time series is stationary with a single regime (MS-AR(1) cannot identify a spurious break)
  - When candidate variables are mutually orthogonal (ML feature selection adds no value over OLS)
  - When the sample period is too short for the rolling-window variance estimator to converge
  - When the exogenous shock proxy is confounded with endogenous feedback (reverse causality)
operator_card:
  operator_class: unclassified_novel
  proposed_operator_class: regime_break_decomposition_with_consensus_feature_selection
  abstract_form: 'A three-stage pipeline that (1) identifies an unknown structural break in a time series
    via a regime-switching model, (2) decomposes a composite target into additive sub-components and estimates
    regime-shift magnitudes per sub-unit, and (3) applies consensus of multiple independent feature-selection
    algorithms to isolate the most influential predictors from a collinear candidate set, then regresses
    the decomposed target changes on the selected predictors plus opposing-valence shock proxies to quantify
    asymmetric driver effects.

    '
  before_state: 'A single aggregate time series assumed homogeneous, with a collinear set of candidate
    explanatory variables and no principled way to identify the regime boundary or select which variables
    matter; sub-unit heterogeneity is invisible.

    '
  obstacle: '(1) Aggregate analysis masks heterogeneous sub-unit responses to a shock. (2) Multi-collinearity
    among candidate predictors makes any single linear model''s coefficient estimates unstable and uninterpretable.
    (3) Without an objective regime-detection method, the pre/post-breakpoint sample split is arbitrary.

    '
  transformation: 'Step 1 — Fit a Markov-switching AR(1) to the aggregate series to objectively locate
    the regime boundary. Step 2 — Decompose the target into additive components (total, systematic, idiosyncratic)
    via rolling-window variance and time-varying regression betas, then compute mean regime-shift differences
    per sub-unit. Step 3 — Run three independent feature-selection algorithms (tree-based importance,
    genetic search, ensemble importance) on the collinear candidate set and retain only variables selected
    by all methods. Step 4 — Construct opposing-valence shock proxies (negative-news and positive-news
    percentages) and regress component-wise target changes on the consensus-selected predictors plus both
    proxies, yielding signed coefficients whose relative magnitudes reveal asymmetry.

    '
  invariant_exploited: 'Additive decomposability of the target (total risk = systematic + idiosyncratic)
    allows component-wise regime comparison; the Markov-switching likelihood provides a principled, data-driven
    breakpoint that is invariant to arbitrary date choices; consensus across algorithmically independent
    feature selectors filters out collinear noise without requiring orthogonality assumptions.

    '
  cost_paid: '(1) Rolling-window variance estimation requires a minimum window length (here M=503), sacrificing
    short-run resolution. (2) Consensus feature selection across three algorithms is computationally heavier
    than single-method selection. (3) The linear regression specification assumes additive, constant-coefficient
    effects within each regime, leaving 60% of variance unexplained (adjusted R² ≈ 0.40). (4) Shock proxies
    based on cumulative counts assume markets respond to levels rather than surprise relative to expectations.

    '
  preconditions:
  - The time series must exhibit at least two statistically distinguishable regimes (different mean or
    variance levels)
  - Candidate explanatory variables must be mutually correlated enough that naive inclusion causes multi-collinearity
  - The target variable must be additively decomposable into sub-components amenable to separate regime-shift
    estimation
  - Two opposing-valence proxy signals for the exogenous shock must be constructible from observable data
  - Sufficient sub-unit granularity must exist for heterogeneous responses to be distinguishable from
    aggregate noise
  failure_modes:
  - If the series is stationary with a single regime, the MS-AR(1) model may identify a spurious breakpoint
    with no economic meaning
  - If candidate variables are already orthogonal, consensus feature selection provides no advantage over
    standard OLS and adds unnecessary computational cost
  - If the rolling window is too short relative to the data frequency, variance estimates are noisy and
    regime-shift t-statistics lose power
  - If the shock proxy measures cumulative levels rather than surprise (innovation), the regression captures
    level effects rather than information-driven volatility changes, breaking down once markets fully
    price in the shock
  - If sub-unit responses are homogeneous, the decomposition adds complexity without revealing new information
    beyond the aggregate
sources:
- id: PMC-7467874
  title: 'COVID-19 and stock market volatility: An industry level analysis'
  url: https://doi.org/10.1016/j.frl.2020.101748
solves:
- P-covid-19-and-stock-market-volatility-an-industry-level-a
uses:
- arima-decomposition-of-volatility-into-predictable-and-unpredicted-components
breaks_obstacle:
- aggregate-homogeneity-masking-sector-heterogeneity
- multi-collinearity-blocking-variable-identification
depends_on: []
combines_with: []
provenance:
  memory_snapshot_sha: 0827d4f9cfe2
  domain_engineer:
    role: eng-03
    exec_on: eng-16
    box: BoxE
    port: '19016'
    tok_s: 61.05
  clarity_editor:
    role: eng-08
    exec_on: eng-15
    box: BoxD
  operator_normalizer:
    role: eng-10
    exec_on: eng-09
    box: BoxC
  intake_triage:
    role: eng-11
    exec_on: eng-17
    box: BoxE
  faithfulness_auditor:
    role: eng-18
    exec_on: eng-15
    box: BoxD
    score: 5
  blind_critic:
    role: eng-16
    exec_on: eng-16
    box: BoxE
    score: 4
---

## 0. One-Sentence Insight & The Trick

- **What Was Getting In The Way:** Prior work treated the U.S. stock market as a single homogeneous entity, assuming aggregate index-level analysis captured all volatility dynamics, when in fact equity returns and volatility at the sector level are heterogeneous depending on each sector's exposure to pandemic risk [s:006]. Additionally, highly correlated economic variables created multi-collinearity that blocked structural linear models from cleanly identifying which indicators actually drove volatility changes [s:014].
- **What Changed:** The authors applied a Markov Switching AR(1) model to objectively identify the regime boundary (February 24, 2020) from low to high volatility, then decomposed risk into total, systematic, and idiosyncratic components across 30 industries using a two-year rolling window, and used three machine learning feature selection methods (CART-Variable Importance, Genetic Algorithm, Random Forest) to isolate the most influential economic indicators from a collinear set of 10 candidates [s:008][s:010][s:014].
- **What Moved:** Total risk increased significantly across all 30 industries (t-statistics all >2.0), with petroleum and natural gas showing the largest shift (increase of 3.92) and food production the smallest (0.70) [s:018]. The regression showed total risk increases by 4.03 percent per one percent increase in deaths versus a decrease of only 1.30 percent per one percent increase in recoveries, confirming a negativity bias roughly 2:1 in magnitude [s:028][s:032].
- **One-Sentence Insight:** Daily volatility changes in U.S. stock markets are driven more by pandemic news (deaths and recoveries) than by traditional economic indicators, and negative news is approximately twice as impactful as positive news [s:033].
- **The Trick:** Using percentage of daily deaths as a proxy for negative news and percentage of daily recoveries as a proxy for positive news, then regressing daily risk changes on these alongside ML-selected economic indicators, cleanly separates the pandemic information channel from the macroeconomic channel [s:009][s:015].
- **Counterfactual:** Without the MS-AR(1) regime identification, the pre/post-COVID sample split would be arbitrary; without ML feature selection, multi-collinearity among 10 economic indicators would obscure which variables matter; without industry-level decomposition, the heterogeneous impact on defensive versus aggressive sectors would remain invisible [s:008][s:014][s:022].

## 1. What Was the Problem?

The onset of the SARS-CoV-2 pandemic in early 2020 produced unprecedented volatility in U.S. financial markets, with the CBOE Volatility Index (VIX) surging over 80 on March 16, 2020, surpassing its 2008 record, and the DJIA dropping over 12 percent in a single day [s:003]. The core problem was understanding what drove this volatility at a granular level—specifically, which industries were most affected, whether the volatility increase was systematic or idiosyncratic, and whether traditional economic indicators or pandemic-specific news better explained the changes [s:006]. Prior research on pandemics like SARS and Ebola had examined stock market performance, but few studies established a direct link between the pandemic and financial market volatility at the industry level [s:004][s:005]. The authors needed to identify the precise regime change point, decompose risk into its components, and determine which variables—economic fundamentals or pandemic reporting—most strongly explained daily volatility shifts [s:008].

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)

Two structural bottlenecks blocked prior analysis. First, aggregate index-level analysis assumed homogeneity in stock market returns and volatility, but equity returns and volatility at the sector level are likely heterogeneous depending on the extent a particular sector is exposed to pandemic risk—meaning a single aggregate measure would mask which industries bore the most damage [s:006]. Second, the 10 economic indicators examined (VIX, WTI crude oil prices, Federal Target Range, Overnight LIBOR, Effective Federal Fund Rate, TED spread, High Yield Bond Index, EPUI, TERM, and others) were highly correlated with each other, making it impossible to build a structural linear model without severe multi-collinearity contaminating coefficient estimates [s:014]. Without a principled way to select which variables mattered, any regression would produce unstable and uninterpretable results. Additionally, no prior work had cleanly separated the information channel of pandemic news (deaths, recoveries) from the macroeconomic channel (interest rates, oil prices, credit spreads) in explaining daily volatility changes [s:005][s:006].

## 3. What Solution Worked

The authors deployed a three-part methodological pipeline. First, they used a Markov Switching AR(1) model to objectively identify the structural break in volatility, finding two distinct regimes: a low-volatility period (January 2–February 23, 2020) and a high-volatility period (February 24–April 30, 2020) [s:008]. Second, they decomposed risk into three components—total risk (variance of daily returns on a two-year rolling window), systematic risk (time-varying CAPM betas regressed on the CRSP Value Weighted market index), and idiosyncratic risk (variance of residuals from the CAPM regression)—and computed mean differences between the two regimes for all 30 industries [s:010][s:011]. Third, they applied three machine learning feature selection methods (CART-Variable Importance, Genetic Algorithm, Random Forest) to identify the most influential economic indicators from the collinear set, finding VIX, Fed Target Range, and EPUI selected by all three algorithms [s:013][s:014]. Finally, they constructed daily percentage-of-deaths and percentage-of-recoveries proxies for negative and positive pandemic news, and regressed daily risk changes on these alongside the ML-selected indicators [s:009][s:015].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)

1. **Regime identification via MS-AR(1):** The Markov Switching AR(1) model identified February 24, 2020 as the structural break point, cleanly dividing the sample into pre-COVID and pandemic regimes without arbitrary date selection [s:008].
2. **Three-component risk decomposition:** Total risk was computed as the variance of daily returns on a two-year rolling window (M=503 observations); systematic risk used time-varying CAPM betas from regressing industry returns on the CRSP VW index; idiosyncratic risk was the variance of CAPM residuals [s:010][s:011].
3. **ML feature selection to combat multi-collinearity:** Three algorithms (CART-Variable Importance, Genetic Algorithm, Random Forest) independently ranked 10 economic indicators; VIX, Fed Target Range, and EPUI emerged as the top three selected by all methods, with VIX showing mean importance of 15.53 (CART), 63.3% (GA), and 12.08 (RF) [s:013][s:014].
4. **Pandemic news proxies:** Daily percentage of deaths served as the negative news proxy and daily percentage of recoveries as the positive news proxy, chosen because the CBOE VIX graph showed an inverse relationship with these measures [s:009].
5. **Regression specification:** The model ΔRisk_t = β₀ + β₁ΔVIX_t + β₂ΔFTR_t + β₃pDeaths_t + β₄pRecoveries_t + ε_t showed that ΔFTR had a coefficient of −0.153 (t=−3.89), pDeaths had a coefficient of 4.03 (t=3.55), and pRecoveries had a coefficient of −1.30 (t=−1.85), with adjusted R² of 0.40 [s:026][s:028].
6. **Industry-level robustness:** All 30 industries showed t-statistics >2.0 for total risk increases, and the coefficient on deaths (γ₃) ranged from −0.997 to 18.331 across industries while ΔVIX and ΔFTR coefficients ranged only from −0.005 to 0.049, confirming pandemic news dominated economic indicators [s:018][s:032].
7. **Asymmetry confirmed:** The coefficient for percentage of deaths was approximately at least two times greater than the absolute values for percentage of recoveries in every industry sector, demonstrating a negativity bias in volatility spillovers [s:032].

## 5. Concrete Walkthrough / Core Equation

The core regression model tests whether daily changes in total risk are explained by economic indicators and pandemic news proxies. The specification is: ΔRisk_t = γ₀ + γ₁ΔVIX_t + γ₂ΔFTR_t + γ₃pDeaths_t + γ₄pRecoveries_t + ε_t [s:015][s:031]. To verify the algebraic identity of this linear model, we construct a toy example with fixed coefficient values matching the aggregate regression from Table 5, column (3): γ₀=0.011, γ₁=0.002, γ₂=−0.153, γ₃=4.03, γ₄=−1.30 [s:026]. We verify that the predicted ΔRisk for a given input vector equals the dot product of coefficients and regressors plus intercept. [d:toy_check]

```python
# [d:toy_check]
import numpy as np

# Coefficients from Table 5, Column (3): intercept, ΔVIX, ΔFTR, pDeaths, pRecoveries
gamma = np.array([0.011, 0.002, -0.153, 4.03, -1.30])

# Toy input: ΔVIX=0.01, ΔFTR=0.005, pDeaths=2.0, pRecoveries=1.5
x = np.array([0.01, 0.005, 2.0, 1.5])

# Compute predicted ΔRisk via dot product + intercept
predicted_risk = gamma[0] + np.dot(gamma[1:], x)

# Manual calculation: 0.011 + 0.002*0.01 + (-0.153)*0.005 + 4.03*2.0 + (-1.30)*1.5
manual = 0.011 + 0.00002 - 0.000765 + 8.06 - 1.95

# Verify algebraic identity
assert np.isclose(predicted_risk, manual, rtol=1e-10), "Dot product identity failed"

# Verify negativity bias: |γ₃| > |γ₄| (deaths coefficient magnitude > recoveries)
assert abs(gamma[3]) > abs(gamma[4]), "Negativity bias condition violated"

# Verify ratio is approximately 2:1 or greater
assert abs(gamma[3]) / abs(gamma[4]) >= 2.0, "Negativity bias ratio below 2x"
```

The assertion confirms that the linear model's predicted risk change equals the manual dot-product calculation, and that the negativity bias condition (|γ₃|/|γ₄| ≈ 3.1) holds as reported in the paper [s:026][s:032]. [d:toy_check]

## 6. Verification & Where It Breaks

The findings are verified through multiple robustness checks. All 30 industries show t-statistics exceeding 2.0 for total risk increases between regimes, confirming the result is not driven by a few outliers [s:018]. The industry-level regressions (Table 6) show that the coefficient on deaths (γ₃) ranges from −0.997 to 18.331 while economic indicator coefficients (γ₁, γ₂) range only from −0.005 to 0.049, confirming pandemic news dominance across all sectors [s:032]. The negativity bias holds universally: the deaths coefficient is at least twice the absolute value of the recoveries coefficient in every industry [s:032]. However, the analysis has boundaries. The sample period is short (January 2–April 30, 2020), limiting generalizability to other pandemic phases or longer-run equilibrium effects [s:007]. The systematic risk results show heterogeneity—defensive industries (utilities, telecom) saw beta increases while aggressive industries (automobiles, business equipment) saw beta decreases—suggesting the mechanism may differ by capital intensity and price elasticity [s:022][s:033]. The adjusted R² of 0.40 for the aggregate regression indicates substantial unexplained variance, meaning the model captures important but not all drivers of volatility [s:026]. The use of percentage of deaths and recoveries as proxies for news assumes markets respond to cumulative case counts rather than information content relative to expectations, which may not hold in later pandemic phases when markets fully price in known death tolls [s:009].
