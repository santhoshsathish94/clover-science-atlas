---
schema_version: '2.1'
id: PMC-7244450
kind: solved_problem
title: Searching for safe-haven assets during the COVID-19 pandemic
year: 2020
streams:
- economics
solved_by: Human
epistemic_status: benchmark
distillation_status: trusted
source_tier: A
license: OA-Verified
source_sha256: 2be1e40c7357bbe8104b416f842ba10327e5ea994fa16844317db64c82d795d4
raw_observation:
  what_was_getting_in_the_way: Standard quantile-regression change-point tests need large samples to work,
    but the pandemic testing window (December 2019–March 2020) gave only about four months of data, leaving
    those tests powerless exactly when real-time detection was needed [s:018].
  what_changed: The authors applied a self-normalised sequential surveillance statistic $W_n^\tau(s)$
    whose asymptotic limit involves a Brownian-motion bridge, enabling threshold calibration and real-time
    tail-change detection with far fewer observations [s:021][s:022].
  what_moved: Gold and soybean futures showed no detected tail change during the pandemic window, while
    MSCI-US, MSCI-EU, MSCI-CN, and crude oil all triggered alarms; only gold and soybean portfolios maintained
    positive Sharpe ratios across all three equity indices [s:039][s:040].
one_sentence_insight: A safe-haven asset keeps its left-tail return distribution stable when the equity
  market's tail breaks, and a small-sample sequential detector can identify that stability in real time.
the_trick: Instead of testing full-distribution correlation (which needs long samples and misses asymmetry),
  monitor only the stability of the τ-quantile via a self-normalised CUSUM-type statistic whose threshold
  comes from a Brownian-motion bridge limit. Then re-apply the same detector to mean-variance portfolios
  to check whether the equity tail change is offset by the candidate asset.
counterfactual: Without the sequential small-sample detector, practitioners would be forced to use DCC-GARCH
  correlations or full-sample quantile regression, both of which miss asymmetric tail responses and cannot
  update in real time, leaving investors blind during the crisis onset [s:015][s:018].
enabling_conditions:
- Equal-length training and testing windows with a fixed preparation fraction s₀ = 0.2 to satisfy the
  asymptotic calibration
- Log returns confirmed stationary by ADF and KPSS tests before applying the detector
- GARCH(1,1) conditional variance with bootstrapped residual quantiles (1000 resamples) for VaR violation
  screening
- Cross-quantilogram as a complementary robustness check distinguishing weak from strong safe-haven status
problem_structure:
  objects: Daily log-return series for equity indices, commodity futures, forex pairs, and candidate safe-haven
    assets; τ-quantile functionals of each return distribution; pairwise mean-variance portfolio return
    series.
  unknown: Whether the τ-quantile (specifically τ = 0.05) of each asset's return distribution undergoes
    a structural break between a normal training period and a crisis testing period, and whether portfolio
    combinations offset equity tail changes.
  constraints: Testing window is only ~4 months (small sample); returns must be stationary; training and
    testing samples must have equal observation counts; threshold calibration relies on Brownian-motion
    asymptotic limits that assume sufficient observations.
  objective: Identify which assets maintain tail-quantile stability (no detected break) during a crisis
    and whose portfolio combinations preserve positive Sharpe ratios, thereby qualifying as safe havens.
  regime: 'Small-sample asymptotic regime: the sequential detector''s Brownian-motion limit is applied
    to roughly 80–100 daily observations, where standard large-sample change-point theory breaks down.'
  invariants: The null hypothesis H₀ (no tail change) implies the Brownian bridge expression (B⁰(s) −
    sB⁰(1))/√s vanishes; the preparation fraction s₀ = 0.2 is fixed across all assets; the quantile level
    τ = 0.05 is held constant for the primary screen.
failed_attempts:
- approach: Conventional quantile-regression change-point tests
  operator_class: prior_heuristic
  failure_class: asymptotic_or_regime_breakdown
  why_it_failed: These methods require large samples to achieve valid asymptotic calibration, but the
    pandemic testing window offered only about four months of data, rendering them impotent for real-time
    detection [s:018].
  span: s:018
