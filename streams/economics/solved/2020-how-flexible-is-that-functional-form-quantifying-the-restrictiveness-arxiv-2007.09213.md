---
schema_version: '2.1'
id: ARXIV-2007.09213
kind: solved_problem
title: How Flexible is that Functional Form? Quantifying the Restrictiveness of Theories
year: 2020
streams:
- economics
solved_by: Human
epistemic_status: theoretical
distillation_status: trusted
source_tier: A
license: arXiv-OA
source_sha256: 4a0884825ad08d28dacf8b25c6183e49083bb1fc69325aeb69d5ae8708e2b657
one_sentence_insight: A model's good fit to real data is weak evidence unless we also
  know how much synthetic data the model would have been able to fit.
the_trick: Measure restrictiveness by sampling eligible synthetic prediction rules
  uniformly, computing the model's average approximation error to those rules, and
  normalizing by a baseline model's average error. This yields a ratio in [0,1] that
  is invariant to affine rescalings of the discrepancy metric and completable with
  a real-data completeness score for Pareto comparison.
counterfactual: Without this comparison, a flexible model with few parameters can
  look informative even when it would fit many conceivable data sets well, making
  parameter count a misleading proxy for restrictiveness. Exact-fit membership tests
  also fail because they cannot distinguish substantively different models that explain
  the same fraction of eligible data.
enabling_conditions:
- A well-defined eligible set of prediction rules satisfying known background constraints
  (e.g., payoff-range bounds, first-order stochastic dominance)
- A discrepancy function that is zero only for identical prediction rules, uniformly
  bounded, and continuous almost everywhere
- A baseline prediction rule lying within the model so that restrictiveness is bounded
  in [0,1]
- Compact outcome space and covariate domain enabling uniform sampling of eligible
  rules
problem_structure:
  objects: Parametric economic models defined as sets of prediction rules mapping
    covariate vectors to outcomes in a compact outcome space; eligible sets of prediction
    rules satisfying background constraints; discrepancy functions measuring distance
    between prediction rules.
  unknown: A scalar restrictiveness measure quantifying how much of the eligible data
    space a model rules out, and a complementary completeness measure quantifying
    how much real-data loss the model closes relative to baseline and best possible
    prediction rules.
  constraints: Background constraints (e.g., payoff-range bounds, first-order stochastic
    dominance) define the eligible set; discrepancy must be zero only for identical
    rules, uniformly bounded, and continuous a.e.; baseline must lie in the model
    for [0,1] normalization; measure must be invariant to affine rescalings of discrepancy
    units.
  objective: Define a restrictiveness-completeness pair enabling Pareto comparison
    of models, preferring those undominated in both dimensions, without requiring
    closed-form representation theorems.
  regime: Finite-sample, non-asymptotic regime over a compact eligible set of prediction
    rules; no large-sample or parametric-rate assumptions invoked.
  invariants: Restrictiveness is invariant to affine rescalings of the discrepancy
    metric; comparative restrictiveness between two models is invariant to baseline
    choice on the same domain; the axioms pin down the uniform distribution (and broader
    weighted versions) as the justified sampling distribution.
failed_attempts:
- approach: Exact-fit restrictiveness counting the fraction of eligible data a model
    can fit exactly
  operator_class: prior_heuristic
  failure_class: expressiveness_bottleneck
  why_it_failed: Exact-fit methods hide important differences between models that
    fit the same fraction of eligible data; a model imposing a substantive ordering
    restriction and one fitting scattered grid points can both explain 50% of eligible
    data yet are not equally restrictive.
  span: s:017
- approach: Counting free parameters as a proxy for model restrictiveness
  operator_class: prior_heuristic
  failure_class: expressiveness_bottleneck
  why_it_failed: A three-parameter model such as CPT can still be very flexible on
    binary lotteries, so parameter count does not capture how much of the eligible
    data space a model actually rules out.
  span: s:013
- approach: Requiring analytical representation theorems to characterize what a model
    can fit
  operator_class: prior_heuristic
  failure_class: expressiveness_bottleneck
  why_it_failed: Exact-fit methods require analytical guidance about what a model
    can fit, which is unavailable for many applied functional forms that lack closed-form
    representation theorems.
  span: s:007
operator_interface:
  requires:
  - A compact outcome space and a well-defined eligible set of prediction rules satisfying
    background constraints
  - A discrepancy function that is zero iff two prediction rules are identical, uniformly
    bounded, and continuous a.e.
  - A baseline prediction rule whose average discrepancy to eligible rules is nonzero
  produces:
  - A scalar restrictiveness in [0,1] (when baseline is in model) measuring how much
    of the eligible space the model rules out
  - A scalar completeness measuring how much real-data loss the model closes relative
    to baseline and optimum
  - A Pareto-comparable (restrictiveness, completeness) pair for ranking models
  conflicts_with:
  - When no natural eligible set or background constraints can be specified, the restrictiveness
    measure is undefined
  - When the baseline lies outside the model, restrictiveness can exceed 1, breaking
    the [0,1] interpretation
  - When the discrepancy function is unbounded or discontinuous, the expected ratios
    may not converge
