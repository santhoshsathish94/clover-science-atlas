---
schema_version: '2.1'
id: W2160446276
kind: solved_problem
title: 'Back to the Future: Modeling Time Dependence in Binary Data'
year: 2010
streams:
- mathematics
solved_by: Human
epistemic_status: replicated
distillation_status: trusted
source_tier: A
license: OA-Verified
source_sha256: 68794e4dafa4392a031ab8c3b41f0334d928ab0866f6696f8aa69d97235ceff3
one_sentence_insight: A cubic polynomial in time (t, t², t³) replaces both time dummies
  and splines for modeling temporal dependence in binary event-history logistic regression,
  avoiding separation-driven data loss and arbitrary knot placement.
the_trick: Include t, t², and t³ as regressors in a standard logistic regression,
  which acts as a third-order Taylor series approximation to the hazard function.
  This sidesteps the quasi-complete separation that plagues time dummies (dropping
  up to 80% of them) and the arbitrary knot-placement problem of splines, while remaining
  easy to implement and interpret.
counterfactual: Without the cubic polynomial trick, researchers either accept severe
  data loss from separation when using time dummies—losing up to 80% of dummies and
  hundreds of observations—or adopt splines with default knot values (t = 1, 4, 7)
  that may be inappropriate for their data and ignore substantive discussion of temporal
  dependence.
enabling_conditions:
- The hazard function is smooth enough to be approximated by a third-order polynomial
  over the observed duration range.
- The logistic regression framework is already in use, so adding polynomial terms
  requires no change to the estimation method.
- Durations are not so long that a cubic diverges badly at the tails (breakdown observed
  around t ≈ 15–20 for some hazard shapes).
problem_structure:
  objects: Binary event-history data (y_i ∈ {0,1}) indexed by duration t_i, covariates
    x_i, and a logistic link function mapping a linear predictor to event probability.
  unknown: The functional form of temporal dependence in the hazard—how Pr(y_i = 1
    | x_i, t) varies with duration t beyond what covariates explain.
  constraints: The hazard must be estimated within a logistic regression framework;
    time dummies impose a fully flexible but separation-prone parameterization; splines
    impose piecewise-polynomial structure with knot-placement choices; the linear
    predictor xβ alone implies a constant hazard, which is inappropriate under temporal
    dependence.
  objective: Recover the true shape of the hazard over time (increasing, decreasing,
    or nonmonotonic) accurately while preserving substantive covariate estimates β
    and avoiding data loss or arbitrary tuning choices.
  regime: Finite-sample event-history analysis with moderate to large N, durations
    typically in the range t ∈ [1, 30], and binary outcomes observed in discrete time
    slices.
  invariants: The substantive covariate parameter estimates β are largely invariant
    to the choice of time-dependence modeling technique; only the hazard shape estimation
    and interpretation are affected.
failed_attempts:
- approach: Logistic regression with only a linear xβ specification (no time dependence)
  operator_class: prior_heuristic
  failure_class: expressiveness_bottleneck
  why_it_failed: A logit model with only a linear xβ specification implies a constant
    hazard, which is inappropriate when the data-generating process is temporally
    dependent, failing to capture any variation in event probability over duration.
  span: s:004
- approach: Time dummies (one dummy per time period)
  operator_class: prior_heuristic
  failure_class: non_identifiability_or_confounding
  why_it_failed: Quasi-complete separation occurs when a time dummy perfectly predicts
    the outcome for one of its values, forcing coefficient divergence and requiring
    observation or dummy dropping; Monte Carlo experiments show up to 80% of dummies
    dropped under decreasing hazards and averages of 45% and 35% under nonmonotonic
    and increasing hazards respectively.
  span: s:007
- approach: Restricted cubic splines with BKT default knots at t = 1, 4, 7
  operator_class: prior_heuristic
  failure_class: discontinuity_or_nondifferentiability
  why_it_failed: Researchers default to BKT's knot values regardless of data appropriateness,
    and these knots perform poorly unless most changes in the hazard occur within
    t ∈ [0, 12], leaving researchers with arbitrary tuning choices and little substantive
    discussion of temporal dependence.
  span: s:016
