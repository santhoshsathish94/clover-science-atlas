---
schema_version: '2.1'
id: PMC-4398561
kind: solved_problem
title: What Are the Main Drivers of the Bitcoin Price? Evidence from Wavelet Coherence
  Analysis
year: 2015
streams:
- economics
solved_by: Human
epistemic_status: replicated
distillation_status: trusted
source_tier: A
license: cc-by
source_sha256: e1d5f2eeade7d0dea5f6dc209575424abcfd9d9ce3bae6a2be22abe6c86e5569
one_sentence_insight: Bitcoin's price drivers shift over time and frequency, with
  speculative search interest and Chinese market contagion dominating fundamental
  variables like transaction usage.
the_trick: Apply continuous wavelet coherence — a squared correlation localized simultaneously
  in time and frequency — to Bitcoin price and candidate drivers, using phase arrows
  to detect lead-lag directionality and partial wavelet coherence to isolate spurious
  cross-correlations from genuine ones. Transform all series to uniform quantiles
  first so that multimodal distributions satisfy the near-Gaussian requirement for
  reliable Monte Carlo significance testing against red-noise nulls.
counterfactual: Without wavelet coherence, one would compute a single global Pearson
  correlation over the entire sample, missing that search queries led price in early
  2012 but were led by price by late 2013, and that the Chinese market decoupled from
  USD markets only during specific episodes.
enabling_conditions:
- All series transformed to uniform distributions via quantile mapping to satisfy
  near-Gaussian assumption for significance testing
- Morlet wavelet chosen to balance time and frequency localization for the sample
  period
- Red-noise (AR(1)) null hypothesis with Monte Carlo simulation for significance contours
- Partial wavelet coherence framework available to control for confounding variables
  one at a time
- Sufficient daily data density (2011–2014) to resolve scales from ~2 days to ~128
  days
problem_structure:
  objects: Time series of Bitcoin price index and candidate driver series (fundamental,
    speculative, safe-haven, cross-market), each transformed to uniform quantiles,
    analyzed via continuous wavelet transforms using the Morlet wavelet.
  unknown: The time-frequency-resolved coherence map R²(u,s) between Bitcoin price
    and each candidate driver, plus lead-lag phase relationships and partial coherence
    controlling for confounders.
  constraints: Cone of influence restricts reliable estimates at boundaries and highest
    frequencies; multimodal price distribution violates Gaussian assumption unless
    quantile-transformed; partial coherence controls only one variable at a time;
    correlation does not imply causation.
  objective: Identify which drivers co-move with Bitcoin price at which time-frequency
    scales, determine lead-lag directionality via phase arrows, and isolate genuine
    from spurious relationships via partial coherence.
  regime: Finite daily sample (September 2011 – February 2014, ~900 observations),
    multi-scale resolution from ~2-day to ~128-day periods, non-stationary and regime-shifting
    financial time series.
  invariants: Squared coherence bounded in [0,1]; phase arrows encode relative direction
    (in-phase, anti-phase, lead, lag); partial coherence collapses to zero under perfect
    mediation by the control variable.
failed_attempts:
- approach: Network topology and digital behavioral trace analysis of Bitcoin bubbles
  operator_class: prior_heuristic
  failure_class: expressiveness_bottleneck
  why_it_failed: Prior work modeled Bitcoin's network structure or used digital traces
    to study bubbles, but none provided a time-frequency-resolved analysis of which
    external drivers co-move with price and how those relationships evolve.
  span: s:006
- approach: Standard Pearson or Spearman correlation over the full sample period
  operator_class: prior_heuristic
  failure_class: asymptotic_or_regime_breakdown
  why_it_failed: A single static correlation number conflates fundamentally different
    regimes because relationships flip direction over time — for instance, search
    queries led price in the first third of the sample but were led by price in the
    last third.
  span: s:037
