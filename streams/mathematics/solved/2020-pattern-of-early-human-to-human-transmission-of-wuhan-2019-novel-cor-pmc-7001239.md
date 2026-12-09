---
schema_version: '2.1'
id: PMC-7001239
kind: solved_problem
title: Pattern of early human-to-human transmission of Wuhan 2019 novel coronavirus
  (2019-nCoV), December 2019 to January 2020
year: 2020
streams:
- mathematics
solved_by: Human
epistemic_status: replicated
distillation_status: trusted
source_tier: A
license: cc-by
source_sha256: 5a1e220584c20227d0ea884271635e9bf1ab2c3d4c1dbd7f862485b6e882144d
one_sentence_insight: Early human-to-human transmission of 2019-nCoV had a basic reproduction
  number around 2.2, comparable to SARS-CoV and pandemic influenza, indicating sustained
  pandemic potential.
the_trick: The authors ran 3.52 million stochastic simulations across a wide grid
  of transmission parameters (R₀, dispersion k, generation time, initial case count)
  and then used approximate Bayesian computation to identify which parameter combinations
  were compatible with the observed epidemic size of 1,000–9,700 cases by 18 January
  2020. By aggregating multiple independent one-index-case epidemics with randomised
  zoonotic onset dates, they propagated uncertainty about the initial event into final
  transmission estimates without relying on unreliable local case counts.
counterfactual: Without the large-scale simulation approach, the scarcity of reliable
  case-count data and unstable reporting rates would have made it impossible to propagate
  multi-dimensional uncertainty about the zoonotic event size, its timing, and generation
  time into final R₀ and k estimates. Traditional point-estimate methods fitting to
  observed case curves would have produced biased or unidentifiable results.
enabling_conditions:
- An indirect estimate of total epidemic size derived from cases exported to foreign
  countries before travel restrictions, bypassing unreliable local reporting rates.
- A negative-binomial offspring distribution parameterised by mean R₀ and dispersion
  k, which captures superspreading heterogeneity in a single compact model.
- Approximate Bayesian computation that replaces intractable likelihood evaluation
  with simulation-based rejection, enabling inference despite noisy and incomplete
  data.
- A wide parameter grid (R₀ from 0.8–5.0, k from 0.01–10, 8 generation-time values,
  6 initial-case-count values) ensuring the true parameter region is not missed.
problem_structure:
  objects: Stochastic branching-process epidemics modelled as negative-binomial offspring
    distributions with gamma-distributed generation times; each simulation is a realisation
    of a transmission tree rooted at one or more index cases.
  unknown: The joint posterior distribution over four parameters — basic reproduction
    number R₀, dispersion parameter k, generation time interval D, and number of initial
    zoonotic cases n — given an observed range of cumulative epidemic size.
  constraints: Case-count data are unreliable due to unstable reporting rates, lack
    of diagnostic tools, and hospital overcrowding; the true epidemic size is only
    bounded (1,000–9,700 by 18 January 2020); the zoonotic onset date is uncertain
    within a two-week window around late November 2019.
  objective: Identify the set of parameter combinations (R₀, k, D, n) whose simulated
    epidemic trajectories are compatible with the observed indirect estimate of cumulative
    case count, and extract posterior summaries (median, 90% HDI) for R₀ and k.
  regime: Early exponential-growth phase of an emerging epidemic with very few observed
    cases, sparse and noisy surveillance data, and no contact-tracing information
    — a regime where classical likelihood-based inference is infeasible.
  invariants: The mean of the negative-binomial offspring distribution equals R₀ by
    construction; the variance always exceeds the mean (overdispersion); the total
    number of simulations (3.52 million one-index-case runs, 2.112 million full epidemics)
    is fixed by the grid resolution and Monte Carlo replication count.
failed_attempts:
- approach: Direct fitting of deterministic epidemic curves to observed case-count
    data from local authorities
  operator_class: prior_heuristic
  failure_class: missing_observable
  why_it_failed: Reporting rates varied over time due to initial lack of proper diagnostic
    tools, focus on severe cases, and overcrowded hospitals, making the observed case
    curve an unreliable observable for direct curve-fitting.
  span: s:014
- approach: Traditional point-estimate methods for transmission parameters
  operator_class: prior_heuristic
  failure_class: non_identifiability_or_confounding
  why_it_failed: Critical parameters — the number of initial index cases, the date
    of zoonotic transmission, and the generation time interval — were all uncertain,
    and point-estimate methods cannot propagate this multi-dimensional uncertainty
    into final R₀ and k estimates.
  span: s:015
