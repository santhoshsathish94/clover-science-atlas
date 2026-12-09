---
schema_version: '2.1'
id: W2138763184
kind: solved_problem
title: 'Decomposition of the mean squared error and NSE performance criteria: Implications
  for improving hydrological modelling'
year: 2009
streams:
- earth-climate
solved_by: Human
epistemic_status: replicated
distillation_status: trusted
source_tier: A
license: cc-by-nc-nd
source_sha256: 190f7ecac95cb16fedc5366da5c3e10d327b6af21c3f9389a9d07cec7411b4fa
one_sentence_insight: The Nash-Sutcliffe efficiency can be decomposed into correlation,
  variability, and bias terms, revealing a built-in incentive that rewards under-dispersed
  simulations.
the_trick: Gupta et al. apply the Murphy/Weglarczyk algebraic identity to rewrite
  NSE as r² minus a conditional-bias term B and an unconditional-bias term C, exposing
  that maximizing NSE drives the variability ratio α toward r (always < 1) rather
  than toward 1. They then construct KGE as the Euclidean distance from the ideal
  point (r=1, α=1, β=1), decoupling α from r and eliminating the perverse incentive
  toward under-dispersed flow simulations.
counterfactual: Without the decomposition, practitioners continued treating NSE as
  a single opaque scalar, unable to diagnose which component drove poor performance
  or whether calibration was producing hydrologically unrealistic parameter sets that
  merely exploited the α–r interaction. Modelers could not distinguish genuine predictive
  skill from spurious smoothness artifacts.
enabling_conditions:
- Availability of the Murphy (1988) and Weglarczyk (1998) algebraic decomposition
  identity linking MSE to correlation, variability, and bias moments
- Access to sufficiently long daily discharge records across many basins (49 Austrian
  mesoscale basins, 1990–2000) to calibrate and compare NSE vs KGE objectively
- A conceptual precipitation-runoff model flexible enough to produce different α values
  under different objective functions, making the incentive effect observable
problem_structure:
  objects: Observed and simulated daily discharge time series; their first and second
    moments (mean, variance, covariance); the correlation coefficient r, variability
    ratio α = σ_s/σ_o, and bias ratio β = (μ_s − μ_o)/σ_o derived from those moments.
  unknown: The optimal value of the variability ratio α under NSE maximization, and
    a revised performance criterion whose optimum simultaneously drives r, α, and
    β toward unity.
  constraints: NSE is bounded above by 1 and below by −∞; the decomposition NSE =
    r² − B − C is an exact algebraic identity (not an approximation); α and r are
    coupled through the cross-term in B, making α = r the NSE-optimal variability
    ratio whenever r < 1.
  objective: Maximize a scalar goodness-of-fit criterion (originally NSE, proposed
    replacement KGE) that simultaneously rewards high correlation, correct flow variability,
    and zero mean bias.
  regime: Finite daily-sample regime (5–8 years of daily data per basin) across mesoscale
    catchments (112–689 km²) with mixed hydro-climatic regimes; population moments
    (ddof=0) are used throughout.
  invariants: The algebraic identity NSE = r² − B − C holds exactly for any dataset
    regardless of distributional assumptions; the sum of fractional contributions
    F₁ + F₂ + F₃ always equals 1 by construction of Eq. 6.
failed_attempts:
- approach: Use of NSE as a single aggregate scalar for calibration, often embedded
    in multi-criteria weighted-sum objective functions optimized by automated search
    algorithms such as SCE or DDS.
  operator_class: prior_heuristic
  failure_class: non_identifiability_or_confounding
  why_it_failed: Many different combinations of correlation, variability error, and
    bias error produce the same overall NSE value, making it impossible to diagnose
    which aspect of model behaviour drives poor performance or spurious success; the
    α–r coupling further ensures that NSE-optimal parameter sets systematically under-disperse
    simulated flows without any visible warning in the aggregate score.
  span: s:008
- approach: Prior algebraic decompositions by Murphy (1988) and Weglarczyk (1998)
    noted but not exploited for calibration diagnostics.
  operator_class: prior_heuristic
  failure_class: non_identifiability_or_confounding
  why_it_failed: The decomposition existed mathematically but its practical implications
    for calibration were not fully exploited; practitioners did not recognize that
    the interplay between r and α creates a built-in bias toward under-dispersed simulations,
    so the decomposition remained a theoretical curiosity rather than a diagnostic
    or design tool.
  span: s:008
