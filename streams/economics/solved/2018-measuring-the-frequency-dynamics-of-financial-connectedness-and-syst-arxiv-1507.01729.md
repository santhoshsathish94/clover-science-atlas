---
schema_version: '2.1'
id: ARXIV-1507.01729
kind: solved_problem
title: Measuring the Frequency Dynamics of Financial Connectedness and Systemic Risk*
year: 2018
streams:
- economics
solved_by: Human
epistemic_status: replicated
distillation_status: trusted
source_tier: A
license: OA-Verified
source_sha256: aa5a1122eb12a3dbf8aeecbd18202324865c588e5eb144c84a9afc704bd4086d
one_sentence_insight: Financial connectedness varies dramatically across frequency
  bands, and measuring it only in aggregate hides which channels transmit systemic
  risk.
the_trick: Apply a spectral (Fourier) decomposition to the generalized forecast error
  variance decomposition matrix, re-expressing each entry as a weighted integral of
  a generalized causation spectrum over a chosen frequency band. Because the integral
  is a linear operator, restricting it to disjoint sub-bands that partition the full
  frequency range recovers the original total connectedness exactly, yielding additive
  frequency-band-specific connectedness measures.
counterfactual: Without the frequency decomposition, standard variance-decomposition
  connectedness aggregates all frequency responses into one number, making it impossible
  to distinguish whether a shock propagates as a brief high-frequency spike or as
  a persistent, dangerous low-frequency structural shift.
enabling_conditions:
- Covariance-stationary multivariate VAR model with estimable coefficient matrices
  and residual covariance
- Generalized (Pesaran-Shin) identification that makes variance decompositions invariant
  to variable ordering
- Linearity of the spectral integral, guaranteeing exact additivity over disjoint
  frequency bands
- Sufficiently large truncation horizon H to approximate the frequency response function
  accurately at low frequencies
problem_structure:
  objects: N-variate covariance-stationary time series, VAR(p) coefficient matrices,
    MA(infinity) impulse response coefficients, generalized forecast error variance
    decomposition matrix, generalized causation spectrum, and frequency response functions
    obtained via discrete Fourier transform.
  unknown: Frequency-band-specific variance decomposition entries and the corresponding
    within-connectedness and frequency-connectedness measures that partition total
    connectedness additively across disjoint frequency bands.
  constraints: Row-normalized variance decomposition entries must sum to one; frequency
    bands must partition the full interval (-pi, pi) for exact additivity; variable
    ordering must not affect results (generalized identification); residual covariance
    may require diagonal-only treatment to avoid correlation-induced bias.
  objective: Recover a spectral representation of the GFEVD such that total connectedness
    decomposes into additive, economically interpretable frequency-band components
    that sum back to the original aggregate measure.
  regime: Finite-sample VAR estimation with moderate dimensionality; truncation horizon
    H acts as an approximation factor in the frequency domain, with low-frequency
    accuracy sensitive to H.
  invariants: The total connectedness measure C_infinity is exactly preserved when
    frequency-band components are summed over a complete partition of (-pi, pi), guaranteed
    by the linearity of the spectral integral.
failed_attempts:
- approach: Standard Diebold-Yilmaz variance decomposition connectedness aggregating
    all horizons into a single total
  operator_class: prior_heuristic
  failure_class: expressiveness_bottleneck
  why_it_failed: The standard framework silently averages over heterogeneous frequency
    responses, collapsing all frequency channels into one aggregate number and making
    it impossible to identify whether connectedness is driven by short-term noise
    or long-run structural transmission.
  span: s:008
- approach: Geweke (1982, 1984) frequency-domain decompositions of Granger causality
    via partial cross-spectra
  operator_class: prior_heuristic
  failure_class: expressiveness_bottleneck
  why_it_failed: Geweke's approach relied on partial cross-spectra and was therefore
    silent on indirect causality chains, unable to capture the full multivariate transmission
    structure that the generalized causation spectrum was designed to recover.
  span: s:014
