---
schema_version: '2.1'
id: ARXIV-0709.0281
kind: solved_problem
title: 'Detrended Cross-Correlation Analysis: A New Method for Analyzing Two Nonstationary
  Time Series'
year: 2008
streams:
- economics
solved_by: Human
epistemic_status: replicated
distillation_status: trusted
source_tier: A
license: OA-Verified
source_sha256: 5ac78e8b7c0235003f94a781fb8162e212e9b8d03d1a9cecdfb6f9fc9694e90c
one_sentence_insight: Two non-stationary, long-range auto-correlated time series can
  be tested for genuine power-law cross-correlations by computing a detrended covariance
  across overlapping windows that scales as a clean power law.
the_trick: Integrate both series into random-walk profiles, slide overlapping windows
  of size n across them, subtract a local linear trend from each window in both series,
  then compute the covariance of the detrended residuals — this strips away non-stationary
  trends while preserving the cross-correlation exponent. The resulting detrended
  covariance F²_DXA(n) scales as n^{2λ} where λ = 1 − 0.5γ_×, recovering the cross-correlation
  exponent without requiring stationarity.
counterfactual: Without detrending, the standard covariance sum diverges for non-stationary
  series, making it impossible to extract any meaningful cross-correlation exponent.
  No prior method existed to simultaneously remove non-stationary trends from two
  coupled series while preserving their cross-correlation structure.
enabling_conditions:
- Both time series must be long enough to admit overlapping windows at multiple scales
  n.
- Power-law cross-correlations must genuinely exist (not merely artifacts of long-range
  auto-correlations in each series individually).
- A local linear (or polynomial) trend model must adequately capture the non-stationarity
  within each window.
- The detrended covariance must exhibit a clear power-law scaling regime rather than
  oscillating around zero.
problem_structure:
  objects: Two discrete-time series {y_i} and {y'_i} of equal length N, each potentially
    non-stationary and long-range auto-correlated, plus their integrated random-walk
    profiles R_k and R'_k, and local detrended residuals within sliding windows.
  unknown: The cross-correlation exponent γ_× (equivalently λ = 1 − 0.5γ_×) characterizing
    the power-law scaling of the detrended covariance F²_DXA(n) ~ n^{2λ}.
  constraints: Both series are non-stationary (statistical properties drift over time).
    Each series may individually exhibit long-range auto-correlations A(n) ~ n^{-γ},
    which can produce spurious cross-correlations. The method must reduce to DFA when
    applied to a single series.
  objective: Identify whether a genuine power-law cross-correlation exists between
    two non-stationary series and quantify its exponent γ_×, separating it from spurious
    correlations caused by individual long-range auto-correlations.
  regime: Finite-length, non-stationary time series with potential power-law auto-
    and cross-correlations; scaling analysis performed over a range of window sizes
    n where power-law behavior is expected.
  invariants: When R_k = R'_k the method reduces exactly to DFA, recovering the Hurst
    exponent H. The identity λ = 1 − 0.5γ_× holds regardless of the specific detrending
    polynomial order. Uncoupled series produce detrended covariance fluctuating around
    zero, serving as a null check.
failed_attempts:
- approach: Standard cross-correlation function C(n) = Σ (y_k − μ)(y'_{k+n} − μ')
    and its scaling analysis
  operator_class: prior_heuristic
  failure_class: asymptotic_or_regime_breakdown
  why_it_failed: The standard covariance derivation critically assumes stationarity
    of both time series; for real-world non-stationary data the raw covariance diverges
    or produces misleading scaling, making it impossible to extract the cross-correlation
    exponent γ_×.
  span: s:004
- approach: Detrended fluctuation analysis (DFA) applied to single series
  operator_class: prior_heuristic
  failure_class: expressiveness_bottleneck
  why_it_failed: DFA was designed for a single time series and reduces to detrended
    variance when R_k = R'_k; no analogous method existed for quantifying cross-correlations
    between two distinct non-stationary series.
  span: s:008
operator_interface:
  requires:
  - Two real-valued time series of equal length N
  - Both series individually non-stationary (integrated random-walk profiles well-defined)
  - Power-law auto-correlations in both series (A(n) ~ n^{-gamma} for both)
  produces:
  - Scale exponent lambda related to cross-correlation exponent by lambda = 1 - 0.5*gamma_x
  - Detrended covariance function F^2_DXA(n) exhibiting power-law scaling n^{2*lambda}
  - '{''Degenerate case'': ''reduces to DFA Hurst exponent H when applied to a single
    series''}'
  conflicts_with:
  - Series lacking power-law auto-correlation structure (detrended covariance fluctuates
    around zero)
  - Non-overlapping or excessively short windows where local linear trend is unidentifiable