operator_interface:
  requires:
  - A scalar observable (e.g., cumulative case count) whose distribution under the
    generative model can be compared to a noisy empirical target
  - A parametric generative model with a tractable forward-simulation procedure (even
    if analytically intractable)
  - A wide enough prior grid to cover the true parameter region without boundary truncation
  produces:
  - A posterior-compatible parameter region (not a point estimate) with quantified
    uncertainty under multi-dimensional nuisance parameters
  - A rejection-filtered ensemble of stochastic trajectories consistent with the observed
    scalar target
  conflicts_with:
  - When the observation model is systematically biased (e.g., undercounting) and
    the bias is not modelled, the compatible region shifts but the method cannot detect
    the shift
  - When the generative model is structurally misspecified (e.g., wrong offspring
    distribution family), the rejection filter converges to the wrong region with
    false confidence
operator_card:
  operator_class: probabilistic_method_or_concentration
  abstract_form: 'Replace an intractable likelihood evaluation with a massive Monte
    Carlo forward-simulation over a dense parameter grid, then apply a rejection filter
    (ABC-style) against a noisy scalar summary statistic to identify a compatible
    parameter region while marginalising over nuisance parameters.

    '
  before_state: 'A generative stochastic process parameterised by a multi-dimensional
    vector θ = (θ₁, …, θ_d) with uncertain nuisance components, and a single noisy
    scalar observation S_obs whose likelihood under the model is analytically intractable
    or unreliable due to unstable observation conditions.

    '
  obstacle: 'Direct likelihood-based inference is blocked because (a) the observation
    model is non-stationary and biased, (b) the parameter space is high-dimensional
    with correlated nuisance parameters, and (c) the forward process is a branching
    stochastic process with no closed-form distribution for the summary statistic.

    '
  transformation: '(1) Enumerate a dense grid over the joint parameter space. (2)
    For each grid point, run N independent stochastic forward simulations of the branching
    process. (3) Aggregate simulations across nuisance-parameter draws (e.g., random
    initial-condition sampling). (4) Compute the empirical proportion of simulations
    whose scalar summary falls within the acceptance window around S_obs. (5) Retain
    grid points whose acceptance proportion exceeds a threshold, yielding a compatible
    parameter region with implicit uncertainty quantification.

    '
  invariant_exploited: 'The law of large numbers guarantees that with sufficient simulations
    per grid point, the empirical acceptance proportion converges to the true probability
    P(S ∈ window | θ), enabling consistent identification of the compatible region
    regardless of the branching process''s analytical intractability.

    '
  cost_paid: 'Computational cost scales as O(|grid| × N × T_sim) where T_sim is the
    cost of one forward trajectory; here 3.52 million one-index-case runs plus 2.11
    million full-epidemic aggregations. The rejection filter also discards >99% of
    simulations, so effective sample size per grid point is low, and the compatible
    region is a set (not a point), requiring downstream summarisation.

    '
  preconditions:
  - A scalar summary statistic S that is monotone in the key parameter(s) of interest
    within the relevant regime
  - A forward simulation procedure that is computationally feasible per trajectory
    (even if the full ensemble is expensive)
  - A prior grid wide enough to contain the true parameter values without boundary
    artefacts
  - An acceptance window that reflects genuine uncertainty in the observation (not
    an artificially narrow target)
  failure_modes:
  - If the observation S_obs is systematically biased (e.g., undercounting due to
    undetected cases), the compatible region is shifted but the method provides no
    diagnostic for this bias
  - If the branching-process structure is misspecified (e.g., wrong offspring distribution
    family), the rejection filter concentrates probability mass on incorrect parameters
    with high confidence
  - If the parameter grid is too coarse relative to the posterior width, the compatible
    region is artificially discretised and may miss the true mode
  - If the nuisance-parameter sampling (e.g., initial-condition date range) is too
    narrow, the aggregated trajectories under-represent the true uncertainty and the
    compatible region is spuriously tight
sources:
- id: PMC-7001239
  title: Pattern of early human-to-human transmission of Wuhan 2019 novel coronavirus
    (2019-nCoV), December 2019 to January 2020
  url: https://doi.org/10.2807/1560-7917.es.2020.25.4.2000058
