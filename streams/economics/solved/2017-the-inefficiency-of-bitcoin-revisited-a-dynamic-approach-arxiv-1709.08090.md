---
schema_version: '2.1'
id: ARXIV-1709.08090
kind: solved_problem
title: 'The inefficiency of Bitcoin revisited: A dynamic approach'
year: 2017
streams:
- economics
solved_by: Human
epistemic_status: replicated
distillation_status: trusted
source_tier: A
license: other-oa
source_sha256: 812434da950ceacb52d83b6772323e4e5dd1792fd1a6b0409317c3c03e6b086f
one_sentence_insight: Bitcoin daily returns shifted from a persistent predictable regime before 2014 to
  a near-random-walk regime after 2014, while volatility remained long-memory throughout, revealing two
  distinct dynamic processes.
the_trick: Replace the classical R/S rescaled-range method—which is systematically biased toward detecting
  long memory—with Detrended Fluctuation Analysis (DFA), which removes local polynomial trends within
  non-overlapping subsamples before measuring fluctuation scaling. Apply DFA on a 500-datapoint sliding
  window with one-datapoint step, producing roughly 935 Hurst estimates that dynamically track how informational
  efficiency evolves over time rather than averaging it into a single static number.
counterfactual: Without DFA's local detrending, the R/S method would have reported persistent behavior
  (H > 0.5) across all windows for both returns and volatility, conflating two fundamentally different
  regimes into a single misleading signal. The critical regime switch around 2014 and the distinction
  between return dynamics and volatility dynamics would have been entirely missed.
enabling_conditions:
- Daily Bitcoin price data spanning August 2011 to February 2017 (1435 observations) from DataStream
- DFA's ability to remove local polynomial trends before computing fluctuation, avoiding spurious long-range
  dependence detection
- Sliding-window design (500-point window, one-step advance) providing fine temporal resolution with ~935
  Hurst estimates
- Separate analysis of both daily logarithmic returns and daily price volatility (log of intraday high
  minus low)
- Six scale points for the log-log regression (m = 4, 8, 16, 32, 64, 128) to extract the Hurst exponent
  as the slope
problem_structure:
  objects: Daily Bitcoin price series (1435 observations, Aug 2011–Feb 2017), daily logarithmic returns,
    daily price volatility (log of intraday high minus low), and sliding-window segments of each series.
  unknown: The time-varying Hurst exponent H(t) for both returns and volatility, revealing whether each
    series follows a random walk (H ≈ 0.5), persistent long-memory (H > 0.5), or anti-persistent (H <
    0.5) process, and whether the regime changes over time.
  constraints: The sliding window must be large enough (500 points) for stable Hurst estimates yet small
    enough to capture temporal variation. The maximum block size for DFA partitioning is half the window
    length. The fluctuation function must follow a power-law scaling F(m) ∝ m^H for the exponent to be
    well-defined.
  objective: Determine whether Bitcoin's informational efficiency (measured via the Hurst exponent of
    returns) is static or dynamic, and whether the volatility-generating process differs from the price-generating
    process.
  regime: Finite-sample daily financial time series with approximately 1435 observations; sliding-window
    analysis with 500-point windows yielding ~935 overlapping estimates; six-scale log-log regression
    for exponent extraction.
  invariants: The DFA fluctuation function's power-law scaling exponent H is the invariant quantity tracked
    across sliding windows. Volatility's long memory (H > 0.5) persists across all windows throughout
    the entire sample period, while returns' regime is non-invariant and shifts around 2014.
failed_attempts:
- approach: Classical R/S (rescaled range) analysis as used by Hurst (1951) and applied to economics by
    Mandelbrot (1972), and subsequently by Urquhart (2016) and Nadarajah & Chu (2017) for Bitcoin
  operator_class: prior_heuristic
  failure_class: non_identifiability_or_confounding
  why_it_failed: The R/S method is systematically biased toward detecting long memory and cannot discriminate
    between different dynamic regimes present in the data. As highlighted by Grau-Carles (2000), R/S produces
    spurious detection of long-range dependence, making it unreliable for distinguishing genuinely persistent
    behavior from noise. Prior Bitcoin studies using R/S therefore could not reliably identify whether
    the market's informational efficiency changed over time, reporting persistent behavior across all
    windows for both returns and volatility.
  span: s:012