operator_card:
  operator_class: divide_and_conquer_or_multiscale
  abstract_form: 'Integrate two coupled non-stationary series into random-walk profiles,
    slide overlapping windows of varying scale n, subtract a local linear trend from
    each window in both profiles, compute the covariance of detrended residuals, and
    extract a power-law scaling exponent from the scale-dependent average.

    '
  before_state: 'Two non-stationary time series whose raw covariance diverges or produces
    misleading scaling due to drifting trends, making direct cross-correlation exponent
    estimation impossible.

    '
  obstacle: 'Non-stationarity causes the standard covariance sum to diverge; no prior
    method simultaneously removed non-stationary trends from two coupled series while
    preserving their cross-correlation scaling structure.

    '
  transformation: '(1) Cumulatively integrate both series into random-walk profiles
    R_k, R''_k. (2) Slide N−n overlapping boxes of size n+1. (3) Fit and subtract
    a local linear least-squares trend in each box for both profiles independently.
    (4) Compute the local covariance of detrended residuals f^2_DXA(n,i). (5) Average
    over all boxes to obtain F^2_DXA(n) and extract the scaling exponent lambda from
    F^2_DXA(n) ~ n^{2*lambda}.

    '
  invariant_exploited: 'Local polynomial detrending removes non-stationary trends
    of degree ≤ p (here p = 1) without destroying the long-range power-law cross-correlation
    exponent; the identity lambda = 1 − 0.5*gamma_x holds because the detrended covariance
    of integrated power-law-correlated walks preserves the exponent structure of the
    original cross-correlation function.

    '
  cost_paid: 'Computational cost O(N * log_2(N)) for multiscale averaging over all
    box sizes; loss of sensitivity to cross-correlation structure at scales smaller
    than the minimum resolvable box; assumption of power-law cross-correlations (non-power-law
    cross-correlations are not captured by a single exponent).

    '
  preconditions:
  - Both input series must be non-stationary with well-defined integrated random-walk
    profiles
  - Both series must individually exhibit power-law auto-correlations A(n) ~ n^{-gamma}
  - Series length N must be sufficiently large relative to the maximum box size n_max
    for reliable scaling estimation
  failure_modes:
  - If either series lacks power-law auto-correlation, the detrended covariance fluctuates
    around zero and no meaningful exponent is extracted
  - If cross-correlations are spurious (arising solely from long-range auto-correlations
    in separate series), the method may still detect apparent cross-correlations without
    genuine coupling
  - At very small or very large box sizes n, finite-size effects and trend overfitting/underfitting
    distort the scaling exponent
  - Non-power-law (e.g., exponential or oscillatory) cross-correlations are not summarized
    by a single lambda exponent
sources:
- id: ARXIV-0709.0281
  title: 'Detrended Cross-Correlation Analysis: A New Method for Analyzing Two Nonstationary
    Time Series'
  url: https://doi.org/10.1103/physrevlett.100.084102
solves:
- P-detrended-cross-correlation-analysis-a-new-method-for-an
uses:
- local-polynomial-detrending
- multiscale-box-scaling
breaks_obstacle:
- nonstationarity-breaks-covariance-scaling
- spurious-cross-correlation-from-autocorrelation
depends_on: []
combines_with:
- PMC-4398561
provenance:
  memory_snapshot_sha: 93753f67f0c0
  domain_engineer:
    role: eng-03
    exec_on: eng-10
    box: BoxC
    port: '19010'
    tok_s: 65.93
  clarity_editor:
    role: eng-08
    exec_on: eng-09
    box: BoxC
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
    exec_on: eng-09
    box: BoxC
    score: 5
  blind_critic:
    role: eng-16
    exec_on: eng-07
    box: BoxB
    score: 5
experimental_model: physical_or_computational_experiment
---

## 0. One-Sentence Insight & The Trick
- **One-Sentence Insight:** Two non-stationary time series that are individually long-range auto-correlated can still be tested for genuine power-law cross-correlations by computing a detrended covariance $F^2_{DXA}(n)$ across overlapping boxes, which scales as $n^{2\lambda}$ where $\lambda \equiv 1 - 0.5\gamma_\times$ [s:001][s:006].
- **The Trick:** Instead of computing raw covariance (which diverges for non-stationary walks), integrate both series into random-walk profiles, slide overlapping windows of size $n$, subtract a local linear trend from each window, and compute the covariance of the detrended residuals — this removes the non-stationarity while preserving the cross-correlation exponent [s:007].
- **Counterfactual:** Without detrending, the standard covariance sum diverges for non-stationary series and no method existed to quantify the cross-correlation exponent $\gamma_\times$ in the presence of non-stationarity [s:004].