solves:
- P-pattern-of-early-human-to-human-transmission-of-wuhan-20
uses:
- stochastic-branching-simulation-grid
- approximate-bayesian-computation-rejection
breaks_obstacle:
- unreliable-observation-counts
- multi-dimensional-parameter-uncertainty
depends_on: []
combines_with:
- PMC-7146642
provenance:
  memory_snapshot_sha: a6e4c253f4ba
  domain_engineer:
    role: eng-00
    exec_on: eng-00
    box: BoxA
    port: '19000'
    tok_s: 74.24
  clarity_editor:
    role: eng-08
    exec_on: eng-00
    box: BoxA
  operator_normalizer:
    role: eng-10
    exec_on: eng-09
    box: BoxC
  intake_triage:
    role: eng-11
    exec_on: eng-05
    box: BoxB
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
experimental_model: mathematical_proof_or_derivation
---

## 0. One-Sentence Insight & The Trick
- **One-Sentence Insight:** Early human-to-human transmission of 2019-nCoV was characterised by a basic reproduction number R₀ around 2.2 (90% high density interval: 1.4–3.8), indicating the potential for sustained transmission chains similar in magnitude to SARS-CoV and pandemic influenza [s:001].
- **The Trick:** Rather than fitting a single deterministic trajectory, the authors ran 3.52 million stochastic simulations spanning a wide grid of R₀, dispersion parameter k, generation time D, and initial case count n, then used approximate Bayesian computation to identify which parameter combinations were compatible with the observed epidemic size of 1,000–9,700 cases by 18 January 2020 [s:005][s:007].
- **Counterfactual:** Without this simulation-based approach, the scarcity of reliable case-count data and unstable reporting rates would have made it impossible to propagate uncertainty about the initial zoonotic event size, its date, and the generation time interval into final transmission estimates [s:014][s:015].

## 1. What Was the Problem?
On 31 December 2019, WHO was alerted about a cluster of pneumonia of unknown aetiology in Wuhan, China, later identified as a novel coronavirus (2019-nCoV) [s:002]. By 29 January 2020, 5,997 confirmed cases existed in China and 68 in other countries, but the actual epidemic size in Wuhan was estimated to be much larger based on exported cases [s:002]. The critical question was whether 2019-nCoV could sustain human-to-human transmission — quantified by whether R₀ exceeds the threshold of 1 — and whether superspreading events (high individual variation in secondary cases) could drive explosive growth [s:003]. Early case counts from local authorities were notoriously unreliable due to unstable reporting rates, lack of diagnostic tools, and hospital overcrowding [s:014].

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)
Standard epidemiological estimation requires reliable case counts by date of disease onset and contact tracing data, both of which were scarce during the early stage of this emerging epidemic [s:014]. Reporting rates varied over time due to initial lack of proper diagnostic tools, focus on severe cases, and overcrowded hospitals, making direct fitting to observed case curves unreliable [s:014]. Furthermore, critical parameters — the number of initial index cases n, the date T of zoonotic transmission, and the generation time interval D — were all uncertain, and traditional point-estimate methods cannot propagate this multi-dimensional uncertainty into final R₀ and k estimates [s:015]. The authors explicitly avoided surveillance bias by relying on an indirect estimate of epidemic size based on cases identified in foreign countries before quarantine measures were implemented on 23 January [s:014].

## 3. What Solution Worked
The authors employed a large-scale stochastic simulation approach: they generated 3.52 million one-index-case simulations exploring R₀ from 0.8–5.0 (22 equidistant values), dispersion k from 0.01–10 (20 equidistant on log₁₀ scale), generation time D across 8 values, and initial case counts n from 1–50 (6 equidistant values) [s:005][s:006]. Secondary cases were generated from a negative-binomial offspring distribution with mean R₀ and dispersion k, while generation times were gamma-distributed with shape parameter 2 [s:005]. In a second step, they aggregated multiple independent one-index-case epidemics to account for uncertainty in the number and timing of initial zoonotic transmissions, running 2,112,000 full epidemics total [s:007]. They then calculated the proportion of simulations reaching 1,000–9,700 total cases by 18 January 2020, using a process related to approximate Bayesian computation to identify compatible parameter regions [s:007].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)
1. Initialise simulations with one index case and generate secondary cases from a negative-binomial offspring distribution parameterised by mean R₀ and dispersion k, with gamma-distributed generation times (shape 2, mean 7–14 days) [s:005].
2. Explore a wide parameter grid: R₀ ∈ {0.8, …, 5.0} (22 values), k ∈ {0.01, …, 10} (20 log₁₀-equidistant values), D across 8 values, and n ∈ {1, …, 50} (6 values), running 1,000 stochastic simulations per combination for 3.52 million total one-index-case runs [s:005][s:006].
3. Account for uncertainty in the initial zoonotic event by sampling n one-index-case epidemics with replacement, assigning each a random onset date uniformly from a 2-week interval around 27 November 2019, and aggregating curves — repeated 100 times per parameter combination for 2,112,000 full epidemics [s:007].
4. Compute the proportion of simulations yielding 1,000–9,700 cumulative cases by 18 January 2020, identifying parameter combinations compatible with the observed epidemic size [s:007][s:008].
5. The compatible region yielded R₀ ≈ 2.2 (median, 90% HDI: 1.4–3.8) and k median 0.54 (90% HDI: 0.014–6.95), with very low k values (< 0.1) found less likely [s:008][s:015].
6. Comparison with SARS-CoV (Beijing, Singapore) and 1918 pandemic influenza confirmed that 2019-nCoV transmission characteristics are of similar magnitude, implying a risk of global spread requiring sustained containment [s:011][s:013].