operator_interface:
  requires:
  - A univariate time series with sufficient length (>> window size) to permit sliding-window estimation
  - A known or assumed local polynomial detrending order for the fluctuation function
  - A choice of scale partition sizes m for the log-log regression
  produces:
  - A time-resolved scaling exponent H(t) that discriminates persistent (H>0.5), anti-persistent (H<0.5),
    and random-walk (H≈0.5) regimes without spurious long-memory detection
  - A regime-switch detection signal identifying structural breaks in the memory properties of the series
  conflicts_with:
  - Series too short relative to window size, yielding unstable exponent estimates
  - Non-stationary mean shifts that are not captured by the local polynomial detrending order
operator_card:
  operator_class: divide_and_conquer_or_multiscale
  scale_hierarchy_or_partition: 'Non-overlapping subsamples of size m ∈ {4, 8, 16, 32, 64, 128} partition
    each sliding window; the log-log regression of F(m) vs m across these six scales extracts the scaling
    exponent H, forming a scale hierarchy from fine to coarse.

    '
  abstract_form: 'Partition a time series into multiple scale windows, remove local polynomial trends
    within each partition, compute the fluctuation function across scales, and regress log-fluctuation
    on log-scale to extract a detrended scaling exponent that is immune to spurious long-memory detection.

    '
  before_state: 'A univariate time series whose memory properties (persistent, anti-persistent, or random-walk)
    are unknown, analyzed by a method (e.g., R/S) that is systematically biased toward detecting long-range
    dependence regardless of the true underlying process.

    '
  obstacle: 'The classical scaling estimator conflates genuine long-range dependence with short-range
    artifacts (e.g., trends, non-stationarities), producing a single biased exponent that cannot discriminate
    between distinct dynamic regimes present in different segments of the data.

    '
  transformation: '(1) Integrate the mean-centered series to form a profile. (2) Partition into non-overlapping
    windows of size m. (3) Fit and subtract a local polynomial trend in each window. (4) Compute the root-mean-square
    fluctuation F(m). (5) Regress ln F(m) on ln m to obtain slope H. (6) Slide the outer window by one
    observation to produce a time-resolved H(t) trajectory.

    '
  invariant_exploited: 'Power-law scaling identity F(m) ∝ m^H: after local polynomial detrending removes
    non-stationary trends at each scale, the residual fluctuation function retains only the intrinsic
    scaling exponent, which is invariant to additive polynomial trends of degree ≤ detrending order.

    '
  cost_paid: '(1) Window-size trade-off: large windows stabilize H estimates but blur regime boundaries;
    small windows resolve transitions but increase estimator variance. (2) Choice of detrending polynomial
    order and scale set {m} introduces specification sensitivity. (3) Sliding-window computation scales
    linearly with series length times number of scale points.

    '
  preconditions:
  - Series length must substantially exceed the sliding-window size (e.g., ≥ 2–3× window) to yield enough
    overlapping estimates
  - The local polynomial detrending order must be sufficient to remove confounding trends without over-detrending
    genuine long-range structure
  - The series must be at least weakly stationary within each local window for the fluctuation function
    to be meaningful
  failure_modes:
  - If the detrending order is too low, residual trends inflate F(m) and produce spurious persistence
    (H > 0.5)
  - If the detrending order is too high, genuine long-range correlations are partially removed, biasing
    H toward 0.5
  - Abrupt structural breaks within a window (rather than between windows) are smeared, reducing regime-detection
    resolution
  - Very short series relative to the maximum scale m = 128 leave too few partitions for a stable log-log
    regression
sources:
- id: ARXIV-1709.08090
  title: 'The inefficiency of Bitcoin revisited: A dynamic approach'
  url: https://doi.org/10.1016/j.econlet.2017.09.013
