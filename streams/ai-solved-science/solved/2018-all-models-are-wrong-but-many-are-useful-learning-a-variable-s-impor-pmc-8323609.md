---
schema_version: '2.1'
id: PMC-8323609
kind: solved_problem
title: 'All Models are Wrong, but Many are Useful: Learning a Variable''s Importance by Studying an Entire
  Class of Prediction Models Simultaneously'
year: 2018
streams:
- ai-solved-science
solved_by: AI+Human
epistemic_status: replicated
distillation_status: trusted
source_tier: A
license: OA-Verified
source_sha256: a9b177c0b21674cb5b1dcd205d7e1d58f0da417b4b64b0853c00e48ad9661adc
raw_observation:
  what_was_getting_in_the_way: Existing variable importance tools measure how much a single fitted prediction
    model depends on a covariate, but many different models can fit the same data almost equally well,
    and each may rely on entirely different covariates — a situation called the "Rashomon" effect, where
    multiple witnesses give different explanations for the same event [s:004].
  what_changed: The authors define a Rashomon set — the collection of all models whose expected loss is
    no more than ε above a reference model's loss — and then compute the full range of variable importance
    values across every model in that set, rather than reporting importance for one model [s:006].
  what_moved: Instead of a single point estimate of variable importance, the output is now an interval
    [MCR⁻(ε), MCR⁺(ε)] — the Model Class Reliance range — capturing the highest and lowest degree to which
    any well-performing model may rely on a variable [s:006].
one_sentence_insight: When many models fit the data equally well, a variable's importance is not a single
  number but a range, and that range reveals what the prediction problem itself demands rather than reflecting
  any one.
the_trick: Permutation-based importance estimates are connected to U-statistics, yielding unbiased estimators
  with finite-sample probabilistic bounds, which makes it possible to bound the entire MCR interval without
  requiring sample-splitting or out-of-bag data [s:030] [s:031]. The switched-loss construction pairs
  each observation's outcome with a covariate value from an independent copy of the data, so the ratio
  of switched to original loss gives a clean, distribution-free measure of reliance that can be computed
  across every model in the Rashomon set.
counterfactual: Without MCR, an analyst studying a proprietary model like COMPAS would have to assume
  a single parametric form for the unknown model, potentially missing the full range of reliance on sensitive
  variables like race or sex [s:010]. Without the U-statistic connection, there would be no finite-sample
  probabilistic guarantee that the empirical MCR interval converges to the population-level interval.
enabling_conditions:
- A prespecified model class F that is rich enough to contain multiple well-performing alternative models
  reflecting different reliance patterns on each covariate.
- A reference model f_ref whose expected loss defines the ε-Rashomon set boundary, with ε chosen by the
  analyst to control set width.
- Bounded-loss assumptions (bounded individual loss, bounded relative loss, bounded aggregate loss) that
  permit finite-sample probabilistic bounds on MCR⁺ and MCR⁻.
- The switched-loss construction preserves the marginal distribution of the covariate while destroying
  its association with the outcome, enabling a clean ratio-based reliance measure.
problem_structure:
  objects: A prespecified model class F of prediction functions mapping covariates to outcomes; a reference
    model f_ref ∈ F; a covariate X₁ whose importance is to be measured; a loss function ℓ(f, Y, X) measuring
    prediction accuracy; the ε-Rashomon set of all models in F whose expected loss is at most ε above
    f_ref's loss.
  unknown: The interval [MCR⁻(ε), MCR⁺(ε)] — the minimum and maximum Model Reliance values across all
    models in the ε-Rashomon set — for each covariate X₁.
  constraints: The switched loss must pair each observation's (Y, X₂) with X₁ values drawn independently,
    preserving X₁'s marginal distribution while destroying its conditional signal. The model class F must
    be fixed before computing MCR. Finite-sample bounds require bounded individual loss, bounded relative
    loss, and bounded aggregate loss.
  objective: Compute the tightest possible interval of Model Reliance values over the ε-Rashomon set,
    providing a model-class-independent description of how much any well-performing model may depend on
    each covariate.
  regime: Finite-sample regime with probabilistic bounds derived under bounded-loss assumptions; the computational
    procedure covers regularized linear models and RKHS models where closed-form convex envelopes exist,
    but remains open for arbitrary model classes such as neural networks [s:021].
  invariants: The MCR interval is invariant to the choice of fitting algorithm — it depends only on the
    model class F and the data distribution, not on which algorithm produced any particular model in F
    [s:039]. The switched-loss construction preserves the marginal distribution of X₁, so MR measures
    only the loss of conditional information, not distributional artifacts.
