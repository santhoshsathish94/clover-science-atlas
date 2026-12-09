---
schema_version: '2.1'
id: PMC-6710621
kind: solved_problem
title: 'Sample size for binary logistic prediction models: Beyond events per variable criteria'
year: 2018
streams:
- mathematics
solved_by: Human
epistemic_status: replicated
distillation_status: trusted
source_tier: A
license: cc-by-nc
source_sha256: d24bcc25b4ea7422738e434590ee699f4058f1753be000ae913234f5576897f4
raw_observation:
  what_was_getting_in_the_way: The field relied on a single ratio — Events Per Variable (EPV ≥ 10) — to
    decide minimum sample size for logistic prediction models, but EPV conflates multiple independent
    data characteristics (events fraction, number of predictors, predictor correlations, effect sizes)
    into one number, masking which factors actually drive predictive performance [s:002][s:006].
  what_changed: The authors ran a full-factorial simulation study varying six factors simultaneously —
    EPV, events fraction, number of candidate predictors, AUC, predictor distributions, and predictor
    effect types — across 4,032 unique scenarios with 5,000 simulation runs each, evaluating nine different
    modeling strategies on large validation datasets [s:027][s:028][s:031].
  what_moved: EPV showed no strong relation with metrics of predictive performance (calibration, discrimination,
    probability prediction error), while events fraction and number of candidate predictors independently
    and more strongly determined out-of-sample performance [s:002][s:042].
one_sentence_insight: Sample size adequacy for prediction models depends on the interplay of events fraction
  and predictor count, not on a single EPV threshold [s:002].
the_trick: Decompose the monolithic EPV criterion into its constituent factors — events fraction, number
  of predictors, AUC, predictor distributions, and effect types — and measure each factor's independent
  contribution to predictive performance via metamodels fitted across a full factorial design [s:035][s:037].
  By varying all six factors simultaneously across 4,032 scenarios and fitting Ridge-penalized linear
  metamodels, the authors could isolate which factors actually drive out-of-sample performance rather
  than assuming EPV captures everything.
counterfactual: Without this decomposition, researchers would continue applying EPV ≥ 10 as a blanket
  rule, potentially over-requiring sample sizes in some settings and under-requiring them in others, while
  remaining blind to which data characteristics actually matter [s:005][s:006].
enabling_conditions:
- Full-factorial simulation design varying six factors simultaneously across 4,032 unique scenarios with
  5,000 runs each, generating 20,160,000 development datasets [s:031][s:039]
- Large validation datasets with 5,000 expected events (25 times larger than recommended minimum) to ensure
  reliable out-of-sample performance measurement [s:030]
- Nine distinct modeling strategies evaluated in parallel (ML, Ridge, Lasso, Firth, heuristic shrinkage,
  and backward elimination variants) to compare across shrinkage and selection approaches [s:031]
- Metamodel framework using Ridge-penalized linear regression to quantify relative impact of each data
  characteristic on each performance metric [s:035][s:038]
- Multiple complementary performance metrics spanning discrimination (ΔAUC), calibration (slope, calibration
  in the large), and probability prediction error (Brier, rMPSE, MAPE) [s:032][s:033][s:034]
problem_structure:
  objects: Binary logistic regression models fitted on development datasets with P candidate predictors
    and binary outcomes; simulation-generated predictor vectors (Bernoulli or multivariate normal with
    correlations 0–0.5); nine model-fitting strategies including ML, Ridge, Lasso, Firth, heuristic shrinkage,
    and backward elimination variants; large validation datasets for out-of-sample evaluation.
  unknown: The independent contribution of each data characteristic (EPV, events fraction, P, AUC, predictor
    distributions, effect types) to out-of-sample predictive performance, and whether EPV ≥ 10 is a valid
    universal threshold.
  constraints: 'Five finite-sample issues plague ML logistic regression in small or sparse data: suboptimal
    probability prediction, finite-sample bias toward extreme values, instability under separation, instability
    under collinearity, and distortions from automated predictor selection [s:010][s:011][s:012][s:013][s:014].
    Each issue decreases with increasing EPV but at different rates and under different conditions [s:015].'
  objective: Quantify how much variance in each predictive performance metric (ΔAUC, calibration slope,
    Brier score, rMPSE, MAPE) is explained by EPV alone versus by the decomposed constituent factors,
    and identify which factors independently drive out-of-sample performance.
  regime: Finite-sample regime with EPV ranging from 3 to 50, events fraction from 1/2 to 1/16, and predictor
    counts P ∈ {4, 8, 12}; separation detected in 0.45% of cases, heuristic shrinkage inestimable in 12.25%
    of cases [s:039].
  invariants: The true predictor effects and outcome-generating mechanism are fixed within each simulation
    scenario; the validation dataset is always large (5,000 expected events) so out-of-sample performance
    reflects development-set quality, not validation-set noise; the metamodel comparison across three
    specifications (full, simplified, EPV-only) provides a consistent framework for variance decomposition.