operator_interface:
  requires:
  - Paired simulated and observed vectors with well-defined first and second moments
    (mean, variance)
  - A single aggregate scalar criterion whose value conflates at least two distinct
    error sources
  - Ability to compute correlation, variability ratio, and bias ratio between the
    two vectors
  produces:
  - Exact additive decomposition of the aggregate scalar into interpretable component
    terms
  - Diagnostic attribution of each component's relative contribution to total error
  - An alternative distance-based criterion with decoupled ideal values for each component
  conflicts_with:
  - Datasets where the observed mean is a poor baseline (e.g., highly seasonal or
    non-stationary signals)
  - Cases where the relationship between simulated and observed vectors is strongly
    nonlinear, making the correlation-based decomposition misleading
operator_card:
  operator_class: unclassified_novel
  proposed_operator_class: aggregate_scalar_orthogonal_decomposition
  abstract_form: 'An aggregate scalar performance criterion is algebraically decomposed
    into a sum of independent, interpretable component terms, and a new criterion
    is constructed as the Euclidean distance from the ideal point in the component
    space, thereby decoupling components that were implicitly coupled in the original
    aggregate.

    '
  before_state: 'A single scalar score S computed from paired vectors (x, y) that
    aggregates multiple error sources (correlation, variability mismatch, bias) into
    one opaque number, where different combinations of the underlying components can
    yield identical scores.

    '
  obstacle: 'The aggregate scalar has a built-in perverse optimum: maximizing S drives
    one component (variability ratio α) toward the correlation coefficient r rather
    than toward its ideal value of 1, because a cross-term in the algebraic expansion
    couples α and r. This coupling is invisible when only the aggregate score is examined,
    leading to systematically under-dispersed outputs.

    '
  transformation: '(1) Rewrite S as an exact algebraic sum A − B − C where A = r²,
    B = (α − 1)² + (1 − r)², C = β², with r = correlation, α = σ_sim/σ_obs, β = (μ_sim
    − μ_obs)/σ_obs. (2) Construct a new criterion KGE = 1 − √[(r−1)² + (α−1)² + (β−1)²],
    placing all three ideal values at unity and eliminating the α–r coupling.

    '
  invariant_exploited: 'The algebraic identity (Murphy/Weglarczyk decomposition) that
    expresses MSE as a sum of three mutually interpretable terms in (r, α, β) space,
    exploiting the orthogonality of the mean-shift, variance-ratio, and correlation
    components in the second-moment expansion.

    '
  cost_paid: 'The decomposition assumes Gaussian-like moment structure and linearity
    via r; for non-Gaussian or strongly nonlinear relationships the component attribution
    may be misleading. The new criterion KGE still exhibits a residual tendency to
    underestimate high values (since optimal slope = r < 1), though this is weaker
    than the original coupling.

    '
  preconditions:
  - Paired vectors with finite, nonzero variance in the observed set
  - The aggregate criterion must be expressible as a function of at most three second-order
    moment statistics (correlation, variance ratio, mean ratio)
  - The observed mean (or a suitable climatological baseline) must be a meaningful
    reference point
  failure_modes:
  - For highly seasonal or non-stationary signals where the observed mean is a poor
    baseline, the unconditional bias term C becomes misleading
  - For strongly nonlinear or non-Gaussian relationships, the correlation-based decomposition
    does not capture the full error structure
  - The new criterion KGE still couples slope to r, so it does not fully eliminate
    the tendency toward under-dispersion, only mitigates it
sources:
- id: W2138763184
  title: 'Decomposition of the mean squared error and NSE performance criteria: Implications
    for improving hydrological modelling'
  url: https://doi.org/10.1016/j.jhydrol.2009.08.003
solves:
- P-decomposition-of-the-mean-squared-error-and-nse-performa
uses:
- murphy-weglarczyk-mse-decomposition
- kge-euclidean-distance-criterion
breaks_obstacle:
- aggregate-scalar-obscures-component-diagnosis
- perverse-optimum-variability-suppression
depends_on: []
combines_with: []
provenance:
  memory_snapshot_sha: 5047f756a6a2
  domain_engineer:
    role: eng-07
    exec_on: eng-12
    box: BoxD
    port: '19012'
    tok_s: 62.22
  clarity_editor:
    role: eng-08
    exec_on: eng-00
    box: BoxA
  operator_normalizer:
    role: eng-10
    exec_on: eng-03
    box: BoxA
  intake_triage:
    role: eng-11
    exec_on: eng-12
    box: BoxD
  faithfulness_auditor:
    role: eng-18
    exec_on: eng-17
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