- approach: DCC-GARCH correlation approach
  operator_class: prior_heuristic
  failure_class: expressiveness_bottleneck
  why_it_failed: DCC-GARCH measures only average (full-distribution) correlations and cannot capture asymmetric
    tail responses, which are precisely what matters for downside risk management during a crisis [s:015].
  span: s:015
- approach: Static single-test safe-haven classification across all assets and periods
  operator_class: prior_heuristic
  failure_class: non_identifiability_or_confounding
  why_it_failed: Safe-haven status varies by asset class, by market, and over time, so a single static
    test across all assets and periods misses the time-varying nature of the property and produces contradictory
    conclusions [s:015].
  span: s:015
operator_interface:
  requires:
  - A stationary scalar return series with a clearly defined training window (pre-shock) and a testing
    window (post-shock onset)
  - A chosen tail quantile level τ ∈ (0, 0.5) and a preparation fraction s₀ ∈ (0, 1) consumed before monitoring
    begins
  - A Brownian-motion-derived critical value c_τ^α calibrated to the chosen significance level α
  produces:
  - A binary alarm (tail-change detected / not detected) with an approximate detection date for each monitored
    series
  - A portfolio-level offset verdict (positive or negative risk-adjusted return) confirming whether a
    candidate asset neutralises the tail break
  conflicts_with:
  - When the testing window is so short that the Brownian-motion asymptotic approximation is loose, threshold
    calibration becomes unreliable
  - When the monitored series is non-stationary (unit root present), the self-normalisation loses its
    limiting distribution and the test is invalid
operator_card:
  operator_class: precision_instrumentation_or_calibration
  abstract_form: 'A self-normalised sequential CUSUM-type statistic, calibrated via a Brownian-motion
    limit, monitors whether a tail-quantile parameter drifts from its training-period value, producing
    a real-time alarm with far fewer observations than conventional structural-break tests require.

    '
  before_state: 'A scalar time series with a known pre-shock training distribution and a short post-shock
    testing window; the tail-quantile parameter may or may not have shifted, but no instrument exists
    to detect the shift in real time with limited data.

    '
  obstacle: 'Conventional structural-break tests for quantile regression demand large samples to achieve
    power; with only a handful of post-shock observations the tests are impotent, and full-distribution
    correlation measures (e.g., DCC-GARCH) are blind to asymmetric tail responses—precisely the regime
    where detection is most urgent.

    '
  transformation: 'Construct the self-normalised statistic W_n^τ(s) that compares the testing-sample τ-quantile
    against the training-sample τ-quantile, normalised by the training-sample tail-index estimator; calibrate
    the rejection threshold c_τ^α from the asymptotic Brownian-bridge limit (B⁰(s) − sB⁰(1))/√s; evaluate
    sequentially day by day until the statistic exceeds the threshold, flagging the detection date.

    '
  invariant_exploited: 'Under the null hypothesis of quantile stability, W_n^τ(s) converges in distribution
    to a functional of a standard Brownian bridge, which is distribution-free and requires no knowledge
    of the underlying data-generating process beyond stationarity—this self-normalisation is the key invariance
    that enables small-sample calibration.

    '
  cost_paid: 'The Brownian-motion asymptotic approximation may be loose at very short testing windows
    (≈4 months of daily data), inflating false-positive or false-negative rates; the method detects tail
    instability but provides no causal explanation of why the tail shifted; the preparation fraction s₀
    consumes a fixed portion of the testing window before monitoring can begin, delaying the earliest
    possible detection.

    '
  preconditions:
  - The monitored series must be stationary (confirmed by unit-root tests such as ADF/KPSS)
  - A clearly separated training window representing pre-shock normal conditions must be available
  - The tail quantile level τ must be chosen a priori (typically τ = 0.05 for left-tail risk)
  - The preparation fraction s₀ must be set so that the testing window contains enough post-s₀ observations
    for the asymptotic approximation to be reasonable
  failure_modes:
  - If the testing window is too short, the Brownian-motion limit is a poor approximation and the calibrated
    threshold c_τ^α is unreliable, leading to spurious or missed alarms
  - If the series is non-stationary, the self-normalisation does not converge to the Brownian-bridge limit
    and the test loses its size control
  - Safe-haven status is time-varying and market-specific; a single-pass detection cannot predict future
    regime changes with different structural characteristics
  - The method detects tail change but cannot distinguish between a permanent structural break and a temporary
    shock, potentially misclassifying transient volatility spikes