failed_attempts:
- approach: EPV ≥ 10 as a universal minimum sample size criterion
  operator_class: prior_heuristic
  failure_class: non_identifiability_or_confounding
  why_it_failed: EPV collapsed multiple independent data characteristics — events fraction, number of
    predictors, predictor correlations, effect sizes — into a single scalar ratio, making it impossible
    to determine which factors actually drove predictive performance [s:004][s:006]. It was found too
    lenient when default stepwise predictor selection strategies were used, yet too strict in settings
    with modern regression shrinkage techniques that showed good out-of-sample performance even at EPV
    ≪ 10 [s:005].
  span: s:005
- approach: Maximum likelihood logistic regression without shrinkage or selection
  operator_class: prior_heuristic
  failure_class: ill_conditioning
  why_it_failed: ML estimators are suboptimal for predicting probabilities in new individuals, predictor
    effects are finite-sample biased toward extreme values, estimation becomes unstable under separation,
    estimation becomes unstable under collinearity, and automated predictor selection strategies cause
    distortions in small datasets [s:010][s:011][s:012][s:013][s:014]. Each issue decreases with increasing
    EPV but at different rates and under different conditions, meaning no single EPV threshold can simultaneously
    address all five problems [s:015].
  span: s:015
- approach: Sample size calculations focused on significance testing of individual coefficients
  operator_class: prior_heuristic
  failure_class: expressiveness_bottleneck
  why_it_failed: Sample size calculations focused on significance testing of individual coefficients were
    of little interest when the goal was accurate prediction of the model as a whole for new individuals
    [s:006]. The target quantity is out-of-sample predictive performance of the full model, not the statistical
    significance of any single predictor.
  span: s:006
- approach: Heuristic shrinkage factor C = G²/(G² + df) as a universal correction
  operator_class: prior_heuristic
  failure_class: asymptotic_or_regime_breakdown
  why_it_failed: The heuristic shrinkage factor was inestimable in 12.25% of cases (2,470,118 datasets),
    where results were replaced by ML results [s:039]. The factor can even become negative if G² < 0,
    signaling that predictor effects switch sign — a warning that the modeling strategy should change
    [s:017].
  span: s:017
operator_interface:
  requires:
  - A monolithic scalar adequacy criterion that conflates multiple independent data-generating factors
  - Ability to simulate development datasets under controlled factorial variation of each factor
  - A large independent validation set to measure out-of-sample performance without contamination
  produces:
  - Decomposed per-factor sensitivity surfaces quantifying each factor's independent contribution to predictive
    performance
  - Identification of which factors are primary drivers versus which are confounded proxies
  conflicts_with:
  - Settings where the scalar criterion is the only available constraint and factorial simulation is infeasible
  - Domains where performance metrics cannot be evaluated out-of-sample (no validation data)