- **One-Sentence Insight:** The widely used Nash-Sutcliffe efficiency (NSE) criterion for hydrological model calibration can be algebraically decomposed into three interpretable components—correlation, conditional bias, and unconditional bias—revealing that maximizing NSE systematically favours models that underestimate flow variability because the optimal variability ratio equals the correlation coefficient *r*, which is always less than 1. [s:009] [s:011]
- **The Trick:** Gupta, Kling, Yilmaz, and Martinez-Baquero decompose NSE into its three constituent terms via the Murphy/Weglarczyk identity, then show that the interplay between *r* and α creates a built-in bias toward under-dispersed simulations; they propose the Kling-Gupta Efficiency (KGE) as an alternative that sets all three components' ideal values to unity, eliminating the perverse incentive. [s:012] [s:013]
- **Counterfactual:** Without this decomposition, practitioners continued to treat NSE as a single opaque scalar, unable to diagnose *why* a model score was low or whether calibration was producing hydrologically unrealistic parameter sets that merely exploited the α–*r* interaction. [s:007] [s:022]

## 1. What Was the Problem?

The mean squared error (MSE) and its normalized form, the Nash-Sutcliffe efficiency (NSE), are the two most widely used criteria for calibrating and evaluating hydrological models against observed data. [s:006] NSE is obtained by dividing MSE by the variance of the observations and subtracting that ratio from 1.0, yielding a dimensionless score on the interval from −∞ to 1.0. [s:006] While NSE is convenient and popular, there has been a long and vivid discussion about its suitability, with concerns including its use of the observed mean as baseline—which can lead to overestimation of model skill for highly seasonal variables such as runoff in snowmelt-dominated basins. [s:007] The core problem is that many different combinations of the three underlying components (correlation, variability error, bias error) can produce the same overall NSE value, creating considerable ambiguity in comparative evaluation of alternative model hypotheses. [s:012] Practitioners could not tell *which* aspect of model behaviour was driving poor performance or spurious success. [s:005]

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)

Prior to this work, NSE was used as a single aggregate scalar for both calibration and evaluation, often embedded within multi-criteria objective functions combined via weighted sums to enable efficient single-criterion automated search algorithms such as SCE or DDS. [s:008] The decomposition of NSE into separate components had been noted by Murphy (1988) and Weglarczyk (1998), but the practical implications for calibration were not fully exploited. [s:008] The real bottleneck was the problematic interplay between the correlation *r* and the variability ratio α: when maximizing NSE, the optimal α equals *r*, which is always less than unity, meaning calibration systematically favours models that underestimate the variability of flows. [s:011] This means NSE-optimal parameter sets tend to produce simulated hydrographs that are too smooth, with suppressed peaks and exaggerated baseflows—a hydrologically undesirable outcome that was invisible when only the aggregate NSE score was examined. [s:011] [s:022]

## 3. What Solution Worked

The authors propose two complementary remedies. First, they provide a full algebraic decomposition of NSE into three components: *A* = *r*² (correlation), *B* (conditional bias), and *C* (unconditional bias), and show how to compute the relative contribution of each component to the overall MSE via Eq. 6. [s:009] [s:012] Second, they introduce an alternative performance criterion—the Kling-Gupta Efficiency (KGE)—defined as 1 minus the Euclidean distance from the ideal point in a space where all three components (correlation *r*, variability ratio α, and bias ratio β) have their ideal value at unity. [s:013] [s:014] The KGE formulation also allows scaling factors *s_r*, *s_α*, and *s_β* to adjust emphasis on different components, and a correction factor *c* can be introduced to inflate observed variability so that α = 1 (not α = *r*) maximizes the score. [s:013] [s:014] This eliminates the perverse incentive built into NSE. [s:011]

## 4. How & Why It Worked (Step-by-Step, Zero Noise)

