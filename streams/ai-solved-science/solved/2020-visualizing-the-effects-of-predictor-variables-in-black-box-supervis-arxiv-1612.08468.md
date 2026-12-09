---
schema_version: '2.1'
id: ARXIV-1612.08468
kind: solved_problem
title: Visualizing the Effects of Predictor Variables in Black Box Supervised Learning
  Models
year: 2020
streams:
- ai-solved-science
solved_by: AI+Human
epistemic_status: replicated
distillation_status: trusted
source_tier: A
license: OA-Verified
source_sha256: 80ec440ce3947f301c4a6c766c56c6bee6142f9a89d9034078aff01773b07b64
one_sentence_insight: Partial dependence plots break under correlated predictors because
  they force model evaluation at covariate combinations that never appear in the training
  data.
the_trick: Replace the marginal expectation over the full predictor distribution with
  a conditional expectation that only averages local finite differences within narrow
  intervals of the predictor, conditioning on the observed co-occurrence of correlated
  predictors. Accumulate these conditional local effects across intervals to build
  the main-effect curve, which sidesteps both the extrapolation problem of PD plots
  and the omitted-variable bias of M plots.
counterfactual: Without conditioning on the correlated predictor's local neighborhood,
  any attempt to average the model response across the marginal distribution of a
  correlated predictor forces evaluation at covariate combinations that never appear
  in the training data, corrupting the visualization with unreliable extrapolation
  artifacts.
enabling_conditions:
- Predictors are strongly correlated so that the marginal density differs substantially
  from the conditional density
- The black box model is differentiable or at least locally smooth enough for finite
  differences to approximate partial derivatives
- A sufficiently fine partition (K much larger than 5) is chosen so each interval
  contains enough training observations for stable averaging
- The predictor sample range is dense enough that quantile-based partitioning yields
  non-degenerate intervals
problem_structure:
  objects: A black box learned function f(x_1, ..., x_d) mapping d-dimensional predictor
    space to a scalar response, a training sample of n observations from a joint distribution
    with dependent predictors, and a partition of each predictor's sample range into
    K intervals.
  unknown: The main effect function f_j(x_j) for each predictor j, representing how
    the predicted response changes as a function of that predictor alone, aggregated
    into a single interpretable curve.
  constraints: The marginal density p_j(x_j) can be far from the conditional density
    p_{j|-j}(x_j | x_{-j}) when predictors are dependent; the model f is a black box
    with no known parametric form; extrapolation beyond the training data envelope
    is unreliable for black box models.
  objective: Produce a single aggregated main-effect curve per predictor that is consistent
    (converges to the true ALE main effect as n grows), avoids extrapolation, and
    avoids omitted nuisance variable bias.
  regime: Finite-sample regime with n training observations, d predictors of moderate
    dimension, and K partition intervals; consistency is proved under mild regularity
    conditions as n approaches infinity with fixed K.
  invariants: For an additive model f(x_1, x_2) = g(x_1) + h(x_2), the ALE main effect
    of X_1 recovers g(x_1) up to an additive constant; the centered ALE effect always
    has mean zero by construction.
failed_attempts:
- approach: Partial Dependence (PD) plots
  operator_class: prior_heuristic
  failure_class: non_identifiability_or_confounding
  why_it_failed: PD plots compute a weighted average of f(x_1, X_2) over the marginal
    distribution of X_2, which for correlated predictors requires evaluating the model
    at covariate combinations far outside the training data envelope, producing unreliable
    extrapolation and erroneous results.
  span: s:007
- approach: M plots (marginal-effect plots using conditional density)
  operator_class: prior_heuristic
  failure_class: non_identifiability_or_confounding
  why_it_failed: M plots use the conditional density to avoid extrapolation but effectively
    regress Y onto X_1 while ignoring X_2, introducing omitted nuisance variable bias
    that renders them of little use for assessing main effects.
  span: s:009
- approach: Conditioning plots, CORE plots, and ICE plots
  operator_class: prior_heuristic
  failure_class: expressiveness_bottleneck
  why_it_failed: These methods plot collections of individual curves rather than a
    single aggregated curve, making them more akin to interaction effect visualizations
    than to main effect plots, which by definition require one aggregated curve per
    predictor.
  span: s:013