operator_card:
  operator_class: randomized_or_monte_carlo_sampling
  abstract_form: 'Replace a single conflated scalar adequacy criterion with a full-factorial Monte Carlo
    simulation that varies each constituent factor independently, then fit metamodels to quantify each
    factor''s marginal contribution to a target performance metric.

    '
  before_state: 'A monolithic scalar threshold (ratio of two aggregate quantities) is used as the sole
    adequacy criterion for a modeling pipeline, conflating multiple independent data-generating characteristics
    into one number.

    '
  obstacle: 'The scalar criterion masks which underlying factors actually drive performance, making it
    impossible to determine whether the criterion is too lenient or too strict in any specific setting;
    all factors are entangled in a single number.

    '
  transformation: '(1) Enumerate all factors previously conflated in the scalar criterion. (2) Design
    a full-factorial simulation grid varying each factor independently across its plausible range. (3)
    For each grid point, generate many synthetic development datasets, fit candidate models, and evaluate
    out-of-sample performance on a large independent validation set. (4) Fit metamodels (regularized regression
    on factor values → performance metric) to decompose total variance into per-factor contributions.
    (5) Compare metamodel specifications (full vs. reduced vs. scalar-only) to quantify how much variance
    the scalar criterion actually captures.

    '
  invariant_exploited: 'Additive variance decomposition: if the scalar criterion is a deterministic function
    of its constituent factors, then a metamodel with all factors included will capture strictly more
    variance than one using only the scalar, and the gap quantifies the information lost by conflating
    factors.

    '
  cost_paid: 'Computational cost of 4,032 scenarios × 5,000 simulation runs = ~20 million synthetic dataset
    generations and model fits; metamodels assume linear main effects, potentially missing interaction
    structure.

    '
  preconditions:
  - Each conflated factor can be independently parameterized and varied in simulation
  - A ground-truth data-generating process is available for simulation
  - A sufficiently large independent validation set exists to evaluate out-of-sample performance without
    overfitting
  failure_modes:
  - Metamodels restricted to linear main effects may miss critical factor interactions
  - If the true data-generating process differs substantially from the simulation design, decomposed sensitivities
    may not transfer
  - Extreme parameter regimes (e.g., near-separation, zero signal) can cause individual model fits to
    degenerate, requiring fallback strategies
sources:
- id: PMC-6710621
  title: 'Sample size for binary logistic prediction models: Beyond events per variable criteria'
  url: https://doi.org/10.1177/0962280218784726
solves:
- P-sample-size-for-binary-logistic-prediction-models-beyond
uses:
- logistic-regression-mle
breaks_obstacle:
- overfitting-parameter-to-sample-ratio
depends_on: []
combines_with:
- PMC-11369751
provenance:
  memory_snapshot_sha: 793f2c835813
  domain_engineer:
    role: eng-00
    exec_on: eng-00
    box: BoxA
    port: '19000'
    tok_s: 65.19
  clarity_editor:
    role: eng-08
    exec_on: eng-07
    box: BoxB
  operator_normalizer:
    role: eng-10
    exec_on: eng-00
    box: BoxA
  intake_triage:
    role: eng-11
    exec_on: eng-00
    box: BoxA
  faithfulness_auditor:
    role: eng-18
    exec_on: eng-11
    box: BoxC
    score: 5
  blind_critic:
    role: eng-16
    exec_on: eng-01
    box: BoxA
    score: 5
---

## 0. One-Sentence Insight & The Trick

- **What Was Getting In The Way:** The field relied on a single ratio — Events Per Variable (EPV ≥ 10) — to decide minimum sample size for logistic prediction models, but EPV conflates multiple independent data characteristics (events fraction, number of predictors, predictor correlations, effect sizes) into one number, masking which factors actually drive predictive performance [s:002][s:006].
- **What Changed:** The authors ran a full-factorial simulation study varying six factors simultaneously — EPV, events fraction, number of candidate predictors, AUC, predictor distributions, and predictor effect types — across 4,032 unique scenarios with 5,000 simulation runs each, evaluating nine different modeling strategies (ML, Ridge, Lasso, Firth, heuristic shrinkage, and backward elimination variants) on large validation datasets [s:027][s:028][s:031].
- **What Moved:** EPV showed no strong relation with metrics of predictive performance (calibration, discrimination, probability prediction error), while events fraction and number of candidate predictors independently and more strongly determined out-of-sample performance [s:002][s:042].
- **One-Sentence Insight:** Sample size adequacy for prediction models depends on the interplay of events fraction and predictor count, not on a single EPV threshold [s:002].
- **The Trick:** Decompose the monolithic EPV criterion into its constituent factors and measure each factor's independent contribution to predictive performance via metamodels fitted across a full factorial design [s:035][s:037].
- **Counterfactual:** Without this decomposition, researchers would continue applying EPV ≥ 10 as a blanket rule, potentially over-requiring sample sizes in some settings and under-requiring them in others, while remaining blind to which data characteristics actually matter [s:005][s:006].