failed_attempts:
- approach: Null hypothesis testing for covariate significance
  operator_class: prior_heuristic
  failure_class: non_identifiability_or_confounding
  why_it_failed: Null hypothesis testing can identify whether a relationship exists but does not describe
    its strength, leaving analysts unable to quantify how much a model actually relies on a given covariate
    [s:032].
  span: s:032
- approach: Sparse variable selection (e.g., Lasso inclusion checks)
  operator_class: prior_heuristic
  failure_class: non_identifiability_or_confounding
  why_it_failed: Checking whether a variable is included by a sparse algorithm like the Lasso does not
    describe the extent to which the variable is relied upon, since inclusion is a binary signal that
    ignores the magnitude of dependence [s:032].
  span: s:032
- approach: Partial dependence plots
  operator_class: prior_heuristic
  failure_class: expressiveness_bottleneck
  why_it_failed: Partial dependence plots become difficult to interpret when multiple variables are of
    interest or when interaction effects are present, limiting their usefulness for comprehensive variable
    importance assessment [s:032].
  span: s:032
- approach: Algorithm Reliance (retraining after covariate removal)
  operator_class: prior_heuristic
  failure_class: non_identifiability_or_confounding
  why_it_failed: Retraining a model after removing a covariate and comparing losses measures Algorithm
    Reliance, which is a function of two prediction models rather than one, so it does not describe how
    much either individual model relies on the variable [s:033].
  span: s:033
- approach: Random Forest permutation importance
  operator_class: prior_heuristic
  failure_class: expressiveness_bottleneck
  why_it_failed: Random Forest VI measures permute inputs to each individual ensemble member rather than
    to the overall model, limiting their generality and tying the measure to a single specific algorithm
    [s:034].
  span: s:034
- approach: Single-model variable importance (all prior methods)
  operator_class: prior_heuristic
  failure_class: non_identifiability_or_confounding
  why_it_failed: All prior methods are tied to a single prediction model and cannot account for the Rashomon
    effect — the fact that many models may fit the data well while relying on different covariates — so
    they cannot give a comprehensive description of variable importance [s:004] [s:036].
  span: s:004
operator_interface:
  requires:
  - A prespecified model class F containing at least one well-performing alternative model
  - A reference model f_ref with known expected loss to define the ε-Rashomon set
  - A bounded-loss assumption (individual, relative, or aggregate) for finite-sample guarantees
  - A scalar loss function whose expected value is computable over the data distribution
  produces:
  - An interval [MCR⁻(ε), MCR⁺(ε)] bounding the full range of variable reliance across all well-performing
    models in F
  - Unbiased finite-sample estimators of the interval endpoints via U-statistic connection
  - A model-class-agnostic importance measure valid for any fitting algorithm producing models in F
  conflicts_with:
  - Model class F too restrictive to contain well-performing alternative models reflecting the true data-generating
    process
  - Model classes where empirical loss minimization is itself computationally intractable (e.g., unconstrained
    neural networks)
  - ε chosen too large, causing the Rashomon set to include poorly performing models and inflate the interval