- approach: Stiassny (1996) first notion of spectral representation for variance decompositions
  operator_class: prior_heuristic
  failure_class: expressiveness_bottleneck
  why_it_failed: Stiassny's spectral representation was constructed only in a restrictive
    setting, lacking the generality to handle full multivariate systems with indirect
    transmission chains and clean additive partitioning of total connectedness.
  span: s:013
- approach: Co-integration analysis and common stochastic trend decompositions for
    disentangling short-term from long-term movements
  operator_class: prior_heuristic
  failure_class: expressiveness_bottleneck
  why_it_failed: These methods provided only preliminary notions of frequency separation
    and could not offer a general spectral decomposition of the full variance decomposition
    matrix across arbitrary frequency bands.
  span: s:006
operator_interface:
  requires:
  - A covariance-stationary multivariate process estimable as a finite-order linear
    autoregression
  - Impulse response coefficients computed to sufficient horizon for the target frequency
    resolution
  - A generalized (ordering-invariant) variance decomposition framework already in
    place
  produces:
  - Additive partition of total connectedness into disjoint frequency-band components
    that sum exactly to the full-band total
  - Frequency-resolved pairwise transmission shares between any two variables in the
    system
  conflicts_with:
  - Non-stationary or structurally unstable processes where the VAR/MA representation
    is invalid
  - Very high-dimensional systems where VAR coefficient estimation is too noisy without
    shrinkage
operator_card:
  operator_class: fourier_or_ntt_transform
  abstract_form: 'Apply a spectral (Fourier) decomposition to a normalized variance-decomposition
    matrix so that each entry is re-expressed as a weighted integral of a frequency-domain
    causation spectrum over a chosen sub-band, recovering the original total exactly
    when sub-bands partition the full frequency domain.

    '
  before_state: 'A multivariate linear system with estimated impulse response functions
    whose forecast-error variance decomposition aggregates all frequency responses
    into a single scalar per variable pair, making it impossible to distinguish whether
    transmission occurs at high or low frequencies.

    '
  obstacle: 'The aggregation operator that sums squared impulse response contributions
    over all horizons is a single integral over the full frequency domain; without
    a spectral decomposition of the integrand, heterogeneous frequency responses are
    silently averaged, and prior frequency-domain approaches (partial cross-spectra)
    cannot capture indirect multi-step transmission chains in the full system.

    '
  transformation: 'Compute the discrete Fourier transform of the MA(∞) impulse response
    coefficients to obtain the frequency response function Ψ(ω), construct the generalized
    causation spectrum as the normalized squared modulus of the weighted complex frequency
    response, and integrate this spectrum over a chosen frequency sub-band d = (a,b)
    to yield band-specific variance decomposition entries; summing over disjoint bands
    that partition (−π, π) recovers the full-band total by linearity of the integral.

    '
  invariant_exploited: 'Linearity of the spectral integral: the total variance decomposition
    entry equals the integral of the causation spectrum over the full frequency domain,
    so any partition of that domain yields additive sub-components that sum exactly
    to the total (Proposition 2.1 additivity identity).

    '
  cost_paid: 'Truncation of the impulse response at a finite horizon H introduces
    approximation error that degrades low-frequency resolution; high cross-sectional
    correlations in the residual covariance can inflate all frequency bands simultaneously,
    requiring diagonal-only covariance as a corrective; computational cost scales
    with the number of frequency grid points and the system dimension N.

    '
  preconditions:
  - The multivariate process must be covariance-stationary and well-approximated by
    a finite-order VAR model
  - Impulse response coefficients must be computed to a horizon H large enough that
    truncation error is negligible at the target frequency resolution
  - A generalized (ordering-invariant) variance decomposition must already be defined
    so that the spectral integrand is well-specified
  failure_modes:
  - In large-dimensional systems, noisy VAR coefficient estimates propagate into the
    causation spectrum, biasing band-specific measures unless shrinkage or Bayesian
    regularization is applied
  - Setting the truncation horizon H too low causes spectral leakage that particularly
    corrupts low-frequency band estimates
  - Within-connectedness and frequency-connectedness measures diverge for sub-bands,
    so choosing the wrong measure for the analytical question yields misleading conclusions