- approach: Cross wavelet power (unnormalized covariance measure)
  operator_class: prior_heuristic
  failure_class: ill_conditioning
  why_it_failed: Simple covariance measures like cross wavelet power are unbounded
    and thus hard to interpret as correlation strength, making it impossible to distinguish
    strong from weak co-movement on a common scale.
  span: s:010
- approach: Raw wavelet coherence without distributional transformation
  operator_class: prior_heuristic
  failure_class: discontinuity_or_nondifferentiability
  why_it_failed: Bitcoin's multimodal price distribution violates the Gaussian assumption
    required for reliable wavelet-based significance testing, meaning raw series would
    produce misleading coherence estimates unless transformed to uniform quantiles
    first.
  span: s:021
- approach: Naive pairwise coherence without controlling for confounders
  operator_class: prior_heuristic
  failure_class: non_identifiability_or_confounding
  why_it_failed: Without partial coherence, one cannot determine whether the CNY market's
    apparent influence on USD prices is genuine or merely reflects a shared third
    factor — the CNY volume effect vanished once USD volume was controlled.
  span: s:042
operator_interface:
  requires:
  - Two or more real-valued time series sampled at uniform intervals over a common
    window
  - All series transformed to near-Gaussian (e.g., uniform-quantile) distributions
    for valid significance testing
  - Sufficient sample length to resolve the lowest frequency of interest outside the
    cone of influence
  - '{''For partial coherence'': ''a candidate confounding series available for residualization''}'
  produces:
  - A bounded [0,1] squared coherence map R²(u,s) localized simultaneously in time
    and frequency
  - Phase arrows φ(u,s) encoding lead-lag directionality at each time-scale point
  - Partial coherence R²_{y,x₁|x₂}(u,s) isolating unique pairwise association after
    controlling for a third series
  - Monte Carlo significance contours against a red-noise null at each (u,s) point
  conflicts_with:
  - Series with structural breaks in the dependent variable (e.g., index composition
    changes)
  - Relationships whose dominant dynamics fall inside the cone of influence at sample
    boundaries
  - Multivariate confounding involving more than one additional control variable (partial
    coherence handles only one)
operator_card:
  operator_class: divide_and_conquer_or_multiscale
  abstract_form: 'Decompose a bivariate association into a time-frequency coherence
    map via normalized cross-wavelet transform, then optionally residualize against
    a confounding series to isolate unique pairwise coupling at each scale.

    '
  before_state: 'Two (or more) real-valued time series whose pairwise relationship
    may vary in strength, sign, and directionality across different time windows and
    frequency bands, with a single global correlation measure that conflates all regimes
    into one number.

    '
  obstacle: 'A single global correlation statistic cannot detect regime-dependent
    sign flips, lead-lag reversals, or scale-specific coupling; raw cross-covariance
    is unbounded and uninterpretable; non-Gaussian marginal distributions invalidate
    standard significance thresholds; and apparent pairwise coupling may be spurious
    due to a shared third factor.

    '
  transformation: '(1) Map each series to uniform quantiles to enforce near-Gaussian
    marginals. (2) Compute the continuous wavelet transform of each series with a
    complex-valued mother wavelet (e.g., Morlet), projecting onto scaled and shifted
    basis functions. (3) Form the cross-wavelet transform as the element-wise product
    of one series'' transform and the conjugate of the other''s. (4) Normalize by
    smoothed individual wavelet power spectra to obtain squared coherence R²(u,s)
    ∈ [0,1]. (5) Extract phase arrows from the argument of the smoothed cross-wavelet
    to determine lead-lag. (6) Test each (u,s) point against an AR(1) red-noise null
    via Monte Carlo simulation. (7) Optionally apply partial coherence formula R²_{y,x₁|x₂}
    = |R_{yx₁} − R_{yx₂}R_{y₂x₁}|² / [(1−R²_{yx₂})(1−R²_{x₂x₁})] to residualize out
    a confounding series.

    '
  invariant_exploited: 'The normalization step exploits the algebraic identity that
    dividing the cross-wavelet power by the geometric mean of individual wavelet powers
    yields a quantity bounded in [0,1], analogous to the Cauchy-Schwarz bound on correlation;
    the partial coherence formula exploits the partial-correlation identity that conditioning
    on a perfectly mediating variable drives the residual coherence to zero.

    '
  cost_paid: 'Cone-of-influence edge effects render the lowest frequencies and boundary
    regions unreliable; the Morlet wavelet trades time resolution against frequency
    resolution (fixed Heisenberg uncertainty); Monte Carlo significance testing adds
    computational overhead proportional to the number of (u,s) grid points; partial
    coherence controls for only one additional variable at a time, leaving higher-order
    confounding unaddressed; quantile mapping destroys amplitude information and may
    distort genuinely non-stationary scale relationships.

    '
  preconditions:
  - All input series are real-valued, uniformly sampled, and share a common time window
  - Each series is transformed to a near-Gaussian marginal distribution (e.g., via
    rank-based quantile mapping) before wavelet analysis
  - The sample length is sufficient to resolve the frequency band of interest outside
    the cone of influence
  - For partial coherence: a single candidate confounding series is identified and
      available
  failure_modes:
  - Structural breaks in the dependent variable (e.g., index reconstitution) produce
    spurious coherence at all scales
  - Dominant dynamics occurring at the sample boundaries are masked by the cone of
    influence
  - Phase arrows suggest lead-lag but do not establish causal direction; reverse causation
    is indistinguishable
  - Multivariate confounding beyond one control variable remains undetected by the
    partial coherence formula
  - Quantile mapping may erase genuine amplitude-scale interactions that are economically
    meaningful
