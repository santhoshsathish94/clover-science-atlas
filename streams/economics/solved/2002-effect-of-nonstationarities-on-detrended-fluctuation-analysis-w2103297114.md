---
schema_version: '2.1'
id: W2103297114
kind: solved_problem
title: Effect of nonstationarities on detrended fluctuation analysis
year: 2002
streams:
- economics
solved_by: Human
epistemic_status: replicated
distillation_status: trusted
source_tier: A
license: OA-Verified
source_sha256: 0f31a7d6bb6c9b36bc4e8d66f37e5fb6aa6c907548ed4e1cf3cd9ccbb823b3ee
one_sentence_insight: Nonstationarities in signals create spurious crossover scales in DFA curves that
  decompose into correlated and random-jump components with distinct exponents.
the_trick: 'The authors decompose the DFA fluctuation function into a superposition of two independent
  contributions: one from the intrinsic correlated signal and one from artificial discontinuity jumps
  at segment boundaries. This yields the rule F(n)/n = sqrt([F_corr/n]² + [F_rand/n]²), which analytically
  predicts crossover scales as a function of cut fraction, segment size, and spike amplitude.'
counterfactual: Without the superposition decomposition, crossover behavior in DFA scaling curves would
  be misattributed to genuine changes in long-range correlation, leading to incorrect estimates of the
  true scaling exponent α of the underlying stationary signal.
enabling_conditions:
- Polynomial detrending in DFA is a linear operation, so residuals of a sum equal the sum of residuals
- Stationary correlated signals with known α can be generated via Fourier filtering as a controlled baseline
- Nonstationarities can be introduced as controlled, isolated perturbations (cuts, spikes, variance changes)
  on otherwise stationary signals
- The fluctuation function squared is additive up to a cross-term, enabling decomposition into independent
  components
problem_structure:
  objects: Discrete time-series signals (possibly nonstationary), DFA integration profiles, polynomial
    detrending residuals Y(k) per box of size n, segment boundaries introducing discontinuity jumps, and
    spike amplitudes at random locations.
  unknown: The true scaling exponent α of the underlying stationary correlated signal, and the analytical
    form of crossover scales n_× as functions of cut fraction p, segment size W, and spike amplitude A_sp.
  constraints: DFA assumes stationarity; nonstationarities (cuts, spikes, varying variance) violate this
    assumption. The fluctuation function must be decomposed into correlated and random components whose
    scaling behaviors are governed by distinct power laws with exponents α and 0.5 respectively.
  objective: Derive analytical expressions for the DFA fluctuation function F(n)/n under each type of
    nonstationarity, identify crossover scales, and provide a correction framework to recover the true
    α.
  regime: Finite-length discrete signals analyzed across multiple box sizes n in DFA; crossover behavior
    spans small scales (n < W) where correlated component dominates, intermediate scales where random-jump
    component dominates, and large scales (n >> W) where correlated component re-emerges.
  invariants: The intrinsic scaling exponent α of the stationary correlated signal is preserved in the
    correlated component at both small and large scales. The random component always scales as n^0.5 regardless
    of α. The superposition identity F²_{f+g} = F²_f + F²_g + 2⟨Y_f, Y_g⟩ holds due to linearity of polynomial
    fitting.
failed_attempts:
- approach: Direct application of DFA to nonstationary signals without accounting for cutting, spiking,
    or varying local variance
  operator_class: prior_heuristic
  failure_class: non_identifiability_or_confounding
  why_it_failed: DFA was designed for stationary signals, and real data frequently violate stationarity
    assumptions; without knowing how each nonstationarity type alters the scaling exponent, researchers
    could not distinguish genuine correlation changes from artifacts, making the true α unidentifiable
    from the observed crossover behavior.
  span: s:001
- approach: Empirical DFA measurement without analytical decomposition of fluctuation function into correlated
    and random components
  operator_class: prior_heuristic
  failure_class: discontinuity_or_nondifferentiability
  why_it_failed: The lack of an analytical framework decomposing F(n)/n into contributions from intrinsic
    correlations versus nonstationarity-induced discontinuities at segment boundaries made it impossible
    to predict or correct for crossover artifacts, leaving crossover scales unexplained as a function
    of segment size, cut fraction, and spike amplitude.
  span: s:012