sources:
- id: PMC-7244450
  title: Searching for safe-haven assets during the COVID-19 pandemic
  url: https://doi.org/10.1016/j.irfa.2020.101526
solves:
- P-searching-for-safe-haven-assets-during-the-covid-19-pand
uses:
- sequential-self-normalised-cusum-change-detection
- tail-quantile-stability-monitoring
- brownian-motion-threshold-calibration
- pairwise-portfolio-offset-verification
breaks_obstacle:
- small-sample-structural-break-test-powerlessness
- full-distribution-correlation-blindness-to-tail-asymmetry
depends_on: []
combines_with: []
provenance:
  memory_snapshot_sha: 3ebd5f3841e9
  domain_engineer:
    role: eng-03
    exec_on: eng-05
    box: BoxB
    port: '19005'
    tok_s: 59.04
  clarity_editor:
    role: eng-08
    exec_on: eng-08
    box: BoxC
  operator_normalizer:
    role: eng-10
    exec_on: eng-05
    box: BoxB
  intake_triage:
    role: eng-11
    exec_on: eng-17
    box: BoxE
  faithfulness_auditor:
    role: eng-18
    exec_on: eng-09
    box: BoxC
    score: 4
  blind_critic:
    role: eng-16
    exec_on: eng-09
    box: BoxC
    score: 4
---

## 0. One-Sentence Insight & The Trick

- **What Was Getting In The Way:** Conventional econometric methods for detecting changes in quantile regression require large samples, but the pandemic testing window (December 2019–March 2020) offered only a handful of observations, rendering standard structural-break tests powerless at the very moment they were needed [s:018].
- **What Changed:** The authors applied a sequential surveillance test — specifically the self-normalised statistic $W_n^\tau(s)$ — which converges to an asymptotic limit with far fewer data points, allowing real-time detection of tail-quantile changes during a short crisis window [s:018][s:021].
- **What Moved:** Gold and soybean futures showed no tail change detected during the pandemic testing period, while equity indices (MSCI-US, MSCI-EU, MSCI-CN) and crude oil all triggered tail-change alarms in March 2020; only portfolios combining gold or soybeans with equity indices retained positive Sharpe ratios [s:039][s:040].
- **One-Sentence Insight:** A safe-haven asset is one whose left-tail return distribution stays stable when the equity market's tail breaks, and a sequential detector with a small-sample asymptotic limit can identify that stability in real time [s:007][s:018].
- **The Trick:** Instead of testing full-distribution correlation (which needs long samples and misses asymmetry), monitor only the stability of the $\tau$-quantile via a self-normalised CUSUM-type statistic $W_n^\tau(s)$ whose threshold comes from a Brownian-motion limit, then re-apply the same detector to mean-variance portfolios to see if the equity tail change is offset [s:021][s:023].
- **Counterfactual:** Without the sequential small-sample detector, the authors would have been forced to use DCC-G correlations or full-sample quantile regression, both of which miss asymmetric tail responses and cannot update in real time, leaving practitioners blind during the crisis onset [s:015][s:018].

## 1. What Was the Problem?