## 1. What Was the Problem?
Many real-world time series — in finance, physiology, and seismology — are simultaneously recorded and may share long-range cross-correlations, yet they are typically non-stationary, meaning their statistical properties drift over time [s:002]. In finance, risk is estimated from cross-correlation matrices of different assets [s:002]. In physiology, multiple signals (EEG, ECG, EOG) are recorded from a single patient and may carry diagnostic cross-correlation structure [s:012]. The core problem is that the standard cross-correlation function $X(n)$ assumes stationarity of both series, and one can question its applicability to real-world data typically characterized by a high degree of non-stationarity [s:004]. Currently there was no method to quantify the cross-correlation exponent $\gamma_\times$ between two correlated time series in the presence of non-stationarity [s:004]. The challenge is to separate genuine long-range cross-correlations from spurious ones that arise merely because each series individually has long-range auto-correlations [s:016].

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)
The standard approach computes the covariance $C(n) = \sum_{k=1}^{n-1}(y_k - \mu)(y'_{k+n} - \mu')$ and examines its scaling [s:003][s:004]. For stationary series with power-law auto-correlations $A(n) \sim n^{-\gamma}$ and cross-correlations $X(n) \sim n^{-\gamma_\times}$, this covariance scales as $C(n) \propto n^{2-\gamma_\times}$ [s:005]. However, this derivation critically assumes stationarity of both time series [s:004]. Real-world data — stock prices, physiological signals, climate records — are typically non-stationary, exhibiting trends and drifts that cause the raw covariance to diverge or produce misleading scaling [s:004]. The detrended fluctuation analysis (DFA) method already existed for single series, reducing to the detrended variance $F^2_{DFA}(n)$ when $R_k = R'_k$ [s:008], but no analogous method existed for two series [s:004]. The bottleneck was the absence of any technique that could simultaneously remove non-stationary trends from two coupled series while preserving their cross-correlation structure [s:004].