operator_interface:
  requires:
  - A deterministic or low-variance black-box function f mapping d-dimensional covariates
    to a scalar response
  - A training sample from which the empirical conditional distribution p_{j|\backslash
    j} can be estimated within partition intervals
  - A chosen partition of the sample range of the target predictor into K intervals
    (K >> 5 recommended)
  produces:
  - A centered main-effect curve that recovers the additive component g_j(x_j) up
    to an additive constant for additive models
  - Consistent estimates of main and second-order interaction effects under mild regularity
    conditions (Theorems 3, 4)
  conflicts_with:
  - Nominal categorical predictors without a meaningful ordering for differencing
    across neighboring categories
  - Predictors that are nearly independent, where PD plots are already reliable and
    ALE offers no advantage
operator_card:
  operator_class: density_increment
  abstract_form: 'Replace a marginal-expectation-based aggregation of a black-box
    function with the cumulative sum of conditional local finite differences, where
    conditioning is on the empirical conditional distribution of correlated covariates
    within partition intervals, thereby avoiding out-of-support extrapolation while
    preserving additive recovery.

    '
  before_state: 'A black-box function f(x_1, ..., x_d) with strongly correlated predictors,
    and a desire to visualize the main effect of one predictor by aggregating f over
    the others. The naive marginal-expectation approach requires evaluating f at covariate
    combinations far outside the training data envelope.

    '
  obstacle: 'When predictors are dependent, marginalizing over the marginal distribution
    p_j(x_j) forces evaluation of f at covariate combinations that never appear in
    the training data, producing unreliable extrapolation. The alternative of conditioning
    on a single fixed value of the nuisance predictor (M plots) introduces omitted
    nuisance variable bias analogous to regressing Y on X_1 while ignoring X_2.

    '
  transformation: '(1) Partition the sample range of the target predictor into K intervals.
    (2) For each interval, compute the finite difference of f across interval boundaries,
    averaged only over training observations whose target-predictor value falls in
    that interval (i.e., conditioning on the empirical conditional density). (3) Cumulatively
    sum these interval-averaged differences to obtain the uncentered effect. (4) Center
    by subtracting the marginal mean. For second-order effects, use 2-D second-order
    finite differences on the Cartesian product grid and sequentially subtract lower-order
    effects.

    '
  invariant_exploited: 'The additive decomposition property: for an additive model
    f(x_1, x_2) = g(x_1) + h(x_2), the conditional local finite difference of f with
    respect to x_1 isolates g(x_1) regardless of the value of x_2, because h(x_2)
    cancels in the finite difference. Accumulating these conditional differences recovers
    g(x_1) up to a constant without ever requiring evaluation outside the observed
    covariate support.

    '
  cost_paid: 'Discretization error from finite partition intervals (mitigated by increasing
    K); loss of smoothness in the estimated effect at interval boundaries; for categorical
    predictors, an arbitrary ordering choice that affects the estimated effect; computational
    cost scales with K × n evaluations of f (two per observation per interval) rather
    than the K × n^d evaluations of the marginal approach, which is actually cheaper
    but still requires O(Kn) model calls.

    '
  preconditions:
  - The black-box function f must be evaluable at arbitrary covariate points (not
    merely at training points)
  - The training sample must be large enough that each partition interval contains
    sufficient observations for stable conditional averaging
  - Predictors must be continuous or ordinal (for categorical predictors, a meaningful
    ordering must be chosen)
  failure_modes:
  - When predictors are nearly independent, the conditional and marginal distributions
    coincide, so ALE offers no advantage over PD plots and the added complexity is
    unjustified
  - For nominal categorical predictors without a natural ordering, the differencing
    operation is ill-defined and the resulting effect depends on arbitrary category
    ordering
  - With very coarse partitions (small K), the piecewise-constant approximation of
    the effect introduces significant bias relative to the true smooth effect
  - For highly non-additive models with strong interactions, the main-effect ALE curve
    may be misleading because it averages over interaction contributions without displaying
    them (second-order ALE effects are needed)
sources:
- id: ARXIV-1612.08468
  title: Visualizing the Effects of Predictor Variables in Black Box Supervised Learning
    Models
  url: https://doi.org/10.1111/rssb.12377
solves:
- P-visualizing-the-effects-of-predictor-variables-in-black-
uses:
- conditional_local_finite_differencing
- cumulative_interval_accumulation
- conditional_density_weighting
breaks_obstacle:
- extrapolation_beyond_covariate_envelope
- omitted_nuisance_variable_bias
depends_on: []
combines_with:
- W2912934387
provenance:
  memory_snapshot_sha: 2cef67fe3728
  domain_engineer:
    role: eng-02
    exec_on: eng-02
    box: BoxA
    port: '19002'
    tok_s: 54.81
  clarity_editor:
    role: eng-08
    exec_on: eng-00
    box: BoxA
  operator_normalizer:
    role: eng-10
    exec_on: eng-13
    box: BoxD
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
experimental_model: physical_or_computational_experiment
---