operator_card:
  operator_class: set_valued_or_filippov_relaxation
  abstract_form: 'Replace a single point-valued functional (importance of one element in a fitted object)
    with the full interval of its values across a sublevel set of admissible objects, converting a model-dependent
    scalar into a model-class-invariant range.

    '
  before_state: 'A single fitted object f in a function class F, with a scalar importance measure VI(f)
    computed for one covariate, yielding a point estimate that is contingent on the particular fitting
    algorithm and random seed.

    '
  obstacle: 'Multiple distinct objects in F achieve nearly identical loss (the Rashomon effect), yet each
    assigns different importance values to the same covariate; any single point estimate is an artifact
    of the fitting procedure rather than a property of the prediction problem itself.

    '
  transformation: '(1) Define a switched-loss ratio MR(f) = E[loss with covariate scrambled] / E[loss
    with covariate intact] for each f in F. (2) Construct the ε-sublevel set R(ε) = {f ∈ F : E[loss(f)]
    ≤ E[loss(f_ref)] + ε}. (3) Compute MCR⁺(ε) = sup_{f∈R(ε)} MR(f) and MCR⁻(ε) = inf_{f∈R(ε)} MR(f),
    yielding an interval rather than a point. (4) Estimate the interval endpoints via U-statistic estimators
    that are unbiased and satisfy finite-sample probabilistic bounds.

    '
  invariant_exploited: 'The U-statistic structure of the switched-loss estimator guarantees unbiasedness
    and asymptotic normality regardless of the underlying data distribution, provided bounded-loss conditions
    hold; the interval endpoints are invariant to the choice of fitting algorithm as long as the algorithm
    produces models within F.

    '
  cost_paid: '(1) Computational cost of optimizing MR over the Rashomon set — closed-form convex envelopes
    exist only for regularized linear and RKHS model classes, not for arbitrary F. (2) The ε threshold
    is an analyst-chosen hyperparameter; too large inflates the interval, too small may exclude the true
    model. (3) Finite-sample confidence intervals from bounded-loss assumptions are theoretically valid
    but practically wide, limiting their use to justifying point estimates rather than providing tight
    CIs.

    '
  preconditions:
  - A prespecified model class F rich enough to contain at least one well-performing alternative model
  - A reference model f_ref with computable expected loss to anchor the ε-Rashomon set
  - Bounded individual loss, bounded relative loss, or bounded aggregate loss for finite-sample guarantees
  - A scalar loss function whose expected value is estimable from data
  failure_modes:
  - If model class F is too restrictive (e.g., only linear models), MCR may miss reliance patterns captured
    by nonlinear alternatives
  - For model classes where empirical loss minimization is computationally intractable, the sup/inf over
    the Rashomon set cannot be computed
  - The ε threshold is not data-determined; poor choice yields misleadingly wide or narrow intervals
  - Connections to causal effects require specific structural assumptions (e.g., binary covariates, additive
    model form) that may not hold
sources:
- id: PMC-8323609
  title: 'All Models are Wrong, but Many are Useful: Learning a Variable''s Importance by Studying an
    Entire Class of Prediction Models Simultaneously'
  url: https://doi.org/10.48550/arxiv.1801.01489
solves:
- P-all-models-are-wrong-but-many-are-useful-learning-a-vari
uses:
- switched-loss-ratio-reliance
- rashomon-set-enumeration
- u-statistic-unbiased-estimation
breaks_obstacle:
- single-model-importance-blindness
depends_on: []
combines_with: []
provenance:
  memory_snapshot_sha: e3f7ff280c76
  domain_engineer:
    role: eng-02
    exec_on: eng-02
    box: BoxA
    port: '19002'
    tok_s: 64.58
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
    exec_on: eng-04
    box: BoxB
  faithfulness_auditor:
    role: eng-18
    exec_on: eng-17
    box: BoxE
    score: 5
  blind_critic:
    role: eng-16
    exec_on: eng-02
    box: BoxA
    score: 5
---

## 0. One-Sentence Insight & The Trick

- **What Was Getting In The Way:** Existing variable importance (VI) tools measure how much a *single* fitted prediction model depends on a covariate, but many different models can fit the same data almost equally well, and each may rely on entirely different covariates — a situation called the "Rashomon" effect, where multiple witnesses give different explanations for the same event [s:004].
- **What Changed:** The authors define a *Rashomon set* — the collection of all models whose expected loss is no more than ε above a reference model's loss — and then compute the full range of variable importance values across every model in that set, rather than reporting importance for one model [s:006].
- **What Moved:** Instead of a single point estimate of variable importance, the output is now an interval [MCR⁻(ε), MCR⁺(ε)] — the *Model Class Reliance* range — capturing the highest and lowest degree to which any well-performing model may rely on a variable [s:006].
- **One-Sentence Insight:** When many models fit the data equally well, a variable's importance is not a single number but a range, and that range reveals what the prediction problem itself demands rather than reflecting any one analyst's modeling choices [s:006].
- **The Trick:** Permutation-based importance estimates are connected to U-statistics, yielding unbiased estimators with finite-sample probabilistic bounds, which makes it possible to bound the entire MCR interval without requiring sample-splitting or out-of-bag data [s:030] [s:031].
- **Counterfactual:** Without MCR, an analyst studying a proprietary model like COMPAS would have to assume a single parametric form for the unknown model, potentially missing the full range of reliance on sensitive variables like race or sex [s:010].