operator_interface:
  requires:
  - A one-dimensional sequential signal amenable to integration and segmentation into boxes of varying
    scale n
  - Known or estimable segment-boundary locations (cut points, spike positions, variance-change points)
  - Polynomial detrending order ℓ chosen a priori and fixed across all scales n
  produces:
  - Decomposition of the fluctuation function F(n)/n into a correlated component F_corr(n)/n and a randomness
    component F_rand(n)/n via the superposition rule
  - Analytical expressions for crossover scale n_× as a function of segment size W, cut fraction p, and
    correlation exponent α
  - Corrected estimate of the true scaling exponent α of the underlying stationary signal, disentangled
    from nonstationarity artifacts
  conflicts_with:
  - When the intrinsic signal exponent α equals the artifact exponent α_sp = 0.5, no crossover occurs
    and the two components are indistinguishable
  - When multiple distinct nonstationarity types co-occur simultaneously, the two-component superposition
    rule does not close and higher-order cross terms dominate
  - When segments with mixed correlations are present, the component with higher positive correlation
    dominates regardless of its fractional size, masking the true global exponent
operator_card:
  operator_class: divide_and_conquer_or_multiscale
  scale_hierarchy_or_partition: 'The signal is partitioned into boxes of varying scale n; within each
    box a polynomial of order ℓ is fitted and residuals are computed. The nonstationary signal is further
    decomposed into a correlated sub-signal (segments with intrinsic correlations) and a random sub-signal
    (artificial jumps at segment boundaries), each exhibiting distinct scaling exponents across the scale
    hierarchy.

    '
  abstract_form: 'A fluctuation function computed over a segmented, nonstationary signal decomposes additively
    in squared amplitude into a correlated component and a boundary-discontinuity component, each with
    distinct power-law scaling exponents, enabling analytical prediction of crossover scales between artifact-dominated
    and signal-dominated regimes.

    '
  before_state: 'A one-dimensional signal contaminated by one or more nonstationarities (segment removal/stitching,
    spike superposition, or local variance heterogeneity), for which a single scaling exponent is measured
    across all scales but is in fact a mixture of genuine correlation and artifact.

    '
  obstacle: 'Nonstationarities introduce discontinuities whose scaling behavior (exponent 0.5, white-noise-like)
    overlaps with or masks the intrinsic correlation exponent α, producing spurious crossovers in the
    fluctuation function that cannot be attributed to either source without an analytical decomposition.

    '
  transformation: '(1) Partition the integrated signal into boxes of scale n and compute polynomial-detrended
    residuals Y(k) in each box. (2) Decompose the signal into a correlated sub-signal f (segments with
    intrinsic correlations, zeros elsewhere) and a random sub-signal g (boundary jumps, zeros elsewhere).
    (3) Apply the superposition identity F²_{f+g} = F²_f + F²_g + 2⟨Y_f, Y_g⟩, exploiting linearity of
    polynomial fitting, to separate the two contributions. (4) Evaluate each component''s scaling asymptotically
    at small n (n < W) and large n (n ≫ W) to obtain closed-form crossover scale n_×.

    '
  invariant_exploited: 'Linearity of the polynomial detrending operator: the residual of a sum equals
    the sum of residuals, i.e., (f+g)_n(k) = f_n(k) + g_n(k), which guarantees that the cross-term ⟨Y_f,
    Y_g⟩ in the squared fluctuation is well-defined and that the two components can be isolated additively
    in F².

    '
  cost_paid: 'Requires prior knowledge or estimation of segment-boundary locations (cut points, spike
    positions, variance-change points); the two-component decomposition is exact only when the nonstationarity
    is of a single type; at intermediate scales where both components contribute comparably, the crossover
    region is narrow and sensitive to the ratio of amplitudes b₀ and h(α), requiring fine-grained scale
    resolution to resolve.

    '
  preconditions:
  - The signal is one-dimensional and can be integrated (cumulative sum) before segmentation
  - Nonstationarity is of a single identifiable type (cuts, spikes, or variance heterogeneity) or types
    are separable
  - The intrinsic signal has a well-defined power-law scaling exponent α in at least one asymptotic regime
  - Polynomial detrending order ℓ is fixed and low enough not to absorb the correlated signal structure
  failure_modes:
  - When α = α_sp = 0.5, the correlated and random components share the same exponent and cannot be separated
    by scaling alone
  - When multiple nonstationarity types co-occur, the two-component superposition does not close and residual
    cross-terms invalidate the decomposition
  - When segments with mixed correlations are present, the component with higher positive correlation
    dominates the fluctuation function regardless of its fractional size, leading to misattribution of
    the global exponent
  - At very large n relative to the signal length, finite-size effects invalidate the asymptotic scaling
    expressions
sources:
- id: W2103297114
  title: Effect of nonstationarities on detrended fluctuation analysis
  url: https://doi.org/10.1103/physreve.65.041107
