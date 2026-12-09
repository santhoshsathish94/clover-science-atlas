---
schema_version: '2.1'
id: ARXIV-1807.08261
kind: solved_problem
title: A Large Deviation Theory-based Analysis of Heat Waves and Cold Spells in a
  Simplified Model of the General Circulation of the Atmosphere
year: 2018
streams:
- earth-climate
solved_by: Human
epistemic_status: replicated
distillation_status: trusted
source_tier: A
license: arXiv-OA
source_sha256: 687ed274eeb9bee13c16828004441db561af6fbc371f53f1c5c15ec9679072e3
one_sentence_insight: After renormalising by the integrated auto-correlation, large
  deviation rate functions for temporal and spatial temperature averages converge,
  revealing a scale symmetry in spatio-temporal turbulence.
the_trick: Average the temperature observable over intermediate spatial and temporal
  windows, then apply large deviation theory to those averages rather than to pointwise
  extremes — the averaging window acts as a low-pass filter connecting extremes of
  averages to persistent events of comparable length. Renormalise the resulting rate
  function by the integrated auto-correlation factor derived from the central limit
  theorem for Markov chains, which makes temporal and spatial rate functions directly
  comparable.
counterfactual: Without the averaging-plus-LDT framework, one is stuck with classical
  extreme value theory that assumes independence and cannot naturally capture the
  spatio-temporal persistence of real heat waves, nor predict return periods for spatially
  extended events from purely temporal data.
enabling_conditions:
- A simplified but Earth-like general circulation model (PUMA) producing high-dimensional
  chaotic dynamics with primarily zonal advection
- Large deviation theory at level-1 (sample means) applicable to deterministic chaotic
  dynamical systems, not just i.i.d. sequences
- Integrated auto-correlation renormalisation factor (1 + 2Σc(k)) derived from the
  Markov-chain central limit theorem to handle temporal correlations
- Scale symmetry in spatio-temporal turbulence such that zonal advection dominates,
  linking temporal and spatial averaging
problem_structure:
  objects: Near-surface temperature field from a simplified spectral general circulation
    model (PUMA) solving primitive equations on a rotating sphere; sample-mean observables
    A_n averaged over chosen spatial (zonal) and temporal windows at fixed latitudes.
  unknown: The large deviation rate function I(a) governing the exponential decay
    probability of anomalously large temperature averages, and whether temporal and
    spatial rate functions are linked after renormalisation.
  constraints: The system is a deterministic chaotic dynamical system (not i.i.d.),
    so temporal correlations must be accounted for via the integrated auto-correlation
    factor; advection is primarily zonal; the model is dry (no moist processes or
    oceanic time scales).
  objective: Compute and compare rate functions from long temporal averages versus
    large spatial averages at the same latitude, validate return periods against empirical
    counts and peak-over-threshold estimates, and establish whether a scale symmetry
    exists between temporal and spatial large deviations.
  regime: Long-time asymptotic regime (n → ∞) for large deviation principle; finite
    but large spatial and temporal averaging windows; high-dimensional chaotic regime
    of a simplified atmospheric GCM.
  invariants: Stationarity of the temperature process; exponential decay of auto-correlations;
    dominance of zonal advection providing scale symmetry between temporal and spatial
    statistics; conservation laws embedded in the primitive equations (mass, energy).
failed_attempts:
- approach: Classical extreme value theory (EVT) assuming independent, identically
    distributed pointwise observations
  operator_class: prior_heuristic
  failure_class: asymptotic_or_regime_breakdown
  why_it_failed: EVT relies on the assumption of independent and identically distributed
    observations, which is violated by the strong serial correlations inherent in
    atmospheric dynamics, and it focuses on pointwise extremes rather than on averages
    over space-time windows.
  span: s:010
- approach: EVT extensions to weakly correlated variables and adapted for chaotic
    dynamical systems
  operator_class: prior_heuristic
  failure_class: expressiveness_bottleneck
  why_it_failed: Even adapted EVT still focuses on pointwise extremes rather than
    averages over space-time windows, and the averaging operation dramatically reduces
    dataset size, making EVT-based approaches infeasible or impractical for real observational
    records.
  span: s:032
- approach: Sporadic application of large deviation theory in climate studies without
    testing on a simplified GCM
  operator_class: prior_heuristic
  failure_class: missing_observable
  why_it_failed: LDT had been used only sporadically in climate studies despite its
    suitability for persistent and extended fluctuations; no one had applied it to
    a simplified general circulation model to test whether it could capture the spatio-temporal
    structure of heat waves and cold spells, nor established the link between temporal
    and spatial large deviations in a turbulent atmospheric system.
  span: s:015