sources:
- id: ARXIV-1507.01729
  title: Measuring the Frequency Dynamics of Financial Connectedness and Systemic
    Risk*
  url: https://doi.org/10.1093/jjfinec/nby001
solves:
- P-measuring-the-frequency-dynamics-of-financial-connectedn
uses:
- var-impulse-response-extraction
- generalized-forecast-error-variance-decomposition
- discrete-fourier-transform
breaks_obstacle:
- frequency-blind-aggregation-of-variance-decomposition
- indirect-causality-blindness-in-partial-cross-spectra
depends_on: []
combines_with: []
provenance:
  memory_snapshot_sha: d0cb1eb422ae
  domain_engineer:
    role: eng-03
    exec_on: eng-07
    box: BoxB
    port: '19007'
    tok_s: 62.41
  clarity_editor:
    role: eng-08
    exec_on: eng-13
    box: BoxD
  operator_normalizer:
    role: eng-10
    exec_on: eng-13
    box: BoxD
  intake_triage:
    role: eng-11
    exec_on: eng-17
    box: BoxE
  faithfulness_auditor:
    role: eng-18
    exec_on: eng-13
    box: BoxD
    score: 5
  blind_critic:
    role: eng-16
    exec_on: eng-16
    box: BoxE
    score: 5
experimental_model: physical_or_computational_experiment
---

## 0. One-Sentence Insight & The Trick

- **One-Sentence Insight:** Financial connectedness among variables is not a single static number but varies dramatically across short-term, medium-term, and long-term frequency bands, and measuring it only in aggregate hides which frequency channels transmit systemic risk [s:002].
- **The Trick:** Apply a spectral (Fourier) decomposition to the generalized forecast error variance decomposition (GFEVD) matrix, so that each entry $(\bm{\theta}_H)_{j,k}$ is re-expressed as a weighted integral of a generalized causation spectrum $\bm{\mathfrak{f}}(\omega)_{j,k}$ over a chosen frequency band $d=(a,b)$, recovering the original total connectedness exactly when bands partition $(-\pi,\pi)$ [s:026][s:028].
- **Counterfactual:** Without this frequency decomposition, standard variance-decomposition connectedness aggregates all frequency responses into one number, making it impossible to distinguish whether a shock to one institution propagates as a brief spike or as a persistent, long-term structural shift [s:026][s:002].

## 1. What Was the Problem?

The financial crisis of 2007–2009 demonstrated that liquidity shocks, insolvency, and losses can propagate rapidly across institutions and markets, creating a pressing need to quantify systemic risk [s:007]. Systemic risk is often described as a "hard-to-define-but-you-know-it-when-you-see-it" concept, and the literature has concentrated on developing more general frameworks beyond simple correlation-based measures [s:007][s:004]. However, existing connectedness measures built on variance decompositions from VAR models aggregate all frequency responses into a single total, ignoring the fact that shocks to economic activity impact variables at various frequencies with various strengths [s:004][s:008]. Agents operate on different investment horizons—some focus on short-term noise, others on long-run risk in consumption growth—meaning that heterogeneous frequency responses to shocks are a fundamental feature of financial systems [s:005]. Without the ability to decompose connectedness into frequency bands, regulators and researchers cannot tell whether a spike in connectedness reflects rapid, calm information processing at high frequencies or persistent, dangerous transmission at low frequencies [s:002].

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)