## 1. What Was the Problem?

Binary logistic regression is among the most frequently used approaches for developing multivariable clinical prediction models for binary outcomes — both diagnostic models (current disease presence) and prognostic models (future health events) [s:003]. A critical practical question is how large the development dataset must be relative to the number of candidate predictors to achieve robust out-of-sample predictive performance [s:004]. The medical literature widely adopted EPV ≥ 10 as the lower limit for sample size, defined as the ratio of the number of events (observations in the smaller outcome group) to the number of degrees of freedom needed to represent the predictors [s:005]. This criterion was also generally accepted as a methodological quality item in appraising published prediction modeling studies [s:005]. However, concerns existed that this rule-of-thumb lacked convincing scientific reasoning and performed poorly in large-scale simulation studies [s:005]. The problem was compounded by the fact that sample size calculations focused on significance testing of individual coefficients were of little interest when the goal was accurate prediction of the model as a whole for new individuals [s:006].

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)

The EPV ≥ 10 criterion collapsed multiple independent data characteristics into a single scalar ratio, making it impossible to determine which factors actually drove predictive performance [s:004][s:006]. EPV was found too lenient when default stepwise predictor selection strategies were used, yet too strict in settings with modern regression shrinkage techniques that showed good out-of-sample performance even at EPV ≪ 10 [s:005]. Five distinct finite-sample issues plagued ML logistic regression in small or sparse data: (1) ML estimators are suboptimal for predicting probabilities in new individuals; (2) predictor effects are finite-sample biased toward extreme values; (3) estimation becomes unstable under separation; (4) estimation becomes unstable under collinearity; and (5) automated predictor selection strategies cause distortions in small datasets [s:010][s:011][s:012][s:013][s:014]. Each issue decreases with increasing EPV but at different rates and under different conditions, meaning no single EPV threshold can simultaneously address all five problems [s:015]. Prior work had not systematically disentangled these factors across multiple modeling strategies.

## 3. What Solution Worked

The authors conducted a full-factorial simulation study examining six design factors: EPV (3–50), events fraction (1/2 to 1/16), number of candidate predictors P (4, 8, 12), model discrimination AUC (0.65, 0.75, 0.85), predictor variable distributions (independent Bernoulli or multivariate normal with correlations 0–0.5), and predictor effect types (equal, strong, noise) [s:027][s:028]. This yielded 4,032 unique simulation scenarios, each run 5,000 times, generating 20,160,000 development datasets [s:031][s:039]. Nine modeling strategies were evaluated: ML (full model), ML with backward elimination at p < 0.050 and p < 0.157, heuristic shrinkage, Firth's penalized likelihood (full model and two backward elimination variants), Ridge, and Lasso [s:031]. Predictive performance was measured by ΔAUC (discrimination loss), calibration slope and calibration in the large, and Brier score, rMPSE, and MAPE (probability prediction error) [s:032][s:033][s:034]. Metamodels using Ridge-penalized linear regression quantified the relative impact of each data characteristic on each performance metric [s:035][s:038].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)