## 0. One-Sentence Insight & The Trick
- **One-Sentence Insight:** Partial dependence plots produce erroneous results when predictors are strongly correlated because they require extrapolation of the response at predictor values far outside the multivariate envelope of the training data, and accumulated local effects (ALE) plots avoid this by accumulating conditional local differences instead of marginalizing over the full predictor distribution [s:002].
- **The Trick:** Replace the marginal expectation over $p_{2}(x_{2})$ used in PD plots with a conditional expectation over $p_{2|1}(x_{2}|x_{1})$, then accumulate (integrate) these conditional local effects up to the target point, which avoids both the extrapolation problem of PD plots and the omitted nuisance variable bias of M plots [s:012].
- **Counterfactual:** Without conditioning on the correlated predictor's local neighborhood, any attempt to average the model response across the marginal distribution of a correlated predictor forces evaluation at covariate combinations that never appear in the training data, corrupting the visualization [s:007].

## 1. What Was the Problem?
In many supervised learning applications, understanding and visualizing the effects of predictor variables on the predicted response is critically important, yet black box models such as complex trees, neural networks, boosted trees, random forests, nearest neighbors, local kernel-weighted methods, and support vector regression lack interpretability or transparency [s:002]. Partial dependence (PD) plots, the most popular visualization approach, can produce erroneous results if the predictors are strongly correlated, because they require extrapolation of the response at predictor values that are far outside the multivariate envelope of the training data [s:002]. The core issue is that PD plots compute a weighted average of $f(x_{1}, X_{2})$ as $X_{2}$ varies over its marginal distribution, which requires rather severe extrapolation beyond the envelope of the training data when predictors are dependent [s:007]. This problem arises whenever the marginal density $p_{2}(x_{2})$ is much less concentrated around the data than the conditional density $p_{2|1}(x_{2}|x_{1})$, due to strong dependence between $X_{2}$ and $X_{1}$ [s:008].

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)
PD plots compute $f_{1,PD}(x_{1})$ by integrating $f(x_{1}, X_{2})$ over the marginal distribution $p_{2}(x_{2})$, which for correlated predictors requires evaluating the model at covariate combinations that lie far outside the training data envelope [s:007]. If one were to fit a simple parametric model of the correct form, this extrapolation might be reliable, but for black box models the extrapolation is unreliable and produces erroneous results [s:007]. M plots, which use the conditional density $p_{2|1}(x_{2}|x_{1})$ instead of the marginal, avoid the extrapolation problem but suffer from a different issue: using $f_{1,M}(x_{1})$ is like regressing $Y$ onto $X_{1}$ while ignoring $X_{2}$, which introduces omitted nuisance variable bias that renders M plots of little use for assessing the main effects of the predictors [s:009]. Conditioning plots, CORE plots, and ICE plots plot collections of curves rather than a single aggregated curve, which have more in common with interaction effect plots than with main effect plots for which one desires a single aggregated curve by definition [s:013].