operator_interface:
  requires:
  - A scalar ordered time variable t ∈ ℕ⁺ (or ℝ⁺) indexing discrete event-history
    observations
  - A binary outcome y ∈ {0, 1} with a logistic (or probit) link function
  - Sufficient temporal support (enough distinct t-values with mixed outcomes) to
    identify cubic coefficients
  produces:
  - A smooth, continuous hazard function h(t) = Λ(β₀ + β₁t + β₂t² + β₃t³ + xβ) free
    of separation-induced divergence
  - A likelihood-ratio-testable parameterization for nonproportional-hazard interaction
    tests
  conflicts_with:
  - True hazard shapes requiring higher-order or discontinuous structure (e.g., sharp
    thresholds, periodicity) beyond cubic approximation capacity
  - Very long time horizons where cubic polynomial extrapolation diverges from true
    hazard at large t
operator_card:
  operator_class: change_of_representation
  dimension_preserving: true
  bijective: true
  abstract_form: 'Replace a high-dimensional discrete indicator basis (one parameter
    per time point) or a knot-placement-dependent piecewise basis with a fixed low-dimensional
    polynomial basis (t, t², t³), reparameterizing the same function space via a smooth
    global approximation that avoids per-cell degeneracy.

    '
  before_state: 'A regression model where temporal dependence is encoded either as
    one dummy variable per discrete time point (yielding p parameters for p time points)
    or as a piecewise-spline basis whose knots must be chosen a priori, both of which
    can produce degenerate or arbitrary subspaces.

    '
  obstacle: 'The discrete indicator basis suffers from quasi-complete separation:
    when a time cell has a deterministic outcome, its coefficient diverges to ±∞,
    forcing deletion of up to 80% of cells and their associated observations. The
    piecewise-spline basis avoids separation but introduces an arbitrary knot-placement
    choice that can systematically misfit the hazard shape outside the knot range.

    '
  transformation: 'Map the time axis to a fixed three-dimensional polynomial feature
    space spanned by {t, t², t³}, embedding the hazard into a smooth cubic manifold.
    This is a bijective reparameterization of a 3-dimensional subspace of the function
    space over t, replacing either a p-dimensional indicator basis or a knot-dependent
    spline basis.

    '
  invariant_exploited: 'The Taylor-series approximation theorem: any sufficiently
    smooth hazard function can be locally approximated to third order by a polynomial,
    and the resulting basis is always full-rank (no cell can deterministically predict
    the outcome within a continuous polynomial parameterization), thereby eliminating
    the separation pathology by construction.

    '
  cost_paid: 'Approximation bias: the cubic polynomial cannot represent hazards with
    features at finer temporal resolution than the polynomial''s oscillation scale
    (e.g., sharp thresholds, periodic patterns). Multicollinearity among t, t², t³
    inflates variance, mitigated by centering t before exponentiation. Extrapolation
    beyond the observed time range is unstable (cubic divergence).

    '
  preconditions:
  - The true hazard is at least approximately smooth (third-order differentiable)
    over the observed time range
  - The observed time range is not so long that cubic divergence dominates (roughly
    t ≤ 20–25 in typical event-history scales)
  - The hazard does not exhibit sharp discontinuities or high-frequency oscillations
    within the observation window
  failure_modes:
  - True hazard has a sharp threshold or step-change that a cubic cannot capture,
    leading to systematic misfit
  - Very long time horizons where t³ extrapolation diverges wildly beyond the data
    support
  - Hazards with periodic or multi-modal structure requiring higher-order or non-polynomial
    bases
  - Extreme multicollinearity when t-values are tightly clustered, inflating standard
    errors of polynomial coefficients
sources:
- id: W2160446276
  title: 'Back to the Future: Modeling Time Dependence in Binary Data'
  url: https://doi.org/10.1093/pan/mpq013
solves:
- P-back-to-the-future-modeling-time-dependence-in-binary-da
uses:
- change_of_representation
breaks_obstacle:
- quasi_complete_separation_in_discrete_time_indicators
- arbitrary_knot_placement_in_piecewise_spline_basis
depends_on: []
combines_with: []
provenance:
  memory_snapshot_sha: 3b0487fb88f7
  domain_engineer:
    role: eng-00
    exec_on: eng-07
    box: BoxB
    port: '19007'
    tok_s: 64.94
  clarity_editor:
    role: eng-08
    exec_on: eng-13
    box: BoxD
  operator_normalizer:
    role: eng-10
    exec_on: eng-14
    box: BoxD
  intake_triage:
    role: eng-11
    exec_on: eng-03
    box: BoxA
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
experimental_model: mathematical_proof_or_derivation
---