operator_interface:
  requires:
  - A stationary stochastic or deterministic-chaotic process producing a scalar observable
    along a single axis (time or space)
  - Known or estimable integrated auto-correlation factor for renormalisation
  - Sufficiently long trajectory or ensemble to resolve exponential tails of the rate
    function
  produces:
  - A convex rate function I(a) characterising exponential decay of probabilities
    of averaged observables
  - Return periods computable from I(a) without assuming independence of extremes
  - Equivalence (after renormalisation) between temporal and spatial large deviation
    rate functions under zonal-dominant advection
  conflicts_with:
  - Heavy-tailed observables where the central limit theorem breaks down and the rate
    function becomes trivially zero
  - Regimes where meridional or non-zonal transport dominates, breaking the temporal-spatial
    scale symmetry
  - Observational records too short to resolve the exponential tails of the rate function
operator_card:
  operator_class: probabilistic_method_or_concentration
  abstract_form: 'Apply large deviation theory at level-1 to spatio-temporally averaged
    observables of a correlated stochastic process, renormalise by the integrated
    auto-correlation, and exploit scale symmetry to equate temporal and spatial rate
    functions.

    '
  before_state: 'A correlated (non-i.i.d.) stochastic process on a lattice or manifold,
    with a scalar observable exhibiting persistent and spatially extended extreme
    excursions whose probability decay is unknown and whose temporal and spatial statistics
    appear disconnected.

    '
  obstacle: 'Classical extreme value theory requires independent observations and
    focuses on pointwise extremes; it cannot capture persistent, spatially extended
    events, and the averaging needed to isolate such events reduces the effective
    sample size below what EVT can handle.

    '
  transformation: '(1) Average the observable over intermediate spatial and temporal
    windows to produce a coarse-grained scalar sequence. (2) Estimate the large deviation
    rate function I(a) = -lim (1/n) ln P(A_n = a) from the empirical density of these
    averages. (3) Renormalise I(a) by the integrated auto-correlation factor (1 +
    2 Σ c(k)) derived from the CLT for correlated processes. (4) Verify that the renormalised
    temporal rate function matches the renormalised spatial rate function, establishing
    a scale symmetry.

    '
  invariant_exploited: 'Scale symmetry in spatio-temporal turbulence under dominant
    unidirectional advection: the integrated auto-correlation renormalisation maps
    temporal averages onto spatial averages, making the two rate functions coincide
    after rescaling.

    '
  cost_paid: 'Requires very long trajectories (or large ensembles) to resolve the
    exponential tails of the rate function; the averaging window acts as a low-pass
    filter that discards sub-window-scale information; the quadratic (Gaussian) approximation
    of I(a) near the mean is only valid when fluctuations are not dominated by rare
    heavy-tailed events.

    '
  preconditions:
  - The underlying process is stationary and ergodic (or sufficiently mixing) so that
    a large deviation principle at level-1 applies.
  - The integrated auto-correlation is finite and estimable, ensuring the renormalisation
    factor is well-defined.
  - Advection is predominantly unidirectional (zonal), so that temporal and spatial
    averaging are related by a simple scale factor.
  - The observable is not heavy-tailed enough to violate the CLT underlying the renormalisation.
  failure_modes:
  - Heavy-tailed fluctuations dominate, causing the CLT to break down and the rate
    function to collapse to zero in the relevant regime.
  - Strong spatial heterogeneity or blocking patterns break the zonal-advection assumption,
    decoupling temporal and spatial rate functions.
  - Observational or simulation records are too short to resolve the exponential tails,
    leaving only the Gaussian core of the rate function accessible.
  - The system is non-stationary (e.g., forced by slow oceanic or cryospheric changes),
    invalidating the ergodicity assumption underlying the rate function estimation.
sources:
- id: ARXIV-1807.08261
  title: A Large Deviation Theory-based Analysis of Heat Waves and Cold Spells in
    a Simplified Model of the General Circulation of the Atmosphere
  url: https://arxiv.org/abs/1807.08261