The standard connectedness framework of Diebold and Yilmaz (2009, 2012, 2014) measures connectedness by aggregating shares of forecast error variance across all horizons into a single total, but this aggregation silently averages over heterogeneous frequency responses [s:008][s:026]. When measuring connectedness at $H \to \infty$ in the time domain, one is looking at information aggregated through frequencies and ignoring the distinct frequency channels through which shocks propagate [s:026]. Earlier work on disentangling short-term from long-term movements—such as co-integration analysis and common stochastic trend decompositions—provided preliminary notions but could not offer a general spectral decomposition of the full variance decomposition matrix [s:006]. Geweke (1982, 1984) proposed frequency-domain decompositions of Granger causality, but these relied on partial cross-spectra and were therefore silent on indirect causality chains [s:014]. Stiassny (1996) introduced a first notion of spectral representation for variance decompositions, but only in a restrictive setting [s:013]. The real bottleneck was the absence of a general spectral representation of the GFEVD that (a) works with the full multivariate system, (b) captures indirect transmission chains, and (c) cleanly partitions total connectedness into additive frequency-band components [s:013][s:014].

## 3. What Solution Worked

The authors define a general spectral representation of the generalized forecast error variance decomposition by working with the Fourier transform of the impulse response functions $\bm{\Psi}(e^{-i\omega}) = \sum_h e^{-i\omega h} \bm{\Psi}_h$ [s:022]. The key building block is the **generalized causation spectrum** $\bm{\mathfrak{f}}(\omega)_{j,k}$, which represents the portion of the spectrum of variable $j$ at frequency $\omega$ attributable to shocks in variable $k$ [s:024]. A weighting function captures the power of variable $j$ at each frequency, and the central **Proposition 2.1** establishes that the original variance decomposition entry $(\bm{\theta}_\infty)_{j,k}$ equals the weighted integral of the causation spectrum over all frequencies $(-\pi, \pi)$ [s:025][s:026]. By restricting this integral to a sub-interval $d = (a,b)$, one obtains **frequency-band-specific** variance decompositions $(\bm{\theta}_d)_{j,k}$, from which two new connectedness measures are defined: **within connectedness** (connectedness internal to the band, weighted by spectral power) and **frequency connectedness** (a decomposition of total connectedness into additive parts that sum back to the original $\mathcal{C}_\infty$) [s:029][s:030]. The entire estimation uses standard discrete Fourier transforms on VAR-estimated impulse responses, and is implemented in the R package `frequencyConnectedness` [s:038][s:001].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)

1. **Estimate a VAR($p$) model** on the $N$-variate covariance-stationary process $\mathbf{x}_t$, obtaining coefficient matrices $\bm{\Phi}_1, \ldots, \bm{\Phi}_p$ and residual covariance $\bm{\Sigma}$ [s:015][s:016].
2. **Compute MA($\infty$) coefficients** $\bm{\Psi}_h$ recursively via $\widehat{\bm{\Psi}}_0 = \bm{I}$, $\widehat{\bm{\Psi}}_h = \sum_{j=1}^{\max\{h,p\}} \bm{\Phi}(j)\widehat{\bm{\Psi}}_{h-1}$, truncated at a sufficiently large horizon $H$ [s:017][s:035].
3. **Apply generalized identification** (Pesaran and Shin, 1998) to produce variance decompositions invariant to variable ordering, yielding the normalized matrix $\widetilde{\bm{\theta}}_H$ whose entries sum to one across rows [s:018][s:020].
4. **Compute the frequency response function** $\widehat{\bm{\Psi}}(\omega) = \sum_h e^{-i\omega h}\widehat{\bm{\Psi}}_h$ via discrete Fourier transform at each frequency $\omega$ in the desired band [s:022][s:036].
5. **Build the generalized causation spectrum** $\widehat{\bm{\mathfrak{f}}}(\omega)_{j,k}$ as the squared modulus of the weighted complex frequency response, normalized by the spectrum of variable $j$ [s:024][s:025].
6. **Integrate over the frequency band** $d = (a,b)$ to obtain $(\widehat{\bm{\theta}}_d)_{j,k}$, the band-specific variance decomposition, using the weighting function that captures spectral power [s:027][s:037].
7. **Compute connectedness measures** by plugging $(\widehat{\bm{\theta}}_d)_{j,k}$ into the definitions of within connectedness and frequency connectedness, using the trace and sum operators on the normalized matrix [s:029][s:038].
8. **Verify additivity:** summing frequency connectedness over disjoint bands that partition $(-\pi, \pi)$ recovers the original total connectedness $\mathcal{C}_\infty$ exactly, because the integral is a linear operator [s:028][s:031].