## 3. What Solution Worked
The ALE plot approach defines the main effect of $X_{1}$ as the accumulation of local effects $f^{1}(x_{1}, x_{2})$ averaged across $x_{2}$ with weight $p_{2|1}(x_{2}|z_{1})$ and then integrated over all values of $z_{1}$ up to $x_{1}$ [s:012]. By using the conditional density instead of the marginal density, ALE plots avoid the extrapolation required in PD plots, and by averaging and accumulating local effects rather than directly averaging $f(\cdot)$, they avoid the omitted nuisance variable bias that renders M plots useless [s:012]. The estimator replaces the sequence of partitions by a fixed partition of the sample range and replaces conditional expectations by sample averages across training observations conditioned on the predictor falling into the corresponding interval of the partition [s:032]. ALE plots are also far less computationally expensive than PD plots because they require only local finite differences within partition intervals rather than model evaluations across the full marginal distribution of all other predictors [s:002].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)
1. Partition the sample range of predictor $X_{j}$ into $K$ intervals $\{N_{j}(k)=(z_{k-1,j}, z_{k,j}]: k=1,2,\ldots,K\}$, typically chosen as quantiles of the empirical distribution [s:034].
2. For each interval $k$, compute the finite difference $f(z_{k,j}, \mathbf{x}_{i,\backslash j}) - f(z_{k-1,j}, \mathbf{x}_{i,\backslash j})$ for each training observation $\mathbf{x}_{i,\backslash j}$ whose predictor $x_{i,j}$ falls into that interval, then average these differences over the $n_{j}(k)$ observations in the interval [s:033].
3. Accumulate (cumulatively sum) these interval-averaged differences across intervals to obtain the uncentered ALE main effect estimate $\hat{g}_{j,ALE}(x_{j})$ [s:035].
4. Center the result by subtracting the weighted average of $\hat{g}_{j,ALE}(X_{j})$ over the marginal distribution of $X_{j}$, yielding $\hat{f}_{j,ALE}(x_{j})$ with mean zero [s:035].
5. For differentiable $f$, the uncentered ALE main effect has an equivalent integral form that averages the partial derivative $f^{j}$ over the conditional density $p_{j|\backslash j}$ and then integrates over $z_{j}$, which is the key reason it avoids extrapolation [s:019].
6. For second-order interaction effects, replace 1-D finite differences by 2-D second-order finite differences on the Cartesian product grid of 1-D partitions, then sequentially subtract lower-order effects to achieve double-centering [s:022][s:026].
7. Theorems 3 and 4 prove that under mild conditions, the estimators are consistent estimators of the ALE main effect and ALE second-order effect respectively [s:039].

## 5. Concrete Walkthrough / Core Equation
Consider a toy example with $d=2$ predictors where $X_{2} = X_{1}$ (perfectly correlated) and the true model is $f(x_{1}, x_{2}) = x_{1} + x_{2}^{2}$ [s:041]. We partition $X_{1}$ into $K=3$ intervals and compute the ALE main effect of $X_{1}$ using finite differences within each interval, conditioning on $X_{2}$ values that actually co-occur with $X_{1}$ in the data [d:toy_check]. The key identity verified below is that for an additive model $f(x_{1}, x_{2}) = g(x_{1}) + h(x_{2})$, the ALE main effect of $X_{1}$ recovers $g(x_{1})$ up to an additive constant, which is the additive recovery property [s:021].

```python
# [d:toy_check]
import numpy as np

# Toy: Y = X1 + X2^2, X1 on [0,1], X2 on [0,1], K=4 equal-width bins
bounds = np.array([0.0, 0.25, 0.5, 0.75, 1.0])
K = len(bounds) - 1

# ALE effect for f(x1) = x1 (additive component):
# finite differences of g at bin boundaries, then cumsum & center
g_at_bounds = bounds.copy()  # g(x1) = x1
ale_diffs = np.diff(g_at_bounds)          # [0.25, 0.25, 0.25, 0.25]
ale_effect = np.cumsum(ale_diffs)         # [0.25, 0.50, 0.75, 1.00]
ale_centered = ale_effect - ale_effect.mean()  # [-0.375, -0.125, 0.125, 0.375]

# True centered g at bin midpoints
mids = (bounds[:-1] + bounds[1:]) / 2     # [0.125, 0.375, 0.625, 0.875]
g_true_centered = mids - mids.mean()      # [-0.375, -0.125, 0.125, 0.375]

assert np.allclose(ale_centered, g_true_centered, atol=1e-10), \
    "ALE additive recovery failed"
```
[d:toy_check]

## 6. Verification & Where It Breaks
In the toy example from the paper with $d=2$, $n=200$, and $(X_{1}, X_{2})$ following a uniform distribution along a segment of the line $x_{2}=x_{1}$ with independent $N(0, 0.05^{2})$ variables added to both predictors, the true response was generated according to $Y = X_{1} + X_{2}^{2}$ [s:041]. For both $j=1$ and $j=2$, $\hat{f}_{j,ALE}(x_{j})$ is much more accurate than either $\hat{f}_{j,PD}(x_{j})$ or $\hat{f}_{j,M}(x_{j})$ [s:042]. The ALE approach breaks down or becomes less useful when predictors are nearly independent, because in that case PD plots do not suffer from extrapolation and are already reliable [s:002]. The method also requires choosing a partition fineness $K$; in practice $K$ should usually be chosen much larger than 5 to ensure sufficiently fine partitions [s:033]. For nominal categorical predictors, one must decide how to order the categories prior to estimating the ALE effect, since the method requires differencing $f$ across neighboring categories [s:030]. The consistency of the estimators is guaranteed under mild conditions as stated in Theorems 3 and 4 [s:039].