1. **Generate development data** satisfying each simulation condition: draw predictor vectors for each individual, then generate binary outcomes as Bernoulli(πᵢ) conditional on true predictor effects [s:029].
2. **Fit nine prediction models** on each development dataset using different regression shrinkage and predictor selection strategies (ML, HS, Firth, Ridge, Lasso, and backward elimination variants) [s:029][s:031].
3. **Generate a large validation dataset** with 5,000 expected events (25 times larger than recommended minimum for validation), using the same sampling approach [s:030].
4. **Evaluate out-of-sample performance** on the validation data using discrimination (ΔAUC), calibration (slope, calibration in the large), and prediction error (Brier, rMPSE, MAPE) [s:032][s:033][s:034].
5. **Fit metamodels** (Ridge-penalized linear regression with linear main effects) to quantify how each data characteristic — N, events fraction, P, AUC, binary predictors, correlations, noise variables — independently affects each performance metric [s:035][s:036][s:038].
6. **Compare three metamodel specifications:** full model with all covariates, simplified model with only N/events fraction/P, and EPV-only model — revealing that EPV alone captures far less variance than the decomposed factors [s:037].
7. **Key finding:** Predictive performance improved when EPV increased (holding events fraction constant) and when events fraction decreased (holding EPV constant), but EPV itself showed no strong independent relation with performance metrics beyond what events fraction and P already explained [s:042].

## 5. Concrete Walkthrough / Core Equation

Consider the heuristic shrinkage factor from Van Houwelingen and Le Cessie, defined as C = G²/(G² + df), where G² is the likelihood ratio statistic and df is the number of predictor degrees of freedom [s:016]. This factor multiplies all ML predictor effects uniformly. When G² is small relative to df, C shrinks toward zero, pulling predictions toward the intercept-only model. When G² is large, C approaches 1 and shrinkage is minimal [s:016]. The factor can even become negative if G² < 0, signaling that predictor effects switch sign — a warning that the modeling strategy should change [s:017]. Below is a deterministic verification of this formula:

```python
# [d:toy_check]
import numpy as np

# Heuristic shrinkage factor: C = G2 / (G2 + df)
# Case 1: Strong signal (G2 large relative to df)
G2_strong = 50.0
df = 5
C_strong = G2_strong / (G2_strong + df)
assert np.isclose(C_strong, 50.0 / 55.0), f"Expected ~0.909, got {C_strong}"

# Case 2: Weak signal (G2 small relative to df)
G2_weak = 3.0
C_weak = G2_weak / (G2_weak + df)
assert np.isclose(C_weak, 3.0 / 8.0), f"Expected 0.375, got {C_weak}"

# Case 3: Degenerate (G2 = 0, no signal)
G2_zero = 0.0
C_zero = G2_zero / (G2_zero + df)
assert np.isclose(C_zero, 0.0), f"Expected 0.0, got {C_zero}"

# Case 4: Large df relative to G2 (overfitting regime)
G2_small = 2.0
df_large = 20
C_small = G2_small / (G2_small + df_large)
assert np.isclose(C_small, 2.0 / 22.0), f"Expected ~0.0909, got {C_small}"

# Verify monotonicity: C increases with G2 for fixed df
G2_vals = np.array([1.0, 5.0, 10.0, 50.0, 100.0])
C_vals = G2_vals / (G2_vals + df)
assert np.all(np.diff(C_vals) > 0), "C should be monotonically increasing in G2"
```
[d:toy_check]

## 6. Verification & Where It Breaks

The simulation study generated 20,160,000 development datasets across 4,032 scenarios, with careful monitoring of estimation errors [s:039]. Separation was detected in 0.45% of cases (90,846 datasets), which were retained to avoid selective missing data [s:039]. Degenerate distributions with fewer than 3 events or non-events occurred in only 0.001% of cases and were treated as missing [s:039]. The heuristic shrinkage factor was inestimable in 12.25% of cases (2,470,118 datasets), where results were replaced by ML results [s:039]. Degenerate linear predictors (no variables selected) occurred in 3.22% of backward elimination runs [s:039]. The approach breaks down when: (1) predictor effects are extremely weak, causing the heuristic shrinkage factor to become negative and switch predictor effect signs [s:017]; (2) Firth's estimator introduces bias in predicted probabilities toward 0.5 due to its use of Fisher's information matrix [s:019]; (3) Lasso performs poorly with highly correlated predictors [s:023]; and (4) Ridge regression can show signs of underfitting in some circumstances [s:021]. The metamodels assumed linear main effects only, which the authors found sufficient but which may not capture complex interactions in all settings [s:038].