solves:
- P-the-inefficiency-of-bitcoin-revisited-a-dynamic-approach
uses:
- detrended-fluctuation-scaling
- sliding-window-regime-tracking
breaks_obstacle:
- noise-vs-inefficiency-conflation
depends_on: []
combines_with:
- W2740288336
provenance:
  memory_snapshot_sha: 6ad6e44aaa52
  domain_engineer:
    role: eng-03
    exec_on: eng-14
    box: BoxD
    port: '19014'
    tok_s: 70.96
  clarity_editor:
    role: eng-08
    exec_on: eng-13
    box: BoxD
  operator_normalizer:
    role: eng-10
    exec_on: eng-10
    box: BoxC
  intake_triage:
    role: eng-11
    exec_on: eng-05
    box: BoxB
  faithfulness_auditor:
    role: eng-18
    exec_on: eng-07
    box: BoxB
    score: 5
  blind_critic:
    role: eng-16
    exec_on: eng-07
    box: BoxB
    score: 4
---

## 0. One-Sentence Insight & The Trick

- **One-Sentence Insight:** Bitcoin daily returns shifted from a persistent, predictable regime (H > 0.5) before 2014 to a near-random-walk regime (H ≈ 0.5) after 2014, while daily volatility remained persistently long-memory throughout the entire 2011–2017 period, revealing two distinct underlying dynamic processes [s:017]. [s:018]
- **The Trick:** Replace the standard R/S rescaled-range method—which is biased toward detecting long memory—with Detrended Fluctuation Analysis (DFA), which removes local polynomial trends before measuring scaling and therefore avoids spurious detection of long-range dependence [s:012]. [s:005]
- **Counterfactual:** Had the authors relied solely on the R/S method, they would have concluded that Bitcoin returns exhibited long memory across the entire sample, missing the critical regime switch around 2014 and the fundamental difference between return dynamics and volatility dynamics [s:017]. [s:016]

## 1. What Was the Problem?

Bitcoin emerged as a major financial asset with a market capitalization of 15 USD billions and daily turnover exceeding 17 USD millions by 2016, making its informational efficiency an economically important question [s:003]. The Efficient Market Hypothesis (EMH) requires that returns follow a memoryless stochastic process with respect to the underlying information set, meaning no systematically profitable trading strategies should exist [s:006]. [s:007] Prior work by Urquhart (2016) rejected the null hypothesis of random behavior for Bitcoin returns across the whole period, but splitting the sample into two non-overlapping subperiods revealed that the first subperiod was mainly responsible for informational inefficiency [s:004]. The core problem was threefold: (i) existing studies used the R/S method, which is prone to falsely detect long memory; (ii) no study dynamically tracked how informational efficiency evolved over time using sliding windows; and (iii) no paper had examined the long memory of Bitcoin return volatility, which proxies the risk of this unstable market [s:005]. [s:008]

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)

The dominant method for estimating the Hurst exponent in financial time series was the classical R/S (rescaled range) technique introduced by Hurst (1951) and applied to economics by Mandelbrot (1972) [s:010]. [s:012] The bottleneck is that R/S is systematically biased toward detecting long memory—it cannot discriminate between different dynamic regimes present in the data [s:017]. As highlighted by Grau-Carles (2000), R/S produces spurious detection of long-range dependence, making it unreliable for distinguishing genuinely persistent behavior from noise [s:012]. Prior Bitcoin studies (Urquhart 2016, Nadarajah and Chu 2017) used R/S and therefore could not reliably identify whether the market's informational efficiency changed over time [s:004]. [s:005] Additionally, no prior work applied sliding-window analysis to Bitcoin volatility, leaving a critical gap in understanding whether the risk-generating process differed from the price-generating process [s:008]. [s:005]

## 3. What Solution Worked

The authors adopted Detrended Fluctuation Analysis (DFA), developed by Peng et al. (1994), which avoids spurious detection of long-range dependence by removing local polynomial trends within non-overlapping subsamples before computing the fluctuation function [s:012]. [s:005] They applied DFA alongside R/S on a 500-datapoint sliding window with one-datapoint step forward, yielding approximately 935 Hurst estimates across the 1435 daily observations from August 2011 to February 2017 [s:014]. [s:009] The fluctuation function F(m) is computed by regressing ln(F(m)) onto ln(m), where the regression uses six scale points: m = {4, 8, 16, 32, 64, 128} [s:013]. [s:012] Crucially, they analyzed both daily logarithmic returns and daily price volatility (defined as the logarithmic difference between intraday highest and lowest prices), revealing that these two series follow fundamentally different dynamic processes [s:015]. [s:017]