operator_card:
  operator_class: amortized_neural_inference
  proposed_operator_class: normalized_approximation_error_ratio
  abstract_form: 'Quantify how much of a feasible hypothesis space a given model rules
    out by computing the ratio of the model''s expected approximation error over uniformly
    sampled feasible targets to a baseline model''s expected approximation error,
    yielding a scale-invariant restrictiveness score.

    '
  before_state: 'A parametric model and a large feasible space of admissible input-output
    mappings, with no analytical characterization of which mappings the model can
    exactly represent.

    '
  obstacle: 'Exact-fit membership tests are either analytically intractable or insensitive
    to qualitative differences in how a model constrains the feasible space (two models
    can explain the same fraction of feasible targets yet impose radically different
    structural constraints).

    '
  transformation: 'Sample feasible targets uniformly from the eligible set, compute
    the model''s average discrepancy to those targets under a bounded metric, divide
    by the baseline''s average discrepancy to obtain a dimensionless restrictiveness
    ratio; complement with a completeness ratio computed on observed data.

    '
  invariant_exploited: 'Scale invariance of the ratio under affine rescaling of the
    discrepancy metric; boundedness of the discrepancy function ensures finite expectations;
    the ratio is invariant to the choice of baseline when comparing two models on
    the same domain.

    '
  cost_paid: 'Monte Carlo sampling over the eligible set (computational cost proportional
    to sample size and dimensionality of the outcome space); dependence on the choice
    of eligible set and discrepancy function; no closed-form guarantee—accuracy depends
    on sampling resolution.

    '
  preconditions:
  - The eligible set of prediction rules must be non-empty, well-defined, and samplable
    (or approximable by sampling)
  - The discrepancy function must be zero only for identical prediction rules, uniformly
    bounded, and continuous almost everywhere
  - A baseline prediction rule with nonzero average discrepancy to eligible rules
    must be specified
  failure_modes:
  - If the eligible set is misspecified (too broad or too narrow), restrictiveness
    scores are misleading
  - If the discrepancy function assigns near-zero values to structurally distinct
    prediction rules, the measure loses discriminating power
  - When the baseline is not in the model, restrictiveness can exceed 1, complicating
    interpretation
  - The measure is context-specific: changing covariates, outcome spaces, or eligible
      sets changes the score, preventing cross-context comparison
sources:
- id: ARXIV-2007.09213
  title: How Flexible is that Functional Form? Quantifying the Restrictiveness of
    Theories
  url: https://arxiv.org/abs/2007.09213
solves:
- P-how-flexible-is-that-functional-form-quantifying-the-res
uses:
- uniform-sampling-of-eligible-space
- normalized-expected-discrepancy-ratio
- pareto-dominance-comparison
breaks_obstacle:
- exact-fit-counting-blindness
- missing-analytical-representation-theorem
depends_on: []
combines_with: []
provenance:
  domain_engineer:
    role: eng-03
    exec_on: eng-11
    box: BoxC
    port: '19011'
    tok_s: 45.04
  clarity_editor:
    role: eng-08
    exec_on: eng-08
    box: BoxC
  operator_normalizer:
    role: eng-10
    exec_on: eng-16
    box: BoxE
  intake_triage:
    role: eng-11
    exec_on: eng-11
    box: BoxC
  faithfulness_auditor:
    role: eng-18
    exec_on: eng-13
    box: BoxD
    score: 5
  blind_critic:
    role: eng-16
    exec_on: eng-13
    box: BoxD
    score: 5
experimental_model: physical_or_computational_experiment
---

## 0. One-Sentence Insight & The Trick
- **One-Sentence Insight:** A model's good fit to real data is weak evidence unless we also know how much synthetic data the model would have been able to fit [s:003].
- **The Trick:** Measure restrictiveness by sampling eligible synthetic data, computing the model's average approximation error, and normalizing that error by a baseline model's average error [s:025].
- **Counterfactual:** Without this comparison, a flexible model with few parameters can look informative even when it would fit many conceivable data sets well [s:013].