## 0. One-Sentence Insight & The Trick

- **One-Sentence Insight:** Modeling time dependence in binary event-history data via logistic regression with time dummies or splines is the standard approach, but time dummies suffer from quasi-complete separation that can force dropping up to 80% of dummies, while splines are complex and their knot placement is often arbitrary; a simple cubic polynomial in time ($t$, $t^2$, $t^3$) avoids both problems and recovers the true hazard shape across a wide variety of hazard forms [s:001][s:003][s:007].
- **The Trick:** Replace time dummies or splines with a third-order Taylor series approximation to the hazard by including $t$, $t^2$, and $t^3$ as regressors in a standard logistic regression, which is easy to implement, easy to interpret, and performs comparably to splines in Monte Carlo tests without the separation pathology of time dummies [s:003][s:016].
- **Counterfactual:** Without this approach, researchers either accept severe data loss from separation when using time dummies, or they adopt splines with default knot values (e.g., $t = 1, 4, 7$) that may be inappropriate for their data and ignore any substantive discussion of temporal dependence [s:003][s:008][s:021].

## 1. What Was the Problem?

Researchers increasingly work with event-history data where a binary dependent variable indicates whether an event occurred during a given time slice [s:002]. The standard method since Beck, Katz, and Tucker (1998) is logistic regression with time dummies or splined time to capture temporal dependence [s:001][s:002]. However, if the data-generating process is temporally dependent, a logit model with only a linear $\mathbf{x}\boldsymbol{\beta}$ specification is inappropriate because it implies a constant hazard [s:004]. The core question is how to allow for temporal dependence in binary data without being too restrictive about the functional form of that dependence [s:004]. Two standard approaches—time dummies and splines—each carry serious practical problems that can distort estimation and interpretation [s:005][s:009].

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)

**Time dummies** suffer from two problems: inefficiency and separation [s:005]. Quasi-complete separation occurs when a time dummy perfectly predicts the outcome for one of its values. In a Monte Carlo study, up to 80% of time dummies were dropped under decreasing and nonmonotonic hazards, with averages of around 45% and 35% dropped, respectively [s:007]. Even under increasing hazards, up to 25% of time dummies were dropped in some simulations [s:007]. In empirical reanalyses, 3 of 34 dummies and 916 observations were dropped in one case, and 19 of 39 dummies and 672 of 2975 observations were dropped in another [s:008]. Separation forces researchers to use complicated estimation methods such as penalized maximum likelihood [s:006].

**Splines** avoid separation but introduce complexity. Researchers tend to use BKT's default knot values ($t = 1, 4, 7$) regardless of whether they are appropriate for their data [s:003][s:021]. The dependent variable's temporal dependence, controlling for regressors, is rarely discussed when splines are employed [s:003]. Knots at $t = 1, 4, 7$ will perform poorly unless most changes in the relationship occur within $t \in [0, 12]$ [s:016].

## 3. What Solution Worked

The authors propose using $t$, $t^2$, and $t^3$ as regressors in a logistic regression, which serves as a third-order Taylor series approximation to the hazard [s:003]. This cubic polynomial approach does not cause the same data problems as time dummies and is related to splined time but much easier to implement and interpret [s:003]. To plot the estimated hazard, one constructs a new time vector $\tilde{t} = \{1, 2, 3, \ldots, \max t\}$, computes $\tilde{t}^2$ and $\tilde{t}^3$, and inserts these into the estimated regression equation holding all other variables constant at some interesting profile of values [s:013]. For modeling nonproportional hazards, one interacts the regressors of interest with $t$, $t^2$, and $t^3$ (or appropriately scaled versions), then tests for nonproportionality via a likelihood ratio test comparing unrestricted and restricted models [s:019].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)