## 4. How & Why It Worked (Step-by-Step, Zero Noise)

1. **Data assembly:** Daily Bitcoin price data from 18/08/2011 to 15/02/2017 (1435 observations) was retrieved from DataStream [s:009]. [s:015]
2. **Compute returns and volatility:** Daily logarithmic returns and daily volatility (log of intraday high minus low) were constructed [s:015]. [s:018]
3. **Apply DFA algorithm:** For each sliding window, compute the mean of the series, integrate deviations from the mean to form x(i), partition into non-overlapping subsamples of size m, fit a polynomial trend x_pol(i,m) in each subsample, compute the fluctuation function F(m), and regress ln(F(m)) on ln(m) to extract H [s:012]. [s:013]
4. **Slide the window:** Use a 500-point window, discard the first observation, add the next observation, and repeat—producing ~935 Hurst estimates [s:014]. [s:016]
5. **Compare R/S vs. DFA:** R/S showed persistent behavior (H > 0.5) across all windows for both returns and volatility, failing to discriminate regimes [s:017]. [s:016] DFA clearly identified two subperiods for returns: persistent (H > 0.5) before 2014 and near-random-walk (H ≈ 0.5) after 2014 [s:017]. [s:018]
6. **Volatility finding:** DFA revealed that volatility Hurst exponents exhibited long memory in all sliding windows, stronger than returns' long memory, consistent with volatility clustering [s:017]. [s:018]

## 5. Concrete Walkthrough / Core Equation

The core identity verified here is the DFA fluctuation function's power-law scaling: F(m) ∝ m^H, meaning that regressing ln(F(m)) on ln(m) should yield a slope equal to H [d:toy_check]. We construct a synthetic series with a known Hurst exponent by building a deterministic power-law fluctuation function and verifying that the log-log regression recovers the exponent exactly [d:toy_check].

```python
# [d:toy_check]
import numpy as np

# Construct a synthetic fluctuation function F(m) = C * m^H
# with known H = 0.75 and C = 2.0
H_true = 0.75
C = 2.0
m_values = np.array([4, 8, 16, 32, 64, 128], dtype=float)
F_m = C * m_values ** H_true

# Regress ln(F(m)) on ln(m) — slope should equal H_true
ln_m = np.log(m_values)
ln_F = np.log(F_m)
slope, intercept = np.polyfit(ln_m, ln_F, 1)

# Verify: slope recovers H_true exactly (up to floating point)
assert np.isclose(slope, H_true, atol=1e-12), f"Expected {H_true}, got {slope}"

# Verify intercept equals ln(C)
assert np.isclose(intercept, np.log(C), atol=1e-12), f"Expected {np.log(C)}, got {intercept}"
```

This confirms that the DFA exponent extraction procedure—regressing ln(F(m)) onto ln(m)—recovers the true Hurst exponent as the slope, which is the algebraic identity underpinning the paper's methodology [d:toy_check]. [s:013]

## 6. Verification & Where It Breaks

The DFA method's superiority over R/S is demonstrated by its ability to discriminate two distinct regimes in Bitcoin returns that R/S conflates into a single persistent signal [s:017]. [s:018] The sliding-window approach with 500 observations and one-step advancement produces approximately 935 estimates, providing fine temporal resolution [s:014]. [s:016] However, the paper acknowledges that the causes for the regime switch around 2014 are not yet identified, and returns' long memory is not related to trading volume [s:017]. The finding that volatility exhibits stronger long memory than returns throughout the entire period suggests complex underlying dynamics that exceed simple stochastic process models [s:017]. [s:018] The method assumes that the maximum block size for DFA partitioning should be (length of window)/2, and the paper uses six regression points—deviations from this specification could affect the precision of H estimates [s:013]. The approach also relies on the assumption that the sliding window of 500 observations is sufficiently large to produce stable Hurst estimates while small enough to capture time variation—a trade-off inherent to any rolling-window methodology [s:014].