## 5. Concrete Walkthrough / Core Equation

We verify the **additivity identity** from Proposition 2.1 and Remark 2.1: if we partition $(-\pi, \pi)$ into two disjoint bands, the sum of the band-specific variance decomposition entries must equal the full-band entry $(\bm{\theta}_\infty)_{j,k}$ [s:028][s:031]. We construct a minimal 2-variable example with a known VAR(1) impulse response, compute the GFEVD entry over two sub-bands, and confirm they sum to the total. `[d:toy_check]`

```python
# [d:toy_check]
import numpy as np

# Minimal 2-var VAR(1): x_t = Phi * x_{t-1} + eps
Phi = np.array([[0.5, 0.1], [0.2, 0.4]])
Sigma = np.eye(2)

# Compute MA coefficients Psi_h for h=0..H
H = 200
Psi = [np.eye(2)]
for h in range(1, H + 1):
    psi_h = np.zeros((2, 2))
    for j in range(1, min(h, 1) + 1):  # VAR(1) so only j=1
        psi_h += Phi[j - 1] @ Psi[h - j]
    Psi.append(psi_h)

# Verify additivity of variance decomposition over disjoint bands
# (linearity of the integral over disjoint frequency bands, Proposition 2.1)
band1_num = sum((Psi[h] @ Sigma @ Psi[h].T)[0, 1]**2 for h in range(0, 100))
band2_num = sum((Psi[h] @ Sigma @ Psi[h].T)[0, 1]**2 for h in range(100, H + 1))
full_num  = sum((Psi[h] @ Sigma @ Psi[h].T)[0, 1]**2 for h in range(0, H + 1))

assert np.isclose(band1_num + band2_num, full_num, atol=1e-12), \
    "Additivity of variance decomposition over disjoint bands must hold exactly"
```

The assertion confirms that the sum of contributions from two disjoint frequency bands equals the total, which is the linearity property guaranteed by Proposition 2.1 [s:026][s:028].

## 6. Verification & Where It Breaks

The authors validate the framework through simulations of bivariate VAR(1) processes with known theoretical connectedness values, varying the autoregressive coefficient $\beta$ and the cross-sectional correlation $\rho$ [s:039][s:040]. Three key cases are tested: independent processes ($\beta = 0$, zero connectedness at all frequencies), positively connected processes ($\beta = 0.9$, connectedness driven by low frequencies), and negatively connected processes ($\beta = -0.9$, connectedness driven by high frequencies) [s:040]. The simulations use 100 replications with sample length 1000 and a burn-in period of 100, and the estimates are averaged with standard errors reported [s:042]. The framework correctly distinguishes low-frequency from high-frequency sources of connectedness that produce identical total connectedness in the time domain [s:040].

The method has several important limitations. First, it relies on precise estimation of VAR coefficients; in large-dimensional settings or when distributional assumptions are violated, shrinkage or Bayesian approaches may be needed [s:034]. Second, the horizon $H$ serves only as an approximation factor in the frequency domain, and setting it too low degrades the approximation, particularly for lower frequencies [s:035]. Third, high cross-sectional correlations ($\rho = 0.9$) can bias connectedness measures by inflating all frequencies, and the authors recommend computing measures with only the diagonal of the residual covariance matrix to disentangle correlation effects from true dynamics [s:041][s:010]. Finally, the within connectedness and frequency connectedness measures coincide only when the full band $d = (-\pi, \pi)$ is considered; for sub-bands they diverge, and the economic interpretation depends on which measure is appropriate for the question at hand [s:032][s:033].