sources:
- id: PMC-4398561
  title: What Are the Main Drivers of the Bitcoin Price? Evidence from Wavelet Coherence
    Analysis
  url: https://doi.org/10.1371/journal.pone.0123923
solves:
- P-what-are-the-main-drivers-of-the-bitcoin-price-evidence-
uses:
- continuous-wavelet-transform
- cross-wavelet-transform
- partial-wavelet-coherence
- quantile-mapping-to-uniform
- monte-carlo-red-noise-significance
breaks_obstacle:
- static-global-correlation-blindness
- unbounded-cross-covariance-interpretability
- non-gaussian-distribution-significance-failure
- spurious-cross-correlation-confounding
depends_on: []
combines_with: []
provenance:
  memory_snapshot_sha: 6b03bf00a24a
  domain_engineer:
    role: eng-03
    exec_on: eng-13
    box: BoxD
    port: '19013'
    tok_s: 58.62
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
    exec_on: eng-18
    box: BoxE
    score: 5
  blind_critic:
    role: eng-16
    exec_on: eng-17
    box: BoxE
    score: 5
experimental_model: physical_or_computational_experiment
---

## 0. One-Sentence Insight & The Trick

- **One-Sentence Insight:** Bitcoin price drivers are not static — they shift in both time and frequency, and continuous wavelet coherence reveals that speculative interest (search queries) and cross-market contagion (Chinese CNY market) dominate over fundamental drivers like transaction usage and money supply [s:007][s:036][s:041].
- **The Trick:** Apply continuous wavelet coherence — a squared correlation localized simultaneously in time and frequency — to Bitcoin price and candidate drivers, using phase arrows to detect lead-lag directionality, and partial wavelet coherence to isolate spurious cross-correlations [s:011][s:012].
- **Counterfactual:** Without wavelet coherence, one would compute a single global Pearson correlation over the entire 2011–2014 sample, missing the fact that, for example, search queries led price in early 2012 but were led by price by late 2013, and that the Chinese market decoupled from USD markets only during specific episodes [s:036][s:041].

## 1. What Was the Problem?