solves:
- P-effect-of-nonstationarities-on-detrended-fluctuation-ana
uses:
- fourier-filtering-synthetic-correlated-signal-generation
- polynomial-detrending-in-segmented-boxes
breaks_obstacle:
- nonstationarity-induced-spurious-scaling-in-fluctuation-analysis
depends_on: []
combines_with: []
provenance:
  memory_snapshot_sha: d1694e09dd81
  domain_engineer:
    role: eng-03
    exec_on: eng-02
    box: BoxA
    port: '19002'
    tok_s: 64.89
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
    exec_on: eng-01
    box: BoxA
  faithfulness_auditor:
    role: eng-18
    exec_on: eng-18
    box: BoxE
    score: 5
  blind_critic:
    role: eng-16
    exec_on: eng-16
    box: BoxE
    score: 5
---

## 0. One-Sentence Insight & The Trick

- **One-Sentence Insight:** Nonstationarities—cutting, spikes, and varying local variance—introduce crossover scales in DFA scaling curves that can be decomposed into a superposition of a "correlated" component and a "randomness" component arising from discontinuity jumps, each with distinct scaling exponents and amplitude factors [s:012].
- **The Trick:** The superposition rule $F(n)/n = \sqrt{[F_{\text{corr}}(n)/n]^2 + [F_{\text{rand}}(n)/n]^2}$ separates the DFA fluctuation function into contributions from the intrinsic correlated signal and from artificial jumps at segment boundaries, enabling analytical prediction of crossover scales [s:012].
- **Counterfactual:** Without this decomposition, one would misattribute crossover behavior to intrinsic changes in correlation properties, leading to incorrect estimates of the true scaling exponent $\alpha$ of the underlying stationary signal [s:002].

## 1. What Was the Problem?

Many physical and biological signals are noisy, heterogeneous, and exhibit nonstationarities that can distort correlation measurements obtained via detrended fluctuation analysis (DFA) [s:001]. Three common types of nonstationarity arise in real data: (i) "cutting" procedures where noisy segments are removed and remaining parts stitched together, (ii) superposition of random spikes from external conditions, and (iii) segments with different local standard deviations [s:001][s:002]. The cutting procedure is especially common in physiological signal analysis where unreliable portions must be discarded before statistical analysis [s:002]. The core problem is that these nonstationarities introduce spurious scaling behavior that can mask or mimic genuine long-range power-law correlations, making it impossible to accurately estimate the true correlation properties of the original stationary signal without understanding how each type of nonstationarity affects DFA [s:001][s:002].

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)

DFA was designed to quantify long-range power-law correlations in stationary signals, but real data frequently violate stationarity assumptions [s:001]. Prior to this work, there was no systematic understanding of how cutting procedures, random spikes, or varying local variance would alter the scaling exponent $\alpha$ measured by DFA [s:001]. Without knowing the crossover scales and their dependence on segment size $W$, cut fraction $p$, and spike amplitude $A_{sp}$, researchers could not distinguish genuine correlation changes from artifacts of nonstationarity [s:004][s:006]. The bottleneck was the lack of an analytical framework decomposing the fluctuation function $F(n)/n$ into contributions from intrinsic correlations versus nonstationarity-induced discontinuities, making it impossible to predict or correct for these artifacts [s:012].

## 3. What Solution Worked

The authors systematically studied three types of nonstationarities by generating stationary correlated signals with known exponent $\alpha$ via Fourier filtering, then introducing controlled nonstationarities and applying DFA [s:003]. They discovered that the fluctuation function for nonstationary signals follows a superposition rule: $F(n)/n = \sqrt{[F_{\text{corr}}(n)/n]^2 + [F_{\text{rand}}(n)/n]^2}$, where $F_{\text{corr}}$ accounts for the correlated segments and $F_{\text{rand}}$ accounts for randomness due to "jumps" at borders between non-zero and zero segments [s:012]. This decomposition revealed that at small scales ($n < W$), the correlated component dominates with scaling $F(n)/n \sim b_0\sqrt{p}\, n^\alpha$, while at large scales ($n \gg W$), the correlated component again dominates with $F(n)/n \sim b_0\, p\, n^\alpha$, and at intermediate scales, the random component $F_{\text{rand}}(n)/n \sim h(\alpha)\sqrt{p(1-p)}\, W^{g_c(\alpha)}\, n^{0.5}$ takes over [s:012][s:013].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)