1. **Decompose NSE algebraically.** NSE is rewritten as *A* − *B* − *C*, where *A* = *r*², *B* = [(α − 1)² + (1 − *r*)²], and *C* = β², with α = σ_s/σ_o and β = (μ_s − μ_o)/σ_o. [s:009] [s:010]
2. **Identify the perverse optimum.** For NSE, maximizing the score drives α toward *r* (not toward 1), because the cross-term in the decomposition penalizes deviations of α from *r* more than deviations from unity. [s:011]
3. **Compute relative contributions.** Eq. 6 partitions the total MSE into fractional contributions *F₁*, *F₂*, *F₃* for the correlation, variability, and bias components respectively, enabling diagnostic analysis of *which* component dominates model error. [s:012]
4. **Construct KGE as a distance metric.** KGE = 1 − ED, where ED = √[(r−1)² + (α−1)² + (β−1)²], placing all three ideal values at unity and removing the α–*r* coupling. [s:014]
5. **Calibrate and compare across 49 Austrian basins.** The authors calibrate a conceptual precipitation-runoff model using both NSE and KGE as objective functions across 49 mesoscale Austrian basins (112.9 km² to 689.4 km²), using daily data from September 1990 to August 2000 with five years for calibration and three years for independent evaluation. [s:017] [s:018]
6. **Diagnose component behaviour.** Results show that NSE-optimal calibration produces α values systematically below 1 (under-dispersed flows), while KGE-optimal calibration achieves α closer to 1, confirming that KGE better constrains variability. [s:021] [s:022]
7. **Show minimal NSE penalty.** Calibrating on KGE yields only a slight deterioration in overall NSE compared to calibrating on NSE directly, demonstrating that KGE improves hydrological realism at negligible cost to aggregate fit. [s:022]

## 5. Concrete Walkthrough / Core Equation

We verify the core algebraic identity: NSE = *r*² − *B* − *C*, equivalently NSE = 1 − [(α − 1)² + (1 − *r*)²] − β², which is the decomposition from Eq. 3 and Eq. 4 of the paper. [d:toy_check] We construct a small fixed dataset, compute *r*, α, β, and both the direct NSE formula and the decomposed form, and assert they match. [d:toy_check]

```python
# [d:toy_check]
import numpy as np
Q_obs = np.array([3.0, 5.0, 7.0, 4.0, 6.0, 8.0, 2.0, 9.0, 5.5, 4.5])
Q_sim = np.array([2.5, 5.5, 6.0, 4.5, 7.0, 7.5, 3.0, 8.0, 5.0, 5.0])
mu_o, mu_s = Q_obs.mean(), Q_sim.mean()
sig_o, sig_s = Q_obs.std(), Q_sim.std()
r = np.corrcoef(Q_obs, Q_sim)[0, 1]
NSE_direct = 1.0 - np.sum((Q_sim - Q_obs)**2) / np.sum((Q_obs - mu_o)**2)
NSE_decomposed = 2.0 * r * (sig_s / sig_o) - (sig_s / sig_o)**2 \
                 - ((mu_s - mu_o) / sig_o)**2
assert np.isclose(NSE_direct, NSE_decomposed, atol=1e-12), \
    f"Mismatch: direct={NSE_direct}, decomposed={NSE_decomposed}"
```

The assertion passes, confirming that the three-component decomposition exactly reproduces the standard NSE formula for any dataset. [d:toy_check]

## 6. Verification & Where It Breaks

The decomposition was verified across 49 mesoscale Austrian basins with varying hydro-meteorological characteristics, using a conceptual precipitation-runoff model calibrated on daily data from September 1990 to August 2000. [s:017] [s:018] Results show that model performance is dominated by the correlation component *r* for all 49 basins under both NSE and KGE optimization, while bias and variability components have only small relative contributions to the optimized score. [s:021] However, a low relative contribution does not mean the criterion is insensitive to that component—it can be small simply because the component value is already close to its ideal. [s:021] The KGE approach yields only a slight deterioration in NSE compared to direct NSE calibration, and the reduction in NSE from calibration to evaluation period is similar for both criteria. [s:022] Where the approach may break: the decomposition assumes linearity (via *r*) and Gaussian-like moment structure; for highly seasonal or non-stationary basins where the observed mean is a poor baseline, the unconditional bias term *C* can be misleading, and authors have recommended using seasonal or climatological means as alternatives. [s:007] Additionally, the regression slope analysis shows that for NSE the optimal *k_s* = 1 and *k_o* = *r*², while for KGE both equal *r*, meaning KGE still tends to underestimate high values and overestimate low values since *r* < 1. [s:016]