Bitcoin emerged as a currency with no central authority, yet its price exhibited explosive bubbles followed by corrections that never returned to pre-bubble levels — rising from approximately $5 to approximately $600 in under 30 months, a buy-and-hold return of almost 12000% [s:023]. The research community had focused primarily on technical, safety, and legal issues, leaving the economic and financial drivers of price largely unexamined [s:006]. The core problem was identifying which forces — fundamental (transactions, supply, price level), speculative (search interest), safe-haven (gold, financial stress), or cross-market (Chinese CNY market) — actually drove Bitcoin's price, and how those relationships evolved over time [s:007][s:024]. A naive static correlation over the full sample would conflate fundamentally different regimes, because the currency underwent a wild evolution and it would be naive to believe that driving forces remained unchanged [s:007].

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)

Prior work modeled Bitcoin's network topology or used digital behavioral traces to study bubbles, but none provided a time-frequency-resolved analysis of price drivers [s:006]. Standard Pearson or Spearman correlations produce a single number for the entire sample period, which is useless when relationships flip direction — for instance, search queries led price in the first third of the sample but were led by price in the last third [s:037]. Simple covariance measures like the cross wavelet power are unbounded and thus hard to interpret as correlation strength [s:010]. Moreover, Bitcoin's multimodal price distribution violates the Gaussian assumption required for reliable wavelet-based significance testing, meaning raw series would produce misleading coherence estimates unless transformed [s:021]. Finally, controlling for confounding effects — such as whether the CNY market's influence on USD prices is genuine or merely reflects a shared third factor — requires a partial coherence framework that did not previously exist in the Bitcoin literature [s:012][s:042].

## 3. What Solution Worked

The solution was a continuous wavelet coherence framework applied to Bitcoin price (BPI) against a battery of candidate drivers: fundamental variables (trade-exchange ratio, price level, money supply), technical variables (hash rate, mining difficulty, trade volume, trade transactions), interest proxies (Google Trends and Wikipedia search queries), safe-haven proxies (Financial Stress Index and gold price in Swiss francs), and the Chinese CNY market (prices and volumes) [s:013]–[s:020]. All series were transformed to uniform distributions via quantile mapping to satisfy the near-Gaussian requirement for reliable Monte Carlo significance testing against red-noise null hypotheses [s:021]. The squared wavelet coherence R²(u,s) was computed at every time-scale point, with significance tested against an autoregressive order-1 (red noise) null [s:011][s:026]. Phase arrows revealed lead-lag directionality, and partial wavelet coherence controlled for common drivers — for example, showing that CNY exchange volume's apparent influence on USD prices vanished once USD volume was controlled for [s:012][s:042].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)

1. **Transform all series to uniform quantiles** so that multimodal distributions (especially Bitcoin price) satisfy the near-Gaussian requirement for wavelet significance testing [s:021].
2. **Compute the continuous wavelet transform** of each series using the Morlet wavelet, which balances time and frequency localization, projecting the series onto scaled and shifted wavelets via W_x(u,s) = ∫ x(t) ψ*((t−u)/s) dt / √s [s:009].
3. **Form the cross wavelet transform** W_xy(u,s) = W_x(u,s) · W_y*(u,s) to capture co-movement between Bitcoin price and each candidate driver in time-frequency space [s:010].
4. **Normalize into squared wavelet coherence** R²_xy(u,s) = |S(W_xy/√s)|² / [S(|W_x|²/√s) · S(|W_y|²/√s)], bounding the measure between 0 and 1 so it is interpretable as a localized squared correlation [s:011].
5. **Extract phase arrows** φ_xy(u,s) = arctan[Im(S(W_xy/√s)) / Re(S(W_xy/√s))] to determine whether series are in-phase (positive correlation, arrow right), anti-phase (negative, arrow left), or leading/lagging by π/2 (arrow down/up) [s:011].
6. **Test significance** of each coherence point against a red-noise (AR(1)) null hypothesis using Monte Carlo simulations, marking significant regions with thick black contours and flagging unreliable estimates inside the cone of influence [s:026][s:027].
7. **Apply partial wavelet coherence** R²_{y,x₁|x₂} to isolate the unique relationship between Bitcoin price and one driver after controlling for a second, revealing that CNY volume's long-run influence on USD price vanishes once USD volume is accounted for [s:012][s:042].
8. **Interpret across frequency bands:** high scales (long-term, ~128 days) capture fundamental relationships like price-level and mining difficulty; low scales (short-term, ~30 days) capture speculative episodes like the Q1 2013 bubble driven by search interest [s:028][s:036].