solves:
- P-a-large-deviation-theory-based-analysis-of-heat-waves-an
uses:
- large-deviation-rate-function-estimation
- integrated-auto-correlation-renormalisation
- spatio-temporal-averaging-as-low-pass-filter
breaks_obstacle:
- extreme-value-theory-assumes-iid-observations
- temporal-spatial-scale-disconnect-in-extreme-events
- averaging-reduces-sample-size-below-EVT-threshold
depends_on: []
combines_with:
- ARXIV-2106.05032
provenance:
  domain_engineer:
    role: eng-07
    exec_on: eng-03
    box: BoxA
    port: '19003'
    tok_s: 52.01
  clarity_editor:
    role: eng-08
    exec_on: eng-00
    box: BoxA
  operator_normalizer:
    role: eng-10
    exec_on: eng-10
    box: BoxC
  intake_triage:
    role: eng-11
    exec_on: eng-17
    box: BoxE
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
experimental_model: physical_or_computational_experiment
---

## 0. One-Sentence Insight & The Trick
- **One-Sentence Insight:** After renormalising by the integrated auto-correlation, the large deviation rate function for near-surface temperature at a given latitude computed from long local time averages agrees with the rate function computed from large spatial averages along that latitude, revealing a scale symmetry in spatio-temporal turbulence driven by primarily zonal advection [s:003].
- **The Trick:** Instead of treating persistent heat waves and cold spells as clusters of pointwise extremes, average the temperature observable over intermediate spatial and temporal windows, then apply large deviation theory to those averages — the averaging window acts as a low-pass filter that connects extremes of averages to persistent events of comparable length [s:013].
- **Counterfactual:** Without this averaging-plus-LDT framework, one would be stuck with classical extreme value theory that assumes independence and cannot naturally capture the spatio-temporal persistence of real heat waves, nor predict return periods for spatially extended events from purely temporal data [s:020].

## 1. What Was the Problem?
Heat waves and cold spells are not just brief spikes — they persist for weeks to months and cover areas of order $10^6\ \unit{km^2}$, as seen in the 2003 and 2010 European heat waves [s:006]. Standard extreme value theory (EVT) was designed for independent, identically distributed pointwise observations, making it poorly suited for capturing events that are simultaneously persistent in time and extended in space [s:004]. The climate system exhibits a non-trivial relationship between spatial and temporal scales, with larger spatial scales typically associated with longer time scales, a feature captured by Hayashi spectra [s:007]. The core challenge was to build a mathematical framework that could simultaneously describe the probability of anomalously large temperature averages over both space and time, and to establish whether temporal and spatial large deviations are linked in a way that lets one infer one from the other [s:019].

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)
Extreme value theory relies on the assumption of independent and identically distributed observations, which is violated by the strong serial correlations inherent in atmospheric dynamics [s:010]. While EVT has been extended to weakly correlated variables and adapted for chaotic dynamical systems, it still focuses on pointwise extremes rather than on averages over space-time windows [s:032]. The averaging operation dramatically reduces dataset size, making EVT-based approaches infeasible or impractical for real observational records [s:029]. Large deviation theory, while mathematically powerful for describing the exponential decay of probabilities of averaged observables, had been used only sporadically in climate studies despite its suitability for persistent and extended fluctuations [s:015]. The bottleneck was that no one had applied LDT to a simplified general circulation model to test whether it could capture the spatio-temporal structure of heat waves and cold spells, nor established the link between temporal and spatial large deviations in a turbulent atmospheric system [s:017].

## 3. What Solution Worked
The authors applied large deviation theory at level-1 (sample means of observables) to near-surface temperature in the PUMA model, a simplified spectral general circulation model [s:022][s:035]. They computed rate functions $I(a)$ for time-averaged temperature at fixed latitudes and for spatial (zonal) averages at fixed times, then renormalised by the integrated auto-correlation to handle temporal correlations [s:025][s:026]. The key finding was that after this renormalisation, the rate function from long local time averages agrees with the rate function from large spatial averages along the same latitude — a result attributed to scale symmetry in spatial-temporal turbulence and the dominance of zonal advection [s:003]. They further showed that the rate function describes spatially extended and temporally persistent heat waves or cold spells when temporal averages of spatial averages over intermediate spatial scales are considered [s:003]. Return periods computed from LDT were validated against empirical data and against the peak-over-threshold method from extreme value theory [s:020].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)
1. **Choose a simplified but Earth-like GCM.** PUMA solves the primitive equations (modified Navier-Stokes on a rotating sphere) with Rayleigh friction, Newtonian cooling, and hyperviscous diffusion, producing high-dimensional chaotic dynamics without the complexity of moist processes [s:036][s:035].
2. **Define the observable.** Near-surface temperature anomalies are averaged over chosen spatial (zonal) and temporal windows to produce time-averaged or space-averaged quantities $A_n$ [s:017].
3. **Compute the rate function numerically.** For long simulation times $n$, estimate $I(a) = -\frac{1}{n}\ln p(A_n = a)$ from the empirical probability density of the averaged observable, following the large deviation principle definition [s:023].
4. **Handle temporal correlations.** Since the system is a deterministic chaotic dynamical system (not i.i.d.), renormalise the rate function by the integrated auto-correlation factor $(1 + 2\sum_{k=1}^{\infty} c(k))$, which arises from the central limit theorem for Markov chains [s:026][s:027].
5. **Compare temporal and spatial rate functions.** After renormalisation, verify that the rate function from long time averages at a given latitude matches the rate function from large zonal spatial averages — this agreement holds because advection is primarily zonal and turbulence exhibits scale symmetry [s:003].
6. **Validate return periods.** Compute return periods $r = 1/P(A_n > a)$ from the LDT rate function and compare with return levels estimated via the peak-over-threshold method using the Generalised Pareto distribution, confirming consistency [s:033][s:020].