## 5. Concrete Walkthrough / Core Equation
The core relationship is the negative-binomial offspring distribution: given mean R₀ and dispersion k, the probability of observing exactly j secondary cases follows a negative binomial with parameters k (number of successes) and k/(k + R₀) (success probability) [s:005]. For example, with R₀ = 2.2 and k = 0.54, we can verify that the mean of this distribution equals R₀ and compute the probability of zero secondary cases (i.e., a "dead-end" transmission chain) [d:toy_check].

```python
# [d:toy_check]
import numpy as np
from math import lgamma, exp

# Parameters from the paper: R0 ≈ 2.2, k ≈ 0.54 [s:008]
R0 = 2.2
k = 0.54

# Negative binomial parameterisation: P(X=j) = Γ(j+k)/(Γ(k)·j!) · p^k · (1-p)^j
# where p = k/(k+R0)
p = k / (k + R0)

# Verify mean = k*(1-p)/p = R0
mean_check = k * (1 - p) / p
assert np.isclose(mean_check, R0), f"Mean {mean_check} != R0 {R0}"

# Verify variance = k*(1-p)/p^2 > mean (overdispersion)
var_check = k * (1 - p) / p**2
assert var_check > mean_check, "Negative binomial must be overdispersed"

# P(X=0) = p^k — compute via log for numerical stability
log_p_zero = k * np.log(p)
p_zero = exp(log_p_zero)
assert p_zero > 0.3, f"P(0 cases) = {p_zero:.3f}, expected > 0.3"

# Verify P(X=0) via lgamma identity: Γ(0+k)/(Γ(k)·0!) · p^k = p^k
# since Γ(k)/Γ(k) = 1 and 0! = 1
p_zero_lgamma = exp(lgamma(0 + k) - lgamma(k) - lgamma(1)) * exp(k * np.log(p))
assert np.isclose(p_zero, p_zero_lgamma), "lgamma identity check failed"

# Verify P(X=1) = k * p^k * (1-p) via direct formula
p_one = exp(lgamma(1 + k) - lgamma(k) - lgamma(2)) * exp(k * np.log(p) + 1 * np.log(1 - p))
assert np.isclose(p_one, k * p_zero * (1 - p)), "P(X=1) identity check failed"

print(f"Mean={mean_check:.2f}, Var={var_check:.2f}, P(0)={p_zero:.4f}, P(1)={p_one:.4f}")
```
[d:toy_check]

## 6. Verification & Where It Breaks
The estimates were validated by checking that 54.3% of simulations with R₀ = 1.8 and k = 1.13 led to cumulative incidence between 1,000 and 9,700 on 18 January 2020, demonstrating the method's ability to identify compatible parameter regions [s:010]. The approach's key strength is full propagation of uncertainties regarding epidemic size, initial zoonotic event scale, transmission dates, and generation time into final estimates [s:015]. However, the analysis breaks down under several conditions: the estimate of epidemic size relies on the assumption that all infected individuals who travelled from Wuhan were detected abroad, which may lead to underestimation of transmissibility especially given reports of asymptomatic cases [s:014]. The estimate of k remains imprecise, though very low values (k < 0.1) are less likely [s:015]. Finally, the scarcity of data does not yet allow for reliable forecasts of epidemic spread beyond the early phase [s:014].