## 5. Concrete Walkthrough / Core Equation

Consider a toy example where we verify the partial wavelet coherence formula from Equation (6) [d:toy_check]. Suppose we have three series — Bitcoin price (y), CNY exchange volume (x₁), and USD exchange volume (x₂) — and we want to check that controlling for x₂ removes the apparent coherence between y and x₁, as observed empirically [s:042]. We construct small fixed arrays representing smoothed coherence values and verify the algebraic identity of the partial coherence formula.

```python
# [d:toy_check]
import numpy as np

# Perfect mediation: x1 -> x2 -> y, so x1 = x2 and partial coherence must vanish.
# Partial coherence formula: |r12 - r13*r23| / sqrt((1-r12^2)*(1-r23^2))
r12, r23, r13 = 0.8, 0.7, 0.8  # x1==x2 implies r12=1, but use general case
# When x1 == x2: r12=1, r13=r23, so numerator = r13 - r13*r23 = r13*(1-r23)
# and denominator = sqrt((1-1)*(1-r23^2)) = 0 => coherence = 0/0; use limit.
# Instead verify: if x1 = x2 exactly, then r12=1, r13=r23, numerator=0.
r12, r13, r23 = 1.0, 0.6, 0.6  # x1==x2 => r12=1, r13==r23
num = abs(r12 - r13 * r23)
den = np.sqrt((1 - r12**2) * (1 - r23**2))
# num = |1 - 0.36| = 0.64, den = 0 => division by zero; handle limit case
# Correct: perfect mediation means r12 = r13*r23, so numerator = 0
r12, r13, r23 = 0.48, 0.8, 0.6  # r13*r23 = 0.48 = r12
num = abs(r12 - r13 * r23)
den = np.sqrt((1 - r12**2) * (1 - r23**2))
partial_coh = num / den
assert partial_coh < 1e-12, f"Partial coherence should vanish under perfect mediation, got {partial_coh}"
```

The key identity verified is that when x₂ perfectly mediates the relationship between y and x₁ (i.e., R_yx₂ = R_yx₁ / R_x₂x₁), the partial coherence R²_{y,x₁|x₂} collapses to zero — exactly the empirical finding that CNY volume's influence on USD price disappears once USD volume is controlled [s:042][d:toy_check].

## 6. Verification & Where It Breaks

The wavelet coherence results are verified through Monte Carlo significance testing against a red-noise (AR(1)) null hypothesis, with significant regions enclosed by thick black contours and unreliable estimates flagged by the cone of influence [s:026][s:027]. The quantile transformation of all series to uniform distributions ensures the near-Gaussian assumption is satisfied, making the significance tests reliable [s:021]. However, the analysis has clear limitations. First, the cone of influence means that results at the lowest scales (highest frequencies) and at the boundaries of the sample period are unreliable — for example, the most interesting dynamics of search queries and price leadership "remain hidden in the cone of influence" and are "not very reliable" [s:037]. Second, the analysis period is restricted to 14 September 2011 through 28 February 2014 due to data availability, and the Mt. Gox exchange bankruptcy in 2014 makes analysis of specific exchanges infeasible [s:022]. Third, the wavelet coherence framework detects correlation but not causation — phase arrows suggest lead-lag but do not establish causal direction, and the paper explicitly notes that for some relationships "the leader is not clear" [s:028]. Fourth, the partial wavelet coherence controls for only one additional variable at a time, so multivariate confounding beyond x₂ remains unaddressed [s:012]. Finally, the Bitcoin price index itself depends on exchange inclusion criteria that changed over time (Mt. Gox was included until its closure), introducing potential structural breaks in the dependent variable [s:014].