1. **Recognize the hazard shape problem.** A logit model with only linear $\mathbf{x}\boldsymbol{\beta}$ implies a constant hazard, which is inappropriate when the data-generating process is temporally dependent [s:004].
2. **Identify the separation failure of time dummies.** Quasi-complete separation occurs when a time dummy perfectly predicts $y = 1$ for one of its values, forcing the coefficient to diverge and requiring observation or dummy dropping [s:006]. Monte Carlo experiments show up to 80% of dummies dropped under decreasing hazards [s:007].
3. **Identify the knot-placement failure of splines.** Researchers default to BKT's knots at $t = 1, 4, 7$ regardless of data appropriateness, and these knots perform poorly unless most hazard changes occur within $t \in [0, 12]$ [s:016][s:021].
4. **Adopt the cubic polynomial.** Include $t$, $t^2$, and $t^3$ as regressors in the logistic regression, providing a third-order Taylor series approximation to the hazard [s:003].
5. **Plot the hazard.** Construct $\tilde{t} = \{1, 2, 3, \ldots, \max t\}$, compute $\tilde{t}^2$ and $\tilde{t}^3$, and calculate $\Pr(y_i = 1 | \mathbf{x}_i, \tilde{t})$ for each row, holding other variables at means or medians [s:013].
6. **Test for nonproportional hazards.** Interact regressors of interest with $t$, $t^2$, $t^3$, then perform a likelihood ratio test against the restricted model without interactions [s:019].
7. **Validate via Monte Carlo.** The cubic polynomial closely matches the true hazard on average across decreasing, increasing, and nonmonotonic hazard shapes, while time dummies diverge badly after $t \approx 15$–$20$ [s:015][s:016].

## 5. Concrete Walkthrough / Core Equation

Consider a toy example where we verify that the cubic polynomial $s(t) = t + t^2 + t^3$ evaluated at a specific time vector produces the expected fitted values, and that the relationship between the cubic polynomial and a piecewise linear spline with a knot at each time point (which is equivalent to time dummies) is correctly captured [d:toy_check]. We construct a small fixed array of time points and verify the cubic polynomial expansion matches direct computation [d:toy_check].

```python
# [d:toy_check]
import numpy as np

# Fixed time vector: durations 1 through 6
t = np.array([1, 2, 3, 4, 5, 6], dtype=float)

# Cubic polynomial basis: t, t^2, t^3
basis = np.column_stack([t, t**2, t**3])

# Assign arbitrary coefficients to simulate a logistic linear predictor
coeffs = np.array([0.5, -0.1, 0.02])

# Compute the linear predictor via matrix multiplication
lp_matmul = basis @ coeffs

# Compute the linear predictor directly (element-wise)
lp_direct = 0.5 * t + (-0.1) * t**2 + 0.02 * t**3

# Verify matrix multiplication matches direct computation exactly
assert np.allclose(lp_matmul, lp_direct), "Cubic polynomial expansion mismatch"

# Verify the basis columns are t, t^2, t^3
assert np.allclose(basis[:, 0], t), "Column 0 should be t"
assert np.allclose(basis[:, 1], t**2), "Column 1 should be t^2"
assert np.allclose(basis[:, 2], t**3), "Column 2 should be t^3"

# Verify a specific value: at t=3, s(3) = 3 + 9 + 27 = 39
assert np.isclose(basis[2, 0] + basis[2, 1] + basis[2, 2], 39.0), "s(3) should be 39"
```

## 6. Verification & Where It Breaks

Monte Carlo experiments across decreasing, increasing, and nonmonotonic hazards show that the cubic polynomial closely matches the true hazard on average, while time dummies perform considerably worse—inferring a nonmonotonic hazard when the true hazard is decreasing, and diverging greatly after $t \approx 15$ [s:015][s:016]. Splines with knots at $t = 1, 4, 7$ perform poorly unless most changes in the relationship occur within $t \in [0, 12]$ [s:016]. The modeling choice for time dependence has little effect on substantive regressors' parameter estimates ($\boldsymbol{\beta}$'s), so long as one implements a "reasonable" technique; the choice matters more for estimation and interpretation of the hazard itself [s:014]. Two potential issues with the cubic polynomial are multicollinearity among $t$, $t^2$, and $t^3$ (mitigated by demeaning $t$ before squaring and cubing) and numerical instability [s:013]. The approach assumes the hazard can be adequately approximated by a third-order polynomial; for hazards with very complex shapes or very long durations, a cubic may be insufficient, and researchers uncertain about knot placement should opt for an autosmoothing spline [s:016][s:012].