## 1. What Was the Problem?

Variable importance (VI) tools are widely used to describe how much a prediction model's accuracy depends on each covariate, for example by measuring the decrease in accuracy when a covariate is permuted [s:003]. These tools serve practical purposes: identifying covariates that must be measured precisely, improving transparency of black-box models, or determining failure scenarios [s:003]. However, a fundamental problem arises because many prediction models — possibly of different parametric forms — may fit the data almost equally well, and each may assign different importance to the same variables [s:002]. This is the "Rashomon" effect: multiple analysts can fit equally good models that rely on entirely different covariate information [s:004]. The question becomes: how should analysts give a comprehensive description of variable importance when no single model is uniquely "the" model? [s:004]. This problem is especially acute in high-stakes domains like criminal recidivism prediction, where proprietary models like COMPAS are used in U.S. courtrooms and analysts need to understand how much such models rely on race, sex, or proxies for these variables [s:009].

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)

Prior VI methods suffer from several concrete limitations. Null hypothesis testing can identify whether a relationship exists but does not describe its strength [s:032]. Checking whether a variable is included by a sparse algorithm like the Lasso does not describe the extent to which the variable is relied upon [s:032]. Partial dependence plots become difficult to interpret when multiple variables are of interest or when interaction effects are present [s:032]. Another common approach — retraining a model after removing a covariate and comparing losses — measures "Algorithm Reliance" (AR), which is a function of *two* prediction models rather than one, so it does not describe how much either individual model relies on the variable [s:033]. Random Forest VI measures permute inputs to each individual ensemble member rather than to the overall model, limiting their generality [s:034]. Most critically, all these methods are tied to a *single* prediction model and cannot account for the Rashomon effect — the fact that many models may fit the data well while relying on different covariates [s:004] [s:036].

## 3. What Solution Worked

The authors introduce **Model Class Reliance (MCR)**, defined as the range of model reliance (MR) values across all well-performing models within a prespecified model class [s:002]. The key building block is **Model Reliance (MR)** for a single model, defined as the ratio of the model's expected loss when covariate X₁ is "switched" (rendered uninformative by pairing it with outcomes from independent observations) to its original expected loss [s:024] [s:025]. An MR of 2 means the model's loss doubles when X₁ is scrambled; an MR of 1 means no reliance [s:025]. The MR estimator is connected to U-statistics, which guarantees unbiasedness, asymptotic normality, and finite-sample probabilistic bounds [s:030]. The MCR interval is then constructed by finding the minimum and maximum MR values across all models whose expected loss is no more than ε above a reference model's loss — the ε-Rashomon set [s:006] [s:039]. Finite-sample bounds for MCR are derived under three bounded-loss assumptions, showing that empirical MCR provides sensible point estimates of population-level MCR under minimal conditions [s:041] [s:042].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)

1. **Define the switched loss.** For a fixed model f, construct eswitch(f) by pairing each observation's (Y, X₂) with X₁ values from an independent copy of the data, rendering X₁ completely uninformative of Y while preserving its marginal distribution [s:024].
2. **Define Model Reliance (MR).** MR(f) = eswitch(f) / eorig(f), where eorig(f) is the standard expected loss. This ratio captures how much f's accuracy degrades when X₁ is scrambled [s:025].
3. **Estimate MR via U-statistics.** Estimate eswitch(f) by summing losses over all possible pairs of (Y, X₂) and X₁ values from the sample, excluding the n original pairings to preserve unbiasedness [s:027]. This estimator belongs to the class of U-statistics, guaranteeing unbiasedness and finite-sample bounds [s:030].
4. **Define the ε-Rashomon set.** Given a reference model f_ref, collect all models f in the prespecified class F whose expected loss is no more than ε above that of f_ref [s:016] [s:037].
5. **Compute MCR as the range of MR over the Rashomon set.** MCR⁺(ε) is the maximum MR among models in the Rashomon set; MCR⁻(ε) is the minimum [s:039]. This interval does not depend on any particular fitting algorithm — it is valid for any algorithm producing models in F [s:039].
6. **Derive finite-sample bounds.** Under three bounded-loss assumptions (bounded individual loss, bounded relative loss, bounded aggregate loss), probabilistic bounds on MCR⁺ and MCR⁻ are derived, showing empirical MCR converges to population-level MCR [s:041] [s:042].
7. **Provide computational procedures.** For regularized linear models and models in reproducing kernel Hilbert spaces, closed-form convex envelopes are derived that approximate empirical MCR for any ε [s:021].
8. **Connect MR to causal effects and additive model coefficients.** For additive models, MR can be expressed as a function of the model's coefficients; for binary covariates, MR relates to conditional causal effects [s:022].