## 1. What Was the Problem?
The problem was to tell whether a parametric economic model fits real data because it captures real structure or because it is flexible enough to fit almost any eligible data [s:003]. Counting parameters does not solve this, because a three-parameter model such as CPT can still be very flexible on binary lotteries [s:013]. The missing quantity was a practical measure of how much of the eligible data space a model rules out, not just how well it matches one observed data set [s:018]. The measure also had to work without closed-form representation theorems for most common functional forms [s:007].

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)
The main bottleneck was that exact-fit restrictiveness can hide important differences between models that fit the same fraction of eligible data [s:017]. A model that imposes a substantive ordering restriction and a model that fits scattered grid points can both exactly explain 50% of eligible data, yet they are not equally restrictive [s:017]. Exact-fit methods also require analytical guidance about what a model can fit, which is unavailable for many applied functional forms [s:007]. The paper therefore needed a measure based on approximate fit, background constraints, and a benchmark rather than exact membership alone [s:018].

## 3. What Solution Worked
The solution was to define restrictiveness relative to an eligible set of prediction rules that satisfy known background constraints [s:024]. The model's restrictiveness is the expected discrepancy from a uniformly sampled eligible prediction rule, divided by the expected discrepancy of a baseline prediction rule [s:025]. This makes the measure invariant to affine rescalings of discrepancy units, and when the baseline lies in the model, restrictiveness ranges from 0 to 1 [s:026]. The paper complements this with completeness, which measures how much real-data loss the model closes relative to the baseline and the best possible prediction rule [s:029].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)
1. Define covariates, outcomes, and prediction rules, where a prediction rule maps each covariate vector to an outcome in a compact outcome space [s:020].
2. Choose a discrepancy function that is zero only when two prediction rules are identical, uniformly bounded, and continuous almost everywhere in the relevant arguments [s:023].
3. Define the eligible set as all prediction rules satisfying user-specified background constraints, such as payoff-range bounds and first-order stochastic dominance in the certainty-equivalent application [s:004].
4. Sample eligible prediction rules uniformly, compute the model's average discrepancy to those rules, and divide by the baseline's average discrepancy to obtain restrictiveness [s:025].
5. Compute completeness from real data by comparing the model's best expected loss to the baseline loss and the best possible expected loss [s:029].
6. Use the restrictiveness-completeness pair as a Pareto comparison, preferring models that are undominated in both dimensions [s:032].

## 5. Concrete Walkthrough / Core Equation
Toy setup: let eligible data be all pairs in `[0,1]^2`, let Model B be all pairs with `y1 > y0`, and let the baseline be `(1/2,1/2)` [d:toy_check]. The core relation is `r = E[d(model,f)] / E[d(base,f)]`, so a smaller ratio means the model is closer to many eligible data sets and therefore less restrictive [s:025]. The paper's illustration reports Model B's restrictiveness as about `0.30` and Model C's as approximately `0.02`, even though both exactly explain 50% of the data under exact-fit counting [s:017]. The toy below verifies the same normalized-error logic with a deterministic grid and a strict-ordering model [d:toy_check].

```python
# [d:toy_check]
import numpy as np

# Eligible data: all pairs (y0, y1) in a 3x3 grid on [0,1]
grid = np.array([0.0, 0.5, 1.0])
pairs = [(y0, y1) for y0 in grid for y1 in grid]

# Model B: prediction rule set {(y0, y1) : y1 > y0}
# Squared-error approximation: 0 if y1 > y0, else (y1 - y0)^2
def model_b_error(y0, y1):
    return 0.0 if y1 > y0 else (y1 - y0) ** 2

# Baseline: constant prediction (0.5, 0.5)
# Squared-error discrepancy: (y0 - 0.5)^2 + (y1 - 0.5)^2
def baseline_error(y0, y1):
    return (y0 - 0.5) ** 2 + (y1 - 0.5) ** 2

model_err = np.mean([model_b_error(y0, y1) for y0, y1 in pairs])
base_err  = np.mean([baseline_error(y0, y1) for y0, y1 in pairs])

# Restrictiveness r = E[d(model, f)] / E[d(base, f)]
r = model_err / base_err

# Verify: r is in (0, 1) — Model B is partially restrictive
assert 0.0 < r < 1.0, f"r={r} should be in (0,1)"

# Verify: r equals exactly 1/2 for this grid
# model_err = mean of squared gaps for violating pairs = 0.25/9
# base_err  = mean of squared distances to (0.5,0.5) = 0.5/9
# r = 0.25/0.5 = 1/2
assert abs(r - 0.5) < 1e-12, f"r={r}, expected 1/2"
```

## 6. Verification & Where It Breaks
Verification has two sides: restrictiveness on synthetic eligible data and completeness on real data [s:031]. A model with high restrictiveness and high completeness is more persuasive than a model with high completeness alone, because its fit is not merely the result of broad flexibility [s:026]. The measure is context-specific, so restrictiveness can differ across feature sets, outcome spaces, and eligible sets [s:035]. It also depends on the chosen eligible set and baseline, although the baseline choice does not affect comparative restrictiveness between two models on the same domain [s:036]. The paper's axioms pin down the uniform distribution and broader weighted versions, so changing the sampling distribution changes the measure being justified [s:006].