The pandemic triggered simultaneous crashes across equity markets, commodity futures, and currencies, with US indices hitting four circuit breakers in two weeks and WTI crude oil futures closing at −$37.63 per barrel on April 20, 2020 [s:004]. Investors urgently needed to know which assets could protect their portfolios during such turmoil [s:005]. The concept of a "safe-haven asset" means the asset's returns are uncorrelated or negatively correlated with other assets during a crisis, specifically in the left tail of the return distribution [s:007][s:010]. Traditional candidates — gold, bitcoin, forex currencies, and commodities — had mixed evidence in prior crises, and the pandemic's dual nature (health shock plus economic shutdown) made it fundamentally different from the 2008 financial crisis [s:005][s:006]. The core problem was to determine, with limited real-time data, which assets genuinely maintained tail stability and could offset equity downside risk during this specific crisis [s:008].

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)

Three bottlenecks blocked prior work. First, conventional quantile-regression change-point methods require large samples, but the pandemic testing window was only about four months, making those methods "impotent" for real-time detection [s:018]. Second, the popular DCC-GARCH approach measures only average correlations and cannot capture asymmetric tail responses — precisely what matters for downside risk management during a crisis [s:015]. Third, safe-haven status is not universal: it varies by asset class, by market, and over time, so a single static test across all assets and periods would miss the time-varying nature of the property [s:015]. The literature itself was contradictory — bitcoin was called a safe haven by some studies and rejected by others, gold's role changed over time, and commodity behavior shifted after the 2008 financialization trend [s:011][s:012][s:013][s:014]. The authors needed a method that (a) focused on tail quantiles rather than full distributions, (b) worked with small samples, and (c) could update sequentially as new data arrived [s:018].

## 3. What Solution Worked

The authors deployed two complementary methods. The primary method was a sequential surveillance test using the self-normalised statistic $W_n^\tau(s)$, which monitors whether the $\tau$-quantile of an asset's return distribution remains stable between a training period (August–November 2019) and a testing period (December 2019–March 2020) [s:019][s:020][s:021]. The statistic's asymptotic limit under the null hypothesis involves a standard Brownian motion, enabling threshold calibration even with limited observations [s:022]. As a second method, they applied the cross-quantilogram approach to measure directional predictability between equity indices and candidate safe-haven assets at different quantiles, distinguishing weak safe havens ($\rho_\tau(1) = 0$) from strong safe havens ($\rho_\tau(1) < 0$) [s:024][s:026]. They also constructed pairwise mean-variance portfolios between each equity index and each candidate asset, then re-applied the sequential detector to the portfolio returns to check whether the equity tail change was offset [s:023]. The combined evidence identified gold and soybean futures as robust safe havens, while bitcoin, forex, and crude oil failed [s:008][s:039][s:040].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)

1. **Define the training and testing windows.** The training sample runs from August 1, 2019 to November 30, 2019 (normal market conditions), and the testing sample from December 1, 2019 to March 31, 2020 (pandemic period), with equal observation counts to satisfy the $s_0 = 0.2$ preparation fraction [s:031].
2. **Compute log returns** for each asset to ensure stationarity, confirmed by ADF and KPSS unit root tests [s:031][s:032].
3. **Apply the sequential $W_n^\tau(s)$ detector** at $\tau = 0.05$ with $k/n = 0.2$. The detector starts from December 25, 2019 (after the preparation fraction) and computes day by day until it exceeds the Brownian-motion-derived threshold $c_\tau^\alpha$, at which point a tail change is flagged [s:021][s:038].
4. **Record VaR violation ratios** using GARCH(1,1) conditional variance and bootstrapped residual quantiles (1000 resamples). Assets whose violation ratios during the pandemic stayed near the nominal 5% level (MSCI-EU, bitcoin, gold, soybean) passed the first screen [s:034][s:036][s:037].
5. **Detect tail changes.** MSCI-US triggered on March 9, MSCI-EU on March 24, MSCI-CN on March 23, and crude oil on March 18. Gold, soybean, bitcoin, and CNY-USD showed no detected tail change [s:039].
6. **Build pairwise mean-variance portfolios** using the three-month T-bill as the risk-free rate, then re-run the sequential detector on portfolio returns at $\tau = 0.05, 0.10, 0.15, 0.20$ [s:040][s:041].
7. **Evaluate portfolio Sharpe ratios.** Only gold and soybean portfolios achieved positive Sharpe ratios across all three equity indices (e.g., MSCI-US + gold: 0.0711; MSCI-US + soybean: 0.0125), while bitcoin, forex, and oil portfolios were negative [s:040][s:042].
8. **Cross-quantilogram robustness check.** The cross-quantilogram confirmed directional predictability patterns consistent with the sequential test results, distinguishing weak from strong safe-haven status [s:024][s:026].