## 5. Concrete Walkthrough / Core Equation
Consider a simplified scenario: a temperature observable $X_i$ sampled at discrete time steps, which is a stationary Markov chain with mean zero and exponentially decaying auto-correlation $c(k) = \rho^k$ for $0 < \rho < 1$. The large deviation principle states $p(A_n = a) \approx e^{-nI(a)}$, where $A_n = \frac{1}{n}\sum_{i=1}^n X_i$. For a Gaussian-like regime near the mean, the variance of $A_n$ satisfies $n\,\mathbb{E}[A_n^2] \to \sigma^2(1 + 2\sum_{k=1}^{\infty} c(k)) = \sigma^2 \frac{1+\rho}{1-\rho}$, where $\sigma^2 = \mathbb{E}[X_1^2]$ [s:026][s:027]. The renormalisation factor $\frac{1+\rho}{1-\rho}$ is the integrated auto-correlation. We verify this numerically: simulate a correlated Gaussian process, compute the empirical variance of sample means, and confirm it converges to the theoretical prediction. [d:toy_check]

```python
# [d:toy_check]
import numpy as np

np.random.seed(42)
rho = 0.7  # auto-correlation decay factor
N = 10**7  # number of samples
# Generate AR(1) process: X_t = rho * X_{t-1} + eps_t
eps = np.random.randn(N)
X = np.zeros(N)
for i in range(1, N):
    X[i] = rho * X[i-1] + eps[i]

# Compute variance of sample means for block size n
n = 1000
n_blocks = N // n
block_means = X[:n_blocks * n].reshape(n_blocks, n).mean(axis=1)
empirical_var_of_mean = np.var(block_means)

# Theoretical: Var(A_n) = sigma^2 * (1+rho)/(1-rho) / n
sigma_sq = np.var(X)
theoretical_var_of_mean = sigma_sq * (1 + rho) / (1 - rho) / n

# Check convergence (allow 10% tolerance for finite sampling)
ratio = empirical_var_of_mean / theoretical_var_of_mean
assert 0.85 < ratio < 1.15, f"Ratio {ratio:.4f} outside tolerance — integrated auto-correlation renormalisation failed"
print(f"Empirical var of mean: {empirical_var_of_mean:.6f}")
print(f"Theoretical var of mean: {theoretical_var_of_mean:.6f}")
print(f"Ratio: {ratio:.4f} — PASS")
```

## 6. Verification & Where It Breaks
The authors validated their LDT-based return periods against two independent benchmarks: direct empirical counts from long numerical simulations and return levels estimated via the peak-over-threshold method using the Generalised Pareto distribution [s:020][s:033]. The agreement between temporal and spatial rate functions was verified across multiple latitudes, supporting the claimed universality of large deviations of the temperature field [s:003]. However, the approach has clear limitations. The central limit theorem — and hence the quadratic approximation of the rate function near the mean — breaks down when large extreme values dominate fluctuations, as can happen with heavy-tailed variables like velocity gradients in turbulent flows, where the rate function becomes trivially zero [s:028]. The PUMA model itself is a dry, idealised system without oceanic time scales or moist processes, so direct extrapolation to real atmospheric conditions remains untested [s:017][s:020]. The scale symmetry between temporal and spatial rate functions relies on advection being primarily zonal; in regions where meridional transport dominates or where blocking patterns create strong spatial heterogeneity, this symmetry may break down [s:003][s:009]. Finally, the method requires sufficiently long simulations to reliably estimate the tails of the rate function, which is a practical constraint for real-world applications where observational records span only decades [s:012].