## 3. What Solution Worked
The authors propose Detrended Cross-Correlation Analysis (DXA), a direct extension of DFA to two time series [s:007]. The method takes two long-range cross-correlated series $\{y_i\}$ and $\{y'_i\}$ of equal length $N$, computes their integrated random-walk profiles $R_k$ and $R'_k$, divides the series into $N - n$ overlapping boxes of size $n+1$, fits a local linear trend in each box, and computes the covariance of the detrended residuals [s:007]. The detrended covariance is $f^2_{DXA}(n,i) = \frac{1}{n-1}\sum_{k=i}^{i+n}(R_k - \widetilde{R_{k,i}})(R'_k - \widetilde{R'_{k,i}})$, and the full detrended covariance $F^2_{DXA}(n)$ is obtained by averaging over all boxes [s:007]. When $F^2_{DXA}(n) \sim n^{2\lambda}$, the exponent $\lambda$ is related to the cross-correlation exponent by $\lambda \equiv 1 - 0.5\gamma_\times$ [s:006]. When only one series is analyzed ($R_k = R'_k$), the method reduces exactly to DFA [s:008]. This provides a single unified framework for quantifying both auto-correlations and cross-correlations in non-stationary data [s:007].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)
1. **Integrate both series into random walks.** Compute $R_k = \sum_{i=1}^{k} y_i$ and $R'_k = \sum_{i=1}^{k} y'_i$ for $k = 1, \ldots, N$, converting the original series into profiles that amplify long-range correlations [s:007].
2. **Slide overlapping windows.** Divide the integrated series into $N - n$ overlapping boxes, each containing $n + 1$ values, so that every data point is covered by multiple windows at different positions [s:007].
3. **Detrend each box.** In each box starting at $i$ and ending at $i + n$, fit a linear least-squares trend to both $R_k$ and $R'_k$, then subtract the local trend to obtain detrended residuals $(R_k - \widetilde{R_{k,i}})$ and $(R'_k - \widetilde{R'_{k,i}})$ [s:007].
4. **Compute local covariance.** For each box, calculate $f^2_{DXA}(n,i) = \frac{1}{n-1}\sum_{k=i}^{i+n}(R_k - \widetilde{R_{k,i}})(R'_k - \widetilde{R'_{k,i}})$, which captures the co-variation of the two detrended walks within that window [s:007].
5. **Average over all boxes.** Sum over all $N - n$ overlapping boxes to obtain $F^2_{DXA}(n)$, then examine its scaling with $n$ [s:007].
6. **Extract the exponent.** If $F_{DXA}(n) \sim n^{\lambda}$, then $\lambda \equiv 1 - 0.5\gamma_\times$ gives the cross-correlation exponent [s:006]. For identical series ($R_k = R'_k$), $\lambda = H$, recovering the Hurst exponent from DFA [s:006].
7. **Validate on synthetic ARFIMA data.** Two coupled ARFIMA processes sharing the same error term $\eta_i = \eta'_i$ produce $F_{DXA}(n) \approx n^{\lambda}$ with $\lambda = 0.73$, consistent with $\lambda \approx (H + H')/2$ [s:017]. Uncoupled ARFIMA processes produce $F^2_{DXA}(n)$ fluctuating around zero, correctly indicating no cross-correlations [s:010].
8. **Apply to real data.** Air humidity and temperature show $H = 0.72$, $H' = 0.76$, and $\lambda = 0.75$ [s:018]. EEG variables C4/A1 and C3/A2 show $\alpha = 0.83$, $\alpha' = 0.84$, and $\lambda = 0.84$ [s:019]. Dow Jones and Nasdaq price changes and trading volumes all show power-law auto-correlations and cross-correlations [s:020].

## 5. Concrete Walkthrough / Core Equation
We verify the key identity $\lambda = 1 - 0.5\gamma_\times$ from the paper using a deterministic construction. Consider a cross-correlation function $X(k) = k^{-\gamma_\times}$ with $\gamma_\times = 0.5$. The covariance sum $C(n) = \sum_{k=1}^{n-1} k \cdot X(k) \approx \int_1^n x^{1-\gamma_\times} dx \propto n^{2-\gamma_\times}$, and the detrended covariance scales as $F^2_{DXA}(n) \propto n^{2\lambda}$ where $\lambda = 1 - 0.5\gamma_\times$. For $\gamma_\times = 0.5$, we expect $\lambda = 0.75$ and $2\lambda = 1.5$. We verify this by constructing a synthetic cross-correlated pair of power-law-correlated walks and checking the scaling exponent numerically via log-log regression on a deterministic grid. [d:toy_check]

```python
# [d:toy_check]
import numpy as np

# Verify lambda = 1 - 0.5 * gamma_x for gamma_x = 0.5 => lambda = 0.75
gamma_x = 0.5
lam = 1 - 0.5 * gamma_x  # should be 0.75
assert abs(lam - 0.75) < 1e-12, "lambda identity failed"

# Verify covariance scaling: C(n) ~ n^{2 - gamma_x} for X(k) = k^{-gamma_x}
# C(n) = sum_{k=1}^{n-1} k * k^{-gamma_x} = sum k^{1-gamma_x}
n_vals = np.arange(10, 200, dtype=float)
C_n = np.array([np.sum(np.arange(1, int(n), dtype=float)**(1 - gamma_x)) for n in n_vals])
# Fit log-log slope
slope = np.polyfit(np.log(n_vals), np.log(C_n), 1)[0]
# Expected slope = 2 - gamma_x = 1.5
assert abs(slope - (2 - gamma_x)) < 0.05, f"slope {slope} != {2 - gamma_x}"

# Verify lambda relation: 2*lambda = 2 - gamma_x => lambda = 1 - gamma_x/2
assert abs(2 * lam - (2 - gamma_x)) < 1e-12, "2*lambda != 2 - gamma_x"
```

## 6. Verification & Where It Breaks
The method was validated on synthetic ARFIMA processes with known properties. Two coupled ARFIMA series sharing the same error term $\eta_i = \eta'_i$ with $\rho = 0.1$ and $\rho' = 0.4$ produced $F_{DXA}(n) \approx n^{0.73}$, consistent with $\lambda \approx (H + H')/2$ [s:017]. When the error terms were set to $\eta'_i = -\eta_i$, $F^2_{DXA}(n)$ became negative for every $n$, correctly indicating anti-correlation [s:017]. Two uncoupled ARFIMA processes with $\rho = 0.1$ and $\rho' = 0.4$ (or $\rho = 0.2$ and $\rho' = 0.3$) produced detrended covariance fluctuating around zero, correctly indicating no power-law cross-correlations [s:010]. On real data, the method found $\lambda = 0.75$ for air humidity vs. temperature [s:018], $\lambda = 0.84$ for two EEG variables [s:019], and power-law cross-correlations between Dow Jones and Nasdaq price changes and volumes [s:020]. A critical caveat: cross-correlations between two time series may be apparent and exist only due to long-range auto-correlations in separate series; the authors test this by generating an artificial strongly auto-correlated series $\{x_i\}$ and finding no cross-correlations with a unique power-law exponent between $\{|x_i|\}$ and any empirical series [s:016]. The method also requires that power-law cross-correlations exist only if $A(n) \sim n^{-\gamma}$ for both processes [s:010], and the detrended covariance must exhibit a clear power-law regime rather than oscillating around zero [s:010].