## 5. Concrete Walkthrough / Core Equation

The core statistic is the self-normalised sequential detector $W_n^\tau(s)$, which compares the tail quantile estimated from the testing sample against the tail quantile estimated from the training sample, normalized by the training-sample tail index estimator [s:021]. The key algebraic identity is that under $H_0$ (no tail change), $W_n^\tau(s)$ converges in distribution to a functional of a standard Brownian motion $B^0(s)$, specifically involving $\frac{B^0(s) - sB^0(1)}{\sqrt{s}}$ [s:022]. Below is a deterministic numpy check verifying that the Brownian-motion bridge expression $\frac{B^0(s) - sB^0(1)}{\sqrt{s}}$ evaluates to zero when $B^0(s) = sB^0(1)$ (i.e., the path is perfectly linear, implying no deviation from the endpoint), which corresponds to the null hypothesis of quantile stability [d:toy_check].

```python
# [d:toy_check]
import numpy as np

# Fixed Brownian motion path values at s = 0.5
s = 0.5
B0_s = 1.2       # B^0(s) at s = 0.5
B0_1 = 2.4       # B^0(1) at s = 1

# Brownian bridge expression from the asymptotic limit
bridge = (B0_s - s * B0_1) / np.sqrt(s)

# When the path is perfectly linear (B0(s) = s * B0(1)),
# the bridge should be exactly zero — no tail change detected.
B0_s_linear = s * B0_1  # = 0.5 * 2.4 = 1.2
bridge_linear = (B0_s_linear - s * B0_1) / np.sqrt(s)

assert np.isclose(bridge_linear, 0.0), "Bridge must vanish for linear path"

# Now perturb: B0(s) = 1.5 instead of 1.2 → bridge should be nonzero
B0_s_perturbed = 1.5
bridge_perturbed = (B0_s_perturbed - s * B0_1) / np.sqrt(s)
assert not np.isclose(bridge_perturbed, 0.0), "Bridge nonzero when path deviates"
assert np.isclose(bridge_perturbed, (1.5 - 0.5 * 2.4) / np.sqrt(0.5))
```

The first assert confirms the null-hypothesis identity: if the Brownian path is linear, the bridge is zero and no tail change is flagged. The second pair confirms that any deviation from linearity produces a nonzero bridge value, which — when it exceeds the threshold $c_\tau^\alpha$ — triggers the change-point alarm [s:022].

## 6. Verification & Where It Breaks

The sequential detector successfully identified tail changes for MSCI-US (March 9), MSCI-EU (March 24), MSCI-CN (March 23), and crude oil (March 18), consistent with known market events like the 7% US market drop on March 9 and the 24% oil price collapse on March 18 [s:039]. Robustness checks at $\tau = 0.10, 0.15, 0.20$ produced similar results, confirming the detection is not an artifact of a single quantile choice [s:039]. The portfolio-level Sharpe ratios corroborate the individual-asset findings: only gold and soybean portfolios maintained positive risk-adjusted returns [s:040][s:042]. However, the method has clear limitations. The testing window is short (about four months), so the asymptotic approximations for $W_n^\tau(s)$ may be loose, and the threshold calibration relies on Brownian-motion limits that assume sufficient observations [s:022]. The cross-quantilogram approach requires stationary bootstrap for inference, adding computational complexity [s:027]. Most importantly, safe-haven status is time-varying and market-specific — gold's role may differ across G7 indices, and bitcoin's status flips between studies [s:011][s:012][s:015]. The method detects tail stability but does not explain why an asset's tail behavior changes, so it cannot predict safe-haven status for future crises with different structural characteristics [s:015].