1. **Generate stationary correlated signals** with known exponent $\alpha$ using Fourier transform: $u(q) = [S(q)]^{1/2}\eta(q)$ where $S(q) \sim q^{-(2\gamma+1)}$ and $\gamma$ is the correlation exponent [s:003].
2. **Apply controlled nonstationarities:** cut segments of size $W$ with fraction $p$ removed, superpose spikes with amplitude $A_{sp}$ at concentration $p$, or amplify local standard deviation in segments [s:003][s:004][s:006].
3. **Apply DFA** to the nonstationary signals: integrate, divide into boxes of length $n$, fit polynomial of order $\ell$, compute $F(n)/n$ [s:003].
4. **Observe crossover behavior:** For anti-correlated signals ($\alpha < 0.5$) with cuts, crossover from $\alpha$ at small scales to $\alpha = 0.5$ at large scales; crossover scale $n_\times$ decreases with increasing cut fraction and increases with segment size $W$ [s:004][s:005].
5. **Decompose into components:** Separate signal into components containing only segments with identical correlations (others set to zero), revealing that mixed-correlation signals are dominated by segments with higher positive correlations even when their fraction is small [s:009].
6. **Derive superposition rule:** Prove that $F^2_{f+g} = F^2_f + F^2_g + 2\sum Y_f(k)Y_g(k)$ via polynomial fit linearity, leading to the superposition formula for $F(n)/n$ [s:012][s:015].
7. **Extract scaling expressions:** At small scales $F(n)/n \approx F_{\text{corr}}(n)/n \sim b_0\sqrt{p}\, n^\alpha$; at large scales $F(n)/n \approx F_{\text{corr}}(n)/n \sim b_0\, p\, n^\alpha$; at intermediate scales $F_{\text{rand}}(n)/n \sim h(\alpha)\sqrt{p(1-p)}\, W^{g_c(\alpha)}\, n^{0.5}$ [s:012][s:013].

## 5. Concrete Walkthrough / Core Equation

Consider verifying the superposition identity from Eq. (A8): for two signals $f$ and $g$ with DFA residuals $Y_f(k) = f(k) - f_n(k)$ and $Y_g(k) = g(k) - g_n(k)$, the squared fluctuation of their sum satisfies $F^2_{f+g} = F^2_f + F^2_g + 2\langle Y_f, Y_g \rangle$ where $\langle \cdot, \cdot \rangle$ denotes the normalized inner product [s:015]. This follows because polynomial fitting is a linear operation: $(f+g)_n(k) = f_n(k) + g_n(k)$ [s:015]. We verify this with small fixed arrays. [d:toy_check]

```python
# [d:toy_check]
import numpy as np

# Two simple signals of length 8
f = np.array([1.0, 3.0, 2.0, 4.0, 3.0, 5.0, 4.0, 6.0])
g = np.array([2.0, 1.0, 3.0, 2.0, 4.0, 3.0, 5.0, 4.0])

# Linear detrending in one box of length n=8 (polynomial order l=1)
x = np.arange(8, dtype=float)

def linear_detrend_residual(y, x):
    """Return residual y - y_fit for linear fit."""
    coeffs = np.polyfit(x, y, 1)
    y_fit = np.polyval(coeffs, x)
    return y - y_fit

Yf = linear_detrend_residual(f, x)
Yg = linear_detrend_residual(g, x)
Yfg = linear_detrend_residual(f + g, x)

# Verify linearity: residual of sum = sum of residuals
assert np.allclose(Yfg, Yf + Yg), "Linearity of detrending failed"

# Verify superposition: F^2_{f+g} = F^2_f + F^2_g + 2*<Yf, Yg>
F2_f = np.mean(Yf**2)
F2_g = np.mean(Yg**2)
F2_fg = np.mean(Yfg**2)
cross_term = 2 * np.mean(Yf * Yg)

assert np.allclose(F2_fg, F2_f + F2_g + cross_term), "Superposition identity failed"
```

## 6. Verification & Where It Breaks

The superposition rule and scaling expressions are verified across multiple configurations: varying cut fraction $p$ from 0% to 50%, segment size $W$ from 20 to large values, and correlation exponents $\alpha$ from 0.1 to 0.9 [s:004][s:005][s:006]. For cutting procedures, the crossover scale $n_\times$ follows an approximate power-law relationship with the fraction of cutout segments for anti-correlated signals with small $\alpha$ [s:005]. For spikes, the crossover direction depends on whether the signal is anti-correlated or correlated: anti-correlated signals crossover from $\alpha$ to $\alpha_{sp} = 0.5$ at large scales, while correlated signals crossover from $\alpha_{sp} = 0.5$ to $\alpha$ at large scales [s:006][s:014]. The framework breaks down when $\alpha = \alpha_{sp} = 0.5$ (no crossover occurs) [s:006], and for signals with mixed correlations, the behavior is dominated by segments with higher positive correlations even when their relative fraction is small, which can mislead interpretation of real data such as heart rate recordings during different sleep stages [s:009].