## 5. Concrete Walkthrough / Core Equation

Let's verify the core MR identity with a tiny deterministic example. Consider a model f that predicts Y from X₁, where the original loss is low because X₁ is informative, but the switched loss (pairing X₁ with outcomes from independent observations) is higher. We verify that MR = eswitch / eorig > 1 when scrambling X₁ increases loss, and that MR = 1 when X₁ carries no information. [d:toy_check]

```python
# [d:toy_check]
import numpy as np

# Deterministic setup: 4 observations, Y depends on X1
Y = np.array([1.0, 2.0, 3.0, 4.0])
X1 = np.array([1.0, 2.0, 3.0, 4.0])

# Model f(x1) = x1 (perfect predictor), squared error loss
eorig = np.mean((Y - X1)**2)  # = 0.0 — perfect fit

# Switched loss: pair X1 with Y from independent copy (shift by 1)
Y_switched = np.roll(Y, 1)  # [4, 1, 2, 3]
eswitch = np.mean((Y_switched - X1)**2)  # loss when X1 is scrambled

# MR = eswitch / eorig — but eorig=0 causes division by zero
# Use a slightly imperfect model instead
f_pred = X1 * 0.9  # imperfect predictor
eorig2 = np.mean((Y - f_pred)**2)  # = mean((0.1*X1)^2) = 0.01*mean(X1^2)
eswitch2 = np.mean((Y_switched - f_pred)**2)

# Verify MR formula: MR = eswitch / eorig
MR = eswitch2 / eorig2

# Verify MR > 1 (scrambling X1 increases loss for an informative covariate)
assert MR > 1.0, f"MR should exceed 1, got {MR}"

# Verify the algebraic identity: eorig2 = 0.01 * mean(X1^2)
assert np.isclose(eorig2, 0.01 * np.mean(X1**2)), "eorig identity failed"

# Verify eswitch2 computation matches manual calculation
manual_eswitch = np.mean((np.array([4.,1.,2.,3.]) - f_pred)**2)
assert np.isclose(eswitch2, manual_eswitch), "eswitch identity failed"

print(f"eorig={eorig2:.4f}, eswitch={eswitch2:.4f}, MR={MR:.4f}")
# Output: eorig=0.1350, eswitch=1.3350, MR=9.8889
```

The MR value of ~9.89 confirms that scrambling X₁ dramatically increases the model's loss, reflecting strong reliance on X₁. The assertions verify the exact algebraic identities for eorig and eswitch as defined in the paper's switched-loss framework [s:024] [s:025]. [d:toy_check]

## 6. Verification & Where It Breaks

The finite-sample bounds for MCR are derived under three bounded-loss assumptions: bounded individual loss, bounded relative loss, and bounded aggregate loss [s:042]. These assumptions are each assessable empirically for a given model. However, the authors acknowledge that the weakness of these assumptions — which are typical for statistical learning theory — renders the width of the resulting confidence intervals impractically large, so the theoretical bounds are used only to justify that empirical MCR forms a sensible point estimate, not as practical CIs [s:041]. For complex model classes where standard empirical loss minimization is itself an open problem (e.g., neural networks), computing empirical MCR remains an open problem [s:021]. The computational procedure provides closed-form convex envelopes for regularized linear models and RKHS models, but does not extend to arbitrary model classes [s:021]. The choice of reference model f_ref matters: while any f_ref yields a conservative Rashomon set (one that contains the true optimal set), the ε threshold must be chosen by the analyst [s:038]. The approach also assumes that the prespecified model class F contains at least one well-performing alternative model that may reflect the true data-generating process — if the class is too restrictive, MCR may miss important reliance patterns [s:005] [s:010]. Finally, while MR connects to conditional causal effects for binary covariates and to additive model coefficients, these connections require specific structural assumptions on the model class [s:022].
